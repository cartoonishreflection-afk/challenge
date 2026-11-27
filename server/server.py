"""
AgriAI Challenge Arena - Web Server & Real-Time Arena Backend
Provides HTTP static asset delivery and REST API for the Human vs AI competition platform.
Powers the Main Arena Kiosk, Audience Mobile Voting App, and Projector Display.
Zero external framework dependencies (Python stdlib + requests).
"""

import os
import sys
import json
import time
import uuid
import random
import socket
import logging
import mimetypes
from urllib.parse import urlparse, parse_qs
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

# Import local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from challenges_db import (
    CHALLENGES,
    CATEGORIES,
    get_all_challenges,
    get_challenge_by_id,
    get_challenges_by_category
)
from agronomic_ai import AgronomicAIEngine

# Ensure mime types are registered
mimetypes.add_type('application/manifest+json', '.webmanifest')
mimetypes.add_type('image/svg+xml', '.svg')
mimetypes.add_type('application/json', '.json')

logger = logging.getLogger("agriai-arena")
if not logger.handlers:
    _h = logging.StreamHandler(sys.stdout)
    _h.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] %(message)s', datefmt='%Y-%m-%d %H:%M:%S'))
    logger.addHandler(_h)
    logger.setLevel(logging.INFO)

# Determine local IP address for audience mobile connections
def get_lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return '127.0.0.1'

# Match Persistence Directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
PUBLIC_DIR = os.path.join(os.path.dirname(BASE_DIR), "public")
MATCHES_FILE = os.path.join(DATA_DIR, "matches.json")
os.makedirs(DATA_DIR, exist_ok=True)

# Global State Management
class ArenaState:
    def __init__(self):
        self.ai_engine = AgronomicAIEngine()
        self.recent_challenges = [] # Keeps track of last 5 challenges to prevent immediate repetition
        self.active_match = None
        self.live_reactions = [] # Ring buffer for floating audience reactions
        self.matches_history = self._load_matches()

    def _load_matches(self):
        if os.path.exists(MATCHES_FILE):
            try:
                with open(MATCHES_FILE, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Error loading matches.json: {e}")
        # Seed initial exhibition demo matches for immediate exciting leaderboard
        seed_data = [
            {
                "match_id": "ARENA-EXHIBIT-01",
                "participant_name": "Dr. Ananya Rao",
                "challenge_id": "SMART-AG-01",
                "challenge_title": "Autonomous Drone Pest Defense on a Zero-Budget Smallholding",
                "category": "Smart Agriculture",
                "winner": "human",
                "votes_human": 42,
                "votes_ai": 38,
                "timestamp": time.time() - 7200,
                "human_score": 92,
                "ai_score": 90,
                "hall_of_fame": True
            },
            {
                "match_id": "ARENA-EXHIBIT-02",
                "participant_name": "Kiran Patel (Student)",
                "challenge_id": "WATER-01",
                "challenge_title": "Autonomous Gravity-Fed Micro-Drip Irrigation with Zero Electronics",
                "category": "Water Management",
                "winner": "human",
                "votes_human": 55,
                "votes_ai": 41,
                "timestamp": time.time() - 3600,
                "human_score": 94,
                "ai_score": 88,
                "hall_of_fame": True
            },
            {
                "match_id": "ARENA-EXHIBIT-03",
                "participant_name": "Guest Challenger #18",
                "challenge_id": "HYDRO-01",
                "challenge_title": "Low-Tech Kratky Hydroponic Tower with Waste-Stream Nutrient Brew",
                "category": "Hydroponics",
                "winner": "ai",
                "votes_human": 31,
                "votes_ai": 49,
                "timestamp": time.time() - 1800,
                "human_score": 84,
                "ai_score": 96,
                "hall_of_fame": False
            }
        ]
        self._save_matches(seed_data)
        return seed_data

    def _save_matches(self, data):
        try:
            with open(MATCHES_FILE, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.error(f"Error saving matches.json: {e}")

    def pick_random_challenge(self, category=None):
        pool = CHALLENGES
        if category and category.lower() != "all":
            pool = [c for c in CHALLENGES if c["category"].lower() == category.lower()]
            if not pool:
                pool = CHALLENGES

        # Filter out recently used challenges if possible
        available = [c for c in pool if c["id"] not in self.recent_challenges]
        if not available:
            # If all were used, reset history
            self.recent_challenges = []
            available = pool

        selected = random.choice(available)
        self.recent_challenges.append(selected["id"])
        if len(self.recent_challenges) > 6:
            self.recent_challenges.pop(0)

        return selected

    def start_match(self, participant_name=None, challenge_id=None, time_limit=90, category=None, avatar=None):
        if challenge_id:
            challenge = get_challenge_by_id(challenge_id)
        else:
            challenge = self.pick_random_challenge(category)

        if not challenge:
            challenge = CHALLENGES[0]

        match_id = f"ARENA-{int(time.time()) % 100000:05d}-{uuid.uuid4().hex[:4].upper()}"
        name = (participant_name or "").strip()
        if not name:
            name = f"Challenger #{random.randint(10, 99)}"

        self.active_match = {
            "match_id": match_id,
            "participant_name": name,
            "avatar": avatar or "🧑‍🌾",
            "challenge": challenge,
            "time_limit": time_limit or challenge.get("time_limit", 90),
            "status": "in_progress", # in_progress -> voting -> revealed
            "start_time": time.time(),
            "human_solution": None,
            "ai_solution": None,
            "ai_meta": None,
            # Blind Mapping
            "blind_mapping": None, # {'alpha': 'human', 'beta': 'ai'} or vice versa
            "votes": {
                "alpha": 0,
                "beta": 0
            },
            "voters": set(), # IP/fingerprint to prevent duplicate clicks from same device
            "voting_open": False,
            "winner": None,
            "debrief": None
        }
        logger.info(f"Started Match: {match_id} for {name} on [{challenge['id']}] {challenge['title']}")
        return self.active_match

    def submit_human_solution(self, match_id, human_solution):
        if not self.active_match or self.active_match["match_id"] != match_id:
            raise ValueError("No active match found for this match ID.")

        self.active_match["human_solution"] = human_solution.strip()

        # Generate AgriAI Pro solution
        ai_result = self.ai_engine.generate_solution(
            self.active_match["challenge"],
            self.active_match["participant_name"]
        )
        self.active_match["ai_solution"] = ai_result["solution_text"]
        self.active_match["ai_meta"] = {
            "engine_source": ai_result["engine_source"],
            "inference_time_ms": ai_result["inference_time_ms"],
            "confidence_score": ai_result["confidence_score"]
        }

        # Randomize blind assignment (50% chance human is Alpha, 50% chance human is Beta)
        is_human_alpha = random.choice([True, False])
        if is_human_alpha:
            self.active_match["blind_mapping"] = {
                "alpha": "human",
                "beta": "ai"
            }
        else:
            self.active_match["blind_mapping"] = {
                "alpha": "ai",
                "beta": "human"
            }

        self.active_match["status"] = "voting"
        self.active_match["voting_open"] = True
        self.active_match["votes"] = {"alpha": 0, "beta": 0}
        self.active_match["voters"].clear()

        logger.info(f"Match {match_id}: Human submitted. Blind mapping initialized: Alpha={self.active_match['blind_mapping']['alpha']}, Beta={self.active_match['blind_mapping']['beta']}")
        return self.get_blind_match_state()

    def get_blind_match_state(self):
        """
        Returns the match state suitable for audience & arena display.
        Before the reveal, it strictly sanitizes solution authorship so the audience remains blind!
        """
        if not self.active_match:
            return {"active": False}

        m = self.active_match
        total_votes = m["votes"]["alpha"] + m["votes"]["beta"]
        pct_alpha = round((m["votes"]["alpha"] / total_votes * 100) if total_votes > 0 else 50)
        pct_beta = 100 - pct_alpha if total_votes > 0 else 50

        # Construct anonymous solutions
        mapping = m.get("blind_mapping")
        sol_alpha = ""
        sol_beta = ""
        if mapping:
            sol_alpha = m["human_solution"] if mapping["alpha"] == "human" else m["ai_solution"]
            sol_beta = m["human_solution"] if mapping["beta"] == "human" else m["ai_solution"]

        state = {
            "active": True,
            "match_id": m["match_id"],
            "participant_name": m["participant_name"],
            "avatar": m["avatar"],
            "challenge": m["challenge"],
            "status": m["status"],
            "voting_open": m["voting_open"],
            "time_limit": m["time_limit"],
            "solution_alpha": sol_alpha,
            "solution_beta": sol_beta,
            "votes": m["votes"],
            "total_votes": total_votes,
            "percentages": {
                "alpha": pct_alpha,
                "beta": pct_beta
            },
            "recent_reactions": self.live_reactions[-15:]
        }

        # If already revealed, attach full unblinded identities, winner, and debrief
        if m["status"] == "revealed":
            state["revealed"] = True
            state["blind_mapping"] = m["blind_mapping"]
            state["winner"] = m["winner"]
            state["debrief"] = m["debrief"]
            state["ai_meta"] = m["ai_meta"]
        else:
            state["revealed"] = False

        return state

    def cast_vote(self, target, voter_id=None):
        """
        Cast vote for 'alpha' or 'beta'.
        """
        if not self.active_match or self.active_match["status"] != "voting":
            return {"success": False, "error": "Voting is not currently active."}

        target = target.lower().strip()
        if target not in ["alpha", "beta"]:
            return {"success": False, "error": "Invalid vote target. Choose 'alpha' or 'beta'."}

        # Check voter uniqueness if provided
        if voter_id:
            if voter_id in self.active_match["voters"]:
                return {"success": False, "error": "You have already voted in this match!", "already_voted": True}
            self.active_match["voters"].add(voter_id)

        self.active_match["votes"][target] += 1
        total = self.active_match["votes"]["alpha"] + self.active_match["votes"]["beta"]
        logger.info(f"Vote cast for {target}. Total votes: {total}")
        return {
            "success": True,
            "votes": self.active_match["votes"],
            "total_votes": total
        }

    def add_reaction(self, emoji, voter_name="Audience Member"):
        """Add real-time floating audience reaction"""
        reaction = {
            "id": uuid.uuid4().hex[:6],
            "emoji": emoji,
            "voter": voter_name,
            "timestamp": time.time()
        }
        self.live_reactions.append(reaction)
        if len(self.live_reactions) > 30:
            self.live_reactions.pop(0)
        return reaction

    def reveal_match(self):
        """
        Closes voting, calculates winner, generates referee debrief,
        and saves match to leaderboard history.
        """
        if not self.active_match:
            return {"success": False, "error": "No active match to reveal."}

        m = self.active_match
        m["voting_open"] = False
        m["status"] = "revealed"

        # Determine winner based on votes
        alpha_votes = m["votes"]["alpha"]
        beta_votes = m["votes"]["beta"]
        mapping = m["blind_mapping"] or {"alpha": "human", "beta": "ai"}

        votes_human = alpha_votes if mapping["alpha"] == "human" else beta_votes
        votes_ai = alpha_votes if mapping["alpha"] == "ai" else beta_votes

        if votes_human > votes_ai:
            winner = "human"
        elif votes_ai > votes_human:
            winner = "ai"
        else:
            winner = "tie"

        m["winner"] = winner

        # Generate Agronomic Referee Debrief
        debrief = self.ai_engine.generate_referee_debrief(
            m["challenge"],
            m["human_solution"],
            m["ai_solution"],
            winner,
            votes_human,
            votes_ai,
            m["participant_name"]
        )
        m["debrief"] = debrief

        # Save to historical records
        record = {
            "match_id": m["match_id"],
            "participant_name": m["participant_name"],
            "avatar": m["avatar"],
            "challenge_id": m["challenge"]["id"],
            "challenge_title": m["challenge"]["title"],
            "category": m["challenge"]["category"],
            "winner": winner,
            "votes_human": votes_human,
            "votes_ai": votes_ai,
            "timestamp": time.time(),
            "human_score": debrief["scores"]["human"]["overall"],
            "ai_score": debrief["scores"]["ai"]["overall"],
            "hall_of_fame": (winner == "human")
        }
        self.matches_history.insert(0, record)
        self._save_matches(self.matches_history)

        logger.info(f"Match {m['match_id']} REVEALED! Winner: {winner.upper()} (Human {votes_human} - AI {votes_ai})")
        return self.get_blind_match_state()

    def get_leaderboard_stats(self):
        history = self.matches_history
        total_matches = len(history)
        human_wins = sum(1 for m in history if m.get("winner") == "human")
        ai_wins = sum(1 for m in history if m.get("winner") == "ai")
        ties = sum(1 for m in history if m.get("winner") == "tie")

        human_win_rate = round((human_wins / total_matches * 100) if total_matches > 0 else 0)

        # Filter Hall of Fame (Human victories sorted by vote margin)
        hall_of_fame = [m for m in history if m.get("winner") == "human"]
        hall_of_fame.sort(key=lambda x: (x.get("votes_human", 0) - x.get("votes_ai", 0)), reverse=True)

        return {
            "total_matches": total_matches,
            "human_wins": human_wins,
            "ai_wins": ai_wins,
            "ties": ties,
            "human_win_rate": human_win_rate,
            "hall_of_fame": hall_of_fame[:10],
            "recent_matches": history[:15]
        }


# Instantiate Singleton Arena State
arena = ArenaState()


# HTTP Request Handler
class ArenaRequestHandler(BaseHTTPRequestHandler):

    def send_cors_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_cors_headers()
        self.end_headers()

    def send_json(self, data, status_code=200):
        try:
            body = json.dumps(data, ensure_ascii=False).encode('utf-8')
            self.send_response(status_code)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.send_cors_headers()
            self.end_headers()
            self.wfile.write(body)
        except Exception as e:
            logger.error(f"Error sending JSON response: {e}")

    def read_json_body(self):
        try:
            length = int(self.headers.get('Content-Length', 0))
            if length > 0:
                raw = self.rfile.read(length).decode('utf-8')
                return json.loads(raw)
        except Exception as e:
            logger.warning(f"Error reading JSON body: {e}")
        return {}

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)

        # API Routes
        if path == '/api/health' or path == '/health':
            self.send_json({
                "status": "healthy",
                "app": "AgriAI Challenge Arena",
                "version": "1.0.0",
                "lan_ip": get_lan_ip(),
                "port": getattr(self.server, "server_port", 3001),
                "active_match": arena.active_match is not None,
                "matches_count": len(arena.matches_history),
                "gemini_connected": bool(arena.ai_engine.api_key)
            })
            return

        if path == '/api/network-info':
            port = getattr(self.server, "server_port", 3001)
            lan_ip = get_lan_ip()
            self.send_json({
                "lan_ip": lan_ip,
                "port": port,
                "local_url": f"http://localhost:{port}",
                "audience_url": f"http://{lan_ip}:{port}/audience.html",
                "projector_url": f"http://localhost:{port}/projector.html"
            })
            return

        if path == '/api/categories':
            self.send_json({"categories": CATEGORIES})
            return

        if path == '/api/challenges':
            cat = query.get('category', [None])[0]
            if cat and cat.lower() != 'all':
                challenges = get_challenges_by_category(cat)
            else:
                challenges = get_all_challenges()
            self.send_json({"challenges": challenges, "count": len(challenges)})
            return

        if path == '/api/challenges/random':
            cat = query.get('category', [None])[0]
            challenge = arena.pick_random_challenge(cat)
            self.send_json({"challenge": challenge})
            return

        if path == '/api/arena/live-state':
            self.send_json(arena.get_blind_match_state())
            return

        if path == '/api/arena/leaderboard':
            self.send_json(arena.get_leaderboard_stats())
            return

        # Static File Serving from public/
        if path == '/' or path == '':
            path = '/index.html'

        # Map clean URLs
        if path == '/audience' or path == '/vote':
            path = '/audience.html'
        elif path == '/projector' or path == '/stage':
            path = '/projector.html'

        filepath = os.path.normpath(os.path.join(PUBLIC_DIR, path.lstrip('/')))

        # Prevent directory traversal
        if not filepath.startswith(PUBLIC_DIR):
            self.send_error(403, "Forbidden")
            return

        if os.path.exists(filepath) and os.path.isfile(filepath):
            mime_type, _ = mimetypes.guess_type(filepath)
            if not mime_type:
                mime_type = 'application/octet-stream'

            try:
                with open(filepath, 'rb') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-Type', mime_type)
                self.send_header('Content-Length', str(len(content)))
                self.send_cors_headers()
                self.end_headers()
                self.wfile.write(content)
                return
            except Exception as e:
                logger.error(f"Error serving file {filepath}: {e}")
                self.send_error(500, f"Internal Error: {e}")
                return

        # Fallback to index.html for SPA routes if file not found
        fallback_index = os.path.join(PUBLIC_DIR, "index.html")
        if os.path.exists(fallback_index):
            try:
                with open(fallback_index, 'rb') as f:
                    content = f.read()
                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(content)))
                self.send_cors_headers()
                self.end_headers()
                self.wfile.write(content)
                return
            except Exception:
                pass

        self.send_error(404, "File Not Found")

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path
        body = self.read_json_body()

        if path == '/api/arena/start':
            participant = body.get('participant_name')
            challenge_id = body.get('challenge_id')
            time_limit = body.get('time_limit', 90)
            category = body.get('category')
            avatar = body.get('avatar')

            match = arena.start_match(
                participant_name=participant,
                challenge_id=challenge_id,
                time_limit=time_limit,
                category=category,
                avatar=avatar
            )
            self.send_json({"success": True, "match": arena.get_blind_match_state()})
            return

        if path == '/api/arena/submit-human':
            match_id = body.get('match_id')
            solution = body.get('solution', '')
            try:
                state = arena.submit_human_solution(match_id, solution)
                self.send_json({"success": True, "state": state})
            except Exception as e:
                self.send_json({"success": False, "error": str(e)}, status_code=400)
            return

        if path == '/api/arena/vote':
            target = body.get('target', '')
            voter_id = body.get('voter_id') or self.client_address[0]
            result = arena.cast_vote(target, voter_id)
            status_code = 200 if result.get("success") else 400
            self.send_json(result, status_code=status_code)
            return

        if path == '/api/arena/react':
            emoji = body.get('emoji', '👏')
            voter_name = body.get('voter_name', 'Audience')
            rx = arena.add_reaction(emoji, voter_name)
            self.send_json({"success": True, "reaction": rx})
            return

        if path == '/api/arena/reveal':
            result = arena.reveal_match()
            self.send_json(result)
            return

        if path == '/api/arena/admin/simulate-votes':
            # Adds test votes for fast booth demonstration
            alpha_add = body.get('alpha', random.randint(3, 8))
            beta_add = body.get('beta', random.randint(3, 8))
            if arena.active_match and arena.active_match.get("status") == "voting":
                arena.active_match["votes"]["alpha"] += alpha_add
                arena.active_match["votes"]["beta"] += beta_add
                self.send_json({
                    "success": True,
                    "votes": arena.active_match["votes"],
                    "total_votes": arena.active_match["votes"]["alpha"] + arena.active_match["votes"]["beta"]
                })
            else:
                self.send_json({"success": False, "error": "No active voting match."}, status_code=400)
            return

        if path == '/api/arena/admin/reset':
            arena.active_match = None
            arena.live_reactions.clear()
            self.send_json({"success": True, "message": "Arena reset successfully."})
            return

        self.send_error(404, "Endpoint Not Found")


def run_server(port=3001, host='0.0.0.0'):
    # Load environment variables if .env exists
    env_file = os.path.join(os.path.dirname(BASE_DIR), ".env")
    if os.path.exists(env_file):
        try:
            with open(env_file, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        k, v = line.split('=', 1)
                        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
        except Exception as e:
            logger.warning(f"Could not load .env: {e}")

    final_port = int(os.environ.get("PORT", port))
    final_host = os.environ.get("HOST", host)

    server_address = (final_host, final_port)
    httpd = ThreadingHTTPServer(server_address, ArenaRequestHandler)
    lan_ip = get_lan_ip()

    print("=" * 70)
    print("🌾  AgriAI Challenge Arena - Web Server Online")
    print("=" * 70)
    print(f"👉 Local Arena Terminal:   http://localhost:{final_port}")
    print(f"👉 Network / Mobile Vote:  http://{lan_ip}:{final_port}/audience.html")
    print(f"👉 Stage Projector View:   http://localhost:{final_port}/projector.html")
    print("=" * 70)

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nArena server shutting down...")
        httpd.server_close()

if __name__ == "__main__":
    port_arg = int(sys.argv[1]) if len(sys.argv) > 1 else 3001
    run_server(port=port_arg)

"""
AgriAI Challenge Arena - End-to-End Automated Test Suite
Validates backend API, challenge database, autonomous AI engine, blind voting, and reveal flow.
"""

import sys
import os
import time
import json
import threading

# Add server directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), "server"))
from server import ArenaState, get_all_challenges, CATEGORIES
from agronomic_ai import AgronomicAIEngine

def run_tests():
    print("=" * 70)
    print("🧪 RUNNING AGRIAI CHALLENGE ARENA VERIFICATION TESTS")
    print("=" * 70)

    # Test 1: Category & Database Validation
    print("\n[Test 1] Validating Challenge Database & Categories...")
    challenges = get_all_challenges()
    assert len(CATEGORIES) == 10, f"Expected 10 categories, found {len(CATEGORIES)}"
    assert len(challenges) >= 20, f"Expected at least 20 challenges, found {len(challenges)}"

    category_names = [c["name"] for c in CATEGORIES]
    print(f"✓ Found {len(challenges)} curated challenges across all 10 categories:")
    for cat in CATEGORIES:
        count = sum(1 for c in challenges if c["category"] == cat["name"])
        print(f"   • {cat['icon']} {cat['name']}: {count} challenges")
        assert count > 0, f"Category {cat['name']} has 0 challenges!"

    # Test 2: AI Engine Generation & Fallback
    print("\n[Test 2] Testing Agronomic AI Engine...")
    engine = AgronomicAIEngine()
    sample_challenge = challenges[0]
    gen_result = engine.generate_solution(sample_challenge, participant_name="Dr. Test")
    assert "solution_text" in gen_result and len(gen_result["solution_text"]) > 50
    assert "engine_source" in gen_result
    print(f"✓ AI Generation succeeded via: {gen_result['engine_source']}")
    print(f"   Confidence: {gen_result['confidence_score']}% | Latency: {gen_result['inference_time_ms']}ms")

    # Test 3: Arena State Machine Simulation
    print("\n[Test 3] Simulating Full Match Lifecycle (Steps 1 -> 6)...")
    arena = ArenaState()

    # Step 1 & 2: Start Match
    match = arena.start_match(
        participant_name="Sarah Chen (Innovator)",
        category="Smart Agriculture",
        time_limit=90,
        avatar="👩‍🔬"
    )
    match_id = match["match_id"]
    assert match_id.startswith("ARENA-"), "Invalid Match ID format"
    assert match["status"] == "in_progress"
    print(f"✓ Match started: {match_id} for {match['participant_name']}")

    # Step 3 & 4: Submit Human Solution & AI Dual-Stream
    human_answer = "Deploy solar UV LED light traps powered by supercapacitors and release Trichogramma parasitoids along paddy edges."
    state_after_sub = arena.submit_human_solution(match_id, human_answer)
    assert state_after_sub["status"] == "voting"
    assert state_after_sub["voting_open"] is True
    assert state_after_sub["revealed"] is False, "Authorship leaked before reveal!"
    assert state_after_sub["solution_alpha"] and state_after_sub["solution_beta"]
    print("✓ Human solution submitted. Blind mapping initialized (Solution Alpha & Beta masked).")

    # Step 5: Anonymous Audience Voting & Reactions
    v1 = arena.cast_vote("alpha", voter_id="voter_1")
    v2 = arena.cast_vote("beta", voter_id="voter_2")
    v3 = arena.cast_vote("beta", voter_id="voter_3")
    assert v1["success"] and v2["success"] and v3["success"]
    assert arena.active_match["votes"]["alpha"] == 1
    assert arena.active_match["votes"]["beta"] == 2
    
    # Cast reaction
    rx = arena.add_reaction("💡", voter_name="Visitor Bob")
    assert rx["emoji"] == "💡"
    print(f"✓ Audience voting verified: Alpha={arena.active_match['votes']['alpha']}, Beta={arena.active_match['votes']['beta']}")

    # Step 6: Dramatic Reveal
    revealed = arena.reveal_match()
    assert revealed["status"] == "revealed"
    assert revealed["revealed"] is True
    assert revealed["winner"] in ["human", "ai", "tie"]
    assert "debrief" in revealed
    scores = revealed["debrief"]["scores"]
    assert "human" in scores and "ai" in scores
    print(f"✓ Match REVEALED! Winner: {revealed['winner'].upper()}")
    print(f"   Human Score: {scores['human']['overall']}% | AI Score: {scores['ai']['overall']}%")
    print(f"   Debrief Headline: {revealed['debrief']['verdict_headline']}")

    # Test 4: Leaderboard Persistence
    print("\n[Test 4] Validating Leaderboard & Stats...")
    stats = arena.get_leaderboard_stats()
    assert stats["total_matches"] >= 1
    assert "human_win_rate" in stats
    print(f"✓ Total Matches Logged: {stats['total_matches']}")
    print(f"   Human Wins: {stats['human_wins']} | AI Wins: {stats['ai_wins']} | Win Rate: {stats['human_win_rate']}%")

    # Test 5: Static File Checks
    print("\n[Test 5] Checking Frontend Assets...")
    public_dir = os.path.join(os.path.dirname(__file__), "public")
    expected_files = [
        "index.html",
        "audience.html",
        "projector.html",
        "css/arena.css",
        "css/components.css",
        "css/animations.css",
        "js/arena-app.js",
        "js/audio-sfx.js",
        "js/certificate.js",
        "js/audience-client.js",
        "assets/logo.svg"
    ]
    for rel_path in expected_files:
        full_path = os.path.join(public_dir, rel_path)
        assert os.path.exists(full_path), f"Missing file: {rel_path}"
        size = os.path.getsize(full_path)
        print(f"✓ {rel_path} ({size} bytes)")

    print("\n" + "=" * 70)
    print("🎉 ALL TESTS PASSED SUCCESSFULLY! APPLICATION IS 100% OPERATIONAL.")
    print("=" * 70)

if __name__ == "__main__":
    run_tests()

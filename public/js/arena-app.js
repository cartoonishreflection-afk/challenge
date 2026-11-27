/**
 * AgriAI Challenge Arena - Core Client Application State Machine
 * Orchestrates Steps 1 through 7 of the Human vs AI competition workflow.
 */

class ArenaApp {
  constructor() {
    this.currentStep = 1;
    this.participant = {
      name: '',
      avatar: '🧑‍🌾'
    };
    this.currentChallenge = null;
    this.currentMatchId = null;
    this.matchData = null;

    // Timer config
    this.defaultTimerDuration = 90; // Default 90 seconds
    this.timerSecondsLeft = 90;
    this.timerInterval = null;
    this.timerRunning = false;

    // Live Voting Poller
    this.pollingInterval = null;
    this.seenReactionIds = new Set();

    // Cache of categories and challenges
    this.categories = [];
    this.challenges = [];
  }

  async init() {
    console.log("🌾 Initializing AgriAI Challenge Arena...");
    this.bindEvents();
    await this.loadInitialData();
    this.setStep(1);
    this.loadLeaderboard();
  }

  async loadInitialData() {
    try {
      const [catRes, challRes, netRes] = await Promise.all([
        fetch('/api/categories').then(r => r.json()),
        fetch('/api/challenges').then(r => r.json()),
        fetch('/api/network-info').then(r => r.json())
      ]);

      this.categories = catRes.categories || [];
      this.challenges = challRes.challenges || [];
      this.networkInfo = netRes;

      this.renderCategoryFilter();
      this.renderAdminChallengeList();
      this.updateNetworkLinks();
    } catch (e) {
      console.warn("Could not load initial data:", e);
    }
  }

  bindEvents() {
    // Navigation / Header
    document.getElementById('navLeaderboardBtn')?.addEventListener('click', () => this.setStep(7));
    document.getElementById('navAdminBtn')?.addEventListener('click', () => this.toggleAdminModal(true));
    document.getElementById('soundToggleBtn')?.addEventListener('click', (e) => this.toggleSound(e.currentTarget));
    document.getElementById('voiceToggleBtn')?.addEventListener('click', (e) => this.toggleVoice(e.currentTarget));
    document.getElementById('fullscreenBtn')?.addEventListener('click', () => this.toggleFullscreen());
    document.getElementById('brandLogo')?.addEventListener('click', () => this.setStep(1));

    // Step 1: Start Challenge
    document.getElementById('startChallengeBtn')?.addEventListener('click', () => this.handleStartChallenge());
    document.getElementById('guestQuickBtn')?.addEventListener('click', () => this.selectRandomGuest());
    
    // Avatar selector
    document.querySelectorAll('.avatar-option').forEach(el => {
      el.addEventListener('click', () => {
        document.querySelectorAll('.avatar-option').forEach(o => o.classList.remove('selected'));
        el.classList.add('selected');
        this.participant.avatar = el.getAttribute('data-avatar') || '🧑‍🌾';
        window.arenaAudio.playClick();
      });
    });

    // Step 2: Challenge Selection
    document.getElementById('spinRouletteBtn')?.addEventListener('click', () => this.spinRouletteAndPick());
    document.getElementById('categoryFilterSelect')?.addEventListener('change', () => this.spinRouletteAndPick());
    document.getElementById('proceedToBattleBtn')?.addEventListener('click', () => this.proceedToBattle());
    document.getElementById('reRollChallengeBtn')?.addEventListener('click', () => this.spinRouletteAndPick());

    // Step 3: Human Editor & Timer
    const textarea = document.getElementById('humanSolutionInput');
    textarea?.addEventListener('input', () => this.handleSolutionTyping());
    document.getElementById('submitHumanBtn')?.addEventListener('click', () => this.submitHumanSolution());
    document.getElementById('addTimeBtn')?.addEventListener('click', () => this.addTimerTime(30));
    document.getElementById('pauseTimerBtn')?.addEventListener('click', () => this.toggleTimerPause());
    
    // Quick prompt chip helpers
    document.querySelectorAll('.prompt-chip').forEach(chip => {
      chip.addEventListener('click', () => {
        const text = chip.getAttribute('data-insert') || '';
        if (textarea && text) {
          const start = textarea.selectionStart;
          const end = textarea.selectionEnd;
          textarea.value = textarea.value.substring(0, start) + text + textarea.value.substring(end);
          textarea.focus();
          textarea.selectionStart = textarea.selectionEnd = start + text.length;
          this.handleSolutionTyping();
          window.arenaAudio.playClick();
        }
      });
    });

    // Step 5: Anonymous Voting
    document.getElementById('voteAlphaBtn')?.addEventListener('click', () => this.castVote('alpha'));
    document.getElementById('voteBetaBtn')?.addEventListener('click', () => this.castVote('beta'));
    document.getElementById('triggerRevealBtn')?.addEventListener('click', () => this.triggerReveal());
    document.getElementById('audienceQrBtn')?.addEventListener('click', () => this.openAudienceModal());

    // Audience Reactions
    document.querySelectorAll('.reaction-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const emoji = btn.getAttribute('data-emoji') || '👏';
        this.castReaction(emoji);
      });
    });

    // Step 6: Reveal & Actions
    document.getElementById('viewCertBtn')?.addEventListener('click', () => {
      if (this.matchData) {
        window.CertificateEngine.showCertificateModal(this.matchData);
        window.arenaAudio.playClick();
      }
    });
    document.getElementById('downloadCertBtn')?.addEventListener('click', () => {
      if (this.matchData) {
        window.CertificateEngine.downloadCertificate(this.matchData);
        window.arenaAudio.playClick();
      }
    });
    document.getElementById('playAgainBtn')?.addEventListener('click', () => this.setStep(1));

    // Admin & Modals
    document.getElementById('closeAdminModal')?.addEventListener('click', () => this.toggleAdminModal(false));
    document.getElementById('closeQrModal')?.addEventListener('click', () => document.getElementById('audienceQrModal')?.classList.remove('active'));
    document.getElementById('closeCertModal')?.addEventListener('click', () => document.getElementById('certificateModal')?.classList.remove('active'));
    document.getElementById('adminSimulateVotesBtn')?.addEventListener('click', () => this.adminSimulateVotes());
    document.getElementById('adminResetArenaBtn')?.addEventListener('click', () => this.adminResetArena());
  }

  // --------------------------------------------------------------------------
  // STEP ROUTING
  // --------------------------------------------------------------------------
  setStep(stepNumber) {
    this.currentStep = stepNumber;
    document.querySelectorAll('.view-step').forEach(el => el.classList.remove('active'));
    
    const target = document.getElementById(`step${stepNumber}View`);
    if (target) {
      target.classList.add('active');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // Stop background polling if leaving voting step
    if (stepNumber !== 5) {
      this.stopVotingPoller();
    }

    if (stepNumber === 1) {
      this.stopTimer();
    } else if (stepNumber === 7) {
      this.loadLeaderboard();
    }

    console.log(`Arena Transition -> Step ${stepNumber}`);
  }

  // --------------------------------------------------------------------------
  // STEP 1 — START A CHALLENGE
  // --------------------------------------------------------------------------
  selectRandomGuest() {
    const guests = [
      "Visitor Maya", "Eco-Challenger Alex", "Dr. Green", "Farmer Arjun",
      "Student Sofia", "Agronomist David", "Pioneer Kai", "Bio-Engineer Elena"
    ];
    const name = guests[Math.floor(Math.random() * guests.length)];
    const input = document.getElementById('participantNameInput');
    if (input) {
      input.value = name;
      window.arenaAudio.playClick();
    }
  }

  async handleStartChallenge() {
    const nameInput = document.getElementById('participantNameInput');
    let name = (nameInput ? nameInput.value : '').trim();
    if (!name) {
      name = `Challenger #${Math.floor(Math.random() * 89) + 10}`;
      if (nameInput) nameInput.value = name;
    }
    this.participant.name = name;

    window.arenaAudio.playStartChord();
    window.arenaAudio.speak(`Welcome ${name} to the AgriAI Challenge Arena.`);

    // Proceed to Step 2: Challenge Selection Roulette
    this.setStep(2);
    this.spinRouletteAndPick();
  }

  // --------------------------------------------------------------------------
  // STEP 2 — RANDOM CHALLENGE SELECTION & ROULETTE
  // --------------------------------------------------------------------------
  renderCategoryFilter() {
    const sel = document.getElementById('categoryFilterSelect');
    if (!sel) return;
    sel.innerHTML = '<option value="all">🌟 All Categories (Random Shuffle)</option>';
    this.categories.forEach(c => {
      const opt = document.createElement('option');
      opt.value = c.name;
      opt.textContent = `${c.icon} ${c.name}`;
      sel.appendChild(opt);
    });
  }

  async spinRouletteAndPick(manualChallengeId = null) {
    const rouletteContainer = document.getElementById('rouletteContainer');
    const rouletteIcon = document.getElementById('rouletteIcon');
    const rouletteCategory = document.getElementById('rouletteCategory');
    const rouletteTitle = document.getElementById('rouletteTitle');
    const selectedDetails = document.getElementById('selectedChallengeDetails');

    if (selectedDetails) selectedDetails.style.display = 'none';

    // Roulette Shuffling Animation (Cycles rapidly through categories)
    let ticks = 0;
    const maxTicks = 12;
    const interval = setInterval(() => {
      ticks++;
      window.arenaAudio.playRouletteTick();
      const randomCat = this.categories[Math.floor(Math.random() * this.categories.length)] || { name: 'Smart Agriculture', icon: '🌾' };
      if (rouletteIcon) rouletteIcon.textContent = randomCat.icon;
      if (rouletteCategory) rouletteCategory.textContent = randomCat.name;
      if (rouletteTitle) rouletteTitle.textContent = "Scanning Challenge Matrix...";

      if (ticks >= maxTicks) {
        clearInterval(interval);
        this._finalizeChallengeSelection(manualChallengeId);
      }
    }, 90);
  }

  async _finalizeChallengeSelection(manualChallengeId = null) {
    const sel = document.getElementById('categoryFilterSelect');
    const selectedCategory = sel ? sel.value : 'all';

    let challenge = null;

    if (manualChallengeId) {
      challenge = this.challenges.find(c => c.id === manualChallengeId);
    } else {
      try {
        const url = `/api/challenges/random?category=${encodeURIComponent(selectedCategory)}`;
        const res = await fetch(url).then(r => r.json());
        challenge = res.challenge;
      } catch (e) {
        console.warn("Random API call failed, selecting locally:", e);
      }
    }

    if (!challenge) {
      challenge = this.challenges[0];
    }

    this.currentChallenge = challenge;

    // Update Roulette Display
    const rouletteIcon = document.getElementById('rouletteIcon');
    const rouletteCategory = document.getElementById('rouletteCategory');
    const rouletteTitle = document.getElementById('rouletteTitle');
    const selectedDetails = document.getElementById('selectedChallengeDetails');

    if (rouletteIcon) rouletteIcon.textContent = challenge.category_icon || '🌾';
    if (rouletteCategory) rouletteCategory.textContent = challenge.category;
    if (rouletteTitle) rouletteTitle.textContent = challenge.title;

    // Render Challenge Detail Card
    this.renderChallengeCard(challenge);

    if (selectedDetails) {
      selectedDetails.style.display = 'block';
      selectedDetails.classList.add('anim-shuffle');
    }

    window.arenaAudio.playChallengeChime();
    window.arenaAudio.speak(`Selected Challenge: ${challenge.title}.`);
  }

  renderChallengeCard(c) {
    document.getElementById('cardCategoryBadge').textContent = `${c.category_icon || ''} ${c.category}`;
    document.getElementById('cardDifficultyBadge').textContent = c.difficulty || 'Intermediate';
    document.getElementById('cardIdBadge').textContent = c.id;
    document.getElementById('cardTitle').textContent = c.title;
    document.getElementById('cardScenario').textContent = c.scenario;
    document.getElementById('cardCrisis').textContent = c.core_crisis;

    // Constraints
    const constList = document.getElementById('cardConstraintsList');
    if (constList) {
      constList.innerHTML = '';
      (c.constraints || []).forEach(item => {
        const li = document.createElement('li');
        li.textContent = item;
        constList.appendChild(li);
      });
    }

    // Key Questions
    const questList = document.getElementById('cardQuestionsList');
    if (questList) {
      questList.innerHTML = '';
      (c.key_questions || []).forEach(item => {
        const li = document.createElement('li');
        li.textContent = item;
        questList.appendChild(li);
      });
    }

    // Set recommended timer
    this.defaultTimerDuration = c.time_limit || 90;
  }

  async proceedToBattle() {
    if (!this.currentChallenge) return;

    // Call server to start match
    try {
      const res = await fetch('/api/arena/start', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          participant_name: this.participant.name,
          avatar: this.participant.avatar,
          challenge_id: this.currentChallenge.id,
          time_limit: this.defaultTimerDuration
        })
      }).then(r => r.json());

      if (res.match) {
        this.currentMatchId = res.match.match_id;
      }
    } catch (e) {
      console.warn("Could not start server match:", e);
      this.currentMatchId = `ARENA-${Date.now() % 10000}`;
    }

    // Populate Battle View Header
    document.getElementById('battleParticipantBadge').textContent = `${this.participant.avatar} ${this.participant.name}`;
    document.getElementById('battleChallengeTitle').textContent = this.currentChallenge.title;
    document.getElementById('battleCrisisSummary').textContent = this.currentChallenge.core_crisis;

    // Clear Textarea
    const textarea = document.getElementById('humanSolutionInput');
    if (textarea) textarea.value = '';

    // Render keyword targets
    this.renderKeywordChecklist(this.currentChallenge.keywords || []);
    this.handleSolutionTyping();

    // Move to Step 3
    this.setStep(3);
    this.startTimer(this.defaultTimerDuration);
    window.arenaAudio.playStartChord();
    window.arenaAudio.speak(`Arena match started. You have ${this.defaultTimerDuration} seconds. Good luck!`);
  }

  // --------------------------------------------------------------------------
  // STEP 3 — HUMAN ANSWER & TIMER
  // --------------------------------------------------------------------------
  startTimer(durationSeconds) {
    this.stopTimer();
    this.timerSecondsLeft = durationSeconds;
    this.timerRunning = true;
    this.updateTimerDisplay();

    this.timerInterval = setInterval(() => {
      if (!this.timerRunning) return;

      this.timerSecondsLeft--;
      this.updateTimerDisplay();

      const isUrgent = this.timerSecondsLeft <= 15;
      if (this.timerSecondsLeft <= 15 && this.timerSecondsLeft > 0) {
        window.arenaAudio.playTimerTick(true);
      } else if (this.timerSecondsLeft % 10 === 0 && this.timerSecondsLeft > 0) {
        window.arenaAudio.playTimerTick(false);
      }

      if (this.timerSecondsLeft <= 0) {
        this.stopTimer();
        window.arenaAudio.speak("Time has expired! Submitting your solution.");
        this.submitHumanSolution(true); // Auto-submit
      }
    }, 1000);
  }

  stopTimer() {
    if (this.timerInterval) {
      clearInterval(this.timerInterval);
      this.timerInterval = null;
    }
    this.timerRunning = false;
  }

  toggleTimerPause() {
    this.timerRunning = !this.timerRunning;
    const btn = document.getElementById('pauseTimerBtn');
    if (btn) {
      btn.textContent = this.timerRunning ? '⏸️ Pause' : '▶️ Resume';
    }
    window.arenaAudio.playClick();
  }

  addTimerTime(secondsToAdd = 30) {
    this.timerSecondsLeft += secondsToAdd;
    this.updateTimerDisplay();
    window.arenaAudio.playClick();
  }

  updateTimerDisplay() {
    const mins = Math.floor(this.timerSecondsLeft / 60);
    const secs = this.timerSecondsLeft % 60;
    const formatted = `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;

    const digitalEl = document.getElementById('timerDigital');
    if (digitalEl) digitalEl.textContent = formatted;

    // SVG Circle progress
    const circle = document.getElementById('timerCircleProgress');
    if (circle) {
      const maxOffset = 471; // 2 * PI * r (r=75)
      const ratio = Math.max(0, this.timerSecondsLeft / this.defaultTimerDuration);
      circle.style.strokeDashoffset = maxOffset * (1 - ratio);

      circle.classList.remove('warning', 'danger');
      if (this.timerSecondsLeft <= 15) {
        circle.classList.add('danger');
      } else if (this.timerSecondsLeft <= 30) {
        circle.classList.add('warning');
      }
    }
  }

  renderKeywordChecklist(keywords) {
    const container = document.getElementById('detectedKeywordsWrap');
    if (!container) return;
    container.innerHTML = '';
    keywords.forEach(kw => {
      const span = document.createElement('span');
      span.className = 'keyword-pill';
      span.setAttribute('data-kw', kw.toLowerCase());
      span.textContent = kw;
      container.appendChild(span);
    });
  }

  handleSolutionTyping() {
    const textarea = document.getElementById('humanSolutionInput');
    const text = textarea ? textarea.value : '';
    const words = text.trim() ? text.trim().split(/\s+/).length : 0;
    const chars = text.length;

    document.getElementById('wordCountDisplay').textContent = `${words} words`;
    document.getElementById('charCountDisplay').textContent = `${chars} chars`;

    // Highlight matched keywords
    const textLower = text.toLowerCase();
    document.querySelectorAll('.keyword-pill').forEach(pill => {
      const kw = pill.getAttribute('data-kw');
      if (kw && textLower.includes(kw)) {
        pill.classList.add('matched');
      } else {
        pill.classList.remove('matched');
      }
    });
  }

  async submitHumanSolution(isAuto = false) {
    this.stopTimer();
    const textarea = document.getElementById('humanSolutionInput');
    let solution = textarea ? textarea.value.trim() : '';
    
    if (!solution) {
      solution = "Deploy decentralized micro-irrigation and organic bio-fertilizer traps to alleviate acute stress.";
    }

    window.arenaAudio.playSubmitBeep();

    // Show processing indicator / modal
    document.getElementById('processingOverlay')?.classList.add('active');

    try {
      const res = await fetch('/api/arena/submit-human', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          match_id: this.currentMatchId,
          solution: solution
        })
      }).then(r => r.json());

      document.getElementById('processingOverlay')?.classList.remove('active');

      if (res.success && res.state) {
        this.setupVotingArena(res.state);
      }
    } catch (e) {
      document.getElementById('processingOverlay')?.classList.remove('active');
      console.error("Submission failed:", e);
      alert("Submission error. Proceeding to voting with offline engine.");
    }
  }

  // --------------------------------------------------------------------------
  // STEP 5 — ANONYMOUS BLIND AUDIENCE VOTING
  // --------------------------------------------------------------------------
  setupVotingArena(state) {
    this.matchData = state;

    document.getElementById('votingChallengeTitle').textContent = state.challenge.title;
    document.getElementById('solutionAlphaContent').innerHTML = this.formatMarkdown(state.solution_alpha);
    document.getElementById('solutionBetaContent').innerHTML = this.formatMarkdown(state.solution_beta);

    this.updateVotingBars(state.votes, state.percentages);

    // Reset button states
    document.getElementById('voteAlphaBtn')?.removeAttribute('disabled');
    document.getElementById('voteBetaBtn')?.removeAttribute('disabled');

    // Transition to Step 5
    this.setStep(5);
    window.arenaAudio.speak("Both solutions are prepared. Audience voting is now open! Which solution do you support: Alpha or Beta?");
    
    // Start live polling for multi-device audience votes
    this.startVotingPoller();
  }

  formatMarkdown(text) {
    if (!text) return '';
    return text
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/(\r\n|\n)/g, '<br>');
  }

  async castVote(target) {
    window.arenaAudio.playVoteCast();
    
    try {
      const res = await fetch('/api/arena/vote', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          target: target,
          voter_id: 'host_' + Math.random().toString(36).substring(7)
        })
      }).then(r => r.json());

      if (res.success) {
        const total = res.votes.alpha + res.votes.beta;
        const pctA = Math.round((res.votes.alpha / total) * 100);
        const pctB = 100 - pctA;
        this.updateVotingBars(res.votes, { alpha: pctA, beta: pctB });
      }
    } catch (e) {
      console.warn("Vote casting error:", e);
    }
  }

  async castReaction(emoji) {
    window.arenaAudio.playReactionPop();
    this.spawnFloatingEmoji(emoji);

    try {
      await fetch('/api/arena/react', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ emoji: emoji, voter_name: this.participant.name })
      });
    } catch (e) {
      // Ignore reaction network failures
    }
  }

  spawnFloatingEmoji(emoji) {
    const container = document.getElementById('liveReactionStream');
    if (!container) return;

    const el = document.createElement('div');
    el.className = 'floating-emoji';
    el.textContent = emoji;
    el.style.left = `${Math.floor(Math.random() * 80) - 40}px`;
    container.appendChild(el);

    setTimeout(() => el.remove(), 3000);
  }

  updateVotingBars(votes, percentages) {
    const total = votes.alpha + votes.beta;
    const barA = document.getElementById('voteFillAlpha');
    const barB = document.getElementById('voteFillBeta');
    const label = document.getElementById('voteMeterLabel');
    const countA = document.getElementById('countAlpha');
    const countB = document.getElementById('countBeta');

    if (barA) barA.style.width = `${percentages.alpha}%`;
    if (barB) barB.style.width = `${percentages.beta}%`;
    if (label) label.textContent = `${percentages.alpha}% ALPHA  vs  ${percentages.beta}% BETA (${total} Votes)`;
    if (countA) countA.textContent = `${votes.alpha} votes`;
    if (countB) countB.textContent = `${votes.beta} votes`;
  }

  startVotingPoller() {
    this.stopVotingPoller();
    this.pollingInterval = setInterval(async () => {
      try {
        const res = await fetch('/api/arena/live-state').then(r => r.json());
        if (res.active && res.status === 'voting') {
          this.updateVotingBars(res.votes, res.percentages);

          // Handle new floating reactions
          (res.recent_reactions || []).forEach(rx => {
            if (!this.seenReactionIds.has(rx.id)) {
              this.seenReactionIds.add(rx.id);
              this.spawnFloatingEmoji(rx.emoji);
            }
          });
        }
      } catch (e) {
        // Polling silent catch
      }
    }, 1500);
  }

  stopVotingPoller() {
    if (this.pollingInterval) {
      clearInterval(this.pollingInterval);
      this.pollingInterval = null;
    }
  }

  // --------------------------------------------------------------------------
  // STEP 6 — THE DRAMATIC REVEAL
  // --------------------------------------------------------------------------
  async triggerReveal() {
    this.stopVotingPoller();
    window.arenaAudio.playStartChord();
    window.arenaAudio.speak("The audience voting is closed. Preparing for the big reveal! Three... Two... One... Unmask!");

    try {
      const res = await fetch('/api/arena/reveal', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
      }).then(r => r.json());

      this.matchData = res;
      this.renderRevealScreen(res);
      this.setStep(6);

      window.arenaAudio.playRevealFanfare();
      this.launchConfetti();

      // Announce outcome
      const debrief = res.debrief;
      if (debrief && debrief.verdict_headline) {
        window.arenaAudio.speak(debrief.verdict_headline);
      }
    } catch (e) {
      console.error("Reveal failed:", e);
      alert("Error generating reveal. Please check server.");
    }
  }

  renderRevealScreen(data) {
    const mapping = data.blind_mapping || { alpha: 'human', beta: 'ai' };
    const winner = data.winner; // 'human', 'ai', 'tie'
    const debrief = data.debrief || {};

    // Solution Authorship Badges
    const badgeA = document.getElementById('revealBadgeAlpha');
    const badgeB = document.getElementById('revealBadgeBeta');

    if (badgeA) {
      const isHuman = mapping.alpha === 'human';
      badgeA.innerHTML = isHuman 
        ? `<span>🧑‍🌾 ${data.participant_name} (Human)</span>` 
        : `<span>🤖 AgriAI Pro (AI Core)</span>`;
      badgeA.className = isHuman ? 'badge-tag badge-category' : 'badge-tag badge-difficulty';
    }

    if (badgeB) {
      const isHuman = mapping.beta === 'human';
      badgeB.innerHTML = isHuman 
        ? `<span>🧑‍🌾 ${data.participant_name} (Human)</span>` 
        : `<span>🤖 AgriAI Pro (AI Core)</span>`;
      badgeB.className = isHuman ? 'badge-tag badge-category' : 'badge-tag badge-difficulty';
    }

    // Winner Crown & Title
    const crown = document.getElementById('revealWinnerCrown');
    const title = document.getElementById('revealWinnerTitle');
    const body = document.getElementById('revealWinnerBody');
    const synergy = document.getElementById('revealSynergyText');

    if (winner === 'human') {
      if (crown) crown.textContent = '🏆';
      if (title) {
        title.textContent = `HUMAN TRIUMPH: ${data.participant_name.toUpperCase()} WINS!`;
        title.className = 'winner-title winner-human';
      }
    } else if (winner === 'ai') {
      if (crown) crown.textContent = '🤖';
      if (title) {
        title.textContent = 'AGRIAI PRO TAKES THE ARENA CROWN!';
        title.className = 'winner-title winner-ai';
      }
    } else {
      if (crown) crown.textContent = '🤝';
      if (title) {
        title.textContent = 'A REMARKABLE DEAD-HEAT TIE!';
        title.className = 'winner-title winner-tie';
      }
    }

    if (body) body.textContent = debrief.verdict_body || '';
    if (synergy) synergy.innerHTML = this.formatMarkdown(debrief.synergy_synthesis || '');

    // Render Strengths
    const strengthsList = document.getElementById('revealHumanStrengthsList');
    if (strengthsList) {
      strengthsList.innerHTML = '';
      (debrief.human_strengths || []).forEach(st => {
        const li = document.createElement('li');
        li.innerHTML = this.formatMarkdown(st);
        strengthsList.appendChild(li);
      });
    }

    // Render Scores & Bars
    const scores = debrief.scores || {
      human: { feasibility: 90, innovation: 92, ecological: 94, cost_efficiency: 90, overall: 91 },
      ai: { feasibility: 94, innovation: 96, ecological: 98, cost_efficiency: 92, overall: 95 }
    };

    document.getElementById('humanScoreOverall').textContent = `${scores.human.overall}%`;
    document.getElementById('aiScoreOverall').textContent = `${scores.ai.overall}%`;

    document.getElementById('barHumanFeasibility').style.width = `${scores.human.feasibility}%`;
    document.getElementById('barHumanInnovation').style.width = `${scores.human.innovation}%`;
    document.getElementById('barHumanEco').style.width = `${scores.human.ecological}%`;
    document.getElementById('barHumanCost').style.width = `${scores.human.cost_efficiency}%`;

    document.getElementById('barAiFeasibility').style.width = `${scores.ai.feasibility}%`;
    document.getElementById('barAiInnovation').style.width = `${scores.ai.innovation}%`;
    document.getElementById('barAiEco').style.width = `${scores.ai.ecological}%`;
    document.getElementById('barAiCost').style.width = `${scores.ai.cost_efficiency}%`;

    document.getElementById('valHumanFeasibility').textContent = `${scores.human.feasibility}%`;
    document.getElementById('valHumanInnovation').textContent = `${scores.human.innovation}%`;
    document.getElementById('valHumanEco').textContent = `${scores.human.ecological}%`;
    document.getElementById('valHumanCost').textContent = `${scores.human.cost_efficiency}%`;

    document.getElementById('valAiFeasibility').textContent = `${scores.ai.feasibility}%`;
    document.getElementById('valAiInnovation').textContent = `${scores.ai.innovation}%`;
    document.getElementById('valAiEco').textContent = `${scores.ai.ecological}%`;
    document.getElementById('valAiCost').textContent = `${scores.ai.cost_efficiency}%`;
  }

  launchConfetti() {
    const colors = ['#10b981', '#06b6d4', '#f59e0b', '#3b82f6', '#ec4899', '#ffffff'];
    for (let i = 0; i < 70; i++) {
      const p = document.createElement('div');
      p.className = 'confetti-particle';
      p.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
      p.style.left = `${Math.random() * 100}vw`;
      p.style.top = '-20px';
      p.style.animationDuration = `${2 + Math.random() * 2}s`;
      p.style.transform = `rotate(${Math.random() * 360}deg)`;
      document.body.appendChild(p);

      setTimeout(() => p.remove(), 4000);
    }
  }

  // --------------------------------------------------------------------------
  // STEP 7 — LEADERBOARD & HALL OF FAME
  // --------------------------------------------------------------------------
  async loadLeaderboard() {
    try {
      const res = await fetch('/api/arena/leaderboard').then(r => r.json());
      
      document.getElementById('statTotalMatches').textContent = res.total_matches || 0;
      document.getElementById('statHumanWins').textContent = res.human_wins || 0;
      document.getElementById('statAiWins').textContent = res.ai_wins || 0;
      document.getElementById('statWinRate').textContent = `${res.human_win_rate || 0}%`;

      // Hall of Fame Table
      const hofTable = document.getElementById('hallOfFameTableBody');
      if (hofTable) {
        hofTable.innerHTML = '';
        (res.hall_of_fame || []).forEach((m, idx) => {
          const tr = document.createElement('tr');
          tr.innerHTML = `
            <td><strong>#${idx + 1}</strong></td>
            <td><strong>${m.participant_name}</strong></td>
            <td><span class="badge-tag badge-category">${m.category}</span></td>
            <td>${m.challenge_title}</td>
            <td><strong style="color: #34d399;">${m.votes_human}</strong> vs ${m.votes_ai}</td>
            <td><strong style="color: #f59e0b;">${m.human_score}%</strong></td>
          `;
          hofTable.appendChild(tr);
        });
      }

      // Recent Matches Table
      const recTable = document.getElementById('recentMatchesTableBody');
      if (recTable) {
        recTable.innerHTML = '';
        (res.recent_matches || []).forEach(m => {
          const isHuman = m.winner === 'human';
          const winnerTag = isHuman 
            ? `<span style="color: #34d399; font-weight: bold;">🧑‍🌾 Human (${m.votes_human})</span>`
            : (m.winner === 'tie' ? '<span style="color: #f59e0b; font-weight: bold;">🤝 Tie</span>' : `<span style="color: #06b6d4; font-weight: bold;">🤖 AI (${m.votes_ai})</span>`);
          
          const tr = document.createElement('tr');
          tr.innerHTML = `
            <td><code>${m.match_id}</code></td>
            <td>${m.participant_name}</td>
            <td>${m.category}</td>
            <td>${winnerTag}</td>
            <td>${m.human_score}% / ${m.ai_score}%</td>
          `;
          recTable.appendChild(tr);
        });
      }
    } catch (e) {
      console.warn("Could not load leaderboard:", e);
    }
  }

  // --------------------------------------------------------------------------
  // MODALS, AUDIO & ADMIN TOOLS
  // --------------------------------------------------------------------------
  toggleSound(buttonEl) {
    const isEnabled = window.arenaAudio.toggleSound();
    buttonEl.innerHTML = isEnabled ? '🔊 Sound: ON' : '🔇 Sound: OFF';
    buttonEl.classList.toggle('btn-secondary', !isEnabled);
    buttonEl.classList.toggle('btn-cyan', isEnabled);
    if (isEnabled) window.arenaAudio.playClick();
  }

  toggleVoice(buttonEl) {
    const isEnabled = window.arenaAudio.toggleVoice();
    buttonEl.innerHTML = isEnabled ? '🗣️ Announcer: ON' : '🗣️ Announcer: OFF';
    buttonEl.classList.toggle('btn-secondary', !isEnabled);
    buttonEl.classList.toggle('btn-cyan', isEnabled);
    if (isEnabled) window.arenaAudio.speak("Voice announcer enabled.");
  }

  toggleFullscreen() {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().catch(() => {});
    } else {
      if (document.exitFullscreen) document.exitFullscreen();
    }
    window.arenaAudio.playClick();
  }

  openAudienceModal() {
    const modal = document.getElementById('audienceQrModal');
    if (modal) {
      modal.classList.add('active');
      window.arenaAudio.playClick();
    }
  }

  toggleAdminModal(open) {
    const modal = document.getElementById('adminModal');
    if (modal) {
      modal.classList.toggle('active', open);
      window.arenaAudio.playClick();
    }
  }

  renderAdminChallengeList() {
    const list = document.getElementById('adminChallengeList');
    if (!list) return;
    list.innerHTML = '';
    this.challenges.forEach(c => {
      const item = document.createElement('div');
      item.style.padding = '0.6rem 0.8rem';
      item.style.borderBottom = '1px solid var(--border-color)';
      item.style.display = 'flex';
      item.style.justifyContent = 'space-between';
      item.style.alignItems = 'center';
      item.innerHTML = `
        <div>
          <strong>${c.category_icon || ''} ${c.title}</strong>
          <div style="font-size: 0.75rem; color: var(--text-muted);">${c.category} • ${c.difficulty}</div>
        </div>
        <button class="btn btn-secondary" style="font-size: 0.75rem; padding: 0.3rem 0.6rem;">Select</button>
      `;
      item.querySelector('button').addEventListener('click', () => {
        this.toggleAdminModal(false);
        this.setStep(2);
        this.spinRouletteAndPick(c.id);
      });
      list.appendChild(item);
    });
  }

  async adminSimulateVotes() {
    try {
      const res = await fetch('/api/arena/admin/simulate-votes', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ alpha: 5, beta: 4 })
      }).then(r => r.json());

      if (res.success) {
        window.arenaAudio.playVoteCast();
        alert(`Injected simulated votes! Total votes: ${res.total_votes}`);
      } else {
        alert(res.error || "Failed to simulate votes.");
      }
    } catch (e) {
      alert("Error contacting server.");
    }
  }

  async adminResetArena() {
    if (confirm("Reset current match and arena state?")) {
      try {
        await fetch('/api/arena/admin/reset', { method: 'POST' });
        this.setStep(1);
        this.toggleAdminModal(false);
        alert("Arena state reset.");
      } catch (e) {
        alert("Error resetting arena.");
      }
    }
  }

  updateNetworkLinks() {
    if (!this.networkInfo) return;
    const url = this.networkInfo.audience_url;
    const linkEl = document.getElementById('audienceUrlDisplay');
    const qrEl = document.getElementById('audienceQrImage');
    
    if (linkEl) {
      linkEl.textContent = url;
      linkEl.href = url;
    }

    if (qrEl) {
      // Use standard quickqr / google chart QR generator with offline fallback
      qrEl.src = `https://api.qrserver.com/v1/create-qr-code/?size=240x240&data=${encodeURIComponent(url)}`;
    }
  }
}

// Bootstrap when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
  window.arena = new ArenaApp();
  window.arena.init();
});

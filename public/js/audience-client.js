/**
 * AgriAI Challenge Arena - Audience Mobile Client
 * Lightweight, touch-optimized polling client for audience voting from smartphones.
 */

class AudienceClient {
  constructor() {
    this.voterId = this._getOrCreateVoterId();
    this.hasVotedCurrentMatch = false;
    this.currentMatchId = null;
    this.pollInterval = null;
  }

  _getOrCreateVoterId() {
    let id = localStorage.getItem('agriai_voter_id');
    if (!id) {
      id = 'voter_' + Math.random().toString(36).substring(2, 9);
      localStorage.setItem('agriai_voter_id', id);
    }
    return id;
  }

  init() {
    console.log("📱 Audience Voting Client Loaded. Voter ID:", this.voterId);
    this.bindEvents();
    this.startPolling();
  }

  bindEvents() {
    document.getElementById('audienceVoteAlphaBtn')?.addEventListener('click', () => this.castVote('alpha'));
    document.getElementById('audienceVoteBetaBtn')?.addEventListener('click', () => this.castVote('beta'));

    document.querySelectorAll('.mob-reaction-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const emoji = btn.getAttribute('data-emoji') || '👏';
        this.sendReaction(emoji);
      });
    });
  }

  async startPolling() {
    await this.pollState();
    this.pollInterval = setInterval(() => this.pollState(), 1500);
  }

  async pollState() {
    try {
      const res = await fetch('/api/arena/live-state').then(r => r.json());
      this.renderState(res);
    } catch (e) {
      this.setConnectionStatus(false);
    }
  }

  setConnectionStatus(online) {
    const el = document.getElementById('connectionStatusPill');
    if (el) {
      el.textContent = online ? '🟢 Connected' : '🔴 Reconnecting...';
      el.style.borderColor = online ? '#10b981' : '#ef4444';
      el.style.color = online ? '#34d399' : '#f87171';
    }
  }

  renderState(state) {
    this.setConnectionStatus(true);

    if (!state.active) {
      this.showView('waitingView');
      document.getElementById('waitingSubtext').textContent = "Waiting for the arena host to initiate a challenge...";
      return;
    }

    // Detect if new match started
    if (this.currentMatchId !== state.match_id) {
      this.currentMatchId = state.match_id;
      this.hasVotedCurrentMatch = false;
      this.resetVoteButtons();
    }

    // Match Header Info
    document.getElementById('mobParticipantBadge').textContent = `${state.avatar || '🧑‍🌾'} ${state.participant_name}`;
    document.getElementById('mobChallengeTitle').textContent = state.challenge ? state.challenge.title : 'Agronomic Challenge';
    document.getElementById('mobCategoryBadge').textContent = state.challenge ? `${state.challenge.category_icon || ''} ${state.challenge.category}` : '';

    if (state.status === 'in_progress') {
      this.showView('draftingView');
      document.getElementById('draftingStatusMsg').textContent = `${state.participant_name} is currently formulating their solution in the console. Prepare to vote soon!`;
    } else if (state.status === 'voting') {
      this.showView('votingView');
      this.renderVotingCards(state);
    } else if (state.status === 'revealed') {
      this.showView('revealedView');
      this.renderRevealedOutcome(state);
    }
  }

  showView(viewId) {
    ['waitingView', 'draftingView', 'votingView', 'revealedView'].forEach(id => {
      const el = document.getElementById(id);
      if (el) el.style.display = (id === viewId) ? 'block' : 'none';
    });
  }

  renderVotingCards(state) {
    document.getElementById('mobAlphaText').innerHTML = this.formatMarkdown(state.solution_alpha);
    document.getElementById('mobBetaText').innerHTML = this.formatMarkdown(state.solution_beta);

    const total = state.votes.alpha + state.votes.beta;
    const pctA = state.percentages.alpha;
    const pctB = state.percentages.beta;

    document.getElementById('mobVoteFillAlpha').style.width = `${pctA}%`;
    document.getElementById('mobVoteFillBeta').style.width = `${pctB}%`;
    document.getElementById('mobVoteMeterLabel').textContent = `${pctA}% ALPHA vs ${pctB}% BETA (${total} Votes)`;

    if (this.hasVotedCurrentMatch) {
      document.getElementById('voteConfirmationMsg').style.display = 'block';
    } else {
      document.getElementById('voteConfirmationMsg').style.display = 'none';
    }
  }

  renderRevealedOutcome(state) {
    const winner = state.winner;
    const debrief = state.debrief || {};

    const titleEl = document.getElementById('mobWinnerTitle');
    const bodyEl = document.getElementById('mobWinnerBody');

    if (winner === 'human') {
      titleEl.textContent = `🏆 ${state.participant_name.toUpperCase()} WINS!`;
      titleEl.style.color = '#34d399';
    } else if (winner === 'ai') {
      titleEl.textContent = '🤖 AGRIAI PRO WINS!';
      titleEl.style.color = '#06b6d4';
    } else {
      titleEl.textContent = '🤝 REMARKABLE TIE!';
      titleEl.style.color = '#f59e0b';
    }

    if (bodyEl) bodyEl.textContent = debrief.verdict_body || 'The audience evaluation is complete.';

    const mapping = state.blind_mapping || { alpha: 'human', beta: 'ai' };
    document.getElementById('mobUnmaskedAlpha').textContent = mapping.alpha === 'human' ? `🧑‍🌾 ${state.participant_name} (Human)` : '🤖 AgriAI Pro (AI)';
    document.getElementById('mobUnmaskedBeta').textContent = mapping.beta === 'human' ? `🧑‍🌾 ${state.participant_name} (Human)` : '🤖 AgriAI Pro (AI)';
  }

  async castVote(target) {
    if (this.hasVotedCurrentMatch) return;

    try {
      const res = await fetch('/api/arena/vote', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ target: target, voter_id: this.voterId })
      }).then(r => r.json());

      if (res.success) {
        this.hasVotedCurrentMatch = true;
        this.disableVoteButtons(target);
      } else {
        if (res.already_voted) {
          this.hasVotedCurrentMatch = true;
          this.disableVoteButtons(target);
        }
      }
    } catch (e) {
      console.warn("Vote failed:", e);
    }
  }

  disableVoteButtons(votedFor) {
    const btnA = document.getElementById('audienceVoteAlphaBtn');
    const btnB = document.getElementById('audienceVoteBetaBtn');
    if (btnA) {
      btnA.disabled = true;
      btnA.style.opacity = votedFor === 'alpha' ? '1' : '0.4';
      if (votedFor === 'alpha') btnA.textContent = '✓ VOTED ALPHA';
    }
    if (btnB) {
      btnB.disabled = true;
      btnB.style.opacity = votedFor === 'beta' ? '1' : '0.4';
      if (votedFor === 'beta') btnB.textContent = '✓ VOTED BETA';
    }
    document.getElementById('voteConfirmationMsg').style.display = 'block';
  }

  resetVoteButtons() {
    const btnA = document.getElementById('audienceVoteAlphaBtn');
    const btnB = document.getElementById('audienceVoteBetaBtn');
    if (btnA) {
      btnA.disabled = false;
      btnA.style.opacity = '1';
      btnA.textContent = '🗳️ VOTE SOLUTION ALPHA';
    }
    if (btnB) {
      btnB.disabled = false;
      btnB.style.opacity = '1';
      btnB.textContent = '🗳️ VOTE SOLUTION BETA';
    }
  }

  async sendReaction(emoji) {
    // Vibrate phone if supported
    if (navigator.vibrate) navigator.vibrate(30);

    try {
      await fetch('/api/arena/react', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ emoji: emoji, voter_name: 'Audience Mobile' })
      });
    } catch (e) {
      // Ignore
    }
  }

  formatMarkdown(text) {
    if (!text) return '';
    return text
      .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
      .replace(/\*(.*?)\*/g, '<em>$1</em>')
      .replace(/(\r\n|\n)/g, '<br>');
  }
}

document.addEventListener('DOMContentLoaded', () => {
  window.audienceClient = new AudienceClient();
  window.audienceClient.init();
});

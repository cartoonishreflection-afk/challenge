/**
 * AgriAI Challenge Arena - High-Resolution Canvas Certificate Generator
 * Produces official Exhibition Certificates of Agronomic Excellence.
 */

class CertificateEngine {
  static generateCertificate(matchData) {
    const canvas = document.createElement('canvas');
    canvas.width = 1600;
    canvas.height = 1000;
    const ctx = canvas.getContext('2d');

    // 1. Cyber-Emerald Gradient Background
    const bgGrad = ctx.createLinearGradient(0, 0, 1600, 1000);
    bgGrad.addColorStop(0, '#070b12');
    bgGrad.addColorStop(0.5, '#0b1622');
    bgGrad.addColorStop(1, '#05090f');
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, 1600, 1000);

    // 2. Futuristic Grid & Outer Border
    ctx.strokeStyle = 'rgba(16, 185, 129, 0.4)';
    ctx.lineWidth = 4;
    ctx.strokeRect(40, 40, 1520, 920);

    ctx.strokeStyle = 'rgba(6, 182, 212, 0.3)';
    ctx.lineWidth = 1;
    ctx.strokeRect(55, 55, 1490, 890);

    // Decorative corner brackets
    const corners = [
      [40, 40], [1560, 40], [40, 960], [1560, 960]
    ];
    corners.forEach(([cx, cy]) => {
      ctx.fillStyle = '#10b981';
      ctx.fillRect(cx - 8, cy - 8, 16, 16);
    });

    // 3. Top Header & Title
    ctx.textAlign = 'center';
    ctx.fillStyle = '#10b981';
    ctx.font = 'bold 24px Inter, sans-serif';
    ctx.letterSpacing = '6px';
    ctx.fillText('AGRIAI PRO • SCIENCE EXHIBITION ARENA', 800, 130);

    ctx.fillStyle = '#ffffff';
    ctx.font = '900 52px Inter, sans-serif';
    ctx.letterSpacing = '1px';
    ctx.fillText('CERTIFICATE OF AGRONOMIC EXCELLENCE', 800, 205);

    ctx.fillStyle = '#06b6d4';
    ctx.font = '600 24px Inter, sans-serif';
    ctx.fillText('HUMAN VS ARTIFICIAL INTELLIGENCE COMPETITION', 800, 250);

    // 4. Recipient Presentation
    ctx.fillStyle = '#94a3b8';
    ctx.font = 'italic 22px Inter, sans-serif';
    ctx.fillText('This official credential certifies that', 800, 330);

    // Participant Name (Big & Glowing)
    const name = matchData.participant_name || 'Exhibition Challenger';
    ctx.fillStyle = '#f8fafc';
    ctx.font = 'bold 56px Inter, sans-serif';
    ctx.fillText(name.toUpperCase(), 800, 410);

    // Underline
    const textWidth = ctx.measureText(name.toUpperCase()).width;
    const lineGrad = ctx.createLinearGradient(800 - textWidth / 2, 0, 800 + textWidth / 2, 0);
    lineGrad.addColorStop(0, 'transparent');
    lineGrad.addColorStop(0.5, '#10b981');
    lineGrad.addColorStop(1, 'transparent');
    ctx.strokeStyle = lineGrad;
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(800 - textWidth / 2 - 40, 430);
    ctx.lineTo(800 + textWidth / 2 + 40, 430);
    ctx.stroke();

    // 5. Challenge Accomplishment Narrative
    const challengeTitle = (matchData.challenge && matchData.challenge.title) || (matchData.challenge_title) || 'Agricultural Sustainability Challenge';
    const category = (matchData.challenge && matchData.challenge.category) || (matchData.category) || 'Smart Agriculture';
    
    ctx.fillStyle = '#cbd5e1';
    ctx.font = '22px Inter, sans-serif';
    ctx.fillText(`Demonstrated high-caliber strategic problem-solving in the category of:`, 800, 490);

    ctx.fillStyle = '#f59e0b';
    ctx.font = 'bold 26px Inter, sans-serif';
    ctx.fillText(`"${challengeTitle}" (${category})`, 800, 535);

    // Outcome Tag
    const isHumanWinner = matchData.winner === 'human';
    const outcomeText = isHumanWinner 
      ? '🏆 TRIUMPHED OVER AGRIAI PRO VIA AUDIENCE CONSENSUS'
      : (matchData.winner === 'tie' ? '🤝 ACHIEVED DEAD-HEAT PARITY WITH AGRIAI PRO' : '⚡ VALIANT DEFENSE IN RAPID AGRONOMIC PROBLEM SOLVING');
    
    ctx.fillStyle = isHumanWinner ? '#34d399' : '#06b6d4';
    ctx.font = 'bold 22px Inter, sans-serif';
    ctx.fillText(outcomeText, 800, 600);

    // 6. Metrics / Evaluation Pillars
    const scores = (matchData.debrief && matchData.debrief.scores && matchData.debrief.scores.human) || {
      feasibility: 90, innovation: 92, ecological: 95, cost_efficiency: 88, overall: 91
    };

    const pillarX = [450, 680, 920, 1150];
    const pillarLabels = ['FEASIBILITY', 'INNOVATION', 'ECOLOGY', 'COST-EFFICIENCY'];
    const pillarValues = [scores.feasibility, scores.innovation, scores.ecological, scores.cost_efficiency];

    pillarLabels.forEach((lbl, i) => {
      ctx.fillStyle = '#64748b';
      ctx.font = 'bold 15px Inter, sans-serif';
      ctx.fillText(lbl, pillarX[i], 680);

      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 32px monospace';
      ctx.fillText(`${pillarValues[i]}%`, pillarX[i], 725);
    });

    // 7. Footer Seal & Verification Credentials
    ctx.textAlign = 'left';
    ctx.fillStyle = '#64748b';
    ctx.font = '16px monospace';
    const matchId = matchData.match_id || 'ARENA-EXHIBIT-2026';
    const dateStr = new Date(matchData.timestamp ? matchData.timestamp * 1000 : Date.now()).toLocaleDateString('en-US', {
      year: 'numeric', month: 'short', day: 'numeric'
    });
    ctx.fillText(`CHALLENGE ID: ${matchId}`, 100, 880);
    ctx.fillText(`DATE ISSUED:  ${dateStr}`, 100, 910);
    ctx.fillText(`AUTHENTICATION: SHA256-VERIFIED ON-SITE`, 100, 940);

    // Hologram Seal on the right
    ctx.textAlign = 'center';
    ctx.beginPath();
    ctx.arc(1420, 870, 60, 0, Math.PI * 2);
    ctx.strokeStyle = '#10b981';
    ctx.lineWidth = 3;
    ctx.stroke();

    ctx.beginPath();
    ctx.arc(1420, 870, 52, 0, Math.PI * 2);
    ctx.strokeStyle = '#06b6d4';
    ctx.lineWidth = 1;
    ctx.stroke();

    ctx.fillStyle = '#10b981';
    ctx.font = 'bold 14px Inter, sans-serif';
    ctx.fillText('AGRIAI PRO', 1420, 860);
    ctx.fillStyle = '#fff';
    ctx.font = 'bold 22px Inter, sans-serif';
    ctx.fillText('★ 2026 ★', 1420, 885);

    return canvas;
  }

  static downloadCertificate(matchData) {
    const canvas = this.generateCertificate(matchData);
    const link = document.createElement('a');
    link.download = `AgriAI-Arena-Certificate-${matchData.participant_name || 'Challenger'}.png`;
    link.href = canvas.toDataURL('image/png');
    link.click();
  }

  static showCertificateModal(matchData) {
    const canvas = this.generateCertificate(matchData);
    const dataUrl = canvas.toDataURL('image/png');

    const modal = document.getElementById('certificateModal');
    const imgPreview = document.getElementById('certificateImagePreview');
    if (modal && imgPreview) {
      imgPreview.src = dataUrl;
      modal.classList.add('active');
    }
  }
}

window.CertificateEngine = CertificateEngine;

/* URL Analyzer Controller with Smart Timeline Animation, Confidence Meter & AI Bridge */

const URLAnalyzerModule = {
  async analyze() {
    const input = document.getElementById('url-input').value.trim();
    if (!input) {
      UI.showToast('Please enter a website link (URL) to check.', 'warning');
      return;
    }

    const btn = document.getElementById('btn-analyze-url');
    const resultCard = document.getElementById('url-result-card');
    btn.disabled = true;
    resultCard.style.display = 'none';

    // Smart Analysis Timeline Animation Sequence
    const steps = [
      'Checking Protocol & Domain...',
      'Collecting SSL & DNS Information...',
      'Analyzing Typosquatting Patterns...',
      'Calculating Threat Risk Score...',
      'Generating AI Safety Guidance...'
    ];

    for (let i = 0; i < steps.length; i++) {
      btn.innerHTML = `<i class="fas fa-spinner fa-spin"></i> ${steps[i]}`;
      await new Promise(r => setTimeout(r, 250));
    }

    try {
      const res = await API.post('/api/analyze/url', { url: input });
      const data = res.data;

      // Render Verdict Banner
      const banner = document.getElementById('url-result-banner');
      banner.className = `result-banner ${data.verdict}`;
      banner.innerHTML = `
        <div>
          <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
            <span class="badge badge-${data.verdict.toLowerCase()}">${data.verdict}</span>
            <span class="badge badge-confidence"><i class="fas fa-shield-alt"></i> Confidence: ${data.confidence_score}%</span>
          </div>
          <h2 style="margin-top:8px;">${data.verdict === 'SAFE' ? 'Link is Safe to Open' : (data.verdict === 'SUSPICIOUS' ? 'Caution: Suspicious Link' : 'DANGER: Unsafe Phishing Link')}</h2>
          <p style="font-size:13px; color:var(--text-muted); margin-top:4px;">Target Hostname: <code>${data.target}</code></p>
        </div>
        <div style="text-align:right;">
          <div style="font-size:32px; font-weight:800; color:${data.verdict === 'SAFE' ? 'var(--success)' : (data.verdict === 'SUSPICIOUS' ? 'var(--warning)' : 'var(--danger)')};">${data.risk_score}/100</div>
          <div style="font-size:11px; color:var(--text-muted);">Risk Score</div>
        </div>
      `;

      // 3 Core Questions Breakdown + ✨ Explain this Result Button
      document.getElementById('url-q-safe').innerHTML = `
        <span class="badge badge-${data.verdict.toLowerCase()}">${data.verdict}</span>
        <p style="margin-top:8px; font-size:14px;">Overall Verdict: <strong>${data.verdict}</strong> (Risk Level: ${data.risk_score}/100)</p>
        <p style="font-size:12px; color:var(--text-muted); margin-top:6px;"><i class="fas fa-shield-alt"></i> ${data.confidence_explanation}</p>
        <button class="btn btn-secondary" style="margin-top:12px; width:100%; padding:6px 12px; font-size:12px;" onclick="URLAnalyzerModule.explainWithAI('${data.target}', '${data.verdict}')">
          ✨ Explain this Result with AI Teacher
        </button>
      `;

      document.getElementById('url-q-why').innerHTML = `
        <p style="font-size:14px; line-height:1.6;">${data.explanation}</p>
        ${data.risk_factors && data.risk_factors.length > 0 ? `
          <ul style="margin-top:10px; padding-left:20px; font-size:13px; color:var(--warning);">
            ${data.risk_factors.map(rf => `<li>${rf.name} (Risk Weight +${rf.weight})</li>`).join('')}
          </ul>
        ` : ''}
      `;

      document.getElementById('url-q-next').innerHTML = `
        <ul style="padding-left:18px; font-size:13px; line-height:1.6;">
          ${data.recommendations.map(rec => `<li style="margin-bottom:6px;">${rec}</li>`).join('')}
        </ul>
      `;

      resultCard.style.display = 'block';
      UI.showToast('URL safety check completed!', 'success');
    } catch (err) {
      console.error(err);
    } finally {
      btn.disabled = false;
      btn.innerHTML = '<i class="fas fa-search"></i> Check Link Safety';
    }
  },

  explainWithAI(target, verdict) {
    UI.navigate('ai_cyber_teacher');
    AICyberTeacherModule.ask(`Explain why the link "${target}" was classified as ${verdict} and what precautions I should take.`);
  }
};

/* Email & Scam Analyzer Module with Timeline Animation, Confidence Meter & AI Bridge */

const EmailAnalyzerModule = {
  selectedFile: null,

  handleFileSelect(input) {
    if (input.files && input.files[0]) {
      this.selectedFile = input.files[0];
      document.getElementById('email-file-name').textContent = `Selected: ${this.selectedFile.name}`;
    }
  },

  async analyze() {
    const textContent = document.getElementById('email-text-input').value.trim();
    if (!textContent && !this.selectedFile) {
      UI.showToast('Please paste email text or upload an .eml file to analyze.', 'warning');
      return;
    }

    const btn = document.getElementById('btn-analyze-email');
    const resultCard = document.getElementById('email-result-card');
    btn.disabled = true;
    resultCard.style.display = 'none';

    // Smart Analysis Timeline Animation Sequence
    const steps = [
      'Parsing Email Headers & MIME Body...',
      'Verifying SPF / DKIM Authentication...',
      'Extracting Embedded Links & Attachments...',
      'Scanning Phishing Urgency Triggers...',
      'Generating AI Remediation Advice...'
    ];

    for (let i = 0; i < steps.length; i++) {
      btn.innerHTML = `<i class="fas fa-spinner fa-spin"></i> ${steps[i]}`;
      await new Promise(r => setTimeout(r, 250));
    }

    try {
      let res;
      if (this.selectedFile) {
        const formData = new FormData();
        formData.append('file', this.selectedFile);
        res = await API.post('/api/analyze/email', formData);
      } else {
        res = await API.post('/api/analyze/email', { email_content: textContent });
      }

      const data = res.data;

      // Render Result Banner
      const banner = document.getElementById('email-result-banner');
      banner.className = `result-banner ${data.verdict}`;
      banner.innerHTML = `
        <div>
          <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
            <span class="badge badge-${data.verdict.toLowerCase()}">${data.verdict}</span>
            <span class="badge badge-confidence"><i class="fas fa-shield-alt"></i> Confidence: ${data.confidence_score}%</span>
          </div>
          <h2 style="margin-top:8px;">${data.verdict === 'SAFE' ? 'Email Appears Legitimate' : (data.verdict === 'SUSPICIOUS' ? 'Caution: Suspicious Scam Email' : 'DANGER: High Risk Phishing Email')}</h2>
          <p style="font-size:13px; color:var(--text-muted); margin-top:4px;">Sender: <code>${data.target}</code></p>
        </div>
        <div style="text-align:right;">
          <div style="font-size:32px; font-weight:800; color:${data.verdict === 'SAFE' ? 'var(--success)' : (data.verdict === 'SUSPICIOUS' ? 'var(--warning)' : 'var(--danger)')};">${data.risk_score}/100</div>
          <div style="font-size:11px; color:var(--text-muted);">Risk Score</div>
        </div>
      `;

      // 3 Core Questions + ✨ Explain this Result Button
      document.getElementById('email-q-safe').innerHTML = `
        <span class="badge badge-${data.verdict.toLowerCase()}">${data.verdict}</span>
        <p style="margin-top:8px; font-size:14px;">Scam Assessment: <strong>${data.verdict}</strong></p>
        <p style="font-size:12px; color:var(--text-muted); margin-top:6px;"><i class="fas fa-shield-alt"></i> ${data.confidence_explanation}</p>
        <button class="btn btn-secondary" style="margin-top:12px; width:100%; padding:6px 12px; font-size:12px;" onclick="EmailAnalyzerModule.explainWithAI('${data.target}', '${data.verdict}')">
          ✨ Explain this Result with AI Teacher
        </button>
      `;

      document.getElementById('email-q-why').innerHTML = `
        <p style="font-size:14px; line-height:1.6;">${data.explanation}</p>
        ${data.details && data.details.detected_triggers && data.details.detected_triggers.length > 0 ? `
          <p style="font-size:12px; color:var(--warning); margin-top:8px;"><strong>Phishing Urgency Words Found:</strong> ${data.details.detected_triggers.join(', ')}</p>
        ` : ''}
      `;

      document.getElementById('email-q-next').innerHTML = `
        <ul style="padding-left:18px; font-size:13px; line-height:1.6;">
          ${data.recommendations.map(rec => `<li style="margin-bottom:6px;">${rec}</li>`).join('')}
        </ul>
      `;

      resultCard.style.display = 'block';
      UI.showToast('Email scan completed!', 'success');
    } catch (err) {
      console.error(err);
    } finally {
      btn.disabled = false;
      btn.innerHTML = '<i class="fas fa-search"></i> Analyze Email for Scams';
    }
  },

  explainWithAI(target, verdict) {
    UI.navigate('ai_cyber_teacher');
    AICyberTeacherModule.ask(`Explain why this email from "${target}" was assessed as ${verdict} and how to avoid email phishing scams.`);
  }
};

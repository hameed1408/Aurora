/* Device Security Health Scanner Module */

const DeviceSecurityModule = {
  async runAudit() {
    const btn = document.getElementById('btn-run-device-audit');
    const resultCard = document.getElementById('device-result-card');
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Auditing Browser & Environment Security...';
    resultCard.style.display = 'none';

    // Collect browser signals & user toggles
    const clientData = {
      is_https: window.location.protocol === 'https:',
      user_agent: navigator.userAgent,
      password_strength: document.getElementById('device-pw-select')?.value || 'STRONG',
      os_updated: document.getElementById('device-os-check')?.checked ?? true,
      antivirus_active: document.getElementById('device-av-check')?.checked ?? true,
      tfa_enabled: document.getElementById('device-2fa-check')?.checked ?? true
    };

    try {
      const res = await API.post('/api/analyze/device', { client_data: clientData });
      const data = res.data;
      const details = data.result_data || {};

      // Render Score Banner
      const banner = document.getElementById('device-result-banner');
      const score = details.health_score || 85;
      const verdict = details.verdict || 'EXCELLENT';

      banner.className = `result-banner ${verdict === 'EXCELLENT' ? 'SAFE' : 'SUSPICIOUS'}`;
      banner.innerHTML = `
        <div>
          <span class="badge ${score >= 80 ? 'badge-safe' : 'badge-suspicious'}">Device Health: ${verdict}</span>
          <h2 style="margin-top:8px;">${details.summary || 'Device environment audit completed.'}</h2>
          <p style="font-size:12px; color:var(--text-muted); margin-top:4px;">${details.scope_disclaimer}</p>
        </div>
        <div style="text-align:right;">
          <div style="font-size:36px; font-weight:800; color:${score >= 80 ? 'var(--success)' : 'var(--warning)'};">${score}/100</div>
          <div style="font-size:11px; color:var(--text-muted);">Health Score</div>
        </div>
      `;

      // Render Audit Checks Breakdown
      const checksList = document.getElementById('device-checks-list');
      if (checksList && details.checks) {
        checksList.innerHTML = details.checks.map(c => `
          <div class="checklist-item">
            <div>
              <strong style="font-size:14px;">${c.title}</strong>
              <div style="font-size:12px; color:var(--text-muted);">${c.category}</div>
            </div>
            <span class="badge ${c.status === 'PASS' ? 'badge-safe' : (c.status === 'WARNING' ? 'badge-suspicious' : 'badge-unsafe')}">
              ${c.status}
            </span>
          </div>
        `).join('');
      }

      // Render Recommendations
      const recsList = document.getElementById('device-recs-list');
      if (recsList && details.recommendations) {
        recsList.innerHTML = details.recommendations.length > 0 ? 
          details.recommendations.map(r => `<li style="margin-bottom:8px; font-size:13px;">${r}</li>`).join('') :
          '<p class="text-muted" style="font-size:13px;">No urgent recommendations required! Keep up your great digital hygiene.</p>';
      }

      resultCard.style.display = 'block';
      UI.showToast('Device health audit completed!', 'success');
    } catch (err) {
      console.error(err);
    } finally {
      btn.disabled = false;
      btn.innerHTML = '<i class="fas fa-microchip"></i> Run Device Health Audit';
    }
  }
};

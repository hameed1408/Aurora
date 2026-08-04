/* Dashboard Module - Cyber Safety Center with Real DB Score Calculation & Widget Explanations */

const DashboardModule = {
  async init() {
    this.loadStats();
    this.loadChecklist();
  },

  async loadStats() {
    try {
      const res = await API.get('/api/dashboard/stats');
      const data = res.data;

      // Update Real DB Security Score Display
      document.getElementById('dash-score-number').textContent = data.security_score;
      document.getElementById('dash-score-verdict').textContent = data.score_verdict;
      document.getElementById('dash-score-desc').textContent = data.score_description;

      const circle = document.getElementById('dash-score-circle');
      if (circle) circle.style.setProperty('--score-pct', data.security_score);

      document.getElementById('dash-stat-scans').textContent = data.total_scans;
      document.getElementById('dash-stat-incidents').textContent = data.incidents_logged;
      document.getElementById('dash-stat-complaints').textContent = data.complaints_generated;

      // Render Recent Scans
      const scanList = document.getElementById('dash-recent-scans-list');
      if (scanList) {
        if (!data.recent_scans || data.recent_scans.length === 0) {
          scanList.innerHTML = '<p class="text-muted" style="font-size:13px;">No recent scans stored in database. Use the tools above to perform your first check!</p>';
        } else {
          scanList.innerHTML = data.recent_scans.map(s => `
            <div class="checklist-item" style="margin-bottom:8px;">
              <div>
                <strong>${s.analysis_type.toUpperCase()} Check</strong>: <span style="font-family:monospace;">${s.target}</span>
                <div style="font-size:11px;" class="text-muted">${new Date(s.created_at).toLocaleString()}</div>
              </div>
              <span class="badge badge-${s.verdict.toLowerCase()}">${s.verdict} (${s.risk_score}/100)</span>
            </div>
          `).join('');
        }
      }
    } catch (err) {
      console.error('Failed to load dashboard stats:', err);
    }
  },

  async loadChecklist() {
    try {
      const res = await API.get('/api/checklist');
      const data = res.data;

      document.getElementById('checklist-pct-text').textContent = `${data.completion_percentage}% Completed`;
      document.getElementById('checklist-progress-fill').style.width = `${data.completion_percentage}%`;

      const listElem = document.getElementById('checklist-items-container');
      if (listElem) {
        listElem.innerHTML = data.items.map(item => `
          <div class="checklist-item ${item.is_completed ? 'completed' : ''}">
            <div style="display:flex; align-items:center; gap:12px;">
              <input type="checkbox" ${item.is_completed ? 'checked' : ''} onchange="DashboardModule.toggleChecklist('${item.item_key}')" style="width:18px; height:18px; cursor:pointer;">
              <div>
                <strong style="font-size:14px;">${item.title}</strong>
                <div style="font-size:12px; color:var(--text-muted);">${item.desc}</div>
              </div>
            </div>
            <span class="badge ${item.is_completed ? 'badge-safe' : 'badge-suspicious'}">
              ${item.is_completed ? '<i class="fas fa-check"></i> Complete' : 'Pending'}
            </span>
          </div>
        `).join('');
      }
    } catch (err) {
      console.error('Failed to load checklist:', err);
    }
  },

  async toggleChecklist(itemKey) {
    try {
      await API.post('/api/checklist/toggle', { item_key: itemKey });
      this.loadChecklist();
      this.loadStats();
    } catch (err) {
      UI.showToast('Failed to update checklist item.', 'danger');
    }
  }
};

/* Categorized History Module */

const HistoryModule = {
  currentCategory: 'all',

  async init() {
    this.loadHistory('all');
  },

  async loadHistory(category = 'all') {
    this.currentCategory = category;

    // Active tab styling
    document.querySelectorAll('.history-tab-btn').forEach(btn => {
      btn.classList.toggle('btn-primary', btn.dataset.cat === category);
      btn.classList.toggle('btn-secondary', btn.dataset.cat !== category);
    });

    const q = document.getElementById('history-search-input')?.value || '';
    const verdict = document.getElementById('history-verdict-filter')?.value || '';

    const container = document.getElementById('history-records-container');
    container.innerHTML = '<div class="skeleton" style="height:200px;"></div>';

    try {
      const res = await API.get(`/api/history/${category}?q=${encodeURIComponent(q)}&verdict=${verdict}`);
      const data = res.data;

      if (!data.records || data.records.length === 0) {
        container.innerHTML = `
          <div style="text-align:center; padding:40px; color:var(--text-muted);">
            <i class="fas fa-history" style="font-size:36px; margin-bottom:12px; opacity:0.5;"></i>
            <p>No history records found for category: <strong>${category}</strong></p>
          </div>
        `;
        return;
      }

      container.innerHTML = `
        <table style="width:100%; border-collapse:collapse; text-align:left; font-size:13px;">
          <thead>
            <tr style="border-bottom:1px solid var(--border-color); color:var(--text-muted);">
              <th style="padding:12px;">Date</th>
              <th style="padding:12px;">Type</th>
              <th style="padding:12px;">Target / Title</th>
              <th style="padding:12px;">Verdict / Status</th>
              <th style="padding:12px;">Score</th>
              <th style="padding:12px; text-align:right;">Actions</th>
            </tr>
          </thead>
          <tbody>
            ${data.records.map(r => `
              <tr style="border-bottom:1px solid var(--border-color);">
                <td style="padding:12px; color:var(--text-muted);">${new Date(r.created_at).toLocaleDateString()}</td>
                <td style="padding:12px;"><span class="badge badge-confidence">${r.analysis_type || category}</span></td>
                <td style="padding:12px; font-family:monospace; max-width:300px; overflow:hidden; text-overflow:ellipsis;">${r.target || r.reference_number || r.complaint_number || r.user_message || 'N/A'}</td>
                <td style="padding:12px;"><span class="badge badge-${(r.verdict || r.status || 'safe').toLowerCase()}">${r.verdict || r.status}</span></td>
                <td style="padding:12px;"><strong>${r.risk_score !== undefined ? r.risk_score + '/100' : 'N/A'}</strong></td>
                <td style="padding:12px; text-align:right;">
                  <button class="btn btn-danger" style="padding:4px 10px; font-size:11px;" onclick="HistoryModule.deleteRecord(${r.id})"><i class="fas fa-trash"></i></button>
                </td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      `;
    } catch (err) {
      container.innerHTML = '<span class="text-danger">Failed to load history records.</span>';
    }
  },

  async deleteRecord(id) {
    if (confirm('Are you sure you want to delete this history record?')) {
      try {
        await API.delete(`/api/history/delete/${id}`);
        UI.showToast('Record deleted.', 'success');
        this.loadHistory(this.currentCategory);
      } catch (err) {}
    }
  },

  exportCSV() {
    window.location.href = `/api/history/export/${this.currentCategory}`;
  }
};

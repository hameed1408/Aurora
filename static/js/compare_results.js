/* Side-by-Side Compare Results Module */

const CompareResultsModule = {
  async showModal() {
    const modal = document.getElementById('modal-compare-results');
    if (!modal) return;

    try {
      const res = await API.get('/api/history/all');
      const records = res.data.records || [];

      const sel1 = document.getElementById('compare-select-1');
      const sel2 = document.getElementById('compare-select-2');

      const optionsHtml = records.map((r, idx) => `
        <option value="${idx}">${r.analysis_type.toUpperCase()}: ${r.target} (${r.verdict})</option>
      `).join('');

      if (sel1 && sel2) {
        sel1.innerHTML = optionsHtml || '<option>No history available</option>';
        sel2.innerHTML = optionsHtml || '<option>No history available</option>';
        if (records.length > 1) sel2.selectedIndex = 1;
      }

      this.records = records;
      this.compare();
      modal.style.display = 'flex';
    } catch (err) {
      UI.showToast('Run a few scans first to use Side-by-Side Comparison.', 'info');
    }
  },

  compare() {
    if (!this.records || this.records.length === 0) return;

    const idx1 = document.getElementById('compare-select-1')?.value || 0;
    const idx2 = document.getElementById('compare-select-2')?.value || 0;

    const r1 = this.records[idx1] || this.records[0];
    const r2 = this.records[idx2] || (this.records[1] || this.records[0]);

    document.getElementById('compare-card-1').innerHTML = this.renderResultCard(r1);
    document.getElementById('compare-card-2').innerHTML = this.renderResultCard(r2);
  },

  renderResultCard(r) {
    return `
      <div class="result-banner ${r.verdict}">
        <div>
          <span class="badge badge-${r.verdict.toLowerCase()}">${r.verdict}</span>
          <h3 style="margin-top:4px;">${r.target}</h3>
          <p style="font-size:11px; color:var(--text-muted); margin-top:2px;">Type: ${r.analysis_type.toUpperCase()}</p>
        </div>
        <div style="font-size:24px; font-weight:800; color:${r.verdict === 'SAFE' ? 'var(--success)' : 'var(--danger)'};">
          ${r.risk_score}/100
        </div>
      </div>
      <p style="font-size:12px; margin-top:8px;"><strong>Explanation:</strong> ${r.explanation}</p>
      <div style="margin-top:8px; font-size:11px; color:var(--secondary);">
        <i class="fas fa-shield-alt"></i> Confidence Score: ${r.confidence_score}%
      </div>
    `;
  },

  closeModal() {
    const modal = document.getElementById('modal-compare-results');
    if (modal) modal.style.display = 'none';
  }
};

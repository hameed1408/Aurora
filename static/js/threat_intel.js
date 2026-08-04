/* Threat Intelligence & IOC Search Module */

const ThreatIntelModule = {
  async init() {
    this.loadFeed();
  },

  async loadFeed() {
    try {
      const res = await API.get('/api/intel/feed');
      const data = res.data;

      // Render CVEs
      const cveContainer = document.getElementById('intel-cves-list');
      if (cveContainer && data.cves) {
        cveContainer.innerHTML = data.cves.map(c => `
          <div class="checklist-item" style="margin-bottom:8px;">
            <div>
              <strong style="color:var(--secondary); font-family:monospace;">${c.id}</strong>: ${c.title}
              <div style="font-size:12px; color:var(--text-muted); margin-top:2px;">${c.description}</div>
            </div>
            <span class="badge badge-unsafe">CVSS ${c.cvss}</span>
          </div>
        `).join('');
      }

      // Render MITRE ATT&CK
      const mitreContainer = document.getElementById('intel-mitre-list');
      if (mitreContainer && data.mitre_attack) {
        mitreContainer.innerHTML = data.mitre_attack.map(m => `
          <div class="checklist-item" style="margin-bottom:8px;">
            <div>
              <strong style="color:var(--primary); font-family:monospace;">${m.id} (${m.name})</strong> - <em>${m.phase}</em>
              <div style="font-size:12px; color:var(--text-muted); margin-top:2px;">${m.description}</div>
            </div>
          </div>
        `).join('');
      }
    } catch (err) {}
  },

  async searchIOC() {
    const input = document.getElementById('intel-ioc-input').value.trim();
    if (!input) {
      UI.showToast('Please enter an IP, domain, or file hash.', 'warning');
      return;
    }

    const resCard = document.getElementById('intel-ioc-result');
    resCard.style.display = 'none';

    try {
      const res = await API.post('/api/intel/ioc', { query: input });
      const data = res.data;

      document.getElementById('ioc-res-type').textContent = data.type;
      document.getElementById('ioc-res-verdict').innerHTML = `<span class="badge badge-${(data.verdict || 'safe').toLowerCase()}">${data.verdict}</span>`;
      document.getElementById('ioc-res-details').textContent = data.associated_campaign || data.threat_family || 'No active malicious campaign associated.';

      resCard.style.display = 'block';
      UI.showToast('IOC Search completed!', 'success');
    } catch (err) {}
  }
};

/* Settings & API Key Manager Module */

const SettingsModule = {
  async init() {
    this.loadSettings();
  },

  async loadSettings() {
    try {
      const res = await API.get('/api/settings');
      const data = res.data;

      document.getElementById('toggle-high-contrast').checked = data.high_contrast;
      document.getElementById('toggle-large-text').checked = data.large_text;
      document.getElementById('toggle-simple-lang').checked = data.simple_language;

      // Update API Key Status Badges
      const statuses = data.api_keys_status || {};
      for (const [key, active] of Object.entries(statuses)) {
        const badge = document.getElementById(`status-${key}`);
        if (badge) {
          badge.className = `badge ${active ? 'badge-safe' : 'badge-suspicious'}`;
          badge.textContent = active ? 'KEY CONNECTED' : 'NOT CONFIGURED (USING HEURISTICS)';
        }
      }
    } catch (err) {}
  },

  async saveAPIKeys() {
    const vt = document.getElementById('key-virustotal').value.trim();
    const openai = document.getElementById('key-openai').value.trim();
    const abuse = document.getElementById('key-abuseipdb').value.trim();
    const gsb = document.getElementById('key-gsb').value.trim();

    try {
      await API.post('/api/settings/keys', {
        VIRUSTOTAL_API_KEY: vt,
        OPENAI_API_KEY: openai,
        ABUSEIPDB_API_KEY: abuse,
        GOOGLE_SAFE_BROWSING_KEY: gsb
      });

      UI.showToast('API Keys saved securely!', 'success');
      this.loadSettings();
    } catch (err) {
      UI.showToast('Failed to save API keys.', 'danger');
    }
  },

  async savePreferences() {
    const contrast = document.getElementById('toggle-high-contrast').checked;
    const largeText = document.getElementById('toggle-large-text').checked;
    const simpleLang = document.getElementById('toggle-simple-lang').checked;

    UI.toggleAccessibilityMode('contrast', contrast);
    UI.toggleAccessibilityMode('large-text', largeText);

    try {
      await API.post('/api/settings/preferences', {
        high_contrast: contrast,
        large_text: largeText,
        simple_language: simpleLang
      });

      UI.showToast('Accessibility preferences saved!', 'success');
    } catch (err) {}
  }
};

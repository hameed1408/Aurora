/* Expo Summary Conclusion Panel Module */

const ExpoSummaryModule = {
  async showSummary() {
    const modal = document.getElementById('modal-expo-summary');
    if (!modal) return;

    try {
      const statsRes = await API.get('/api/dashboard/stats');
      const data = statsRes.data;

      document.getElementById('expo-sum-duration').textContent = document.getElementById('demo-timer-display')?.textContent || '05:00';
      document.getElementById('expo-sum-scans').textContent = data.total_scans || 0;
      document.getElementById('expo-sum-unsafe').textContent = data.unsafe_count || 0;
      document.getElementById('expo-sum-incidents').textContent = data.incidents_logged || 0;
      document.getElementById('expo-sum-complaints').textContent = data.complaints_generated || 0;
      document.getElementById('expo-sum-score').textContent = data.security_score || 85;

      modal.style.display = 'flex';
      UI.showToast('Expo Demonstration Summary compiled!', 'success');
    } catch (err) {
      modal.style.display = 'flex';
    }
  },

  closeSummary() {
    const modal = document.getElementById('modal-expo-summary');
    if (modal) modal.style.display = 'none';
  }
};

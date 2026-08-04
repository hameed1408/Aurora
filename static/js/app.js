/* Project Aurora Central SPA & Keyboard Shortcuts Controller */

const AppState = {
  user: null,
  currentView: 'dashboard'
};

const UI = {
  showToast(message, type = 'info') {
    const container = document.getElementById('toast-container');
    if (!container) return;

    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    
    let icon = 'fa-info-circle';
    if (type === 'success') icon = 'fa-check-circle';
    if (type === 'danger') icon = 'fa-exclamation-triangle';
    if (type === 'warning') icon = 'fa-exclamation-circle';

    toast.innerHTML = `<i class="fas ${icon}"></i> <span>${message}</span>`;
    container.appendChild(toast);

    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transform = 'translateY(10px)';
      setTimeout(() => toast.remove(), 300);
    }, 4000);
  },

  navigate(viewId) {
    const views = document.querySelectorAll('.page-view');
    views.forEach(view => view.classList.remove('active'));

    const targetView = document.getElementById(`view-${viewId}`) || document.getElementById('view-dashboard');
    targetView.classList.add('active');

    // Update Nav links
    document.querySelectorAll('.nav-item').forEach(item => {
      item.classList.remove('active');
      if (item.dataset.view === viewId) {
        item.classList.add('active');
      }
    });

    const titleMap = {
      dashboard: 'Cyber Safety Center',
      url_analyzer: 'URL Safety Check',
      email_analyzer: 'Email & Scam Analyzer',
      malware_analyzer: 'Malware & File Safety Scanner',
      device_security: 'Device Security Health Check',
      emergency_mode: '🚨 Emergency Recovery Assistant ("I Think I Was Hacked")',
      complaint_center: 'Cybercrime Complaint Assistant',
      ai_cyber_teacher: 'Multilingual AI Cyber Teacher',
      threat_intel: 'Global Threat Intelligence & IOC Search',
      history: 'Categorized History & Reports',
      settings: 'Settings & API Keys Configuration'
    };

    document.getElementById('current-page-title').textContent = titleMap[viewId] || 'Cyber Safety Companion';
    AppState.currentView = viewId;

    // Auto-update Presenter Notes for active module
    if (typeof PresenterNotesModule !== 'undefined') {
      PresenterNotesModule.updatePresenterNotes(viewId);
    }

    // Trigger page init hooks
    if (viewId === 'dashboard') DashboardModule.init();
    if (viewId === 'history') HistoryModule.init();
    if (viewId === 'notifications') NotificationsModule.init();
    if (viewId === 'threat_intel') ThreatIntelModule.init();
    if (viewId === 'settings') SettingsModule.init();
  },

  toggleAccessibilityMode(type, enable) {
    if (type === 'contrast') {
      document.body.classList.toggle('high-contrast', enable);
    } else if (type === 'large-text') {
      document.body.classList.toggle('large-text', enable);
    }
  }
};

document.addEventListener('DOMContentLoaded', async () => {
  // Check auth session
  try {
    const res = await API.get('/api/auth/me');
    if (res.data && res.data.username) {
      AppState.user = res.data;
      document.getElementById('topbar-user-name').textContent = res.data.username;
      document.getElementById('btn-auth-trigger').style.display = 'none';
      document.getElementById('user-profile-menu').style.display = 'flex';
    }
  } catch (err) {}

  // Navigation Click Handlers
  document.querySelectorAll('[data-view]').forEach(elem => {
    elem.addEventListener('click', (e) => {
      e.preventDefault();
      const view = elem.dataset.view;
      UI.navigate(view);
    });
  });

  // Emergency Mode Button Handlers
  document.querySelectorAll('.trigger-emergency').forEach(btn => {
    btn.addEventListener('click', () => UI.navigate('emergency_mode'));
  });

  // Keyboard Shortcuts Handler
  document.addEventListener('keydown', (e) => {
    if (e.altKey) {
      if (e.key === 'd' || e.key === 'D') {
        e.preventDefault();
        DemoModeModule.toggleDemoMode();
      }
      else if (e.key === '1') { e.preventDefault(); UI.navigate('dashboard'); }
      else if (e.key === '2') { e.preventDefault(); UI.navigate('url_analyzer'); }
      else if (e.key === '3') { e.preventDefault(); UI.navigate('email_analyzer'); }
      else if (e.key === '4') { e.preventDefault(); UI.navigate('malware_analyzer'); }
      else if (e.key === '5') { e.preventDefault(); UI.navigate('device_security'); }
      else if (e.key === '6') { e.preventDefault(); UI.navigate('emergency_mode'); }
      else if (e.key === '7') { e.preventDefault(); UI.navigate('complaint_center'); }
      else if (e.key === '8') { e.preventDefault(); UI.navigate('ai_cyber_teacher'); }
      else if (e.key === '9') { e.preventDefault(); UI.navigate('history'); }
    }
    if (e.key === 'Escape') {
      const authModal = document.getElementById('modal-auth');
      const expoModal = document.getElementById('modal-expo-summary');
      if (authModal) authModal.style.display = 'none';
      if (expoModal) expoModal.style.display = 'none';
    }
  });

  // Init Dashboard by default
  UI.navigate('dashboard');
});

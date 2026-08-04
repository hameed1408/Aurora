/* Presentation Mode & Demo Control Panel Module */

const DemoModeModule = {
  isEnabled: false,
  timerSeconds: 300, // Default 5 min
  timerInterval: null,
  timerRunning: false,
  completedSteps: new Set(),

  scenarios: {
    'bank_phishing': {
      view: 'url_analyzer',
      title: 'Banking Phishing Website',
      url: 'http://secure-verify-sbi-banking-login.xyz/update-pan'
    },
    'amazon_email': {
      view: 'email_analyzer',
      title: 'Fake Amazon Email',
      email: `From: order-update@amazon-security-alert.xyz
Subject: URGENT: Order #408-982173 Suspension Notice
Body: Dear Customer, Your Amazon order #408-982173 has been placed on hold due to failed payment verification. Click http://amazon-verify-login.site to confirm your credit card details immediately.`
    },
    'whatsapp_otp': {
      view: 'ai_cyber_teacher',
      title: 'WhatsApp OTP Scam',
      question: 'How do WhatsApp OTP takeover scams work?'
    },
    'malicious_apk': {
      view: 'malware_analyzer',
      title: 'Malicious APK',
      filename: 'free_premium_mod.apk (Android Trojan App)'
    },
    'fake_pdf': {
      view: 'malware_analyzer',
      title: 'Fake PDF Invoice',
      filename: 'invoice_statement_2026.pdf (Embedded JS Exploit)'
    },
    'suspicious_zip': {
      view: 'malware_analyzer',
      title: 'Suspicious ZIP File',
      filename: 'update_patch.zip (Nested .exe file)'
    },
    'identity_theft': {
      view: 'emergency_mode',
      title: 'Identity Theft Case',
      account: 'alex.identity@gmail.com',
      loss: 0,
      desc: 'Hacker created duplicate social media profile and requested money from contacts.'
    },
    'upi_fraud': {
      view: 'complaint_center',
      title: 'UPI Fraud Complaint',
      name: 'Alex Johnson',
      email: 'alex@example.com',
      phone: '+91 9876543210',
      suspect: 'UPI ID: scammer.fakebank@paytm',
      loss: 15000,
      desc: 'Buyer sent fake QR code on OLX claiming to transfer money, entering PIN debited ₹15,000.'
    },
    'social_hack': {
      view: 'emergency_mode',
      title: 'Social Media Account Hack',
      account: '@alex_official_insta',
      loss: 0,
      desc: 'Hacked via fake copyright violation phishing link sent in Instagram DMs.'
    }
  },

  demoSteps: [
    { id: 'dashboard', label: '1. Dashboard' },
    { id: 'url_analyzer', label: '2. URL Analyzer' },
    { id: 'email_analyzer', label: '3. Email Analyzer' },
    { id: 'malware_analyzer', label: '4. Malware Scanner' },
    { id: 'device_security', label: '5. Device Health' },
    { id: 'emergency_mode', label: '6. Emergency Mode' },
    { id: 'complaint_center', label: '7. Complaint Assistant' },
    { id: 'ai_cyber_teacher', label: '8. AI Cyber Teacher' },
    { id: 'history', label: '9. History & Reports' },
    { id: 'notifications', label: '10. Notifications' },
    { id: 'settings', label: '11. Settings' }
  ],

  toggleDemoMode() {
    this.isEnabled = !this.isEnabled;
    const panel = document.getElementById('demo-control-panel');
    const badge = document.getElementById('topbar-demo-status');

    if (panel) panel.style.display = this.isEnabled ? 'block' : 'none';
    if (badge) {
      badge.className = `badge ${this.isEnabled ? 'badge-safe' : 'badge-confidence'}`;
      badge.textContent = this.isEnabled ? 'PRESENTATION MODE ACTIVE' : 'STANDARD MODE';
    }

    if (this.isEnabled) {
      UI.showToast('Presentation Mode Enabled! Select demo scenarios or use Alt+D.', 'success');
      this.renderProgressTracker();
    } else {
      UI.showToast('Presentation Mode Disabled.', 'info');
    }
  },

  selectScenario(scenarioKey) {
    const s = this.scenarios[scenarioKey];
    if (!s) return;

    UI.navigate(s.view);
    this.completedSteps.add(s.view);
    this.renderProgressTracker();

    if (s.view === 'url_analyzer') {
      const input = document.getElementById('url-input');
      if (input) input.value = s.url;
      UI.showToast(`Scenario Loaded: ${s.title}. Click "Check Link Safety" to analyze.`, 'info');
    }
    else if (s.view === 'email_analyzer') {
      const input = document.getElementById('email-text-input');
      if (input) input.value = s.email;
      UI.showToast(`Scenario Loaded: ${s.title}. Click "Analyze Email" to run.`, 'info');
    }
    else if (s.view === 'malware_analyzer') {
      const nameElem = document.getElementById('malware-file-name');
      if (nameElem) {
        nameElem.innerHTML = `<div style="margin-top:12px; font-weight:600; color:var(--secondary);"><i class="fas fa-file"></i> Demo Sample Loaded: ${s.filename}</div>`;
      }
      UI.showToast(`Scenario Loaded: ${s.title}. Click "Scan File" to run.`, 'info');
    }
    else if (s.view === 'emergency_mode') {
      document.getElementById('emg-account').value = s.account || '';
      document.getElementById('emg-loss').value = s.loss || 0;
      document.getElementById('emg-desc').value = s.desc || '';
      UI.showToast(`Scenario Loaded: ${s.title}. Fill details & click Generate.`, 'info');
    }
    else if (s.view === 'complaint_center') {
      document.getElementById('cmp-name').value = s.name || '';
      document.getElementById('cmp-email').value = s.email || '';
      document.getElementById('cmp-phone').value = s.phone || '';
      document.getElementById('cmp-suspect').value = s.suspect || '';
      document.getElementById('cmp-loss').value = s.loss || 0;
      document.getElementById('cmp-desc').value = s.desc || '';
      UI.showToast(`Scenario Loaded: ${s.title}. Click Compile Statement.`, 'info');
    }
    else if (s.view === 'ai_cyber_teacher') {
      AICyberTeacherModule.ask(s.question);
    }
  },

  setTimerMode(minutes) {
    this.timerSeconds = minutes * 60;
    this.updateTimerDisplay();
  },

  startTimer() {
    if (this.timerRunning) return;
    this.timerRunning = true;
    this.timerInterval = setInterval(() => {
      if (this.timerSeconds > 0) {
        this.timerSeconds--;
        this.updateTimerDisplay();
      } else {
        this.pauseTimer();
        UI.showToast('Demo Timer Finished! Show the Expo Summary Panel.', 'warning');
      }
    }, 1000);
  },

  pauseTimer() {
    this.timerRunning = false;
    clearInterval(this.timerInterval);
  },

  resetTimer() {
    this.pauseTimer();
    this.timerSeconds = 300;
    this.updateTimerDisplay();
  },

  updateTimerDisplay() {
    const mins = Math.floor(this.timerSeconds / 60);
    const secs = this.timerSeconds % 60;
    const display = `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    const elem = document.getElementById('demo-timer-display');
    if (elem) elem.textContent = display;
  },

  navigateToDemoStep(viewId) {
    UI.navigate(viewId);
    this.completedSteps.add(viewId);
    this.renderProgressTracker();
  },

  renderProgressTracker() {
    const container = document.getElementById('demo-tracker-container');
    if (!container) return;

    container.innerHTML = this.demoSteps.map(s => `
      <div class="checklist-item" style="padding:6px 10px; margin-bottom:4px; font-size:12px; cursor:pointer;" onclick="DemoModeModule.navigateToDemoStep('${s.id}')">
        <span style="color:${this.completedSteps.has(s.id) ? 'var(--success)' : 'var(--text-muted)'};">
          <i class="fas ${this.completedSteps.has(s.id) ? 'fa-check-circle' : 'fa-circle'}"></i> ${s.label}
        </span>
      </div>
    `).join('');
  }
};

/* Presenter Cue Cards & Judge Mode Module */

const PresenterNotesModule = {
  isJudgeMode: false,

  moduleNotes: {
    dashboard: {
      name: "Cyber Safety Center (Dashboard)",
      purpose: "Main digital security home screen showing real DB safety score.",
      problem: "Cybersecurity metrics are hard for non-technical users to digest.",
      how: "Calculates dynamic score from actual SQLite AnalysisHistory records and active checklist progress.",
      tech: "Python Flask, SQLAlchemy ORM, HTML5 Canvas circular gauge, CSS Grid.",
      expected: "Displays real 0-100 score and interactive safety checklist.",
      judges: "Point out that score is computed from real stored database data—never random numbers.",
      use_case: "Daily morning digital health checkup."
    },
    url_analyzer: {
      name: "URL Safety Check",
      purpose: "Detect phishing links, typosquatting domains, and scam sites.",
      problem: "Users click fraudulent SMS/WhatsApp bank links thinking they are official.",
      how: "Inspects SSL cert validity, WHOIS domain creation age, DNS resolution, and Google SafeBrowsing API.",
      tech: "Python socket/ssl, dnspython, WHOIS heuristics, Google SafeBrowsing API.",
      expected: "Returns SAFE/SUSPICIOUS/UNSAFE badge, risk score, confidence score, and answers 3 Core Questions.",
      judges: "Show how every analysis answers: Is it Safe? Why? What should I do next?",
      use_case: "Verifying SMS bank update links before clicking."
    },
    email_analyzer: {
      name: "Email & Scam Analyzer",
      purpose: "Inspect raw email headers and text for phishing scams.",
      problem: "Scammers spoof bank email headers and use urgent panic language.",
      how: "Parses email MIME structure, verifies SPF/DKIM headers, extracts links, and scans urgency triggers.",
      tech: "Python email.policy, regex link parser, EML header inspector.",
      expected: "Flags fake sender headers, misleading href links, and panic urgency triggers.",
      judges: "Highlight how SPF/DKIM verification detects email spoofing.",
      use_case: "Scanning suspicious emails claiming account suspension."
    },
    malware_analyzer: {
      name: "Malware & File Safety Scanner",
      purpose: "Calculate file hashes (MD5/SHA256) and static binary inspection.",
      problem: "Users accidentally run malicious APKs or weaponized PDF/Docx files.",
      how: "Computes MD5/SHA256 hashes, queries VirusTotal v3 API, and inspects PE headers, Android manifest permissions, PDF JS code, and VBA macros.",
      tech: "Python hashlib, zipfile, VirusTotal v3 REST API.",
      expected: "Generates instant SHA256 fingerprint and static threat verdict.",
      judges: "Emphasize strict technical honesty: Aurora does not pretend to scan entire local hard drives.",
      use_case: "Scanning downloaded APK files or email attachments before opening."
    },
    device_security: {
      name: "Device Security Health Check",
      purpose: "Audit browser environment connection and self-reported safety habits.",
      problem: "Users do not know if their browser connection or password habits are safe.",
      how: "Audits HTTPS connection enforcement, browser user agent, cookie headers, and user-confirmed security habits.",
      tech: "Client JS Diagnostic signals & Flask auditor engine.",
      expected: "Renders 0-100 Device Health Score with prioritized action items.",
      judges: "Explain how browser diagnostic signals are combined with user habit checks.",
      use_case: "Routine monthly security checkup."
    },
    emergency_mode: {
      name: "🚨 Emergency Mode ('I Think I Was Hacked')",
      purpose: "Provide calm, step-by-step recovery guidance for active cyber victims.",
      problem: "Victims panic during cyber attacks and don't know who to call or how to preserve evidence.",
      how: "Questionnaire classifies incident type, generates immediate recovery steps, evidence checklist, and exports official Incident PDF.",
      tech: "Flask Blueprint, FPDF2 PDF Generator engine.",
      expected: "Generates Emergency Action Plan and downloadable Incident Report PDF.",
      judges: "Highlight the 1930 National Cybercrime Helpline guidance and bank freeze instructions.",
      use_case: "Immediate response after financial scam, WhatsApp takeover, or ransomware."
    },
    complaint_center: {
      name: "Cybercrime Complaint Assistant",
      purpose: "Compile formal Cybercrime Complaint statements for police submission.",
      problem: "Victims struggle to write structured complaints for police cyber cells.",
      how: "Formats victim/suspect details and financial loss into a formal complaint statement matching official portal requirements.",
      tech: "Flask complaint compiler & FPDF2 PDF Generator.",
      expected: "Produces formatted Complaint Statement and ready-to-submit PDF document.",
      judges: "Show the required documents checklist and official portal guidance (cybercrime.gov.in).",
      use_case: "Filing official complaints after online fraud."
    },
    ai_cyber_teacher: {
      name: "Multilingual AI Cyber Teacher",
      purpose: "Friendly cybersecurity mentor explaining concepts in plain language.",
      problem: "Traditional cybersecurity articles are filled with confusing jargon.",
      how: "Context-aware conversation session memory with 15+ local knowledge modules and OpenAI GPT integration.",
      tech: "OpenAI GPT API, session memory context parser, 8-section structured JSON output.",
      expected: "Provides 8-section response (Summary, Simple Explanation, Real Example, Stay Safe, Avoid, Resources, Related Topics).",
      judges: "Demonstrate multilingual support (English, Hindi, Telugu, Tamil) and follow-up context memory.",
      use_case: "Learning about phishing, 2FA, or OTP scams in everyday language."
    },
    history: {
      name: "Categorized History & Reports",
      purpose: "Centralized archive for past safety checks, incidents, and complaints.",
      problem: "Users lose track of previous analysis reports.",
      how: "SQLite queries filtered by category, search term, and risk level with CSV export.",
      tech: "SQLAlchemy ORM, Python csv module.",
      expected: "Displays paginated history table with search, filter, and CSV export.",
      judges: "Show how all analyses are persistently saved and exportable.",
      use_case: "Reviewing past scan reports."
    },
    notifications: {
      name: "Educational Notifications Drawer",
      purpose: "Proactive alert center teaching safer digital habits.",
      problem: "Users ignore security warnings because they sound scolding.",
      how: "Dispatches friendly educational reminders encouraging 2FA, strong passwords, and backups.",
      tech: "Flask Notification model & JS drawer UI.",
      expected: "Displays educational alert cards with read/unread flags.",
      judges: "Explain how notifications educate rather than simply alarm users.",
      use_case: "Daily digital hygiene reminders."
    },
    settings: {
      name: "Settings & Profile Preferences",
      purpose: "Manage user profile details and accessibility preferences.",
      problem: "Users have different accessibility needs.",
      how: "Manages High Contrast / Large Text modes and personal profile credentials.",
      tech: "Flask settings manager, CSS accessibility variables.",
      expected: "Applies High Contrast and Large Text modes instantly.",
      judges: "Highlight accessibility compliance (High Contrast, Large Text, ARIA).",
      use_case: "Customizing UI preferences or changing password."
    }
  },

  updatePresenterNotes(viewId) {
    const notes = this.moduleNotes[viewId] || this.moduleNotes.dashboard;
    const container = document.getElementById('presenter-notes-content');
    if (!container) return;

    container.innerHTML = `
      <div style="font-size:12px; font-weight:700; color:var(--secondary); text-transform:uppercase; margin-bottom:4px;">
        <i class="fas fa-chalkboard-user"></i> Presenter Cue Card (20s Overview)
      </div>
      <p style="font-size:12px; margin-bottom:4px;"><strong>Module:</strong> ${notes.name}</p>
      <p style="font-size:12px; margin-bottom:4px;"><strong>Purpose:</strong> ${notes.purpose}</p>
      <p style="font-size:12px; margin-bottom:4px;"><strong>Problem Solved:</strong> ${notes.problem}</p>
      <p style="font-size:12px; margin-bottom:4px;"><strong>Technology Used:</strong> <code>${notes.tech}</code></p>
      <p style="font-size:12px; margin-bottom:4px; color:var(--success);"><strong>Judge Highlight:</strong> ${notes.judges}</p>
    `;
  },

  toggleJudgeMode() {
    this.isJudgeMode = !this.isJudgeMode;
    document.body.classList.toggle('judge-mode', this.isJudgeMode);
    const badge = document.getElementById('topbar-judge-status');
    if (badge) {
      badge.className = `badge ${this.isJudgeMode ? 'badge-safe' : 'badge-confidence'}`;
      badge.textContent = this.isJudgeMode ? 'JUDGE MODE ACTIVE' : 'STANDARD VIEW';
    }
    UI.showToast(this.isJudgeMode ? 'Judge Mode Activated: Low-level debug info hidden.' : 'Standard View Restored.', 'info');
  }
};

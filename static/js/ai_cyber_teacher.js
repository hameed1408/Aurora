/* Multilingual AI Cyber Teacher Chat Module with Session Memory & Topic Badges */

const AICyberTeacherModule = {
  sessionId: 'session-' + Math.random().toString(36).substr(2, 9),
  lastQuestion: '',

  async ask(customQuestion = null) {
    const input = document.getElementById('chat-input');
    const question = customQuestion || input.value.trim();
    const language = document.getElementById('chat-language-select')?.value || 'English';

    if (!question) {
      UI.showToast('Please type a question for your AI Cyber Teacher.', 'warning');
      return;
    }

    this.lastQuestion = question;
    if (!customQuestion) input.value = '';

    const chatWindow = document.getElementById('chat-window-messages');
    
    // User Message Bubble
    const userMsg = document.createElement('div');
    userMsg.style.cssText = 'align-self:flex-end; background:var(--primary); color:#fff; padding:12px 18px; border-radius:18px 18px 4px 18px; max-width:80%; margin-bottom:16px; box-shadow:0 4px 12px var(--primary-glow);';
    userMsg.innerHTML = `<strong>You:</strong> ${question}`;
    chatWindow.appendChild(userMsg);

    // AI Loading Typing Indicator
    const aiLoading = document.createElement('div');
    aiLoading.style.cssText = 'align-self:flex-start; background:var(--bg-card); border:1px solid var(--border-color); padding:14px 18px; border-radius:18px 18px 18px 4px; max-width:85%; margin-bottom:16px;';
    aiLoading.innerHTML = `<i class="fas fa-robot fa-spin text-secondary"></i> Aurora AI Cyber Teacher is analyzing question and context memory...`;
    chatWindow.appendChild(aiLoading);
    chatWindow.scrollTop = chatWindow.scrollHeight;

    try {
      const res = await API.post('/api/teacher/ask', {
        question: question,
        language: language,
        session_id: this.sessionId
      });

      const data = res.data;
      const ai = data.ai_response;

      // Update Topic Badge Indicator
      const topicBadge = document.getElementById('chat-topic-badge');
      if (topicBadge) {
        topicBadge.innerHTML = `
          <span class="badge badge-safe"><i class="fas fa-bookmark"></i> Topic: ${ai.topic || 'Cyber Security'}</span>
          <span class="badge badge-confidence"><i class="fas fa-shield-alt"></i> ${ai.confidence || 'High'}</span>
          <span class="badge badge-confidence"><i class="fas fa-language"></i> ${language}</span>
        `;
      }

      // Render 8-Section Structured Card
      aiLoading.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
          <div style="font-weight:700; color:var(--secondary);">
            <i class="fas fa-robot"></i> Aurora AI Cyber Teacher (${language}):
          </div>
          <div>
            <button class="btn btn-secondary" style="padding:2px 8px; font-size:11px;" onclick="AICyberTeacherModule.copyMessage(this)" title="Copy Response"><i class="fas fa-copy"></i> Copy</button>
            <button class="btn btn-secondary" style="padding:2px 8px; font-size:11px;" onclick="AICyberTeacherModule.regenerate()" title="Regenerate Answer"><i class="fas fa-rotate"></i> Retry</button>
          </div>
        </div>

        ${ai.summary ? `<div style="background:var(--bg-dark); border-left:4px solid var(--secondary); padding:10px 14px; border-radius:var(--radius-sm); margin-bottom:12px; font-weight:600; font-size:13px;">${ai.summary}</div>` : ''}

        <div class="teacher-step-card">
          <h5><i class="fas fa-lightbulb"></i> 1. Simple Explanation</h5>
          <p style="font-size:13px; line-height:1.5;">${ai.simple_explanation || ai.explanation || 'No explanation provided.'}</p>
        </div>

        ${ai.real_life_example ? `
          <div class="teacher-step-card" style="border-left-color:var(--secondary);">
            <h5><i class="fas fa-book-open"></i> 2. Real-Life Example</h5>
            <p style="font-size:13px; line-height:1.5;">${ai.real_life_example}</p>
          </div>
        ` : ''}

        ${ai.why_it_matters ? `
          <div class="teacher-step-card" style="border-left-color:var(--warning);">
            <h5><i class="fas fa-circle-exclamation"></i> 3. Why It Matters</h5>
            <p style="font-size:13px; line-height:1.5;">${ai.why_it_matters}</p>
          </div>
        ` : ''}

        ${ai.how_to_stay_safe ? `
          <div class="teacher-step-card" style="border-left-color:var(--success);">
            <h5><i class="fas fa-shield-alt"></i> 4. How to Stay Safe</h5>
            <ul style="padding-left:18px; font-size:13px;">
              ${Array.isArray(ai.how_to_stay_safe) ? ai.how_to_stay_safe.map(s => `<li>${s}</li>`).join('') : `<li>${ai.how_to_stay_safe}</li>`}
            </ul>
          </div>
        ` : ''}

        ${ai.things_to_avoid ? `
          <div class="teacher-step-card" style="border-left-color:var(--danger);">
            <h5><i class="fas fa-times-circle"></i> 5. Things to Avoid</h5>
            <ul style="padding-left:18px; font-size:13px;">
              ${Array.isArray(ai.things_to_avoid) ? ai.things_to_avoid.map(s => `<li>${s}</li>`).join('') : `<li>${ai.things_to_avoid}</li>`}
            </ul>
          </div>
        ` : ''}

        ${ai.useful_resources ? `
          <div style="margin-top:10px; font-size:12px;">
            <strong style="color:var(--secondary);">Official Resources & Helplines:</strong>
            <ul style="padding-left:18px; margin-top:4px;">
              ${(Array.isArray(ai.useful_resources) ? ai.useful_resources : [ai.useful_resources]).map(r => `<li>${r}</li>`).join('')}
            </ul>
          </div>
        ` : ''}

        ${ai.related_topics ? `
          <div style="margin-top:12px; font-size:12px;">
            <strong class="text-muted">Suggested Related Questions:</strong>
            <div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:6px;">
              ${(Array.isArray(ai.related_topics) ? ai.related_topics : [ai.related_topics]).map(t => `
                <button class="btn btn-secondary" style="padding:4px 10px; font-size:11px;" onclick="AICyberTeacherModule.ask('${t}')">${t}</button>
              `).join('')}
            </div>
          </div>
        ` : ''}
      `;
      chatWindow.scrollTop = chatWindow.scrollHeight;
    } catch (err) {
      aiLoading.innerHTML = `<span class="text-danger"><i class="fas fa-exclamation-triangle"></i> Error fetching AI response. Please try again.</span>`;
    }
  },

  regenerate() {
    if (this.lastQuestion) {
      this.ask(this.lastQuestion);
    }
  },

  clearChat() {
    const chatWindow = document.getElementById('chat-window-messages');
    if (chatWindow) {
      chatWindow.innerHTML = `
        <div style="align-self:flex-start; background:var(--bg-dark); border:1px solid var(--border-color); padding:16px; border-radius:18px; max-width:85%; margin-bottom:16px;">
          <div style="font-weight:700; color:var(--secondary); margin-bottom:6px;"><i class="fas fa-robot"></i> Aurora AI Cyber Teacher:</div>
          <p style="font-size:14px; line-height:1.5;">Chat reset. Ask me any question in English, Hindi, Telugu, or Tamil!</p>
        </div>
      `;
    }
  },

  copyMessage(btn) {
    const card = btn.closest('div').parentElement;
    navigator.clipboard.writeText(card.innerText);
    UI.showToast('Response copied to clipboard!', 'success');
  }
};

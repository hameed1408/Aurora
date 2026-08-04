/* Notifications Module */

const NotificationsModule = {
  async init() {
    this.loadNotifications();
  },

  async loadNotifications() {
    try {
      const res = await API.get('/api/notifications');
      const data = res.data;

      const badge = document.getElementById('topbar-notif-badge');
      if (badge) {
        badge.textContent = data.unread_count;
        badge.style.display = data.unread_count > 0 ? 'flex' : 'none';
      }

      const listElem = document.getElementById('notifications-list-container');
      if (listElem) {
        if (!data.notifications || data.notifications.length === 0) {
          listElem.innerHTML = '<p class="text-muted" style="padding:20px; text-align:center;">No notifications yet.</p>';
          return;
        }

        listElem.innerHTML = data.notifications.map(n => `
          <div class="checklist-item ${!n.is_read ? 'completed' : ''}" style="margin-bottom:8px;">
            <div>
              <strong style="font-size:14px;">${n.title}</strong>
              <p style="font-size:12px; color:var(--text-muted); margin-top:2px;">${n.message}</p>
              <div style="font-size:10px; color:var(--text-dark); margin-top:4px;">${new Date(n.created_at).toLocaleString()}</div>
            </div>
            ${!n.is_read ? `<button class="btn btn-secondary" style="padding:4px 8px; font-size:11px;" onclick="NotificationsModule.markRead(${n.id})">Mark Read</button>` : ''}
          </div>
        `).join('');
      }
    } catch (err) {}
  },

  async markRead(id) {
    try {
      await API.post(`/api/notifications/read/${id}`);
      this.loadNotifications();
    } catch (err) {}
  },

  async markAllRead() {
    try {
      await API.post('/api/notifications/read-all');
      UI.showToast('All notifications marked as read.', 'success');
      this.loadNotifications();
    } catch (err) {}
  }
};

/* Project Aurora Standardized API Client */

const API = {
  async request(endpoint, options = {}) {
    const defaultHeaders = {};
    if (!(options.body instanceof FormData)) {
      defaultHeaders['Content-Type'] = 'application/json';
    }

    const config = {
      method: options.method || 'GET',
      headers: { ...defaultHeaders, ...options.headers },
      body: options.body instanceof FormData ? options.body : (options.body ? JSON.stringify(options.body) : null)
    };

    try {
      const response = await fetch(endpoint, config);
      const data = await response.json();

      if (!response.ok || data.success === false) {
        const errorMsg = data.error || data.message || 'An error occurred during processing.';
        UI.showToast(errorMsg, 'danger');
        throw new Error(errorMsg);
      }

      return data;
    } catch (err) {
      console.error(`API Error [${endpoint}]:`, err);
      throw err;
    }
  },

  get(endpoint) {
    return this.request(endpoint, { method: 'GET' });
  },

  post(endpoint, body) {
    return this.request(endpoint, { method: 'POST', body });
  },

  delete(endpoint) {
    return this.request(endpoint, { method: 'DELETE' });
  }
};

/* Landing Page Controller */

const LandingPageModule = {
  showLanding() {
    document.querySelectorAll('.page-view').forEach(v => v.classList.remove('active'));
    const landing = document.getElementById('view-landing');
    if (landing) landing.classList.add('active');
  },

  enterApp() {
    UI.navigate('dashboard');
  }
};

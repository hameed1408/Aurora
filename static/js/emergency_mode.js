/* Emergency Mode ("I Think I Was Hacked") Assistant Module */

const EmergencyModeModule = {
  currentStep: 1,

  nextStep() {
    if (this.currentStep < 3) {
      this.currentStep++;
      this.renderStep();
    }
  },

  prevStep() {
    if (this.currentStep > 1) {
      this.currentStep--;
      this.renderStep();
    }
  },

  renderStep() {
    document.querySelectorAll('.emergency-wizard-step').forEach((el, idx) => {
      el.classList.toggle('active', idx + 1 === this.currentStep);
    });

    document.querySelectorAll('.step-dot').forEach((dot, idx) => {
      dot.classList.remove('active', 'done');
      if (idx + 1 === this.currentStep) dot.classList.add('active');
      if (idx + 1 < this.currentStep) dot.classList.add('done');
    });
  },

  async submitIncident() {
    const type = document.getElementById('emg-type').value;
    const account = document.getElementById('emg-account').value.trim();
    const date = document.getElementById('emg-date').value || new Date().toISOString().split('T')[0];
    const loss = document.getElementById('emg-loss').value || 0;
    const desc = document.getElementById('emg-desc').value.trim();

    if (!desc) {
      UI.showToast('Please provide a brief description of what happened.', 'warning');
      return;
    }

    const btn = document.getElementById('btn-submit-incident');
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generating Emergency Action Plan...';

    try {
      const res = await API.post('/api/recovery/submit', {
        incident_type: type,
        affected_account: account,
        date_occurred: date,
        financial_loss: loss,
        description: desc
      });

      const data = res.data;

      // Render Step 3 Results
      document.getElementById('emg-ref-num').textContent = data.reference_number;
      document.getElementById('emg-classification').textContent = data.attack_classification;

      // Render Recovery Steps
      const stepsContainer = document.getElementById('emg-recovery-steps-list');
      stepsContainer.innerHTML = data.recovery_steps.map(s => `
        <div style="background:var(--bg-card); border-left:4px solid var(--danger); padding:14px; border-radius:var(--radius-sm); margin-bottom:10px;">
          <strong style="font-size:14px; color:var(--text-main);">${s}</strong>
        </div>
      `).join('');

      // Render Evidence Checklist
      const evidenceContainer = document.getElementById('emg-evidence-list');
      evidenceContainer.innerHTML = data.evidence_checklist.map(e => `
        <li style="margin-bottom:6px; font-size:13px;"><i class="fas fa-camera text-muted"></i> ${e}</li>
      `).join('');

      // PDF Download Link
      const pdfBtn = document.getElementById('btn-download-incident-pdf');
      if (pdfBtn && data.report_id) {
        pdfBtn.href = `/api/recovery/pdf/${data.report_id}`;
        pdfBtn.style.display = 'inline-flex';
      }

      this.nextStep(); // Advance to step 3 view
      UI.showToast('Emergency Incident Plan generated successfully!', 'success');
    } catch (err) {
      console.error(err);
    } finally {
      btn.disabled = false;
      btn.innerHTML = 'Generate Emergency Recovery Plan <i class="fas fa-arrow-right"></i>';
    }
  }
};

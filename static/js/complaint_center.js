/* Cybercrime Complaint Assistant Module */

const ComplaintCenterModule = {
  async generateComplaint() {
    const type = document.getElementById('cmp-type').value;
    const name = document.getElementById('cmp-name').value.trim();
    const email = document.getElementById('cmp-email').value.trim();
    const phone = document.getElementById('cmp-phone').value.trim();
    const suspect = document.getElementById('cmp-suspect').value.trim();
    const loss = document.getElementById('cmp-loss').value || 0;
    const desc = document.getElementById('cmp-desc').value.trim();

    if (!name || !phone || !desc) {
      UI.showToast('Please fill in your name, contact phone, and incident details.', 'warning');
      return;
    }

    const btn = document.getElementById('btn-generate-complaint');
    const resultCard = document.getElementById('cmp-result-card');
    btn.disabled = true;
    btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Formatting Official Cybercrime Complaint Statement...';
    resultCard.style.display = 'none';

    try {
      const res = await API.post('/api/complaint/generate', {
        complaint_type: type,
        victim_name: name,
        victim_email: email,
        victim_phone: phone,
        suspect_details: suspect,
        loss_amount: loss,
        description: desc
      });

      const data = res.data;

      // Render Formatted Statement
      document.getElementById('cmp-statement-text').textContent = data.formatted_complaint_text;

      // Required Documents
      const docsContainer = document.getElementById('cmp-docs-list');
      docsContainer.innerHTML = data.required_documents.map(d => `<li style="margin-bottom:6px; font-size:13px;">${d}</li>`).join('');

      // PDF Link
      const pdfBtn = document.getElementById('btn-download-complaint-pdf');
      if (pdfBtn && data.id) {
        pdfBtn.href = `/api/complaint/pdf/${data.id}`;
      }

      resultCard.style.display = 'block';
      UI.showToast('Cybercrime Complaint Statement compiled!', 'success');
    } catch (err) {
      console.error(err);
    } finally {
      btn.disabled = false;
      btn.innerHTML = '<i class="fas fa-file-contract"></i> Compile Official Complaint Statement';
    }
  }
};

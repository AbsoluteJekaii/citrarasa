/* CitraRasa — main.js */

(function () {
  'use strict';

  // ── UPLOAD PAGE ───────────────────────────────────────────────────────────
  const dropZone   = document.getElementById('dropZone');
  const fileInput  = document.getElementById('fileInput');
  const btnPredict = document.getElementById('btnPredict');
  const uploadForm = document.getElementById('uploadForm');
  const dropDefault = document.getElementById('dropDefault');
  const dropPreview = document.getElementById('dropPreview');
  const previewImg  = document.getElementById('previewImg');
  const previewName = document.getElementById('previewName');

  const MAX_SIZE = 16 * 1024 * 1024;
  const ALLOWED  = ['image/jpeg', 'image/png', 'image/webp'];

  function showError(msg) {
    const existing = document.querySelector('.alert-error');
    if (existing) existing.remove();
    const el = document.createElement('div');
    el.className = 'alert-error';
    el.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg><span>${msg}</span>`;
    const heroInner = document.querySelector('.hero-inner') || document.body;
    const uploadCard = document.querySelector('.upload-card');
    if (uploadCard) heroInner.insertBefore(el, uploadCard);
  }

  function setFile(file) {
    if (!file) return;
    if (!ALLOWED.includes(file.type)) {
      showError('Format tidak didukung. Gunakan JPG, PNG, atau WEBP.');
      return;
    }
    if (file.size > MAX_SIZE) {
      showError('Ukuran file terlalu besar. Maksimum 16 MB.');
      return;
    }
    const reader = new FileReader();
    reader.onload = (e) => {
      if (previewImg)  previewImg.src = e.target.result;
      if (previewName) previewName.textContent = file.name;
      if (dropDefault) dropDefault.style.display = 'none';
      if (dropPreview) dropPreview.style.display = 'block';
      if (btnPredict)  btnPredict.disabled = false;
    };
    reader.readAsDataURL(file);
  }

  if (fileInput) {
    fileInput.addEventListener('change', () => {
      if (fileInput.files.length) setFile(fileInput.files[0]);
    });
  }

  if (dropZone) {
    dropZone.addEventListener('click', (e) => {
      if (e.target.classList.contains('preview-change')) return;
      fileInput && fileInput.click();
    });
    ['dragenter', 'dragover'].forEach(ev => {
      dropZone.addEventListener(ev, (e) => { e.preventDefault(); dropZone.classList.add('drag-over'); });
    });
    ['dragleave', 'dragend'].forEach(ev => {
      dropZone.addEventListener(ev, () => dropZone.classList.remove('drag-over'));
    });
    dropZone.addEventListener('drop', (e) => {
      e.preventDefault();
      dropZone.classList.remove('drag-over');
      const file = e.dataTransfer.files[0];
      if (file) {
        // Attach to form input via DataTransfer
        const dt = new DataTransfer();
        dt.items.add(file);
        if (fileInput) fileInput.files = dt.files;
        setFile(file);
      }
    });
  }

  if (uploadForm) {
    uploadForm.addEventListener('submit', () => {
      if (btnPredict) {
        const btnText    = btnPredict.querySelector('.btn-text');
        const btnSpinner = btnPredict.querySelector('.btn-spinner');
        if (btnText)    btnText.style.display    = 'none';
        if (btnSpinner) btnSpinner.style.display = 'flex';
        btnPredict.disabled = true;
      }
    });
  }

  // ── RESULT PAGE ───────────────────────────────────────────────────────────
  // Animate progress bars
  document.querySelectorAll('.top3-bar').forEach(bar => {
    const w = bar.style.getPropertyValue('--w') || bar.getAttribute('style')?.match(/--w:\s*([\d.]+%)/)?.[1];
    if (w) {
      bar.style.width = '0';
      requestAnimationFrame(() => {
        setTimeout(() => { bar.style.width = w; }, 300);
      });
    }
  });

  // Animate confidence ring on result page
  const ringFill = document.querySelector('.ring-fill');
  if (ringFill) {
    const originalOffset = ringFill.getAttribute('stroke-dashoffset');
    ringFill.style.strokeDashoffset = '213.6';
    setTimeout(() => {
      ringFill.style.strokeDashoffset = originalOffset;
    }, 400);
  }

  // Stagger step items on result page
  document.querySelectorAll('.step-item-recipe').forEach((el, i) => {
    el.style.opacity = '0';
    el.style.transform = 'translateX(-12px)';
    el.style.transition = `opacity .4s ease ${0.3 + i * 0.08}s, transform .4s ease ${0.3 + i * 0.08}s`;
    setTimeout(() => {
      el.style.opacity = '1';
      el.style.transform = 'translateX(0)';
    }, 100);
  });

})();

(() => {
  'use strict';

  const form = document.getElementById('contact-form');
  form?.addEventListener('submit', async event => {
    event.preventDefault();
    if (!form.reportValidity() || form.dataset.sending === 'true') return;
    const status = form.querySelector('.form-status');
    const submit = form.querySelector('[type="submit"]');
    const data = new FormData(form);
    if (data.get('_honey')) return;
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 20000);
    form.dataset.sending = 'true';
    form.setAttribute('aria-busy', 'true');
    submit.disabled = true;
    status.textContent = 'Wysyłamy wiadomość…';
    status.classList.remove('is-error');
    try {
      const response = await fetch('https://artefekt.pl/contact-submit.php', {
        method: 'POST',
        body: data,
        headers: { Accept: 'application/json' },
        signal: controller.signal
      });
      const result = await response.json();
      if (!response.ok || result.success !== true) {
        const error = new Error('Submission rejected');
        if ([413, 422, 429].includes(response.status)) error.formMessage = result.message;
        throw error;
      }
      status.textContent = result.message;
      form.reset();
    } catch (error) {
      status.textContent = error.formMessage || 'Nie udało się potwierdzić wysłania wiadomości. Twoje dane pozostały w formularzu. Spróbuj ponownie albo napisz na studio@artefekt.pl lub zadzwoń: 693 294 393.';
      status.classList.add('is-error');
    } finally {
      clearTimeout(timer);
      form.dataset.sending = 'false';
      form.removeAttribute('aria-busy');
      submit.disabled = false;
      status.focus({ preventScroll: true });
    }
  });

})();

// Hoffmann Toiture – formulaire de devis, suivi des contacts et bandeau cookies
(() => {
  // ============================================================
  // Réglages
  // ============================================================
  const FORM_ENDPOINT = 'https://api.web3forms.com/submit';
  const WEB3FORMS_KEY = '5acaaeb2-08fa-43cd-8914-72b8f3c79ada'; // envoi des demandes par e-mail
  const PIXEL_ID = '1191665407142163';                            // pixel Meta (Facebook)
  const GADS_ID = 'AW-18586907638';                               // compte Google Ads
  const GADS_LEAD_LABEL = 'h8HhCPD3ur4dEPbn9p5F';                 // conversion : formulaire de devis
  const GADS_CALL_LABEL = 'JPbqCIehu74dEPbn9p5F';                 // conversion : contact (appel, WhatsApp)
  const COOKIE_KEY = 'hoffmann_cookies';
  const PAGE = document.body.dataset.page || 'Accueil';

  // ============================================================
  // Provenance du visiteur (ajoutée à chaque demande de devis)
  // ============================================================
  try {
    const p = new URLSearchParams(location.search);
    const src = p.get('utm_source') || (p.get('fbclid') ? 'facebook' : '') || (p.get('gclid') ? 'google' : '');
    if (src) {
      const camp = p.get('utm_campaign');
      sessionStorage.setItem('hoffmann_source', src + (camp ? ' / ' + camp : ''));
    } else if (!sessionStorage.getItem('hoffmann_source')) {
      let r = 'Direct';
      if (document.referrer && !document.referrer.includes(location.hostname)) {
        try { r = new URL(document.referrer).hostname; } catch (e) {}
      }
      sessionStorage.setItem('hoffmann_source', r);
    }
  } catch (e) {}
  const source = () => { try { return sessionStorage.getItem('hoffmann_source') || 'Direct'; } catch (e) { return 'Inconnue'; } };

  // ============================================================
  // Pixel Meta et balise Google Ads, chargés seulement après accord
  // ============================================================
  let pixelLoaded = false, gadsLoaded = false;
  function loadPixel() {
    if (pixelLoaded) return;
    pixelLoaded = true;
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
    n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
    document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init', PIXEL_ID);
    fbq('track', 'PageView');
  }
  function loadGoogleAds() {
    if (gadsLoaded) return;
    gadsLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function(){ dataLayer.push(arguments); };
    gtag('consent', 'default', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'denied', analytics_storage: 'denied' });
    gtag('js', new Date());
    gtag('config', GADS_ID);
    const t = document.createElement('script');
    t.async = true;
    t.src = 'https://www.googletagmanager.com/gtag/js?id=' + GADS_ID;
    document.head.appendChild(t);
  }
  const gadsConversion = label => {
    if (gadsLoaded && label && window.gtag) gtag('event', 'conversion', { send_to: GADS_ID + '/' + label, value: 1.0, currency: 'EUR' });
  };
  function trackLead() {
    if (pixelLoaded && window.fbq) fbq('track', 'Lead');
    gadsConversion(GADS_LEAD_LABEL);
  }
  function trackContact() {
    if (pixelLoaded && window.fbq) fbq('track', 'Contact');
    gadsConversion(GADS_CALL_LABEL);
  }
  document.querySelectorAll('a[href^="tel:"], a[href*="wa.me/"]').forEach(a => a.addEventListener('click', trackContact));

  // ============================================================
  // Bandeau cookies
  // ============================================================
  const banner = document.getElementById('cookie-banner');
  const getChoice = () => { try { return localStorage.getItem(COOKIE_KEY); } catch (e) { return null; } };
  const setChoice = v => { try { localStorage.setItem(COOKIE_KEY, v); } catch (e) {} };
  const loadTrackers = () => { loadPixel(); loadGoogleAds(); };
  const choice = getChoice();
  if (choice === 'accepte') loadTrackers();
  else if (choice !== 'refuse' && banner) banner.hidden = false;
  if (banner) {
    banner.querySelector('[data-cookie-accept]').addEventListener('click', () => { setChoice('accepte'); banner.hidden = true; loadTrackers(); });
    banner.querySelector('[data-cookie-refuse]').addEventListener('click', () => {
      setChoice('refuse'); banner.hidden = true;
      if (pixelLoaded || gadsLoaded) location.reload();
    });
  }
  document.querySelectorAll('[data-cookie-settings]').forEach(b => b.addEventListener('click', () => { if (banner) banner.hidden = false; }));

  // ============================================================
  // Formulaires de devis (envoi par e-mail via Web3Forms)
  // ============================================================
  document.querySelectorAll('form[data-devis]').forEach(form => {
    const errorBox = form.querySelector('.form-error');
    const submitBtn = form.querySelector('button[type="submit"]');
    const fields = form.querySelectorAll('[data-check]');
    const showError = msg => { errorBox.textContent = msg; errorBox.hidden = false; };
    fields.forEach(i => i.addEventListener('input', () => { i.removeAttribute('aria-invalid'); errorBox.hidden = true; }));

    form.addEventListener('submit', async e => {
      e.preventDefault();
      errorBox.hidden = true;
      let firstInvalid = null;
      fields.forEach(input => {
        if (input.tagName === 'INPUT') input.value = input.value.trim();
        const ok = input.checkValidity();
        input.setAttribute('aria-invalid', ok ? 'false' : 'true');
        if (!ok && !firstInvalid) firstInvalid = input;
      });
      if (firstInvalid) {
        const msgs = {
          telephone: 'Vérifiez votre numéro de téléphone (ex : 06 12 34 56 78).',
          code_postal: 'Le code postal doit contenir 5 chiffres.'
        };
        showError(firstInvalid.value ? (msgs[firstInvalid.name] || 'Merci de compléter ce champ.') : 'Merci de remplir tous les champs.');
        firstInvalid.focus();
        return;
      }
      const done = () => {
        form.querySelector('.form-body').hidden = true;
        form.querySelector('.form-done').hidden = false;
      };
      if (form.site_web.value) { done(); return; } // robot

      const data = {
        access_key: WEB3FORMS_KEY,
        subject: `Demande de devis – ${form.travaux.value} – ${form.prenom.value} (${form.code_postal.value})`,
        from_name: 'Site Hoffmann Toiture',
        'Travaux': form.travaux.value,
        'Prénom': form.prenom.value,
        'Téléphone': form.telephone.value,
        'Code postal du chantier': form.code_postal.value,
        'Page vue': PAGE,
        'Source': source()
      };
      submitBtn.disabled = true;
      const label = submitBtn.textContent;
      submitBtn.textContent = 'Envoi…';
      try {
        const res = await fetch(FORM_ENDPOINT, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
          body: JSON.stringify(data)
        });
        const json = await res.json().catch(() => ({}));
        if (!res.ok || json.success === false) throw new Error(json.message || ('HTTP ' + res.status));
        trackLead();
        done();
      } catch (err) {
        showError("L'envoi n'a pas fonctionné. Réessayez ou appelez-nous au 06 72 44 92 46.");
      } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = label;
      }
    });
  });
})();

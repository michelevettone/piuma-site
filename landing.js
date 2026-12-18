(function () {
  var REDIRECT_COPY = {
    en: { label: 'Opening the room…', message: 'One moment, taking you to the room.', open: 'Open the room', hint: 'Open this link in a browser on the same Wi‑Fi as the host, or on one phone’s hotspot.', invalidLabel: 'Invalid link', invalidMessage: 'This link does not contain a valid room address.' },
    it: { label: 'Apro la stanza…', message: 'Un momento, ti porto nella stanza.', open: 'Apri la stanza', hint: 'Apri questo link in un browser sulla stessa Wi‑Fi dell’host o sull’hotspot di un telefono.', invalidLabel: 'Link non valido', invalidMessage: 'Questo link non contiene un indirizzo di stanza valido.' },
    es: { label: 'Abriendo la sala…', message: 'Un momento, te llevamos a la sala.', open: 'Abrir la sala', hint: 'Abre este enlace en un navegador en el mismo Wi‑Fi que el anfitrión o en el hotspot de un teléfono.', invalidLabel: 'Enlace no válido', invalidMessage: 'Este enlace no contiene una dirección de sala válida.' },
    fr: { label: 'Ouverture de la salle…', message: 'Un instant, direction la salle.', open: 'Ouvrir la salle', hint: 'Ouvre ce lien dans un navigateur sur le même Wi‑Fi que l’hôte ou sur le partage de connexion d’un téléphone.', invalidLabel: 'Lien invalide', invalidMessage: 'Ce lien ne contient pas d’adresse de salle valide.' },
    'pt-BR': { label: 'Abrindo a sala…', message: 'Um instante, levando você à sala.', open: 'Abrir a sala', hint: 'Abra este link em um navegador no mesmo Wi‑Fi do anfitrião ou no hotspot de um celular.', invalidLabel: 'Link inválido', invalidMessage: 'Este link não contém um endereço de sala válido.' },
    'pt-PT': { label: 'A abrir a sala…', message: 'Um momento, a levar-te à sala.', open: 'Abrir a sala', hint: 'Abre esta ligação num navegador no mesmo Wi‑Fi do anfitrião ou no hotspot de um telemóvel.', invalidLabel: 'Ligação inválida', invalidMessage: 'Esta ligação não contém um endereço de sala válido.' },
    de: { label: 'Raum wird geöffnet…', message: 'Einen Moment, wir bringen dich zum Raum.', open: 'Raum öffnen', hint: 'Öffne diesen Link in einem Browser im selben WLAN wie der Host oder über den Hotspot eines Handys.', invalidLabel: 'Ungültiger Link', invalidMessage: 'Dieser Link enthält keine gültige Raumadresse.' }
  };
  function redirectLang() {
    var l = String(navigator.language || 'en').toLowerCase();
    if (l.indexOf('pt-br') === 0) return 'pt-BR';
    if (l.indexOf('pt') === 0) return 'pt-PT';
    if (l.indexOf('it') === 0) return 'it';
    if (l.indexOf('es') === 0) return 'es';
    if (l.indexOf('fr') === 0) return 'fr';
    if (l.indexOf('de') === 0) return 'de';
    return 'en';
  }
  var params = new URLSearchParams(location.search);
  if (params.has('u')) {
    var landing = document.getElementById('landing');
    if (landing) landing.hidden = true;
    var redirect = document.getElementById('redirect');
    if (redirect) redirect.hidden = false;

    var raw = params.get('u') || '';
    var target = null;
    if (raw) {
      if (!/^https?:\/\//i.test(raw)) raw = 'http://' + raw;
      try {
        var url = new URL(raw);
        var okHost = /^(10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}|169\.254\.\d{1,3}\.\d{1,3})$/;
        if ((url.protocol === 'http:' || url.protocol === 'https:') && okHost.test(url.hostname)) {
          target = url.href;
        }
      } catch (e) {}
    }

    var rc = REDIRECT_COPY[redirectLang()] || REDIRECT_COPY.en;
    var label = document.getElementById('label');
    var message = document.getElementById('message');
    var open = document.getElementById('open');
    var hint = document.getElementById('hint');
    label.textContent = rc.label;
    message.textContent = rc.message;
    open.textContent = rc.open;
    hint.textContent = rc.hint;

    if (target) {
      open.href = target;
      open.hidden = false;
      setTimeout(function () { location.replace(target); }, 250);
    } else {
      label.textContent = rc.invalidLabel;
      message.textContent = rc.invalidMessage;
      hint.hidden = false;
    }
    return;
  }

  document.documentElement.classList.add('js');

  var reduce = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false, addEventListener: null };

  /* Scroll reveal */
  var revealEls = Array.prototype.slice.call(document.querySelectorAll('[data-reveal]'));
  if ('IntersectionObserver' in window && !reduce.matches) {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in-view');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    revealEls.forEach(function (el) { revealObserver.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('in-view'); });
  }

  /* Count-up numbers */
  var counters = Array.prototype.slice.call(document.querySelectorAll('[data-count]'));
  function countUp(el) {
    var target = parseInt(el.getAttribute('data-count'), 10);
    if (isNaN(target) || target === 0 || reduce.matches) return;
    var start = null;
    var duration = 900;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min(1, (ts - start) / duration);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = String(Math.round(target * eased));
      if (p < 1) requestAnimationFrame(step);
      else el.textContent = String(target);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window && !reduce.matches) {
    var countObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          countUp(entry.target);
          countObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { countObserver.observe(el); });
  }

  /* Header progress + active nav */
  var progress = document.getElementById('scrollProgress');
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav a[href^="#"]'));
  var sections = navLinks.map(function (link) {
    return document.querySelector(link.getAttribute('href'));
  });
  function updateScroll() {
    var doc = document.documentElement;
    var max = doc.scrollHeight - window.innerHeight;
    var pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
    if (progress) progress.style.width = pct.toFixed(2) + '%';

    var current = -1;
    var y = window.scrollY + 130;
    sections.forEach(function (section, i) {
      if (section && section.offsetTop <= y) current = i;
    });
    navLinks.forEach(function (link, i) {
      link.classList.toggle('active', i === current);
      if (i === current) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  }
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      updateScroll();
      ticking = false;
    });
  }, { passive: true });
  window.addEventListener('resize', updateScroll);
  updateScroll();

  /* Theme carousel */
  var carousel = document.getElementById('themeCarousel');
  if (!carousel) return;

  var themes = [
    { theme: 'Things at the beach', word: 'Umbrella' },
    { theme: 'Animals', word: 'Elephant' },
    { theme: 'Things in a kitchen', word: 'Fork' },
    { theme: 'Things in a garden', word: 'Flower' },
    { theme: 'Things in a museum', word: 'Painting' },
    { theme: 'Things in the sky', word: 'Cloud' },
    { theme: 'Breakfast foods', word: 'Cookie' }
  ];
  var themeDataEl = document.getElementById('themeData');
  if (themeDataEl) {
    try {
      var parsedThemes = JSON.parse(themeDataEl.textContent || '[]');
      if (Array.isArray(parsedThemes) && parsedThemes.length) themes = parsedThemes;
    } catch (e) {}
  }
  var card = document.getElementById('tcCard');
  var title = document.getElementById('tcTitle');
  var word = document.getElementById('tcWord');
  var index = 0;
  var runId = 0;

  function setScale() {
    var w = card.getBoundingClientRect().width || 300;
    var s = Math.max(0.62, Math.min(1.0, w / 400));
    carousel.style.setProperty('--s', s.toFixed(3));
  }
  setScale();
  function onResize() { setScale(); fitTitle(); }
  if (window.ResizeObserver) new ResizeObserver(onResize).observe(carousel);
  else window.addEventListener('resize', onResize);

  function fitTitle() {
    title.style.fontSize = '';
    title.style.webkitLineClamp = 'unset';
    title.style.display = 'block';
    title.style.overflow = 'visible';
    var clip = title.parentElement;
    var clipStyle = window.getComputedStyle(clip);
    var tag = clip.querySelector('.tc-tag');
    var gap = parseFloat(clipStyle.rowGap) || parseFloat(clipStyle.gap) || 0;
    var available = clip.clientHeight
      - parseFloat(clipStyle.paddingTop) - parseFloat(clipStyle.paddingBottom)
      - (tag ? tag.offsetHeight : 0) - gap;
    var base = parseFloat(window.getComputedStyle(title).fontSize) || 20;
    var size = base;
    while (title.scrollHeight > available && size > base * 0.5) {
      size -= 0.5;
      title.style.fontSize = size + 'px';
    }
    title.style.webkitLineClamp = '3';
    title.style.display = '-webkit-box';
    title.style.overflow = 'hidden';
  }

  function applyTheme(i) {
    title.textContent = themes[i].theme;
    word.textContent = themes[i].word;
    fitTitle();
  }

  function wait(ms) {
    return new Promise(function (resolve) { setTimeout(resolve, ms); });
  }

  async function run() {
    var id = ++runId;
    function alive() { return id === runId; }
    card.classList.remove('is-shouting', 'slide-out', 'slide-in');
    if (reduce.matches) {
      card.classList.add('is-shouting');
      return;
    }
    while (alive()) {
      await wait(1700);
      if (!alive()) return;
      card.classList.add('is-shouting');
      await wait(2300);
      if (!alive()) return;
      card.classList.remove('is-shouting');
      await wait(350);
      if (!alive()) return;
      card.classList.add('slide-out');
      await wait(380);
      if (!alive()) return;
      index = (index + 1) % themes.length;
      applyTheme(index);
      card.classList.remove('slide-out');
      card.classList.add('slide-in');
      void card.offsetWidth;
      card.classList.remove('slide-in');
      await wait(750);
    }
  }

  document.addEventListener('visibilitychange', function () {
    if (document.hidden) {
      runId++;
      card.classList.remove('slide-out', 'slide-in');
    } else {
      run();
    }
  });
  if (reduce.addEventListener) reduce.addEventListener('change', run);
  fitTitle();
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(function () { setScale(); fitTitle(); });
  }
  window.addEventListener('load', function () { setScale(); fitTitle(); });
  run();
})();

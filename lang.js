(function () {
  var select = document.querySelector('select.lang-select');
  if (select) {
    select.addEventListener('change', function () {
      var opt = select.options[select.selectedIndex];
      var code = opt ? opt.getAttribute('data-code') : '';
      try { if (code) localStorage.setItem('piuma.lang', code); } catch (e) {}
      if (select.value) location.href = select.value;
    });
  }

  var path = location.pathname;
  if (path !== '/' && path !== '/index.html') return;
  if (new URLSearchParams(location.search).has('u')) return;

  var stored = null;
  try { stored = localStorage.getItem('piuma.lang'); } catch (e) {}

  function detect() {
    var langs = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || 'en'];
    for (var i = 0; i < langs.length; i++) {
      var l = String(langs[i]).toLowerCase();
      if (l.indexOf('pt-br') === 0) return 'pt-BR';
      if (l.indexOf('pt-pt') === 0) return 'pt-PT';
      if (l === 'pt' || l.indexOf('pt-') === 0) return 'pt-BR';
      if (l.indexOf('it') === 0) return 'it';
      if (l.indexOf('es') === 0) return 'es';
      if (l.indexOf('fr') === 0) return 'fr';
      if (l.indexOf('de') === 0) return 'de';
      if (l.indexOf('en') === 0) return 'en';
    }
    return 'en';
  }

  var target = stored || detect();
  if (target && target !== 'en') {
    location.replace('/' + target + '/');
  }
})();

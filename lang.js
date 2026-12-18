(function () {
  var switcher = document.querySelector('details.lang-switch');
  if (switcher) {
    Array.prototype.forEach.call(switcher.querySelectorAll('.lang-menu a[data-code]'), function (link) {
      link.addEventListener('click', function () {
        var code = link.getAttribute('data-code');
        try { if (code) localStorage.setItem('piuma.lang', code); } catch (e) {}
      });
    });
    document.addEventListener('click', function (event) {
      if (switcher.open && !switcher.contains(event.target)) switcher.open = false;
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && switcher.open) {
        switcher.open = false;
        var summary = switcher.querySelector('summary');
        if (summary) summary.focus();
      }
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

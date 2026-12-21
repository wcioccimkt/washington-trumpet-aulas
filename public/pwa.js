// PWA: registra o service worker e mostra o botão discreto "Instalar aplicativo".
// Android/Chrome: só aparece quando o navegador oferece a instalação (beforeinstallprompt).
// iPhone/iPad: instrução discreta de "Adicionar à Tela de Início", com botão de fechar.
(function () {
  'use strict';
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/sw.js').catch(function () {});
    });
  }

  var DISMISS_KEY = 'pwa-ios-dismissed-trompete';
  var standalone = window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
  if (standalone) return; // já instalado/aberto como aplicativo

  var style = document.createElement('style');
  style.textContent =
    '.pwa-install{position:fixed;left:1rem;bottom:1rem;z-index:30;display:flex;align-items:center;gap:.6rem;' +
    'max-width:min(92vw,340px);background:#0b1020;color:#f4f1e8;border:1px solid #e8b64c;border-radius:14px;' +
    'padding:.65rem .8rem;font:600 .9rem/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;' +
    'box-shadow:0 12px 32px rgba(0,0,0,.45)}' +
    '.pwa-install button{cursor:pointer;border:0;border-radius:999px;font:inherit}' +
    '.pwa-install .pwa-go{background:#e8b64c;color:#241703;font-weight:800;padding:.5rem .95rem;white-space:nowrap}' +
    '.pwa-install .pwa-close{background:transparent;color:#f4f1e8;padding:.3rem .45rem;font-size:1rem;line-height:1}' +
    '@media (max-width:480px){.pwa-install{left:.7rem;bottom:.7rem}}';
  document.head.appendChild(style);

  function box() {
    var el = document.createElement('div');
    el.className = 'pwa-install';
    el.setAttribute('role', 'region');
    el.setAttribute('aria-label', 'Instalar aplicativo');
    document.body.appendChild(el);
    return el;
  }

  var deferred = null;
  window.addEventListener('beforeinstallprompt', function (event) {
    event.preventDefault();
    deferred = event;
    if (document.querySelector('.pwa-install')) return;
    var el = box();
    var go = document.createElement('button');
    go.type = 'button';
    go.className = 'pwa-go';
    go.textContent = 'Instalar aplicativo';
    var close = document.createElement('button');
    close.type = 'button';
    close.className = 'pwa-close';
    close.setAttribute('aria-label', 'Fechar');
    close.textContent = '\u00d7';
    close.addEventListener('click', function () { el.remove(); });
    go.addEventListener('click', function () {
      if (!deferred) { el.remove(); return; }
      deferred.prompt();
      deferred.userChoice.then(function () { deferred = null; el.remove(); });
    });
    el.appendChild(go);
    el.appendChild(close);
  });

  window.addEventListener('appinstalled', function () {
    var el = document.querySelector('.pwa-install');
    if (el) el.remove();
  });

  // iPhone/iPad (Safari não tem beforeinstallprompt): instrução discreta, dispensável.
  var ua = navigator.userAgent || '';
  var isIOS = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var dismissed = false;
  try { dismissed = localStorage.getItem(DISMISS_KEY) === '1'; } catch (e) {}
  if (isIOS && !dismissed) {
    var el2 = box();
    var msg = document.createElement('span');
    msg.textContent = 'Para instalar: toque em Compartilhar e depois em \u201cAdicionar \u00e0 Tela de In\u00edcio\u201d.';
    var close2 = document.createElement('button');
    close2.type = 'button';
    close2.className = 'pwa-close';
    close2.setAttribute('aria-label', 'Fechar');
    close2.textContent = '\u00d7';
    close2.addEventListener('click', function () {
      try { localStorage.setItem(DISMISS_KEY, '1'); } catch (e) {}
      el2.remove();
    });
    el2.appendChild(msg);
    el2.appendChild(close2);
  }
})();

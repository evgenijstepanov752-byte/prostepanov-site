/* PROSTEPANOV ENGINEERING AI — site scripts (no dependencies) */
(function () {
  'use strict';
  var C = window.PS_CONFIG || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- Яндекс Метрика (включается, если указан metrikaId) ---------- */
  var mid = String(C.metrikaId || '').replace(/\D/g, '');
  function goal(name, params) {
    if (mid && typeof window.ym === 'function') { try { window.ym(+mid, 'reachGoal', name, params || {}); } catch (e) {} }
  }
  window.psGoal = goal;
  if (mid) {
    (function (m, e, t, r, i, k, a) {
      m[i] = m[i] || function () { (m[i].a = m[i].a || []).push(arguments); }; m[i].l = 1 * new Date();
      k = e.createElement(t); a = e.getElementsByTagName(t)[0]; k.async = 1; k.src = r; a.parentNode.insertBefore(k, a);
    })(window, document, 'script', 'https://mc.yandex.ru/metrika/tag.js', 'ym');
    window.ym(+mid, 'init', { clickmap: true, trackLinks: true, accurateTrackBounce: true, webvisor: false });
    try {
      if (!localStorage.getItem('ps_cookie_ok')) {
        var ck = $('#cookie');
        if (ck) { ck.classList.add('show'); $('button', ck).addEventListener('click', function () { localStorage.setItem('ps_cookie_ok', '1'); ck.classList.remove('show'); }); }
      }
    } catch (e) {}
  }
  // Цели по кликам: data-goal или автоматически по типу ссылки
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a,button');
    if (!a) return;
    var g = a.getAttribute('data-goal');
    var h = a.getAttribute('href') || '';
    if (!g) {
      if (h.indexOf('wa.me') > -1) g = 'click_whatsapp';
      else if (h.indexOf('t.me') > -1) g = 'click_telegram';
      else if (h.indexOf('tel:') === 0) g = 'click_phone';
      else if (h.indexOf('mailto:') === 0) g = 'click_email';
      else if (/\.pdf($|\?)/.test(h)) g = 'open_pdf';
      else if (/\.xlsx($|\?)/.test(h)) g = 'download_xlsx';
    }
    if (g) goal(g, { href: h });
  });

  /* ---------- Навигация ---------- */
  var dd = $('.dd');
  if (dd) {
    var ddb = $('button', dd), ddm = $('.dd-menu', dd);
    var setDD = function (open) { ddb.setAttribute('aria-expanded', open ? 'true' : 'false'); ddm.classList.toggle('open', open); };
    ddb.addEventListener('click', function (e) { e.stopPropagation(); setDD(ddb.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('click', function (e) { if (!dd.contains(e.target)) setDD(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setDD(false); } });
    dd.addEventListener('focusout', function (e) { if (!dd.contains(e.relatedTarget)) setDD(false); });
  }
  var bg = $('.burger'), mn = $('#mnav');
  if (bg && mn) {
    var setM = function (open) { bg.setAttribute('aria-expanded', open ? 'true' : 'false'); bg.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню'); mn.classList.toggle('open', open); document.body.classList.toggle('lock', open); };
    bg.addEventListener('click', function () { setM(bg.getAttribute('aria-expanded') !== 'true'); });
    $$('a', mn).forEach(function (a) { a.addEventListener('click', function () { setM(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && mn.classList.contains('open')) { setM(false); bg.focus(); } });
    window.addEventListener('resize', function () { if (window.innerWidth > 1120) setM(false); });
  }

  /* ---------- Анимация чертежей при появлении ---------- */
  var anims = $$('.anim');
  if (anims.length) {
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }); }, { threshold: .25 });
      anims.forEach(function (el) { io.observe(el); });
    } else anims.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- Вкладки ---------- */
  $$('[role=tablist]').forEach(function (tl) {
    var tabs = $$('[role=tab]', tl);
    var show = function (t, focus) {
      tabs.forEach(function (x) { var on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; var p = document.getElementById(x.getAttribute('aria-controls')); if (p) p.hidden = !on; });
      if (focus) t.focus();
      if (history.replaceState && t.dataset.hash) history.replaceState(null, '', '#' + t.dataset.hash);
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { show(t); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, j = k === 'ArrowRight' ? i + 1 : k === 'ArrowLeft' ? i - 1 : k === 'Home' ? 0 : k === 'End' ? tabs.length - 1 : null;
        if (j === null) return; e.preventDefault(); show(tabs[(j + tabs.length) % tabs.length], true);
      });
    });
    var h = location.hash.slice(1);
    var init = tabs.filter(function (t) { return t.dataset.hash === h; })[0];
    if (init) show(init);
  });

  /* ---------- Форма заявки ---------- */
  $$('form.lead-form').forEach(function (f) {
    var t0 = Date.now();
    var st = $('.fstatus', f);
    var say = function (msg, cls) { st.className = 'fstatus' + (cls ? ' ' + cls : ''); st.textContent = msg; };
    var val = function (n) { var el = f.elements[n]; return el ? String(el.value || '').trim() : ''; };
    var service = function () { var c = $('input[name=service]:checked', f); return c ? c.value : ''; };
    var fields = ['contact', 'object'];
    var check = function () {
      var ok = true, first = null;
      fields.forEach(function (n) {
        var el = f.elements[n]; if (!el) return;
        var v = el.value.trim(), bad = false;
        if (n === 'contact') bad = v.length < 5;
        if (n === 'object') bad = v.length < 10;
        el.setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad) { ok = false; first = first || el; }
      });
      var cs = f.elements.consent;
      if (cs && !cs.checked) { ok = false; first = first || cs; say('Подтвердите согласие с политикой конфиденциальности.', 'bad'); }
      if (first) first.focus();
      return ok;
    };
    fields.forEach(function (n) { var el = f.elements[n]; if (el) el.addEventListener('input', function () { if (el.getAttribute('aria-invalid') === 'true') el.setAttribute('aria-invalid', 'false'); }); });
    var guard = function () {
      if (val('website')) return false; // honeypot
      if (Date.now() - t0 < 2500) { say('Пожалуйста, проверьте данные и нажмите ещё раз.', 'bad'); return false; }
      try { var last = +localStorage.getItem('ps_last_send') || 0; if (Date.now() - last < 20000) { say('Заявка уже отправлена. Повторить можно через несколько секунд.', 'bad'); return false; } } catch (e) {}
      return true;
    };
    var text = function () {
      var name = val('name'), dl = val('deadline');
      return 'Здравствуйте! Заявка с сайта PROSTEPANOV ENGINEERING AI.\n' +
        'Услуга: ' + (service() || 'не выбрана') + '\n' +
        'Объект и задача: ' + val('object').slice(0, 1500) + '\n' +
        (dl ? 'Срок: ' + dl.slice(0, 100) + '\n' : '') +
        (name ? 'Имя: ' + name.slice(0, 100) + '\n' : '') +
        'Контакт: ' + val('contact').slice(0, 120);
    };
    var done = function (route) {
      try { localStorage.setItem('ps_last_send', String(Date.now())); } catch (e) {}
      goal('form_submit', { route: route, service: service() });
    };
    var open = function (url) { var w = window.open(url, '_blank', 'noopener'); if (!w) location.href = url; };
    var sendWA = function () { done('whatsapp'); open('https://wa.me/' + (C.phone || '79224695653') + '?text=' + encodeURIComponent(text())); say('Открываем WhatsApp с готовым сообщением — нажмите «Отправить» в чате.', 'ok'); };
    var copy = function (s) {
      if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(s);
      return new Promise(function (res, rej) { var ta = document.createElement('textarea'); ta.value = s; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy') ? res() : rej(); } catch (e) { rej(e); } ta.remove(); });
    };
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!check() || !guard()) return;
      var ep = String(C.formEndpoint || '').trim();
      if (!ep) { sendWA(); return; }
      var btn = $('button[type=submit]', f); btn.disabled = true; say('Отправляем заявку…');
      var body = { service: service(), object: val('object'), deadline: val('deadline'), name: val('name'), contact: val('contact'), page: location.pathname, message: text() };
      if (C.web3formsKey) { body.access_key = C.web3formsKey; body.subject = 'Заявка с сайта: ' + (service() || 'услуга'); body.from_name = 'PROSTEPANOV сайт'; }
      fetch(ep, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(body) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); done('form'); f.reset(); say('Заявка отправлена. Ответим в течение 2 часов в рабочее время. Если срочно — WhatsApp ' + (C.phoneHuman || ''), 'ok'); })
        .catch(function () { say('Не удалось отправить через сайт. Открываем WhatsApp — заявка уже заполнена.', 'bad'); sendWA(); })
        .then(function () { btn.disabled = false; });
    });
    var tg = $('[data-send=tg]', f), em = $('[data-send=mail]', f);
    if (tg) tg.addEventListener('click', function () {
      if (!check() || !guard()) return;
      var s = text();
      copy(s).then(function () { say('Текст заявки скопирован. В Telegram вставьте его в чат (удерживайте поле ввода → «Вставить»).', 'ok'); })
        .catch(function () { say('Откройте Telegram и напишите нам: ' + (C.phoneHuman || ''), 'ok'); });
      done('telegram'); open(C.telegram || 'https://t.me/+79224695653');
    });
    if (em) em.addEventListener('click', function () {
      if (!check() || !guard()) return;
      done('email');
      location.href = 'mailto:' + (C.email || '') + '?subject=' + encodeURIComponent('Заявка с сайта: ' + (service() || 'оценка задачи')) + '&body=' + encodeURIComponent(text());
      say('Открываем почтовую программу с готовым письмом. Файлы можно приложить к письму.', 'ok');
    });
    // предвыбор услуги из ссылки ?service=...
    try {
      var q = new URLSearchParams(location.search).get('service');
      if (q) { var r = $('input[name=service][data-key="' + q.replace(/[^a-z0-9-]/gi, '') + '"]', f); if (r) r.checked = true; }
    } catch (e) {}
  });
  $$('[data-service]').forEach(function (a) {
    a.addEventListener('click', function () {
      var r = $('form.lead-form input[name=service][data-key="' + a.getAttribute('data-service') + '"]');
      if (r) r.checked = true;
    });
  });

  /* ---------- Тема ---------- */
  var setThemeBtns = function () {
    var d = document.documentElement.getAttribute('data-theme') === 'dark';
    $$('.theme-btn').forEach(function (x) { x.setAttribute('aria-pressed', d ? 'true' : 'false'); x.setAttribute('aria-label', d ? 'Включить светлую тему' : 'Включить тёмную тему'); });
  };
  setThemeBtns();
  $$('.theme-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var d = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', d);
      try { localStorage.setItem('ps_theme', d); } catch (e) {}
      setThemeBtns(); goal('theme_' + d);
    });
  });

  /* ---------- Анимация показателей ---------- */
  var cnt = $$('[data-count]');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (cnt.length && !reduce && 'IntersectionObserver' in window) {
    var fmt = function (v, el) { var s = Math.round(v).toLocaleString('ru-RU').replace(/\u00a0/g, '\u2009'); return (el.dataset.pre || '') + s + (el.dataset.suf || ''); };
    cnt.forEach(function (el) { el.textContent = fmt(0, el); });
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return; co.unobserve(en.target);
        var el = en.target, to = +el.dataset.count, t0 = null, dur = 1400;
        var step = function (ts) { if (!t0) t0 = ts; var k = Math.min(1, (ts - t0) / dur); k = 1 - Math.pow(1 - k, 3); el.textContent = fmt(to * k, el); if (k < 1) requestAnimationFrame(step); };
        requestAnimationFrame(step);
      });
    }, { threshold: .4 });
    cnt.forEach(function (el) { co.observe(el); });
  }

  /* ---------- Просмотр демонстрационного отчёта ---------- */
  var vw = $('#viewer');
  if (vw) {
    var imgs = JSON.parse(vw.getAttribute('data-pages') || '[]'), cur = 0, lastFocus = null;
    var vs = $('.vs', vw), vimg = $('.vs img', vw), vpg = $('.pg', vw), th = $$('.thumbs button', vw);
    var show = function (i) {
      cur = (i + imgs.length) % imgs.length; vimg.src = imgs[cur];
      vimg.alt = 'Пример отчёта, страница ' + (cur + 1) + ' из ' + imgs.length;
      vpg.textContent = (cur + 1) + ' / ' + imgs.length;
      th.forEach(function (b, j) { b.setAttribute('aria-current', j === cur ? 'true' : 'false'); });
      vs.scrollTop = 0;
    };
    var openV = function (i) { lastFocus = document.activeElement; vw.classList.add('open'); vw.classList.remove('zoom'); document.body.classList.add('lock'); show(i || 0); $('.vclose', vw).focus(); goal('report_viewer_open'); };
    var closeV = function () { vw.classList.remove('open'); document.body.classList.remove('lock'); if (lastFocus) lastFocus.focus(); };
    $$('[data-viewer]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); openV(+(a.getAttribute('data-viewer') || 0)); }); });
    $('.vclose', vw).addEventListener('click', closeV);
    $('.prev', vw).addEventListener('click', function () { show(cur - 1); });
    $('.next', vw).addEventListener('click', function () { show(cur + 1); });
    $('.vzoom', vw).addEventListener('click', function () { vw.classList.toggle('zoom'); });
    vs.addEventListener('click', function (e) { if (e.target === vimg) vw.classList.toggle('zoom'); else closeV(); });
    th.forEach(function (b, j) { b.addEventListener('click', function () { show(j); }); });
    document.addEventListener('keydown', function (e) {
      if (!vw.classList.contains('open')) return;
      if (e.key === 'Escape') closeV();
      else if (e.key === 'ArrowRight') show(cur + 1);
      else if (e.key === 'ArrowLeft') show(cur - 1);
      else if (e.key === 'Tab') {
        var f = $$('button,a', vw).filter(function (x) { return x.offsetParent !== null; });
        var i = f.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
      }
    });
    var sx = null;
    vs.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    vs.addEventListener('touchend', function (e) { if (sx === null || vw.classList.contains('zoom')) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 60) show(cur + (dx < 0 ? 1 : -1)); sx = null; });
  }

  /* ---------- Быстрая заявка «Бесплатная диагностика» ---------- */
  $$('form.diag-form').forEach(function (f) {
    var t0 = Date.now(), st = $('.fstatus', f);
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var c = f.elements.contact, ok = c.value.trim().length >= 5;
      c.setAttribute('aria-invalid', ok ? 'false' : 'true');
      if (!ok) { st.textContent = 'Укажите телефон или e-mail для ответа.'; c.focus(); return; }
      if (!f.elements.consent.checked) { st.textContent = 'Подтвердите согласие с политикой конфиденциальности.'; f.elements.consent.focus(); return; }
      if (f.elements.website.value || Date.now() - t0 < 2000) { st.textContent = 'Проверьте данные и нажмите ещё раз.'; return; }
      var txt = 'Здравствуйте! Хочу бесплатную диагностику до 10 листов.\nНаправление: ' + f.elements.service.value + '\nКонтакт: ' + c.value.trim().slice(0, 120);
      goal('form_submit', { route: 'diag_whatsapp', service: f.elements.service.value });
      var u = 'https://wa.me/' + (C.phone || '79224695653') + '?text=' + encodeURIComponent(txt);
      var w = window.open(u, '_blank', 'noopener'); if (!w) location.href = u;
      st.textContent = 'Открываем WhatsApp с готовым сообщением — нажмите «Отправить» и приложите файлы.';
    });
  });

  var y = $('#year'); if (y) y.textContent = new Date().getFullYear();
})();

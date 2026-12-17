/* =========================================================================
   SPEED TURBO — interações compartilhadas (todas as cidades)
   Config por página: <body data-wa="55..." data-webhook="https://..." data-cidade="...">
   ========================================================================= */
(function () {
  'use strict';
  var doc = document.documentElement;
  doc.classList.add('js');

  var body = document.body;
  var WHATSAPP = body.getAttribute('data-wa') || '';
  var WEBHOOK = body.getAttribute('data-webhook') || '';
  var CIDADE = body.getAttribute('data-cidade') || '';
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var selectedPlan = '';

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }

  /* ---------- Dialogs (cidades + lead) ---------- */
  function openDialog(d) {
    if (!d) return;
    if (typeof d.showModal === 'function') d.showModal(); else d.setAttribute('open', '');
  }
  function closeDialog(d) {
    if (!d) return;
    if (typeof d.close === 'function') d.close(); else d.removeAttribute('open');
  }
  $$('dialog').forEach(function (d) {
    d.addEventListener('click', function (e) {
      if (e.target === d) closeDialog(d); // clique no fundo
    });
    $$('[data-close]', d).forEach(function (b) { b.addEventListener('click', function () { closeDialog(d); }); });
  });
  $$('[data-open]').forEach(function (b) {
    b.addEventListener('click', function () { openDialog(document.getElementById(b.getAttribute('data-open'))); });
  });

  /* ---------- Lead → WhatsApp ---------- */
  var modal = document.getElementById('wa-modal');
  var form = document.getElementById('wa-form');
  var nameIn = document.getElementById('wa-name');
  var phoneIn = document.getElementById('wa-phone');
  var errBox = document.getElementById('wa-err');

  $$('[data-plan]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      selectedPlan = btn.getAttribute('data-plan') || '';
      var pn = document.getElementById('wa-plan-name');
      if (pn) pn.textContent = selectedPlan;
      showErr('');
      openDialog(modal);
      setTimeout(function () { if (nameIn && window.innerWidth >= 960) nameIn.focus(); }, 60);
    });
  });

  if (phoneIn) {
    phoneIn.addEventListener('input', function (e) {
      var x = e.target.value.replace(/\D/g, '').slice(0, 11).match(/(\d{0,2})(\d{0,5})(\d{0,4})/);
      e.target.value = !x[2] ? (x[1] ? '(' + x[1] : '') : '(' + x[1] + ') ' + x[2] + (x[3] ? '-' + x[3] : '');
    });
  }

  function showErr(msg, field) {
    if (!errBox) return;
    errBox.textContent = msg;
    errBox.hidden = !msg;
    [nameIn, phoneIn].forEach(function (f) { if (f) f.removeAttribute('aria-invalid'); });
    if (field) { field.setAttribute('aria-invalid', 'true'); field.focus(); }
  }

  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var nome = nameIn.value.trim();
      var telefone = phoneIn.value.trim();
      if (!isValidName(nome)) { showErr('Digite o seu nome e sobrenome.', nameIn); return; }
      if (!isValidPhone(telefone)) { showErr('Digite um WhatsApp válido com DDD, por exemplo (62) 99999-9999.', phoneIn); return; }
      showErr('');

      var submit = form.querySelector('.wa-submit');
      submit.disabled = true;
      submit.lastChild.textContent = 'Abrindo o WhatsApp...';

      var msg = 'Olá, me chamo ' + nome + '. Tenho interesse em assinar o plano Fibra ' + selectedPlan +
        (CIDADE ? ' em ' + CIDADE : '') + '. Meu número para contato é ' + telefone + '.';
      var url = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(msg);
      var done = false;
      var redirect = function () { if (done) return; done = true; window.location.href = url; };

      if (WEBHOOK && window.fetch) {
        var payload = JSON.stringify({ nome: nome, telefone: telefone, plano: selectedPlan, cidade: CIDADE, pagina: location.pathname });
        fetch(WEBHOOK, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: payload, keepalive: true })
          .catch(function (err) { console.error('Erro ao enviar para n8n:', err); })
          .finally(redirect);
        setTimeout(redirect, 2500); // não deixa o cliente esperando se o webhook demorar
      } else {
        redirect();
      }
    });
  }

  function isValidName(name) {
    var t = name.trim();
    if (!t.includes(' ')) return false;
    var parts = t.split(/\s+/);
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i];
      if (p.length < 2) continue;
      if (/^[aeiou]+$/i.test(p)) return false;
      if (/^[^aeiouáéíóúâêôãõà]+$/i.test(p)) return false;
      if (/(.)\1{2,}/i.test(p)) return false;
    }
    return true;
  }
  function isValidPhone(phone) {
    var d = phone.replace(/\D/g, '');
    if (d.length !== 11) return false;
    if (/^(\d)\1+$/.test(d)) return false;
    if ('01234567890123456789'.includes(d)) return false;
    return true;
  }

  /* ---------- Header + barra fixa mobile ---------- */
  var header = $('.header');
  var mbar = $('.mbar');
  var hero = $('.hero');
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle('is-scrolled', y > 8);
    if (mbar && hero) mbar.classList.toggle('is-visible', y > hero.offsetHeight * 0.6);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- Carrossel de planos (mobile) ---------- */
  var scroller = $('.plans__scroller');
  var cards = $$('.plan');
  var dots = $$('.plans__dots button');
  function cardCenter(card) { return card.offsetLeft + card.offsetWidth / 2 - scroller.clientWidth / 2; }
  function activeIndex() {
    var mid = scroller.scrollLeft + scroller.clientWidth / 2, best = 0, dist = Infinity;
    cards.forEach(function (c, i) {
      var d = Math.abs(c.offsetLeft + c.offsetWidth / 2 - mid);
      if (d < dist) { dist = d; best = i; }
    });
    return best;
  }
  if (scroller && cards.length) {
    var setDots = function () { var a = activeIndex(); dots.forEach(function (d, i) { d.classList.toggle('is-active', i === a); }); };
    scroller.addEventListener('scroll', function () { window.requestAnimationFrame(setDots); }, { passive: true });
    dots.forEach(function (d, i) {
      d.addEventListener('click', function () { scroller.scrollTo({ left: cardCenter(cards[i]), behavior: reduceMotion ? 'auto' : 'smooth' }); });
    });
    // abre no plano em destaque
    var featured = cards.findIndex ? cards.findIndex(function (c) { return c.classList.contains('plan--featured'); }) : -1;
    if (featured > 0 && scroller.scrollWidth > scroller.clientWidth) scroller.scrollLeft = cardCenter(cards[featured]);
    setDots();
  }

  /* ---------- Trilho de destaques ---------- */
  var rail = $('.rail__track');
  $$('[data-rail]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!rail) return;
      var dir = parseInt(b.getAttribute('data-rail'), 10);
      rail.scrollBy({ left: dir * rail.clientWidth * 0.8, behavior: reduceMotion ? 'auto' : 'smooth' });
    });
  });

  /* ---------- FAQ: um aberto por vez ---------- */
  var faqs = $$('.faq__item');
  faqs.forEach(function (d) {
    d.addEventListener('toggle', function () {
      if (d.open) faqs.forEach(function (o) { if (o !== d) o.open = false; });
    });
  });

  /* ---------- Revelar ao rolar ---------- */
  var reveal = $$('[data-reveal]');
  if (!reduceMotion && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveal.forEach(function (el) { io.observe(el); });
  } else {
    reveal.forEach(function (el) { el.classList.add('is-in'); });
  }
})();

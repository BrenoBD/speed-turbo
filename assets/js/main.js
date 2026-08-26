/* =========================================================================
   SPEED TURBO — interações compartilhadas (todas as cidades)
   Config por página: <body data-wa="55..." data-webhook="https://...">
   ========================================================================= */
(function () {
  'use strict';
  function ready(fn) { if (document.readyState !== 'loading') fn(); else document.addEventListener('DOMContentLoaded', fn); }

  var WHATSAPP = document.body.getAttribute('data-wa') || '';
  var WEBHOOK = document.body.getAttribute('data-webhook') || '';
  var selectedPlan = '';

  /* ---------- Modal ---------- */
  function initModal() {
    var overlay = document.getElementById('wa-modal');
    if (!overlay) return;
    var planName = document.getElementById('wa-plan-name');

    function open(plan) {
      selectedPlan = plan || '';
      if (planName) planName.textContent = selectedPlan;
      overlay.classList.add('open');
    }
    function close() { overlay.classList.remove('open'); }

    document.querySelectorAll('[data-plan]').forEach(function (btn) {
      btn.addEventListener('click', function () { open(btn.getAttribute('data-plan')); });
    });
    overlay.querySelectorAll('[data-close]').forEach(function (el) {
      el.addEventListener('click', function (e) { if (e.target === el) close(); });
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });

    /* Máscara de telefone */
    var phone = document.getElementById('wa-phone');
    if (phone) {
      phone.addEventListener('input', function (e) {
        var x = e.target.value.replace(/\D/g, '').match(/(\d{0,2})(\d{0,5})(\d{0,4})/);
        e.target.value = !x[2] ? x[1] : '(' + x[1] + ') ' + x[2] + (x[3] ? '-' + x[3] : '');
      });
    }

    /* Submissão */
    var form = document.getElementById('wa-form');
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var nome = document.getElementById('wa-name').value;
        var telefone = document.getElementById('wa-phone').value;
        if (!isValidName(nome)) { alert('Por favor, insira um nome e sobrenome válidos.'); return; }
        if (!isValidPhone(telefone)) { alert('Por favor, insira um telefone válido com DDD.'); return; }

        var submit = form.querySelector('.wa-submit');
        submit.textContent = 'Aguarde...';
        submit.disabled = true;

        var redirect = function () {
          var msg = 'Olá, me chamo ' + nome + '. Tenho interesse em assinar o plano Fibra ' +
                    selectedPlan + '. Meu número para contato é ' + telefone + '.';
          window.location.href = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(msg);
        };

        if (WEBHOOK) {
          fetch(WEBHOOK, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ nome: nome, telefone: telefone, plano: selectedPlan })
          }).catch(function (err) { console.error('Erro ao enviar para n8n:', err); })
            .finally(redirect);
        } else {
          redirect();
        }
      });
    }
  }

  /* ---------- Validações ---------- */
  function isValidName(name) {
    var t = name.trim();
    if (!t.includes(' ')) return false;
    var parts = t.split(/\s+/);
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i];
      if (p.length < 2) continue;
      if (/^[aeiou]+$/i.test(p)) return false;
      if (/^[^aeiou]+$/i.test(p)) return false;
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

  /* ---------- FAQ acordeão ---------- */
  function initFaq() {
    var items = document.querySelectorAll('.faq-item');
    if (!items.length) return;
    items.forEach(function (item) {
      var q = item.querySelector('.faq-q');
      var wrap = item.querySelector('.faq-a-wrap');
      q.addEventListener('click', function () {
        var open = item.classList.contains('active');
        items.forEach(function (o) { o.classList.remove('active'); o.querySelector('.faq-a-wrap').style.maxHeight = null; });
        if (!open) { item.classList.add('active'); wrap.style.maxHeight = wrap.scrollHeight + 'px'; }
      });
    });
  }

  ready(function () { initModal(); initFaq(); });
})();

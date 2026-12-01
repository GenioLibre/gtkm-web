// GTKM — interacciones simples (menú, búsqueda, carrito demo, filtros, formularios)
(function () {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  // Menú móvil
  const nav = $('.nav');
  $('.menu-toggle')?.addEventListener('click', () => nav.classList.toggle('open'));
  $$('.nav a').forEach(a => a.addEventListener('click', () => nav.classList.remove('open')));

  // Página actual
  const here = location.pathname.split('/').pop() || 'index.html';
  $$('.nav a').forEach(a => { if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page'); });

  // Búsqueda
  const sb = $('.search-bar');
  $('[data-search]')?.addEventListener('click', () => { sb.classList.toggle('open'); $('input', sb)?.focus(); });

  // Carrito demo (en Wix se reemplaza por Wix Stores)
  const drawer = $('.drawer'), bg = $('.drawer-bg');
  let cart = [];
  try { cart = JSON.parse(localStorage.getItem('gtkm-cart') || '[]'); } catch (e) {}
  const save = () => { try { localStorage.setItem('gtkm-cart', JSON.stringify(cart)); } catch (e) {} };
  const render = () => {
    $$('.cart-count').forEach(el => el.textContent = cart.length);
    const box = $('.drawer-items'); if (!box) return;
    box.innerHTML = cart.length ? cart.map((i, n) =>
      `<div class="drawer-item"><span>${i.name}</span><span>$${i.price.toFixed(2)} <button class="icon-btn" data-rm="${n}" aria-label="Quitar">×</button></span></div>`
    ).join('') : '<p style="color:var(--muted)">Your cart is empty.</p>';
    $('.drawer .total span:last-child').textContent = '$' + cart.reduce((s, i) => s + i.price, 0).toFixed(2);
  };
  const open = () => { drawer.classList.add('open'); bg.classList.add('open'); };
  const close = () => { drawer.classList.remove('open'); bg.classList.remove('open'); };
  $('[data-cart]')?.addEventListener('click', open);
  bg?.addEventListener('click', close);
  $('[data-close]')?.addEventListener('click', close);
  document.addEventListener('click', e => {
    const add = e.target.closest('[data-add]');
    if (add) { cart.push({ name: add.dataset.add, price: parseFloat(add.dataset.price) }); save(); render(); open(); }
    const rm = e.target.closest('[data-rm]');
    if (rm) { cart.splice(+rm.dataset.rm, 1); save(); render(); }
  });
  render();

  // Filtros por categoría
  $$('.chips').forEach(group => {
    const target = $(group.dataset.target);
    group.addEventListener('click', e => {
      const chip = e.target.closest('.chip'); if (!chip) return;
      $$('.chip', group).forEach(c => c.classList.toggle('active', c === chip));
      const f = chip.dataset.filter;
      $$('[data-cat]', target).forEach(el => el.style.display = (f === 'all' || el.dataset.cat.includes(f)) ? '' : 'none');
    });
  });

  // Formularios demo
  $$('form[data-demo]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    f.outerHTML = `<p class="form-ok">${f.dataset.demo}</p>`;
  }));

  // Reveal al hacer scroll
  const io = 'IntersectionObserver' in window && new IntersectionObserver(es => es.forEach(x => {
    if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); }
  }), { threshold: .12 });
  $$('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));

  const y = $('#year'); if (y) y.textContent = new Date().getFullYear();
})();

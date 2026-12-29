/* Dalvi Consultancy — shared site behavior */
(() => {
  'use strict';

  document.documentElement.classList.add('js');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ── Nav hairline on scroll ─────────────────────────────────────────
  const nav = document.getElementById('main-nav');
  if (nav) {
    const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 8);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // ── Mobile menu ────────────────────────────────────────────────────
  const menu = document.getElementById('mobile-menu');
  const menuBtn = document.getElementById('mobile-menu-btn');
  const menuClose = document.getElementById('mobile-menu-close');
  const setMenu = (open) => {
    if (!menu) return;
    menu.classList.toggle('open', open);
    menu.setAttribute('aria-hidden', String(!open));
    if (menuBtn) menuBtn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  };
  if (menuBtn) menuBtn.addEventListener('click', () => setMenu(true));
  if (menuClose) menuClose.addEventListener('click', () => setMenu(false));
  if (menu) {
    menu.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && menu.classList.contains('open')) setMenu(false);
    });
  }

  // ── Scroll reveal (enhances already-visible content) ───────────────
  const revealEls = document.querySelectorAll('.reveal, .reveal-media');
  if (revealEls.length && 'IntersectionObserver' in window) {
    const seen = new WeakSet();
    const io = new IntersectionObserver((entries) => {
      let stagger = 0;
      entries.forEach((entry) => {
        if (!entry.isIntersecting || seen.has(entry.target)) return;
        seen.add(entry.target);
        entry.target.style.setProperty('--reveal-delay', reducedMotion ? '0ms' : `${stagger}ms`);
        entry.target.classList.add('is-visible');
        stagger += 70;
        io.unobserve(entry.target);
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-visible'));
  }

  // ── Scrollspy: highlight the section the reader is in ──────────────
  const spyLinks = new Map();
  document.querySelectorAll('#main-nav .nav-link[href^="#"]').forEach((link) => {
    const section = document.getElementById(link.getAttribute('href').slice(1));
    if (section) spyLinks.set(section, link);
  });
  if (spyLinks.size && 'IntersectionObserver' in window) {
    const setActive = (section) => {
      spyLinks.forEach((link, sec) => {
        const on = sec === section;
        link.classList.toggle('active', on);
        if (on) link.setAttribute('aria-current', 'true');
        else link.removeAttribute('aria-current');
      });
    };
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) setActive(entry.target);
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    spyLinks.forEach((_link, section) => spy.observe(section));
  }

  // ── Toast ──────────────────────────────────────────────────────────
  let toastTimer;
  window.showToast = (message) => {
    let toast = document.getElementById('toast');
    if (!toast) {
      toast = document.createElement('div');
      toast.id = 'toast';
      toast.setAttribute('role', 'status');
      document.body.appendChild(toast);
    }
    toast.textContent = message;
    toast.offsetHeight; // force reflow so the transition animates from hidden state
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 2600);
  };

  // ── Contact form (inline validation + status) ──────────────────────
  const form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      let valid = true;
      form.querySelectorAll('.field[required]').forEach((field) => {
        const empty = !field.value.trim();
        const badEmail = field.type === 'email' && field.value && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(field.value);
        field.setAttribute('aria-invalid', String(empty || badEmail));
        if (empty || badEmail) valid = false;
      });
      if (!valid) return;

      const btn = form.querySelector('button[type=submit]');
      const original = btn.innerHTML;
      btn.disabled = true;
      btn.textContent = 'Message sent. We reply within 24 hours.';
      window.showToast('Thanks — your message is on its way.');
      setTimeout(() => {
        btn.disabled = false;
        btn.innerHTML = original;
        form.reset();
      }, 3200);
    });
    form.querySelectorAll('.field').forEach((field) => {
      field.addEventListener('input', () => field.setAttribute('aria-invalid', 'false'));
    });
  }

  // ── Command palette (Ctrl/Cmd+K) ───────────────────────────────────
  const inProjects = window.location.pathname.includes('/projects/');
  const base = inProjects ? '../' : '';
  const commands = [
    { title: 'Home', category: 'Navigate', url: `${base}index.html`, icon: 'home' },
    { title: 'Services', category: 'Navigate', url: `${base}index.html#services`, icon: 'construction' },
    { title: 'Work', category: 'Navigate', url: `${base}index.html#work`, icon: 'folder_open' },
    { title: 'Products', category: 'Navigate', url: `${base}index.html#products`, icon: 'widgets' },
    { title: 'Contact', category: 'Navigate', url: `${base}index.html#contact`, icon: 'mail' },
    { title: 'RTO Buddy — vehicle registration SaaS', category: 'Case studies', url: `${base}projects/rtobuddy.html`, icon: 'directions_car' },
    { title: 'SMPG — social media post generator', category: 'Case studies', url: `${base}projects/smpg.html`, icon: 'campaign' },
    { title: 'VPTC — virtual transport card', category: 'Case studies', url: `${base}projects/vptc.html`, icon: 'qr_code_2' },
    { title: 'Berrybash — dessert franchise site', category: 'Case studies', url: `${base}projects/berrybash.html`, icon: 'storefront' },
    { title: 'Buon Cibo — restaurant website', category: 'Case studies', url: `${base}projects/buoncibo.html`, icon: 'restaurant' },
    { title: 'Dirt Shack — off-road gear store', category: 'Case studies', url: `${base}projects/dirtshack.html`, icon: 'shopping_cart' },
    { title: 'Millet Bee — D2C brand site', category: 'Case studies', url: `${base}projects/milletbee.html`, icon: 'spa' },
    { title: 'Playverse — gaming community', category: 'Case studies', url: `${base}projects/playverse.html`, icon: 'sports_esports' },
    { title: 'Boundless Generosity — charity platform', category: 'Case studies', url: `${base}projects/boundlessgenerosity.html`, icon: 'volunteer_activism' },
    { title: 'Foodle Be — food delivery platform', category: 'Case studies', url: `${base}projects/foodlebe.html`, icon: 'delivery_dining' },
    { title: 'Copy email address', category: 'Actions', action: 'copyEmail', icon: 'content_copy' },
  ];

  let paletteVisible = false;
  let selectedIndex = 0;
  let filtered = [];

  const palette = document.getElementById('command-palette');
  const paletteInput = document.getElementById('command-palette-input');
  const paletteList = document.getElementById('command-palette-list');

  const copyEmail = () => {
    navigator.clipboard.writeText('consultancy@dalvigroup.co.in')
      .then(() => window.showToast('consultancy@dalvigroup.co.in copied'))
      .catch(() => window.showToast('Copy failed — email: consultancy@dalvigroup.co.in'));
  };

  const setPalette = (open) => {
    if (!palette) return;
    paletteVisible = open;
    palette.classList.toggle('visible', open);
    palette.setAttribute('aria-hidden', String(!open));
    if (open) {
      paletteInput.value = '';
      selectedIndex = 0;
      renderCommands('');
      paletteInput.focus();
    } else {
      paletteInput.blur();
    }
  };
  window.toggleCommandPalette = setPalette;

  function renderCommands(query) {
    if (!paletteList) return;
    paletteList.innerHTML = '';
    const q = query.toLowerCase().trim();
    filtered = commands.filter((c) => c.title.toLowerCase().includes(q) || c.category.toLowerCase().includes(q));
    if (!filtered.length) {
      const empty = document.createElement('div');
      empty.className = 'px-4 py-8 text-center text-ink-soft text-sm';
      empty.textContent = `Nothing found for “${query}”`;
      paletteList.appendChild(empty);
      return;
    }
    if (selectedIndex >= filtered.length) selectedIndex = 0;
    let group = '';
    filtered.forEach((cmd, idx) => {
      if (cmd.category !== group) {
        group = cmd.category;
        const head = document.createElement('div');
        head.className = 'command-group-title';
        head.textContent = group;
        paletteList.appendChild(head);
      }
      const item = document.createElement('div');
      item.className = `command-item${idx === selectedIndex ? ' selected' : ''}`;
      item.setAttribute('role', 'option');
      item.setAttribute('aria-selected', String(idx === selectedIndex));
      const icon = document.createElement('span');
      icon.className = 'material-symbols-outlined text-[18px] mr-3 text-ink-soft';
      icon.textContent = cmd.icon;
      const label = document.createElement('span');
      label.textContent = cmd.title;
      const left = document.createElement('div');
      left.className = 'flex items-center';
      left.append(icon, label);
      item.appendChild(left);
      item.addEventListener('click', () => { selectedIndex = idx; execute(); });
      item.addEventListener('mouseenter', () => {
        selectedIndex = idx;
        paletteList.querySelectorAll('.command-item').forEach((el, i) =>
          el.classList.toggle('selected', i === idx));
      });
      paletteList.appendChild(item);
    });
  }

  function moveSelection(dir) {
    if (!filtered.length) return;
    selectedIndex = (selectedIndex + dir + filtered.length) % filtered.length;
    const items = paletteList.querySelectorAll('.command-item');
    items.forEach((el, i) => {
      el.classList.toggle('selected', i === selectedIndex);
      if (i === selectedIndex) el.scrollIntoView({ block: 'nearest' });
    });
  }

  function execute() {
    const cmd = filtered[selectedIndex];
    if (!cmd) return;
    setPalette(false);
    if (cmd.action === 'copyEmail') return copyEmail();
    if (cmd.url) {
      const [path, hash] = cmd.url.split('#');
      const onHome = !inProjects && (window.location.pathname.endsWith('/') || window.location.pathname.endsWith('index.html'));
      if (hash && onHome) {
        const el = document.getElementById(hash);
        if (el) {
          el.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth' });
          history.pushState(null, '', `#${hash}`);
          return;
        }
      }
      window.location.href = cmd.url;
    }
  }

  window.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) {
      e.preventDefault();
      setPalette(!paletteVisible);
      return;
    }
    if (!paletteVisible) return;
    if (e.key === 'Escape') { e.preventDefault(); setPalette(false); }
    else if (e.key === 'ArrowDown') { e.preventDefault(); moveSelection(1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); moveSelection(-1); }
    else if (e.key === 'Enter') { e.preventDefault(); execute(); }
  });

  if (paletteInput) {
    paletteInput.addEventListener('input', (e) => {
      selectedIndex = 0;
      renderCommands(e.target.value);
    });
  }

  // ── Botpress: ensure injected avatars keep alt text ────────────────
  const observer = new MutationObserver((mutations) => {
    mutations.forEach((m) => m.addedNodes.forEach((node) => {
      if (node.nodeType !== 1) return;
      node.querySelectorAll?.('img:not([alt])').forEach((img) =>
        img.setAttribute('alt', 'Chat assistant avatar'));
    }));
  });
  observer.observe(document.body, { childList: true, subtree: true });
})();

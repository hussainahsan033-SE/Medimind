/* ============================================================
   MediMind — shared app script
   Renders the sidebar + topbar on every logged-in page so you
   only edit navigation in ONE place (the NAV array below).

   Each page calls:  MediMind.shell({ active: 'dashboard', title: '...', subtitle: '...', search: true })
   ============================================================ */

const MediMind = (() => {

  // ---- Icons (inline SVG so there are no extra files to load) ----
  const I = {
    dashboard: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 9.5 12 3l9 6.5V20a1 1 0 0 1-1 1h-5v-6H10v6H4a1 1 0 0 1-1-1z"/></svg>',
    chat:      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M21 12a8 8 0 0 1-11.5 7.2L4 21l1.8-5.5A8 8 0 1 1 21 12z"/></svg>',
    analysis:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 3v18h18M7 14l3-3 3 3 5-6"/></svg>',
    voice:     '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
    reports:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M7 3h7l5 5v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>',
    medicine:  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="9" width="18" height="9" rx="4.5" transform="rotate(-45 12 12)"/><path d="M8.5 8.5 15.5 15.5"/></svg>',
    appointments:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    doctors:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
    emergency: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3 2 20h20z"/><path d="M12 9v5M12 17h.01"/></svg>',
    profile:   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
    bell:      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 9a6 6 0 1 1 12 0c0 5 2 6 2 6H4s2-1 2-6zM9 19a3 3 0 0 0 6 0"/></svg>',
    gear:      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="3.2"/><path d="M19 12a7 7 0 0 0-.1-1.2l2-1.5-2-3.4-2.3 1a7 7 0 0 0-2-1.2l-.3-2.5h-4l-.3 2.5a7 7 0 0 0-2 1.2l-2.3-1-2 3.4 2 1.5A7 7 0 0 0 5 12a7 7 0 0 0 .1 1.2l-2 1.5 2 3.4 2.3-1a7 7 0 0 0 2 1.2l.3 2.5h4l.3-2.5a7 7 0 0 0 2-1.2l2.3 1 2-3.4-2-1.5c.07-.4.1-.8.1-1.2z"/></svg>',
    search:    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
  };

  // ---- The navigation. Add / rename / reorder items here. ----
  const NAV = {
    MAIN: [
      { id: 'dashboard',        label: 'Dashboard',       href: 'dashboard.html',         icon: 'dashboard' },
      { id: 'symptom-chat',     label: 'Symptom Chat',    href: 'symptom-chat.html',      icon: 'chat' },
      { id: 'symptom-analysis', label: 'Symptom Analysis',href: 'symptom-analysis.html',  icon: 'analysis' },
      { id: 'voice',            label: 'AI Voice Agent',  href: 'voice-assistant.html',   icon: 'voice' },
      { id: 'reports',          label: 'Reports',         href: 'reports.html',           icon: 'reports', badge: 3 },
      { id: 'medicine',         label: 'Medicine',        href: 'medicine.html',          icon: 'medicine' }
    ],
    CARE: [
      { id: 'appointments',     label: 'Appointments',    href: 'appointments.html',      icon: 'appointments' },
      { id: 'doctors',          label: 'Doctors',         href: 'doctors.html',           icon: 'doctors' },
      { id: 'emergency',        label: 'Emergency',       href: 'emergency.html',         icon: 'emergency' },
      { id: 'profile',          label: 'Profile',         href: 'profile.html',           icon: 'profile' }
    ]
  };

  // ---- The signed-in user (edit once, used in sidebar footer) ----
  const USER = { name: 'Ahsan Hashir Yahya', plan: 'Free Plan', initial: 'A' };

  function navItems(group, active) {
    return NAV[group].map(item => `
      <a class="nav-item ${item.id === active ? 'active' : ''}" href="${item.href}">
        ${I[item.icon]}
        <span>${item.label}</span>
        ${item.badge ? `<span class="badge">${item.badge}</span>` : ''}
      </a>`).join('');
  }

  function sidebar(active) {
    return `
    <aside class="sidebar">
      <div class="brand">
        <div class="logo">+</div>
        <div class="name">MediMind</div>
      </div>
      <div class="nav-scroll">
        <div class="nav-group">
          <div class="nav-label">Main</div>
          ${navItems('MAIN', active)}
        </div>
        <div class="nav-group">
          <div class="nav-label">Care</div>
          ${navItems('CARE', active)}
        </div>
      </div>
      <div class="sidebar-footer">
        <div class="avatar">${USER.initial}</div>
        <div class="who"><b>${USER.name}</b></div>
        <a class="gear" href="profile.html">${I.gear}</a>
      </div>
    </aside>`;
  }

  function topbar({ title, subtitle, search }) {
    return `
    <div class="topbar">
      <div class="titles">
        <h1>${title}</h1>
        ${subtitle ? `<p>${subtitle}</p>` : ''}
      </div>
      <div class="spacer"></div>
      ${search ? `<div class="search">${I.search}<input placeholder="Search symptoms, reports..."></div>` : ''}
      <button class="icon-btn">${I.bell}<span class="dot"></span></button>
      <a class="icon-btn" href="profile.html">${I.gear}</a>
    </div>`;
  }

  /* Public: build the page shell.
     Put a <div id="page"></div> (your content) inside <div class="app"></div>. */
  function shell(opts) {
    const app = document.querySelector('.app');
    const page = document.getElementById('page');
    // inject sidebar before the page content
    app.insertAdjacentHTML('afterbegin', sidebar(opts.active));
    // wrap page content in .main with a topbar
    const main = document.createElement('div');
    main.className = 'main';
    main.innerHTML = topbar(opts);
    page.parentNode.insertBefore(main, page);
    main.appendChild(page);
  }

  return { shell, I, NAV, USER };
})();

/* ---- small shared interactions ---- */
document.addEventListener('click', e => {
  // toggle switches
  const t = e.target.closest('.toggle');
  if (t) t.classList.toggle('on');
  // checkboxes
  const c = e.target.closest('.checkbox');
  if (c) c.classList.toggle('on');
});

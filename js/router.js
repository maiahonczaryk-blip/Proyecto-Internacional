/* ============================================
   RE/MAX Inmomás — SPA Router
   ============================================
   Hash-based routing with role-based access
   control, sidebar management, and smooth
   view transitions.
   ============================================ */

window.App = window.App || {};

App.router = (function() {

  /* ---- Route Definitions ---- */
  const routes = {
    // Public routes (no auth required)
    'home':           { view: 'view-home',           role: null,      sidebar: false, title: 'Home' },
    'about-spain':    { view: 'view-about-spain',    role: null,      sidebar: false, title: 'About Spain' },
    'professionals':  { view: 'view-for-realtors',   role: null,      sidebar: false, title: 'For Professionals' },
    'login':          { view: 'view-login',          role: null,      sidebar: false, title: 'Login' },
    'register':       { view: 'view-register',       role: null,      sidebar: false, title: 'Register' },
    'pending':        { view: 'view-pending',        role: null,      sidebar: false, title: 'Application Pending' },
    'intake':         { view: 'view-intake',         role: null,      sidebar: false, title: 'VIP Client Intake' },
    'referral':       { view: 'view-referral-form',   role: null,      sidebar: false, title: 'Referral Form' },
    'webinar':        { view: 'view-webinar-register', role: null,      sidebar: false, title: 'Beyond Borders Webinar' },
    'survey':         { view: 'view-survey-feedback',  role: null,      sidebar: false, title: 'Masterclass Feedback Survey' },

    // Profile route
    'profile':        { view: 'view-profile',        role: 'authenticated', sidebar: 'user',  title: 'My Profile' },

    // Admin routes
    'admin/dashboard':        { view: 'view-admin-dashboard',  role: 'admin',  sidebar: 'admin', title: 'Admin Dashboard' },
    'admin/users':            { view: 'view-admin-users',      role: 'admin',  sidebar: 'admin', title: 'Manage Users' },
    'admin/clients':          { view: 'view-admin-clients',    role: 'admin',  sidebar: 'admin', title: 'Clients' },
    'admin/tracking-b2b':     { view: 'view-tracking-b2b',     role: 'admin',  sidebar: 'admin', title: 'Seguimiento B2B' },
    'admin/tracking-clients': { view: 'view-tracking-clients', role: 'admin',  sidebar: 'admin', title: 'Seguimiento Clientes' },
    'admin/agreements':       { view: 'view-admin-agreements', role: 'admin',  sidebar: 'admin', title: 'Referral Agreements' },
    'admin/marketing':        { view: 'view-marketing-lab',    role: 'admin',  sidebar: 'admin', title: 'Marketing Lab' },
    'admin/newsletter':       { view: 'view-admin-newsletter', role: 'admin',  sidebar: 'admin', title: 'Newsletter' },
    'admin/webinar':          { view: 'view-admin-webinar',    role: 'admin',  sidebar: 'admin', title: 'Webinar Registrations' },
    'admin/unified':          { view: 'view-admin-unified',    role: 'admin',  sidebar: 'admin', title: 'Unified Directory' },

    // Embajador routes (above Broker, right below Admin for their umbrella)
    'embajador/dashboard': { view: 'view-embajador-dashboard', role: 'embajador', sidebar: 'embajador', title: 'Ambassador Dashboard' },
    'embajador/network':   { view: 'view-embajador-network',   role: 'embajador', sidebar: 'embajador', title: 'My Umbrella Network' },
    'embajador/clients':   { view: 'view-embajador-clients',   role: 'embajador', sidebar: 'embajador', title: 'Umbrella Clients' },
    'embajador/webinar':   { view: 'view-embajador-webinar',   role: 'embajador', sidebar: 'embajador', title: 'Webinar Registrations' },
    'embajador/marketing': { view: 'view-marketing-lab',       role: 'embajador', sidebar: 'embajador', title: 'Marketing Lab' },
    'embajador/documents': { view: 'view-embajador-documents', role: 'embajador', sidebar: 'embajador', title: 'Documents & Agreement' },
    'embajador/finances':  { view: 'view-embajador-finances',  role: 'embajador', sidebar: 'embajador', title: 'Finances & Commissions' },

    // Broker routes
    'broker/dashboard': { view: 'view-broker-dashboard', role: 'broker', sidebar: 'broker', title: 'Broker Dashboard' },
    'broker/team':      { view: 'view-broker-team',      role: 'broker', sidebar: 'broker', title: 'My Team' },
    'broker/clients':   { view: 'view-broker-clients',   role: 'broker', sidebar: 'broker', title: 'Clients' },
    'broker/marketing': { view: 'view-marketing-lab',    role: 'broker', sidebar: 'broker', title: 'Marketing Lab' },
    'broker/documents': { view: 'view-broker-documents', role: 'broker', sidebar: 'broker', title: 'Documents' },
    'broker/finances':  { view: 'view-broker-finances',  role: 'broker', sidebar: 'broker', title: 'Finances' },

    // Realtor routes
    'realtor/dashboard': { view: 'view-realtor-dashboard', role: 'realtor', sidebar: 'realtor', title: 'My Dashboard' },
    'realtor/clients':   { view: 'view-realtor-clients',   role: 'realtor', sidebar: 'realtor', title: 'My Clients' },
    'realtor/referral':  { view: 'view-realtor-referral',  role: 'realtor', sidebar: 'realtor', title: 'Referral Tools' },
    'realtor/marketing': { view: 'view-marketing-lab',     role: 'realtor', sidebar: 'realtor', title: 'Marketing Lab' },
    'realtor/documents': { view: 'view-realtor-documents', role: 'realtor', sidebar: 'realtor', title: 'Documents' },
    'realtor/finances':  { view: 'view-realtor-finances',  role: 'realtor', sidebar: 'realtor', title: 'Finances' },

    // Agente Inmomás routes
    'agent_inmomas/dashboard':        { view: 'view-agent-dashboard',  role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'Dashboard' },
    'agent_inmomas/clients':          { view: 'view-agent-clients',    role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'Clients' },
    'agent_inmomas/tracking-b2b':     { view: 'view-tracking-b2b',     role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'Seguimiento B2B' },
    'agent_inmomas/tracking-clients': { view: 'view-tracking-clients', role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'Seguimiento Clientes' },
    'agent_inmomas/marketing':        { view: 'view-marketing-lab',    role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'Marketing Lab' },
    'agent_inmomas/documents':        { view: 'view-agent-documents',  role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'Documents' },
    'agent_inmomas/finances':         { view: 'view-agent-finances',   role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'Finances' },
    'agent_inmomas/webinar':          { view: 'view-agent-webinar',    role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'Webinar Registrations' },
    'agent_inmomas/partners':         { view: 'view-agent-partners',   role: 'agent_inmomas', sidebar: 'agent_inmomas', title: 'My Partners' },

    // Colaborador routes
    'colaborador/dashboard': { view: 'view-agent-dashboard',       role: 'colaborador', sidebar: 'colaborador', title: 'Dashboard' },
    'colaborador/clients':   { view: 'view-agent-clients',         role: 'colaborador', sidebar: 'colaborador', title: 'Clients' },
    'colaborador/marketing': { view: 'view-marketing-lab',         role: 'colaborador', sidebar: 'colaborador', title: 'Marketing Lab' },
    'colaborador/documents': { view: 'view-colaborador-documents', role: 'colaborador', sidebar: 'colaborador', title: 'Documents & Agreement' },
    'colaborador/finances':  { view: 'view-agent-finances',        role: 'colaborador', sidebar: 'colaborador', title: 'Finances' },
    'colaborador/webinar':   { view: 'view-agent-webinar',         role: 'colaborador', sidebar: 'colaborador', title: 'Webinar Registrations' },
    'colaborador/partners':  { view: 'view-agent-partners',        role: 'colaborador', sidebar: 'colaborador', title: 'My Partners' },

    // Partner routes
    'partner/dashboard': { view: 'view-partner-dashboard', role: 'partner', sidebar: 'partner', title: 'Partner Dashboard' },
    'partner/marketing': { view: 'view-marketing-lab',     role: 'partner', sidebar: 'partner', title: 'Marketing Lab' },

    // Newsletter Manager routes (Dailet Expósito — dedicated newsletter-only admin)
    'newsletter/dashboard': { view: 'view-newsletter-database',  role: 'newsletter', sidebar: 'newsletter', title: 'Newsletter · Base de Datos' },
    'newsletter/studio':    { view: 'view-newsletter-studio',    role: 'newsletter', sidebar: 'newsletter', title: 'Newsletter · Estudio Visual & IA' },
    'newsletter/campaigns': { view: 'view-newsletter-campaigns', role: 'newsletter', sidebar: 'newsletter', title: 'Newsletter · Campañas y Frecuencias' }
  };

  let currentRoute = null;
  let currentView = null;

  /* ---- Initialize Router ---- */
  function init() {
    // Intercept ?ref= code and ?type= from URL (query string or hash params)
    const searchParams = new URLSearchParams(window.location.search);
    let refCode = searchParams.get('ref');
    let refType = searchParams.get('type');
    let regionParam = searchParams.get('region') || '';

    const rawHash = (window.location.hash || '').replace(/^#/, '');
    const hashQueryIdx = rawHash.indexOf('?');
    const hashRouteKey = hashQueryIdx >= 0 ? rawHash.substring(0, hashQueryIdx) : rawHash;
    if (hashQueryIdx >= 0) {
      const hashParams = new URLSearchParams(rawHash.substring(hashQueryIdx + 1));
      if (!refCode) refCode = hashParams.get('ref');
      if (!refType) refType = hashParams.get('type');
      if (!regionParam) regionParam = hashParams.get('region') || '';
    }

    if (refCode) {
      sessionStorage.setItem('referralCode', refCode);
      if (hashRouteKey === 'webinar' || refType === 'client') {
        sessionStorage.setItem('webinarReferralCode', refCode);
        sessionStorage.setItem('webinarClientInvite', '1');
        sessionStorage.removeItem('referralType');
        const cleanWebinarHash = regionParam ? `#webinar?region=${encodeURIComponent(regionParam)}` : '#webinar';
        window.history.replaceState({}, document.title, window.location.pathname + cleanWebinarHash);
      } else {
        sessionStorage.removeItem('webinarClientInvite');
        if (refType) {
          sessionStorage.setItem('referralType', refType);
        } else {
          sessionStorage.removeItem('referralType');
        }
        window.history.replaceState({}, document.title, window.location.pathname + '#referral');
      }
    }

    window.addEventListener('hashchange', handleRouteChange);
    
    // Intercept link clicks for SPA navigation
    document.addEventListener('click', (e) => {
      const link = e.target.closest('a[href^="#"]');
      if (link) {
        const hash = link.getAttribute('href').substring(1);
        const scrollTo = link.getAttribute('data-scroll-to');
        if (routes[hash]) {
          e.preventDefault();
          navigateTo(hash);
          
          // If a scroll target is specified, scroll to it after the view renders
          if (scrollTo) {
            setTimeout(() => {
              const target = document.getElementById(scrollTo);
              if (target) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
              }
            }, 150);
          }
          
          // On mobile, close sidebar after navigation
          if (window.innerWidth < 992) {
            closeMobileSidebar();
          }
        }
      }
    });

    // Mobile sidebar / menu drawer toggles (topbar menu btn, legacy toggle, bottom-nav 'More' btn, close btn)
    const toggleMobileSidebar = () => {
      const sidebar = document.getElementById('dashboard-sidebar');
      const sidebarBackdrop = document.getElementById('sidebar-backdrop');
      const isOpen = sidebar?.classList.contains('active');
      if (isOpen) {
        closeMobileSidebar();
      } else {
        sidebar?.classList.add('active');
        sidebarBackdrop?.classList.add('active');
      }
    };

    ['mobile-sidebar-toggle', 'sidebar-toggle-btn', 'mobile-topbar-menu-btn'].forEach(id => {
      const btn = document.getElementById(id);
      if (btn) btn.addEventListener('click', toggleMobileSidebar);
    });

    document.querySelectorAll('.js-open-mobile-menu').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        toggleMobileSidebar();
      });
    });

    const sidebarCloseBtn = document.getElementById('sidebar-mobile-close-btn');
    if (sidebarCloseBtn) {
      sidebarCloseBtn.addEventListener('click', closeMobileSidebar);
    }

    const sidebarBackdrop = document.getElementById('sidebar-backdrop');
    if (sidebarBackdrop) {
      sidebarBackdrop.addEventListener('click', () => {
        closeMobileSidebar();
      });
    }

    // Re-sync sidebar & mobile nav (and enforce role route guard) whenever auth state finishes loading or updates
    if (App.auth && typeof App.auth.onAuthChange === 'function') {
      App.auth.onAuthChange((authedUser) => {
        const activeHash = window.location.hash.substring(1) || 'home';
        const queryIdx = activeHash.indexOf('?');
        const routeKey = queryIdx >= 0 ? activeHash.substring(0, queryIdx) : activeHash;
        const route = routes[routeKey];
        if (authedUser && route && route.role && route.role !== 'authenticated' && authedUser.role && authedUser.role !== route.role) {
          navigateTo(authedUser.role + '/dashboard', true);
          return;
        }
        if (route && route.sidebar) {
          updateSidebar(route.sidebar);
          updateActiveSidebarLink(routeKey);
        }
      });
    }

    // Sync sidebar layout on window resize
    window.addEventListener('resize', () => {
      const activeHash = window.location.hash.substring(1) || 'home';
      const queryIdx = activeHash.indexOf('?');
      const routeKey = queryIdx >= 0 ? activeHash.substring(0, queryIdx) : activeHash;
      const route = routes[routeKey];
      if (route && route.sidebar) {
        const sidebar = document.getElementById('dashboard-sidebar');
        if (sidebar) {
          if (window.innerWidth >= 992) {
            sidebar.classList.add('active');
          } else {
            // Only close if backdrop is not active (user hasn't explicitly opened the sidebar)
            const backdrop = document.getElementById('sidebar-backdrop');
            if (backdrop && !backdrop.classList.contains('active')) {
              sidebar.classList.remove('active');
            }
          }
        }
      }
    });

    // Handle initial route
    handleRouteChange();
  }

  /* ---- Navigate To Route ---- */
  function navigateTo(route, replace = false) {
    const isPublic = !routes[route].role;
    const isCurrentPublic = window.location.pathname.includes('index.html') || window.location.pathname.endsWith('/') || window.location.pathname === '';
    
    // Cross-page navigation
    if (isPublic && !isCurrentPublic) {
      window.location.href = 'index.html#' + route;
      return;
    } else if (!isPublic && isCurrentPublic) {
      window.location.href = 'app.html#' + route;
      return;
    }

    if (replace) {
      window.location.replace('#' + route);
    } else {
      window.location.hash = route;
    }
  }

   /* ---- Handle Route Change ---- */
  function handleRouteChange() {
    let hash = window.location.hash.substring(1) || 'home';
    
    // Strip query parameters for route matching
    const queryIndex = hash.indexOf('?');
    let routeKey = queryIndex >= 0 ? hash.substring(0, queryIndex) : hash;
    let queryString = queryIndex >= 0 ? hash.substring(queryIndex + 1) : '';

    // Capture ref code from hash-based Client Webinar links (#webinar?ref=CODE)
    if (routeKey === 'webinar' && queryString) {
      const hashParams = new URLSearchParams(queryString);
      const refParam = hashParams.get('ref');
      const regionParam = hashParams.get('region') || '';
      if (refParam) {
        sessionStorage.setItem('referralCode', refParam);
        sessionStorage.setItem('webinarReferralCode', refParam);
        sessionStorage.setItem('webinarClientInvite', '1');
        const cleanWebinarHash = regionParam ? `#webinar?region=${encodeURIComponent(regionParam)}` : '#webinar';
        queryString = regionParam ? `region=${encodeURIComponent(regionParam)}` : '';
        window.history.replaceState({}, document.title, window.location.pathname + cleanWebinarHash);
      }
    }

    // Capture ref code from hash-based Professional referral links (e.g. #referral?ref=CODE)
    if (routeKey === 'referral' && queryString) {
      const hashParams = new URLSearchParams(queryString);
      const refParam = hashParams.get('ref');
      const typeParam = hashParams.get('type');
      if (refParam) {
        sessionStorage.setItem('referralCode', refParam);
        if (typeParam === 'client') {
          // Legacy client referral links redirect seamlessly to the dedicated Client Webinar page
          sessionStorage.setItem('webinarReferralCode', refParam);
          sessionStorage.setItem('webinarClientInvite', '1');
          sessionStorage.removeItem('referralType');
          routeKey = 'webinar';
          queryString = '';
          window.history.replaceState({}, document.title, window.location.pathname + '#webinar');
        } else {
          sessionStorage.removeItem('webinarClientInvite');
          if (typeParam) {
            sessionStorage.setItem('referralType', typeParam);
          } else {
            sessionStorage.removeItem('referralType');
          }
          // Clean the URL to remove the ref param
          window.history.replaceState({}, document.title, window.location.pathname + '#referral');
        }
      }
    }

    const route = routes[routeKey];

    if (!route) {
      navigateTo('home', true);
      return;
    }

    // Auth guard
    if (route.role) {
      const user = App.auth.getCurrentUser();
      if (!user) {
        window.location.href = 'index.html#login';
        return;
      }
      // Block pending users from accessing any protected route
      if (user.status === 'pending') {
        window.location.href = 'index.html#pending';
        return;
      }
      if (route.role !== 'authenticated' && user.role !== route.role) {
        // Redirect to appropriate dashboard
        navigateTo(user.role + '/dashboard', true);
        return;
      }
    }



    currentRoute = routeKey;

    // Set data-route attribute on body for CSS targeting
    document.body.setAttribute("data-route", routeKey);

    // Update document title
    document.title = `${route.title} | RE/MAX Inmomás`;

    // Hide all views
    document.querySelectorAll('.app-view').forEach(v => v.classList.remove('active'));

    // Show target view
    const viewEl = document.getElementById(route.view);
    if (viewEl) {
      viewEl.classList.add('active');
    }

    // Manage sidebar visibility
    updateSidebar(route.sidebar);

    // Manage navbar visibility  
    updateNavbar(route.sidebar);

    // Update active sidebar link
    updateActiveSidebarLink(routeKey);

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'instant' });

    // Initialize view logic
    initView(routeKey, queryString);

    currentView = routeKey;
  }

  /* ---- Update Sidebar ---- */
  function updateSidebar(sidebarType) {
    const sidebar = document.getElementById('dashboard-sidebar');
    const appMain = document.getElementById('app-main');
    
    if (!sidebar || !appMain) return;

    if (sidebarType) {
      // On desktop (>=992px): sidebar is permanently visible when a dashboard route is active.
      // On mobile (<992px): sidebar starts closed — user opens it via the hamburger button.
      if (window.innerWidth >= 992) {
        sidebar.classList.add('active');
      } else {
        // Ensure sidebar is closed when navigating on mobile
        closeMobileSidebar();
      }
      appMain.classList.add('has-sidebar');

      // Show correct sidebar nav, bottom nav group, and mobile top section pills for role
      document.querySelectorAll('.sidebar-nav').forEach(g => {
        g.style.display = 'none';
        g.classList.remove('active');
      });
      document.querySelectorAll('.dashboard-bnav-group').forEach(g => {
        g.style.display = 'none';
        g.classList.remove('active');
      });
      document.querySelectorAll('.mobile-section-group').forEach(g => {
        g.style.display = 'none';
        g.classList.remove('active');
      });

      let effectiveRole = sidebarType;
      const user = App.auth.getCurrentUser();
      if (sidebarType === 'user' && user && user.role) {
        effectiveRole = user.role;
      }

      document.body.setAttribute('data-role', effectiveRole);

      const roleNav = document.getElementById(`sidebar-${effectiveRole}`);
      if (roleNav) {
        roleNav.style.display = 'block';
        roleNav.classList.add('active');
      }

      const bnavGroup = document.getElementById(`bnav-group-${effectiveRole}`);
      if (bnavGroup) {
        bnavGroup.style.display = 'flex';
        bnavGroup.classList.add('active');
      }

      const msecGroup = document.getElementById(`msec-group-${effectiveRole}`);
      if (msecGroup) {
        msecGroup.style.display = 'flex';
        msecGroup.classList.add('active');
      }

      // Update sidebar & mobile topbar user info
      if (user) {
        const nameEl = document.getElementById('sidebar-user-name');
        const roleEl = document.getElementById('sidebar-user-role');
        const avatarEl = document.getElementById('sidebar-user-avatar');
        const mobileRoleEl = document.getElementById('mobile-topbar-role');
        const mobileAvatarEl = document.getElementById('mobile-user-avatar');
        
        const roleLabelsHtml = {
          admin: '🛡️ Admin · RE/MAX Inmomás',
          embajador: '👑 <span><span class="lang-en">Ambassador</span><span class="lang-es">Embajador</span><span class="lang-fr">Ambassadeur</span><span class="lang-fr-eu">Ambassadeur</span><span class="lang-nl">Ambassadeur</span><span class="lang-sv">Ambassadör</span><span class="lang-bg">Посланик</span><span class="lang-it">Ambasciatore</span><span class="lang-ru">Посол</span></span>',
          agent_inmomas: '🇪🇸 <span><span class="lang-en">Inmomás Agent</span><span class="lang-es">Agente Inmomás</span><span class="lang-fr">Agent Inmomás</span><span class="lang-fr-eu">Conseiller Inmomás</span><span class="lang-nl">Inmomás-adviseur</span><span class="lang-sv">Inmomás-rådgivare</span><span class="lang-bg">Консултант Inmomás</span><span class="lang-it">Consulente Inmomás</span><span class="lang-ru">Агент Inmomás</span></span>',
          colaborador: '🤝 <span><span class="lang-en">Collaborator</span><span class="lang-es">Colaborador</span><span class="lang-fr">Collaborateur</span><span class="lang-fr-eu">Apporteur / CGP</span><span class="lang-nl">Partner</span><span class="lang-sv">Partner</span><span class="lang-bg">Партньор</span><span class="lang-it">Collaboratore</span><span class="lang-ru">Партнёр</span></span>',
          broker: '🏢 <span><span class="lang-en">Broker</span><span class="lang-es">Broker</span><span class="lang-fr">Agence / Courtier</span><span class="lang-fr-eu">Agence / Cabinet</span><span class="lang-nl">Makelaarskantoor</span><span class="lang-sv">Mäklarbyrå</span><span class="lang-bg">Агенция</span><span class="lang-it">Agenzia / Broker</span><span class="lang-ru">Брокер / Агентство</span></span>',
          realtor: '🏠 <span><span class="lang-en">Realtor</span><span class="lang-es">Realtor</span><span class="lang-fr">Courtier / Agent</span><span class="lang-fr-eu">Mandataire / Agent</span><span class="lang-nl">Makelaar</span><span class="lang-sv">Mäklare</span><span class="lang-bg">Брокер</span><span class="lang-it">Agente Immobiliare</span><span class="lang-ru">Риелтор / Агент</span></span>',
          partner: '🤝 <span><span class="lang-en">Partner</span><span class="lang-es">Partner</span><span class="lang-fr">Partenaire</span><span class="lang-fr-eu">Partenaire</span><span class="lang-nl">Partner</span><span class="lang-sv">Partner</span><span class="lang-bg">Партньор</span><span class="lang-it">Partner</span><span class="lang-ru">Партнёр</span></span>',
          newsletter: '📧 <span><span class="lang-en">Newsletter Admin</span><span class="lang-es">Admin Newsletters</span><span class="lang-fr">Admin Newsletter</span><span class="lang-fr-eu">Admin Newsletter</span><span class="lang-nl">Nieuwsbrief Admin</span><span class="lang-sv">Nyhetsbrev Admin</span><span class="lang-bg">Бюлетин Админ</span><span class="lang-it">Admin Newsletter</span><span class="lang-ru">Админ рассылок</span></span>'
        };
        let formattedRoleHtml = roleLabelsHtml[user.role] || App.utils.escapeHtml(user.role ? (user.role.charAt(0).toUpperCase() + user.role.slice(1)) : '');
        if (user.role !== 'admin' && user.role !== 'newsletter' && App.utils && typeof App.utils.getUserRegions === 'function') {
          const uRegs = App.utils.getUserRegions(user);
          if (uRegs.length > 0 && App.utils.REGIONS && App.utils.REGIONS[uRegs[0]]) {
            const regMeta = App.utils.REGIONS[uRegs[0]];
            formattedRoleHtml += ` · <span><span class="lang-en">${App.utils.escapeHtml(regMeta.shortEn)}</span><span class="lang-es">${App.utils.escapeHtml(regMeta.shortEs)}</span></span>`;
          }
        }
        const initials = App.utils.getInitials(user.firstName, user.lastName);
        const avatarPhoto = user.profileImage || (user.buyerGuide && user.buyerGuide.photo) || '';

        if (nameEl) nameEl.textContent = `${user.firstName || ''} ${user.lastName || ''}`.trim() || user.email || '—';
        if (roleEl) {
          roleEl.innerHTML = formattedRoleHtml;
          roleEl.className = `sidebar-user__role sidebar-user__role--${user.role}`;
        }
        if (avatarEl) {
          if (avatarPhoto) {
            avatarEl.innerHTML = '';
            avatarEl.style.backgroundImage = `url("${avatarPhoto}")`;
          } else {
            avatarEl.style.backgroundImage = 'none';
            avatarEl.innerHTML = initials;
          }
        }
        if (mobileRoleEl) mobileRoleEl.innerHTML = formattedRoleHtml;
        if (mobileAvatarEl) {
          if (avatarPhoto) {
            mobileAvatarEl.innerHTML = '';
            mobileAvatarEl.style.backgroundImage = `url("${avatarPhoto}")`;
            mobileAvatarEl.style.backgroundSize = 'cover';
            mobileAvatarEl.style.backgroundPosition = 'center';
          } else {
            mobileAvatarEl.style.backgroundImage = 'none';
            mobileAvatarEl.innerHTML = initials;
          }
        }
        
        sidebar.classList.remove('sidebar--admin', 'sidebar--embajador', 'sidebar--broker', 'sidebar--realtor', 'sidebar--agent_inmomas', 'sidebar--colaborador', 'sidebar--newsletter');
        sidebar.classList.add(`sidebar--${user.role}`);
      }
    } else {
      sidebar.classList.remove('active');
      appMain.classList.remove('has-sidebar');
      document.body.removeAttribute('data-role');
    }
  }

  /* ---- Update Navbar ---- */
  function updateNavbar(sidebarType) {
    const publicNav = document.getElementById('public-nav');
    const dashNav = document.getElementById('dashboard-nav');
    // NOTE: sidebar toggle visibility is now handled by CSS media query only
    // We only need to toggle the data-has-sidebar attribute for context
    const appMain = document.getElementById('app-main');

    if (publicNav) publicNav.style.display = sidebarType ? 'none' : '';
    if (dashNav) dashNav.style.display = sidebarType ? 'flex' : 'none';

    // On mobile, always close the sidebar when switching routes
    if (window.innerWidth < 992) {
      closeMobileSidebar();
    }
  }

  /* ---- Close Mobile Sidebar ---- */
  function closeMobileSidebar() {
    document.getElementById('dashboard-sidebar')?.classList.remove('active');
    document.getElementById('sidebar-backdrop')?.classList.remove('active');
  }

  /* ---- Update Active Sidebar Link ---- */
  function updateActiveSidebarLink(routeKey) {
    document.querySelectorAll('.sidebar-link').forEach(link => {
      const href = link.getAttribute('href');
      if (href) {
        const linkRoute = href.substring(1);
        link.classList.toggle('active', linkRoute === routeKey);
      }
    });

    // Sync mobile bottom navigation active tab
    document.querySelectorAll('.dashboard-bnav-item').forEach(item => {
      const href = item.getAttribute('href');
      if (href && href.startsWith('#') && href.length > 1) {
        const linkRoute = href.substring(1);
        const isActive = linkRoute === routeKey;
        item.classList.toggle('active', isActive);
      }
    });

    // Sync mobile top section switcher pills
    document.querySelectorAll('.mobile-section-pill').forEach(pill => {
      const href = pill.getAttribute('href');
      if (href && href.startsWith('#') && href.length > 1) {
        const linkRoute = href.substring(1);
        const isActive = linkRoute === routeKey;
        pill.classList.toggle('active', isActive);
        if (isActive && pill.offsetParent !== null) {
          try {
            pill.scrollIntoView({ behavior: 'smooth', inline: 'center', block: 'nearest' });
          } catch (_) {}
        }
      }
    });

    // Highlight mobile topbar avatar when on #profile
    const mobileAvatarEl = document.getElementById('mobile-user-avatar');
    if (mobileAvatarEl) {
      mobileAvatarEl.classList.toggle('active', routeKey === 'profile');
    }
  }

  /* ---- Initialize View Logic ---- */
  function initView(routeKey, queryString) {
    // Parse query string
    const params = {};
    if (queryString) {
      queryString.split('&').forEach(pair => {
        const [key, val] = pair.split('=');
        params[decodeURIComponent(key)] = decodeURIComponent(val || '');
      });
    }

    // Call view-specific init function
    const viewInits = {
      'home':              () => App.views.home && App.views.home.init(),
      'about-spain':       () => App.views.aboutSpain && App.views.aboutSpain.init(),
      'for-realtors':      () => App.views.forRealtors && App.views.forRealtors.init(),
      'login':             () => App.views.auth && App.views.auth.initLogin(),
      'register':          () => App.views.auth && App.views.auth.initRegister(params),
      'pending':           () => App.views.auth && App.views.auth.initPending(),
      'intake':            () => App.views.public && App.views.public.initIntake(),
      'referral':          () => App.views.public && App.views.public.initReferralForm(),
      'admin/dashboard':        () => App.views.admin && App.views.admin.initDashboard(),
      'admin/users':            () => App.views.admin && App.views.admin.initUsers(),
      'admin/clients':          () => App.views.admin && App.views.admin.initClients(),
      'admin/tracking-b2b':     () => App.views.tracking && App.views.tracking.initB2B(),
      'admin/tracking-clients': () => App.views.tracking && App.views.tracking.initClients(),
      'admin/agreements':       () => App.views.admin && App.views.admin.initAgreementsView(),
      'admin/marketing':   () => App.marketingLab && App.marketingLab.initView(),
      'admin/newsletter':  () => App.views.admin && App.views.admin.initNewsletter(),
      'admin/webinar':    () => App.views.admin && App.views.admin.initWebinar(),
      'admin/unified':    () => App.views.admin && App.views.admin.initUnified(),
      'embajador/dashboard': () => App.views.embajador && App.views.embajador.initDashboard(),
      'embajador/network':   () => App.views.embajador && App.views.embajador.initNetwork(),
      'embajador/clients':   () => App.views.embajador && App.views.embajador.initClients(),
      'embajador/webinar':   () => App.views.embajador && App.views.embajador.initWebinar(),
      'embajador/marketing': () => App.marketingLab && App.marketingLab.initView(),
      'embajador/documents': () => App.views.embajador && App.views.embajador.initDocuments(),
      'embajador/finances':  () => App.views.embajador && App.views.embajador.initFinances(),
      'webinar':          () => App.views.public && App.views.public.initWebinarRegister(),
      'broker/dashboard':  () => App.views.broker && App.views.broker.initDashboard(),
      'broker/team':       () => App.views.broker && App.views.broker.initTeam(),
      'broker/clients':    () => App.views.broker && App.views.broker.initClients(),
      'broker/marketing':  () => App.marketingLab && App.marketingLab.initView(),
      'broker/documents':  () => App.views.broker && App.views.broker.initDocuments(),
      'broker/finances':   () => App.views.broker && App.views.broker.initFinances(),
      'realtor/dashboard': () => App.views.realtor && App.views.realtor.initDashboard(),
      'realtor/clients':   () => App.views.realtor && App.views.realtor.initClients(),
      'realtor/referral':  () => App.views.realtor && App.views.realtor.initReferral(),
      'realtor/marketing': () => App.marketingLab && App.marketingLab.initView(),
      'realtor/documents': () => App.views.realtor && App.views.realtor.initDocuments(),
      'realtor/finances':  () => App.views.realtor && App.views.realtor.initFinances(),
      'agent_inmomas/dashboard':        () => App.views.agentInmomas && App.views.agentInmomas.initDashboard(),
      'agent_inmomas/clients':          () => App.views.agentInmomas && App.views.agentInmomas.initClients(),
      'agent_inmomas/tracking-b2b':     () => App.views.tracking && App.views.tracking.initB2B(),
      'agent_inmomas/tracking-clients': () => App.views.tracking && App.views.tracking.initClients(),
      'agent_inmomas/marketing':        () => App.marketingLab && App.marketingLab.initView(),
      'agent_inmomas/documents': () => App.views.agentInmomas && App.views.agentInmomas.initAgentDocuments(),
      'agent_inmomas/finances':  () => App.views.agentInmomas && App.views.agentInmomas.initFinances(),
      'agent_inmomas/webinar':   () => App.views.agentInmomas && App.views.agentInmomas.initWebinar(),
      'agent_inmomas/partners':  () => App.views.agentInmomas && App.views.agentInmomas.initPartners(),
      'colaborador/dashboard': () => App.views.agentInmomas && App.views.agentInmomas.initDashboard(),
      'colaborador/clients':   () => App.views.agentInmomas && App.views.agentInmomas.initClients(),
      'colaborador/marketing': () => App.marketingLab && App.marketingLab.initView(),
      'colaborador/documents': () => App.views.agentInmomas && App.views.agentInmomas.initDocuments(),
      'colaborador/finances':  () => App.views.agentInmomas && App.views.agentInmomas.initFinances(),
      'colaborador/webinar':   () => App.views.agentInmomas && App.views.agentInmomas.initWebinar(),
      'colaborador/partners':  () => App.views.agentInmomas && App.views.agentInmomas.initPartners(),
      'partner/dashboard': () => App.views.partner && App.views.partner.initDashboard(),
      'partner/marketing': () => App.marketingLab && App.marketingLab.initView(),
      'newsletter/dashboard': () => App.views.newsletter && App.views.newsletter.initDatabase(),
      'newsletter/studio':    () => App.views.newsletter && App.views.newsletter.initStudio(),
      'newsletter/campaigns': () => App.views.newsletter && App.views.newsletter.initCampaigns(),
      'profile':           () => App.views.auth && App.views.auth.initProfile(),
      'survey':            () => App.views.public && App.views.public.initSurvey && App.views.public.initSurvey()
    };

    const initFn = viewInits[routeKey];
    if (initFn) {
      try { initFn(); } catch(e) { console.error(`[Router] Error initializing view "${routeKey}":`, e); }
    }

    applyClientLinkVisibility(routeKey);
  }

  /* Client webinar link cards are hidden by default; admin enables them in Admin > Webinar */
  async function applyClientLinkVisibility(routeKey) {
    if (String(routeKey).startsWith('admin/')) return;
    const nodes = document.querySelectorAll('[data-hidden-client-link]');
    if (!nodes.length) return;
    try {
      const st = App.auth && App.auth.getWebinarSettings ? await App.auth.getWebinarSettings() : null;
      const show = !!(st && st.showClientLinks);
      nodes.forEach(n => { n.style.display = show ? '' : 'none'; });
    } catch (e) { /* keep hidden */ }
  }

  /* ---- Get Current Route ---- */
  function getCurrentRoute() {
    return currentRoute;
  }

  function getRouteForRole(role) {
    return role + '/dashboard';
  }

  /* ---- Public API ---- */
  return {
    init,
    navigateTo,
    getCurrentRoute,
    getRouteForRole,
    routes
  };
})();

/* ============================================================
   The Spain Connection — Newsletter Admin Portal
   ============================================================
   Dedicated portal for Dailet Espósito (dailet.esposito@remax.es)
   and newsletter management:
     1) Unified Audience Database (Clients + Realtors, Brokers,
        Collaborators, Ambassadors) with subscription toggle,
        client status, type A/B, urgency/temperature & origin.
     2) Visual & AI Newsletter Studio with The Spain Connection
        brand palette, real Costa Blanca photo gallery, custom
        vector SVG illustrations ("dibujitos"), block editor,
        live desktop/mobile preview, HTML export & sending.
     3) Campaigns, Drafts & Segment Frequency Cadence Planner.
   ============================================================ */

window.App = window.App || {};
App.views = App.views || {};

App.views.newsletter = (function () {
  /* ---- State ---- */
  let allUsers = [];
  let allClients = [];
  let allHistory = [];
  let allDrafts = [];
  let allCadences = [];
  let dataLoaded = false;

  // Database filters
  const dbFilters = {
    tab: 'all',          // all | client | realtor | broker | colaborador | embajador
    subscription: 'all', // all | subscribed | unsubscribed
    clientStatus: '',
    clientType: '',      // '' | A | B | unassigned
    urgency: '',         // '' | hot | warm | cold | unassigned
    region: '',
    search: ''
  };

  // Active target segment passed from Database or Cadence Planner to Studio
  let activeSegment = {
    label: 'Todos los suscriptores',
    audienceType: 'all',
    cadenceKey: '',
    urgency: '',
    clientType: '',
    region: '',
    emails: [],
    contacts: []
  };

  // Studio UI state
  let previewMode = 'desktop'; // desktop | mobile
  let studioTab = 'ai';        // ai | edit | visual
  let currentDraftId = null;

  /* ---- Official Brand Assets & Palette ---- */
  const SITE_BASE = 'https://thespainconnection.com/';
  const LOCAL_BASE = (window.location.origin && window.location.origin !== 'null')
    ? (window.location.origin + window.location.pathname.replace(/[^/]*$/, ''))
    : SITE_BASE;

  const THEMES = {
    mediterranean_sun: {
      name: '☀️ Sol Mediterráneo (TSC Oficial)',
      headerBg: '#0B1E36',
      headerGrad: 'linear-gradient(135deg, #0B1E36 0%, #0672C5 100%)',
      primary: '#0672C5',
      secondary: '#0A89F6',
      accent: '#FE8933',
      softBg: '#F4F8FD',
      cardBorder: '#DCE8F5',
      textDark: '#1E293B',
      textMuted: '#4B5A70'
    },
    costa_blanca_blue: {
      name: '🌊 Azul Costa Blanca',
      headerBg: '#0672C5',
      headerGrad: 'linear-gradient(135deg, #0672C5 0%, #0A89F6 100%)',
      primary: '#0672C5',
      secondary: '#0A89F6',
      accent: '#FE8933',
      softBg: '#EFF6FF',
      cardBorder: '#BFDBFE',
      textDark: '#0F172A',
      textMuted: '#4B5A70'
    },
    luxury_sand: {
      name: '🏛️ Editorial Lujo Arena',
      headerBg: '#0B1E36',
      headerGrad: 'linear-gradient(135deg, #0B1E36 0%, #1E3A5F 100%)',
      primary: '#0B1E36',
      secondary: '#0672C5',
      accent: '#FE8933',
      softBg: '#FAF5EC',
      cardBorder: '#EDE3D2',
      textDark: '#1E293B',
      textMuted: '#4B5A70'
    }
  };

  const PHOTO_GALLERY = [
    { key: 'alicante_premium',      label: 'Alicante Premium',     path: 'images/alicante_premium_hero.png' },
    { key: 'villa_luxury',          label: 'Villa de Lujo',        path: 'images/villa-luxury.png' },
    { key: 'mediterranean_terrace', label: 'Terraza Mediterránea', path: 'images/mediterranean_terrace.png' },
    { key: 'alicante_lifestyle',    label: 'Lifestyle Alicante',   path: 'images/alicante_lifestyle.png' },
    { key: 'alicante_explanada',    label: 'Explanada Alicante',   path: 'images/alicante_explanada.png' },
    { key: 'alicante_castle',       label: 'Castillo Santa Bárbara', path: 'images/alicante_castle.png' },
    { key: 'beach',                 label: 'Playa Costa Blanca',   path: 'images/guia/beach.jpg' },
    { key: 'newbuild',              label: 'Obra Nueva',           path: 'images/guia/newbuild.jpg' },
    { key: 'sunset_walk',           label: 'Atardecer en el Mar',  path: 'images/guia/sunset-walk.jpg' },
    { key: 'investment',            label: 'Inversión España',     path: 'images/investment.png' },
    { key: 'couple',                label: 'Pareja / Retiro',      path: 'images/guia/couple.jpg' },
    { key: 'keys',                  label: 'Entrega de Llaves',    path: 'images/guia/keys.jpg' }
  ];

  const ILLUSTRATIONS = {
    sun_waves: {
      label: '☀️ Sol y Olas Costa Blanca',
      svg: `<svg width="96" height="96" viewBox="0 0 96 96" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="48" cy="48" r="46" fill="#FFF7ED" stroke="#FED7AA" stroke-width="2"/>
        <path d="M24 52C24 38.745 34.745 28 48 28C61.255 28 72 38.745 72 52H24Z" fill="#FE8933"/>
        <path d="M18 58C26 52 34 52 42 58C50 64 58 64 66 58C70 55 74 54 78 56V66H18V58Z" fill="#0A89F6"/>
        <path d="M18 67C26 62 34 62 42 67C50 72 58 72 66 67C70 64.5 74 64 78 65.5V74C78 76.2 76.2 78 74 78H22C19.8 78 18 76.2 18 74V67Z" fill="#0672C5"/>
        <circle cx="48" cy="18" r="2.5" fill="#FE8933"/><circle cx="29" cy="24" r="2" fill="#FE8933"/><circle cx="67" cy="24" r="2" fill="#FE8933"/>
      </svg>`
    },
    mediterranean_villa: {
      label: '🏡 Villa Mediterránea',
      svg: `<svg width="96" height="96" viewBox="0 0 96 96" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="48" cy="48" r="46" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="2"/>
        <circle cx="68" cy="28" r="9" fill="#FE8933"/>
        <path d="M22 48L48 28L74 48" stroke="#0672C5" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="28" y="47" width="40" height="26" rx="3" fill="#FFFFFF" stroke="#0672C5" stroke-width="2.5"/>
        <rect x="43" y="57" width="10" height="16" rx="5" fill="#FE8933"/>
        <rect x="33" y="53" width="7" height="7" rx="1.5" fill="#0A89F6"/>
        <rect x="56" y="53" width="7" height="7" rx="1.5" fill="#0A89F6"/>
        <path d="M18 76H78" stroke="#0A89F6" stroke-width="3" stroke-linecap="round"/>
      </svg>`
    },
    golden_keys: {
      label: '🔑 Llaves de tu Hogar',
      svg: `<svg width="96" height="96" viewBox="0 0 96 96" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="48" cy="48" r="46" fill="#FFF7ED" stroke="#FDBA74" stroke-width="2"/>
        <circle cx="35" cy="46" r="13" fill="#FE8933" stroke="#0B1E36" stroke-width="2.5"/>
        <circle cx="35" cy="46" r="5" fill="#FFF7ED"/>
        <path d="M48 46H74M64 46V56M71 46V53" stroke="#0B1E36" stroke-width="4" stroke-linecap="round"/>
        <path d="M56 26L60 22M66 30L72 28M52 66L58 70" stroke="#0A89F6" stroke-width="2.5" stroke-linecap="round"/>
      </svg>`
    },
    world_bridge: {
      label: '✈️ Conexión Internacional',
      svg: `<svg width="96" height="96" viewBox="0 0 96 96" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="48" cy="48" r="46" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="2"/>
        <circle cx="48" cy="52" r="24" fill="#0A89F6" opacity="0.16" stroke="#0672C5" stroke-width="2.5"/>
        <ellipse cx="48" cy="52" rx="11" ry="24" stroke="#0672C5" stroke-width="2"/>
        <path d="M24 52H72M28 41H68M28 63H68" stroke="#0672C5" stroke-width="1.8"/>
        <path d="M22 30C36 18 60 18 74 30" stroke="#FE8933" stroke-width="3" stroke-dasharray="4 4" stroke-linecap="round"/>
        <circle cx="74" cy="30" r="4.5" fill="#FE8933"/>
        <circle cx="22" cy="30" r="3.5" fill="#0672C5"/>
      </svg>`
    },
    investment_growth: {
      label: '📈 Inversión & Rentabilidad',
      svg: `<svg width="96" height="96" viewBox="0 0 96 96" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="48" cy="48" r="46" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="2"/>
        <rect x="24" y="56" width="10" height="16" rx="2" fill="#0A89F6"/>
        <rect x="42" y="44" width="10" height="28" rx="2" fill="#0672C5"/>
        <rect x="60" y="30" width="10" height="42" rx="2" fill="#FE8933"/>
        <path d="M24 46L44 34L68 22" stroke="#0B1E36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M61 22H68V29" stroke="#0B1E36" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>`
    },
    lifestyle_cheers: {
      label: '🥂 Lifestyle Mediterráneo',
      svg: `<svg width="96" height="96" viewBox="0 0 96 96" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="48" cy="48" r="46" fill="#FAF5EC" stroke="#FDE68A" stroke-width="2"/>
        <circle cx="48" cy="34" r="14" fill="#FE8933" opacity="0.22"/>
        <path d="M32 34H46L43 52C42.5 55.5 39.5 58 36 58C32.5 58 29.5 55.5 29 52L32 34Z" fill="#FE8933" opacity="0.85" stroke="#0B1E36" stroke-width="2"/>
        <path d="M36 58V72M30 72H42" stroke="#0B1E36" stroke-width="2.5" stroke-linecap="round"/>
        <path d="M52 34H66L63 52C62.5 55.5 59.5 58 56 58C52.5 58 49.5 55.5 49 52L52 34Z" fill="#0A89F6" opacity="0.85" stroke="#0B1E36" stroke-width="2"/>
        <path d="M56 58V72M50 72H62" stroke="#0B1E36" stroke-width="2.5" stroke-linecap="round"/>
        <circle cx="48" cy="22" r="2.5" fill="#FE8933"/>
      </svg>`
    },
    vip_calendar: {
      label: '📅 Visita VIP / Webinar',
      svg: `<svg width="96" height="96" viewBox="0 0 96 96" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="48" cy="48" r="46" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="2"/>
        <rect x="22" y="28" width="52" height="44" rx="7" fill="#FFFFFF" stroke="#0672C5" stroke-width="2.5"/>
        <path d="M22 40H74" stroke="#0672C5" stroke-width="2.5"/>
        <rect x="22" y="28" width="52" height="12" rx="5" fill="#0672C5"/>
        <path d="M34 22V32M62 22V32" stroke="#0B1E36" stroke-width="3.5" stroke-linecap="round"/>
        <circle cx="48" cy="56" r="9" fill="#FE8933"/>
        <path d="M44 56L47 59L53 53" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>`
    }
  };

  // Current newsletter document in Studio
  let docState = createDefaultNewsletterDoc();

  function createDefaultNewsletterDoc() {
    return {
      theme: 'mediterranean_sun',
      subject: '☀️ Novedades exclusivas en la Costa Blanca — The Spain Connection',
      preheader: 'Descubre oportunidades seleccionadas en Alicante, Jávea y Moraira con asesoramiento integral.',
      eyebrow: 'THE SPAIN CONNECTION · COSTA BLANCA',
      heroTitle: 'Tu conexión directa con el estilo de vida mediterráneo',
      heroSubtitle: 'Obra nueva seleccionada, acompañamiento legal y financiación a medida para compradores e inversores internacionales.',
      heroImageKey: 'alicante_premium',
      heroCustomUrl: '',
      greeting: 'Hola {{nombre}},',
      intro: 'Te compartimos nuestra selección mensual de oportunidades en la Costa Blanca, novedades del mercado inmobiliario español y recursos clave para tomar la mejor decisión con total tranquilidad.',
      blocks: [
        {
          id: 'blk-1',
          type: 'illustration',
          illustrationKey: 'sun_waves',
          title: 'Más de 320 días de sol y calidad de vida incomparable',
          text: 'Alicante y la Costa Blanca siguen liderando la demanda internacional gracias a su conectividad aérea directa, seguridad, gastronomía y rentabilidad sostenida.'
        },
        {
          id: 'blk-2',
          type: 'stats',
          items: [
            { value: '320+', label: 'Días de sol al año' },
            { value: '15 min', label: 'Aeropuerto internacional' },
            { value: '6–8%', label: 'Rentabilidad estimada' }
          ]
        },
        {
          id: 'blk-3',
          type: 'card',
          imageKey: 'villa_luxury',
          customImageUrl: '',
          badge: 'SELECCIÓN DESTACADA',
          title: 'Villas de Obra Nueva con Vistas al Mediterráneo',
          text: 'Residenciales contemporáneos en Jávea, Moraira y Playa de San Juan con eficiencia energética A, piscina privada y entrega llave en mano.',
          meta: '📍 Costa Blanca · Desde €385.000 · Financiación UCI disponible',
          ctaText: 'Solicitar Dossier Privado',
          ctaUrl: 'https://thespainconnection.com'
        }
      ],
      ctaText: 'Agendar Asesoría Personalizada',
      ctaUrl: 'https://thespainconnection.com',
      footerNote: '¿Tienes alguna consulta o quieres recibir una selección a medida? Responde directamente a este correo y nuestro equipo de The Spain Connection te atenderá personalmente.'
    };
  }

  /* ---- Utilities ---- */
  function esc(str) {
    if (App.utils && typeof App.utils.escapeHtml === 'function') return App.utils.escapeHtml(str || '');
    return String(str || '').replace(/[&<>"']/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));
  }

  function resolvePhotoUrl(imageKey, customUrl, forEmailExport = false) {
    if (customUrl && String(customUrl).trim()) return String(customUrl).trim();
    const found = PHOTO_GALLERY.find(p => p.key === imageKey) || PHOTO_GALLERY[0];
    return (forEmailExport ? SITE_BASE : LOCAL_BASE) + found.path;
  }

  function resolveLogoUrl(forEmailExport = false) {
    return (forEmailExport ? SITE_BASE : LOCAL_BASE) + 'images/spain-connection-logo-white.png';
  }

  function getRoleMeta(role) {
    const map = {
      client:      { icon: '🏡', label: 'Cliente',     cls: 'nl-role--client' },
      realtor:     { icon: '🏠', label: 'Realtor',     cls: 'nl-role--realtor' },
      broker:      { icon: '🏢', label: 'Broker',      cls: 'nl-role--broker' },
      colaborador: { icon: '🤝', label: 'Colaborador', cls: 'nl-role--colaborador' },
      embajador:   { icon: '👑', label: 'Embajador',   cls: 'nl-role--embajador' }
    };
    return map[role] || { icon: '👤', label: role || '—', cls: '' };
  }

  function getUrgencyMeta(temp) {
    const map = {
      hot:  { icon: '🔥', label: 'Caliente (0–6m)',  cls: 'nl-urg--hot' },
      warm: { icon: '🌤️', label: 'Templado (6–12m)', cls: 'nl-urg--warm' },
      cold: { icon: '❄️', label: 'Frío (+12m)',      cls: 'nl-urg--cold' }
    };
    return map[temp] || null;
  }

  function getRegionLabel(code) {
    if (!code) return '';
    if (App.utils && App.utils.REGIONS && App.utils.REGIONS[code]) {
      const r = App.utils.REGIONS[code];
      return `${r.flag || ''} ${r.shortEs || r.es || code}`.trim();
    }
    return code;
  }

  function getRecordOriginDisplay(row) {
    const parts = [];
    if (row.country) parts.push(row.country);
    if (row.regionLabel && (!row.country || !row.regionLabel.toLowerCase().includes(row.country.toLowerCase()))) {
      parts.push(row.regionLabel);
    }
    return parts.join(' · ') || 'Sin especificar';
  }

  /* ---- Data Loading ---- */
  async function loadAllData(force = false) {
    if (dataLoaded && !force) return;
    const [users, clients, history, drafts, cadences] = await Promise.all([
      App.auth.getAllUsers(),
      App.auth.getClients({}, true),
      App.auth.getNewsletterHistory(),
      App.auth.getNewsletterDrafts(),
      App.auth.getNewsletterCadences()
    ]);
    allUsers = Array.isArray(users) ? users : [];
    allClients = Array.isArray(clients) ? clients : [];
    allHistory = Array.isArray(history) ? history : [];
    allDrafts = Array.isArray(drafts) ? drafts : [];
    allCadences = Array.isArray(cadences) ? cadences : [];
    dataLoaded = true;
  }

  const CLIENT_STATUS_ES = {
    contacted: 'Contactado',
    options_sent: 'Opciones enviadas',
    properties_visited: 'Propiedades visitadas',
    offer_made: 'Oferta realizada',
    notary_pending: 'Pendiente Notaría',
    closed: 'Cerrado',
    lost: 'Descartado'
  };

  function getPlainClientStatusLabel(status) {
    if (CLIENT_STATUS_ES[status]) return CLIENT_STATUS_ES[status];
    if (App.utils && typeof App.utils.getStatusLabel === 'function') {
      const raw = String(App.utils.getStatusLabel(status) || '');
      const esMatch = raw.match(/<span class="lang-es">([^<]+)<\/span>/i);
      if (esMatch && esMatch[1]) return esMatch[1].trim();
      return raw.replace(/<[^>]+>/g, '').trim() || status;
    }
    return status || 'Contactado';
  }

  function buildUnifiedContacts() {
    const rows = [];

    // 1. All Clients
    allClients.forEach(c => {
      const regCode = (App.utils && App.utils.getRecordRegion) ? App.utils.getRecordRegion(c, allUsers) : (c.region || '');
      rows.push({
        kind: 'client',
        id: c.id,
        role: 'client',
        firstName: c.firstName || '',
        lastName: c.lastName || '',
        fullName: `${c.firstName || ''} ${c.lastName || ''}`.trim() || c.email || 'Cliente sin nombre',
        email: String(c.email || '').trim(),
        phone: c.phone || '',
        subscribed: c.newsletterConsent === true,
        subscribedAt: c.newsletterConsentAt || null,
        status: c.status || 'contacted',
        statusLabel: getPlainClientStatusLabel(c.status || 'contacted'),
        clientType: c.clientType || '',
        urgency: c.temperature || '',
        timeline: c.timeline || '',
        country: c.country || c.nationality || '',
        region: regCode || '',
        regionLabel: getRegionLabel(regCode),
        interestArea: (c.searchCriteria && c.searchCriteria.zones) || c.interestArea || '',
        budget: (c.searchCriteria && c.searchCriteria.budget) || c.budget || '',
        agencyName: c.localAgentName ? `Agente: ${c.localAgentName}` : '',
        raw: c
      });
    });

    // 2. All B2B Professionals (Realtors, Brokers, Colaboradores, Embajadores)
    const b2bRoles = new Set(['realtor', 'broker', 'colaborador', 'embajador']);
    allUsers.forEach(u => {
      if (!b2bRoles.has(u.role)) return;
      const uRegs = (App.utils && App.utils.getUserRegions) ? App.utils.getUserRegions(u) : (u.region ? [u.region] : []);
      const primaryReg = uRegs[0] || '';
      rows.push({
        kind: 'user',
        id: u.id,
        role: u.role,
        firstName: u.firstName || '',
        lastName: u.lastName || '',
        fullName: `${u.firstName || ''} ${u.lastName || ''}`.trim() || u.email || 'Usuario',
        email: String(u.email || '').trim(),
        phone: u.phone || '',
        subscribed: u.newsletterConsent === true,
        subscribedAt: u.newsletterConsentAt || null,
        status: u.status || 'active',
        statusLabel: u.status === 'active' ? 'Activo' : (u.status === 'pending' || u.status === 'pending_broker' ? 'Pendiente' : (u.status || '—')),
        clientType: '',
        urgency: '',
        timeline: '',
        country: u.country || u.nationality || '',
        region: primaryReg,
        regions: uRegs,
        regionLabel: getRegionLabel(primaryReg),
        interestArea: '',
        budget: '',
        agencyName: u.agencyName || '',
        raw: u
      });
    });

    return rows;
  }

  function getFilteredContacts() {
    let rows = buildUnifiedContacts();

    if (dbFilters.tab !== 'all') {
      rows = rows.filter(r => r.role === dbFilters.tab);
    }
    if (dbFilters.subscription === 'subscribed') {
      rows = rows.filter(r => r.subscribed);
    } else if (dbFilters.subscription === 'unsubscribed') {
      rows = rows.filter(r => !r.subscribed);
    }
    if (dbFilters.clientStatus) {
      rows = rows.filter(r => r.kind === 'client' && r.status === dbFilters.clientStatus);
    }
    if (dbFilters.clientType === 'unassigned') {
      rows = rows.filter(r => r.kind === 'client' && !r.clientType);
    } else if (dbFilters.clientType) {
      rows = rows.filter(r => r.kind === 'client' && r.clientType === dbFilters.clientType);
    }
    if (dbFilters.urgency === 'unassigned') {
      rows = rows.filter(r => r.kind === 'client' && !r.urgency);
    } else if (dbFilters.urgency) {
      rows = rows.filter(r => r.kind === 'client' && r.urgency === dbFilters.urgency);
    }
    if (dbFilters.region) {
      rows = rows.filter(r => r.region === dbFilters.region || (Array.isArray(r.regions) && r.regions.includes(dbFilters.region)));
    }
    if (dbFilters.search) {
      const q = dbFilters.search.toLowerCase().trim();
      rows = rows.filter(r => {
        const hay = `${r.fullName} ${r.email} ${r.phone} ${r.agencyName} ${r.country} ${r.regionLabel} ${r.interestArea} ${r.statusLabel} ${r.role}`.toLowerCase();
        return hay.includes(q);
      });
    }

    // Sort: subscribed first, then clients hot->warm->cold, then alphabetical
    const urgRank = { hot: 1, warm: 2, cold: 3 };
    rows.sort((a, b) => {
      if (a.subscribed !== b.subscribed) return a.subscribed ? -1 : 1;
      const ua = urgRank[a.urgency] || 4;
      const ub = urgRank[b.urgency] || 4;
      if (ua !== ub) return ua - ub;
      return a.fullName.localeCompare(b.fullName);
    });
    return rows;
  }

  function buildSegmentSummaryFromFilters() {
    const tabLabels = {
      all: 'Toda la Base de Datos',
      client: 'Clientes',
      realtor: 'Realtors',
      broker: 'Brokers',
      colaborador: 'Colaboradores',
      embajador: 'Embajadores'
    };
    const parts = [tabLabels[dbFilters.tab] || 'Todos'];
    if (dbFilters.clientType === 'A' || dbFilters.clientType === 'B') parts.push(`Tipo ${dbFilters.clientType}`);
    if (dbFilters.urgency) {
      const um = getUrgencyMeta(dbFilters.urgency);
      if (um) parts.push(um.label);
    }
    if (dbFilters.clientStatus) parts.push(`Estado: ${dbFilters.clientStatus}`);
    if (dbFilters.region) parts.push(getRegionLabel(dbFilters.region));
    return parts.join(' · ');
  }

  /* ============================================================
     VIEW 1: AUDIENCE DATABASE (#newsletter/dashboard)
     ============================================================ */
  async function initDatabase() {
    const root = document.getElementById('newsletter-database-root');
    if (!root) return;

    root.innerHTML = `<div class="nl-loading"><span class="spinner"></span> Cargando base de datos de The Spain Connection...</div>`;
    try {
      await loadAllData(true);
      renderDatabaseView();
    } catch (err) {
      console.error('[Newsletter] initDatabase error:', err);
      root.innerHTML = `<div class="dashboard-section" style="color:#dc2626;padding:24px;">Error cargando la base de datos: ${esc(err.message)}</div>`;
    }
  }

  function renderDatabaseView() {
    const root = document.getElementById('newsletter-database-root');
    if (!root) return;

    const allContacts = buildUnifiedContacts();
    const filtered = getFilteredContacts();
    const filteredSubs = filtered.filter(r => r.subscribed && r.email && r.email.includes('@'));

    const totalClients = allContacts.filter(r => r.role === 'client').length;
    const totalB2B = allContacts.length - totalClients;
    const totalSubscribed = allContacts.filter(r => r.subscribed).length;
    const subPct = allContacts.length ? Math.round((totalSubscribed / allContacts.length) * 100) : 0;
    const hotClients = allContacts.filter(r => r.role === 'client' && r.urgency === 'hot').length;
    const warmClients = allContacts.filter(r => r.role === 'client' && r.urgency === 'warm').length;
    const coldClients = allContacts.filter(r => r.role === 'client' && r.urgency === 'cold').length;
    const typeAClients = allContacts.filter(r => r.role === 'client' && r.clientType === 'A').length;

    const regionOptionsHtml = (App.utils && App.utils.getRegionFilterOptionsHtml)
      ? App.utils.getRegionFilterOptionsHtml(dbFilters.region, '🌍 Todas las Regiones', '🌍 All Regions')
      : '<option value="">🌍 Todas las Regiones</option>';

    const countByRole = (rKey) => rKey === 'all' ? allContacts.length : allContacts.filter(r => r.role === rKey).length;

    root.innerHTML = `
      <div class="nl-hero-banner">
        <div class="nl-hero-banner__left">
          <div class="nl-hero-eyebrow">THE SPAIN CONNECTION · GESTIÓN DE NEWSLETTERS</div>
          <h1>🗂️ Base de Datos y Segmentación de Audiencias</h1>
          <p>Visualiza todos los <strong>clientes</strong>, <strong>realtors</strong>, <strong>brokers</strong>, <strong>colaboradores</strong> y <strong>embajadores</strong>. Filtra por suscripción, estado, tipo, urgencia o lugar de origen y lanza newsletters a medida.</p>
        </div>
        <div class="nl-hero-banner__actions">
          <button type="button" class="btn nl-btn-sun" onclick="App.views.newsletter.launchStudioFromFiltered()">
            ✨ Crear Newsletter para este segmento (${filteredSubs.length})
          </button>
          <a href="#newsletter/campaigns" class="btn nl-btn-ghost">📅 Ver Frecuencias y Campañas</a>
        </div>
      </div>

      <!-- KPI Cards -->
      <div class="stat-cards-grid stat-cards-grid--autofit" style="margin-bottom:22px;">
        <div class="stat-card stat-card--blue">
          <div class="stat-card__icon stat-card__icon--blue">👥</div>
          <div class="stat-card__body">
            <div class="stat-card__value">${allContacts.length}</div>
            <div class="stat-card__label">Base Total (${totalClients} Clientes · ${totalB2B} B2B)</div>
          </div>
        </div>
        <div class="stat-card stat-card--green">
          <div class="stat-card__icon stat-card__icon--green">✅</div>
          <div class="stat-card__body">
            <div class="stat-card__value">${totalSubscribed} <small style="font-size:0.85rem;color:#059669;">(${subPct}%)</small></div>
            <div class="stat-card__label">Suscriptos al Newsletter</div>
          </div>
        </div>
        <div class="stat-card stat-card--purple">
          <div class="stat-card__icon stat-card__icon--purple">🔥</div>
          <div class="stat-card__body">
            <div class="stat-card__value">${hotClients} / ${warmClients} / ${coldClients}</div>
            <div class="stat-card__label">Urgencia Clientes (Caliente / Templado / Frío)</div>
          </div>
        </div>
        <div class="stat-card stat-card--blue">
          <div class="stat-card__icon stat-card__icon--blue">⭐</div>
          <div class="stat-card__body">
            <div class="stat-card__value">${typeAClients}</div>
            <div class="stat-card__label">Clientes VIP Tipo A · ${allHistory.length} Campañas</div>
          </div>
        </div>
      </div>

      <!-- Audience Tabs -->
      <div class="nl-tabs-bar">
        ${[
          { key: 'all',         icon: '🌐', label: 'Todos' },
          { key: 'client',      icon: '🏡', label: 'Clientes' },
          { key: 'realtor',     icon: '🏠', label: 'Realtors' },
          { key: 'broker',      icon: '🏢', label: 'Brokers' },
          { key: 'colaborador', icon: '🤝', label: 'Colaboradores' },
          { key: 'embajador',   icon: '👑', label: 'Embajadores' }
        ].map(t => `
          <button type="button" class="nl-tab ${dbFilters.tab === t.key ? 'active' : ''}" onclick="App.views.newsletter.setDbFilter('tab', '${t.key}')">
            <span>${t.icon}</span> ${t.label} <span class="nl-tab__count">${countByRole(t.key)}</span>
          </button>
        `).join('')}
      </div>

      <!-- Filter Panel -->
      <div class="dashboard-section nl-filter-panel">
        <div class="nl-filter-grid">
          <div class="nl-filter-field nl-filter-field--search">
            <label>🔍 Buscar</label>
            <input type="text" id="nl-db-search" value="${esc(dbFilters.search)}" placeholder="Nombre, email, país, zona, agencia..." oninput="App.views.newsletter.setDbFilter('search', this.value)">
          </div>

          <div class="nl-filter-field">
            <label>📧 Suscripción</label>
            <select onchange="App.views.newsletter.setDbFilter('subscription', this.value)">
              <option value="all" ${dbFilters.subscription === 'all' ? 'selected' : ''}>Todos</option>
              <option value="subscribed" ${dbFilters.subscription === 'subscribed' ? 'selected' : ''}>✅ Suscriptos</option>
              <option value="unsubscribed" ${dbFilters.subscription === 'unsubscribed' ? 'selected' : ''}>⛔ No suscriptos</option>
            </select>
          </div>

          <div class="nl-filter-field">
            <label>🎯 Estado Cliente</label>
            <select onchange="App.views.newsletter.setDbFilter('clientStatus', this.value)">
              <option value="" ${!dbFilters.clientStatus ? 'selected' : ''}>Todos los estados</option>
              <option value="contacted" ${dbFilters.clientStatus === 'contacted' ? 'selected' : ''}>Contactado</option>
              <option value="options_sent" ${dbFilters.clientStatus === 'options_sent' ? 'selected' : ''}>Opciones enviadas</option>
              <option value="properties_visited" ${dbFilters.clientStatus === 'properties_visited' ? 'selected' : ''}>Propiedades visitadas</option>
              <option value="offer_made" ${dbFilters.clientStatus === 'offer_made' ? 'selected' : ''}>Oferta realizada</option>
              <option value="notary_pending" ${dbFilters.clientStatus === 'notary_pending' ? 'selected' : ''}>Pendiente Notaría</option>
              <option value="closed" ${dbFilters.clientStatus === 'closed' ? 'selected' : ''}>Cerrado</option>
            </select>
          </div>

          <div class="nl-filter-field">
            <label>⭐ Tipo Cliente</label>
            <select onchange="App.views.newsletter.setDbFilter('clientType', this.value)">
              <option value="" ${!dbFilters.clientType ? 'selected' : ''}>Todos los tipos</option>
              <option value="A" ${dbFilters.clientType === 'A' ? 'selected' : ''}>⭐ Tipo A</option>
              <option value="B" ${dbFilters.clientType === 'B' ? 'selected' : ''}>🔹 Tipo B</option>
              <option value="unassigned" ${dbFilters.clientType === 'unassigned' ? 'selected' : ''}>Sin definir</option>
            </select>
          </div>

          <div class="nl-filter-field">
            <label>🔥 Urgencia</label>
            <select onchange="App.views.newsletter.setDbFilter('urgency', this.value)">
              <option value="" ${!dbFilters.urgency ? 'selected' : ''}>Todas las urgencias</option>
              <option value="hot" ${dbFilters.urgency === 'hot' ? 'selected' : ''}>🔥 Caliente (0–6m)</option>
              <option value="warm" ${dbFilters.urgency === 'warm' ? 'selected' : ''}>🌤️ Templado (6–12m)</option>
              <option value="cold" ${dbFilters.urgency === 'cold' ? 'selected' : ''}>❄️ Frío (+12m)</option>
              <option value="unassigned" ${dbFilters.urgency === 'unassigned' ? 'selected' : ''}>Sin urgencia</option>
            </select>
          </div>

          <div class="nl-filter-field">
            <label>🌍 Lugar / Región</label>
            <select onchange="App.views.newsletter.setDbFilter('region', this.value)">
              ${regionOptionsHtml}
            </select>
          </div>
        </div>

        <div class="nl-segment-bar">
          <div class="nl-segment-bar__info">
            Mostrando <strong>${filtered.length}</strong> contactos ·
            <span class="nl-pill nl-pill--ok">✅ ${filteredSubs.length} suscriptos listos para envío</span>
            <span class="nl-segment-bar__label">${esc(buildSegmentSummaryFromFilters())}</span>
          </div>
          <div class="nl-segment-bar__actions">
            <button type="button" class="btn btn-outline btn-sm" onclick="App.views.newsletter.resetDbFilters()">🔄 Limpiar filtros</button>
            <button type="button" class="btn btn-outline btn-sm" onclick="App.views.newsletter.copyFilteredEmails()">📋 Copiar Emails (CCO)</button>
            <button type="button" class="btn btn-outline btn-sm" onclick="App.views.newsletter.exportFilteredExcel()">📥 Exportar Excel</button>
            <button type="button" class="btn nl-btn-primary btn-sm" onclick="App.views.newsletter.launchStudioFromFiltered()">✨ Diseñar Newsletter (${filteredSubs.length})</button>
          </div>
        </div>
      </div>

      <!-- Contacts Table -->
      <div class="dashboard-section" style="padding:0;overflow:hidden;">
        <div style="overflow-x:auto;">
          <table class="data-table nl-db-table">
            <thead>
              <tr>
                <th>Contacto</th>
                <th>Perfil / Rol</th>
                <th>Suscripción</th>
                <th>Estado</th>
                <th>Tipo &amp; Urgencia</th>
                <th>Lugar / Origen &amp; Zona</th>
              </tr>
            </thead>
            <tbody>
              ${filtered.length === 0 ? `
                <tr><td colspan="6" style="text-align:center;padding:40px;color:var(--text-muted);">No hay contactos que coincidan con los filtros seleccionados.</td></tr>
              ` : filtered.map(r => renderDatabaseRow(r)).join('')}
            </tbody>
          </table>
        </div>
      </div>
    `;

    // Restore focus to search input if user was typing
    const searchEl = document.getElementById('nl-db-search');
    if (searchEl && document.activeElement && document.activeElement.id === 'nl-db-search') {
      searchEl.focus();
    }
  }

  function renderDatabaseRow(r) {
    const rm = getRoleMeta(r.role);
    const um = getUrgencyMeta(r.urgency);
    const subBtn = r.subscribed
      ? `<button type="button" class="nl-sub-toggle nl-sub-toggle--yes" onclick="App.views.newsletter.toggleSubscription('${r.kind}', '${esc(r.id)}', false)" title="Clic para dar de baja del newsletter">✅ Suscripto</button>`
      : `<button type="button" class="nl-sub-toggle nl-sub-toggle--no" onclick="App.views.newsletter.toggleSubscription('${r.kind}', '${esc(r.id)}', true)" title="Clic para suscribir al newsletter">⛔ No suscripto</button>`;

    const statusHtml = r.kind === 'client'
      ? `<span class="badge ${App.utils && App.utils.getStatusBadgeClass ? App.utils.getStatusBadgeClass(r.status) : ''}" style="font-size:0.75rem;">${esc(r.statusLabel)}</span>`
      : `<span class="nl-pill ${r.status === 'active' ? 'nl-pill--ok' : 'nl-pill--warn'}">${esc(r.statusLabel)}</span>`;

    let typeUrgHtml = '<span style="color:#94a3b8;font-size:0.8rem;">—</span>';
    if (r.kind === 'client') {
      const parts = [];
      if (r.clientType === 'A') parts.push(`<span class="nl-pill nl-pill--type-a">⭐ Tipo A</span>`);
      else if (r.clientType === 'B') parts.push(`<span class="nl-pill nl-pill--type-b">🔹 Tipo B</span>`);
      else parts.push(`<span class="nl-pill nl-pill--muted">Tipo s/d</span>`);

      if (um) parts.push(`<span class="nl-pill ${um.cls}">${um.icon} ${um.label}</span>`);
      else if (r.timeline && r.timeline !== '—') parts.push(`<span class="nl-pill nl-pill--muted">⏱️ ${esc(r.timeline)}</span>`);
      else parts.push(`<span class="nl-pill nl-pill--muted">Sin urgencia</span>`);

      typeUrgHtml = `<div style="display:flex;flex-wrap:wrap;gap:5px;">${parts.join('')}</div>`;
    } else {
      typeUrgHtml = `<span style="color:#64748b;font-size:0.8rem;">Perfil B2B</span>`;
    }

    const originText = getRecordOriginDisplay(r);
    const interestLine = r.interestArea && r.interestArea !== '—'
      ? `<div style="font-size:0.78rem;color:#0672C5;margin-top:2px;">📍 Busca en: ${esc(r.interestArea)}</div>`
      : '';

    return `
      <tr>
        <td>
          <div style="font-weight:600;color:#0f172a;">${esc(r.fullName)}</div>
          <div style="font-size:0.8rem;color:#475569;">${r.email ? esc(r.email) : '<span style="color:#ef4444;">Sin email</span>'}</div>
          ${r.phone ? `<div style="font-size:0.76rem;color:#64748b;">${esc(r.phone)}</div>` : ''}
        </td>
        <td>
          <span class="nl-role-badge ${rm.cls}">${rm.icon} ${rm.label}</span>
          ${r.agencyName ? `<div style="font-size:0.76rem;color:#64748b;margin-top:3px;">${esc(r.agencyName)}</div>` : ''}
        </td>
        <td>${subBtn}</td>
        <td>${statusHtml}</td>
        <td>${typeUrgHtml}</td>
        <td>
          <div style="font-size:0.84rem;color:#1e293b;font-weight:500;">🌍 ${esc(originText)}</div>
          ${interestLine}
        </td>
      </tr>
    `;
  }

  function setDbFilter(key, val) {
    dbFilters[key] = val;
    renderDatabaseView();
  }

  function resetDbFilters() {
    dbFilters.tab = 'all';
    dbFilters.subscription = 'all';
    dbFilters.clientStatus = '';
    dbFilters.clientType = '';
    dbFilters.urgency = '';
    dbFilters.region = '';
    dbFilters.search = '';
    renderDatabaseView();
  }

  async function toggleSubscription(kind, id, nextVal) {
    try {
      if (kind === 'client') {
        await App.auth.updateClientNewsletter(id, nextVal);
        const c = allClients.find(x => x.id === id);
        if (c) { c.newsletterConsent = nextVal; c.newsletterConsentAt = nextVal ? new Date().toISOString() : null; }
      } else {
        await App.auth.updateUserNewsletter(id, nextVal);
        const u = allUsers.find(x => x.id === id);
        if (u) { u.newsletterConsent = nextVal; u.newsletterConsentAt = nextVal ? new Date().toISOString() : null; }
      }
      App.utils.showToast(nextVal ? '✅ Marcado como suscripto al newsletter.' : '⛔ Marcado como no suscripto.', 'success');
      renderDatabaseView();
    } catch (err) {
      App.utils.showToast('Error actualizando suscripción: ' + err.message, 'error');
    }
  }

  function copyFilteredEmails() {
    const subs = getFilteredContacts().filter(r => r.subscribed && r.email && r.email.includes('@'));
    if (!subs.length) {
      App.utils.showToast('No hay emails suscriptos en el filtro actual.', 'error');
      return;
    }
    const text = subs.map(r => r.email).join(', ');
    navigator.clipboard.writeText(text).then(() => {
      App.utils.showToast(`📋 ${subs.length} emails copiados al portapapeles.`, 'success');
    }).catch(() => {
      App.utils.showToast('No se pudo copiar automáticamente.', 'error');
    });
  }

  function exportFilteredExcel() {
    const rows = getFilteredContacts();
    if (!rows.length) {
      App.utils.showToast('No hay contactos para exportar.', 'error');
      return;
    }
    const data = rows.map(r => ({
      Nombre: r.fullName,
      Email: r.email,
      Telefono: r.phone,
      Perfil: getRoleMeta(r.role).label,
      Suscripto_Newsletter: r.subscribed ? 'SI' : 'NO',
      Estado: r.statusLabel,
      Tipo_Cliente: r.clientType || '',
      Urgencia: getUrgencyMeta(r.urgency) ? getUrgencyMeta(r.urgency).label : '',
      Origen_Pais: r.country || '',
      Region: r.regionLabel || '',
      Zona_Interes: r.interestArea || '',
      Agencia_Agente: r.agencyName || ''
    }));

    if (typeof XLSX !== 'undefined') {
      const ws = XLSX.utils.json_to_sheet(data);
      const wb = XLSX.utils.book_new();
      XLSX.utils.book_append_sheet(wb, ws, 'Audiencia Newsletter');
      XLSX.writeFile(wb, `TheSpainConnection_Newsletter_${new Date().toISOString().slice(0, 10)}.xlsx`);
      App.utils.showToast(`📥 Exportados ${rows.length} contactos a Excel.`, 'success');
    } else {
      const headers = Object.keys(data[0]);
      const csv = [headers.join(','), ...data.map(d => headers.map(h => `"${String(d[h] || '').replace(/"/g, '""')}"`).join(','))].join('\n');
      const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = `TheSpainConnection_Newsletter_${new Date().toISOString().slice(0, 10)}.csv`;
      a.click();
    }
  }

  function launchStudioFromFiltered() {
    const subs = getFilteredContacts().filter(r => r.subscribed && r.email && r.email.includes('@'));
    activeSegment = {
      label: buildSegmentSummaryFromFilters(),
      audienceType: dbFilters.tab,
      cadenceKey: inferCadenceKeyFromFilters(),
      urgency: dbFilters.urgency,
      clientType: dbFilters.clientType,
      region: dbFilters.region,
      emails: subs.map(r => r.email),
      contacts: subs
    };
    App.router.navigateTo('newsletter/studio');
  }

  function inferCadenceKeyFromFilters() {
    if (dbFilters.tab === 'client' && dbFilters.urgency === 'hot') return 'clients_hot';
    if (dbFilters.tab === 'client' && dbFilters.urgency === 'warm') return 'clients_warm';
    if (dbFilters.tab === 'client' && dbFilters.urgency === 'cold') return 'clients_cold';
    if (dbFilters.tab === 'client' && dbFilters.clientType === 'A') return 'clients_type_a';
    if (dbFilters.tab === 'realtor') return 'b2b_realtors';
    if (dbFilters.tab === 'broker') return 'b2b_brokers';
    if (dbFilters.tab === 'embajador' || dbFilters.tab === 'colaborador') return 'b2b_ambassadors';
    return '';
  }

  /* ============================================================
     VIEW 2: VISUAL & AI NEWSLETTER STUDIO (#newsletter/studio)
     ============================================================ */
  async function initStudio() {
    const root = document.getElementById('newsletter-studio-root');
    if (!root) return;
    if (!dataLoaded) {
      root.innerHTML = `<div class="nl-loading"><span class="spinner"></span> Cargando Estudio Visual &amp; IA...</div>`;
      await loadAllData();
    }
    if (!activeSegment.contacts || activeSegment.contacts.length === 0) {
      applyPresetSegment('all');
    }
    renderStudioView();
  }

  function applyPresetSegment(presetKey) {
    const all = buildUnifiedContacts().filter(r => r.subscribed && r.email && r.email.includes('@'));
    let matched = all;
    let label = 'Todos los suscriptores';
    let cadenceKey = '';
    let urgency = '';
    let clientType = '';

    if (presetKey === 'clients_all') {
      matched = all.filter(r => r.role === 'client');
      label = 'Todos los Clientes Suscriptos';
    } else if (presetKey === 'clients_hot') {
      matched = all.filter(r => r.role === 'client' && r.urgency === 'hot');
      label = 'Clientes Calientes 🔥 (0–6 meses)';
      cadenceKey = 'clients_hot'; urgency = 'hot';
    } else if (presetKey === 'clients_warm') {
      matched = all.filter(r => r.role === 'client' && r.urgency === 'warm');
      label = 'Clientes Templados 🌤️ (6–12 meses)';
      cadenceKey = 'clients_warm'; urgency = 'warm';
    } else if (presetKey === 'clients_cold') {
      matched = all.filter(r => r.role === 'client' && r.urgency === 'cold');
      label = 'Clientes Fríos ❄️ (+12 meses)';
      cadenceKey = 'clients_cold'; urgency = 'cold';
    } else if (presetKey === 'clients_type_a') {
      matched = all.filter(r => r.role === 'client' && r.clientType === 'A');
      label = 'Clientes VIP ⭐ Tipo A';
      cadenceKey = 'clients_type_a'; clientType = 'A';
    } else if (presetKey === 'b2b_realtors') {
      matched = all.filter(r => r.role === 'realtor');
      label = 'Realtors Internacionales 🏠';
      cadenceKey = 'b2b_realtors';
    } else if (presetKey === 'b2b_brokers') {
      matched = all.filter(r => r.role === 'broker');
      label = 'Brokers & Agencias 🏢';
      cadenceKey = 'b2b_brokers';
    } else if (presetKey === 'b2b_ambassadors') {
      matched = all.filter(r => r.role === 'embajador' || r.role === 'colaborador');
      label = 'Embajadores & Colaboradores 👑🤝';
      cadenceKey = 'b2b_ambassadors';
    }

    activeSegment = {
      label,
      audienceType: presetKey,
      cadenceKey,
      urgency,
      clientType,
      region: '',
      emails: matched.map(r => r.email),
      contacts: matched
    };
  }

  function renderStudioView() {
    const root = document.getElementById('newsletter-studio-root');
    if (!root) return;

    const firstIllusIdx = docState.blocks.findIndex(b => b.type === 'illustration');
    const activeIllus = firstIllusIdx >= 0 ? docState.blocks[firstIllusIdx] : null;
    const curatedPhotos = PHOTO_GALLERY.slice(0, 6);

    const tabContentHtml = studioTab === 'ai'
      ? `
        <div class="nl-simple-panel">
          <div class="nl-step-intro">
            <h3>🤖 Cuéntale al motor IA qué quieres enviar</h3>
            <p>Conoce toda la propuesta de <strong>The Spain Connection</strong>: Guía del Comprador, Obra Nueva, Tour VIP, Fuster (Legal), UCI (Hipotecas 70%), Inmomás Holidays (Rentas 5–8%) y Acuerdos B2B.</p>
            <div class="nl-kb-badge">📚 Contexto oficial The Spain Connection activo · Motor gratuito</div>
          </div>

          <div class="nl-field">
            <label>Tema o idea del newsletter</label>
            <textarea id="nl-ai-prompt" rows="3" placeholder="Ej: Financiación UCI hasta el 70% para compradores de EE.UU. interesados en obra nueva en Jávea..."></textarea>
          </div>

          <div class="nl-quick-ideas">
            <span>Ideas dirigidas:</span>
            <button type="button" onclick="App.views.newsletter.fillAiPrompt('Guía Completa para Comprar tu Casa en España: pasos, ahorro del 40-60% en coste de vida, sanidad y 320 días de sol en Alicante')">📘 Guía del Comprador</button>
            <button type="button" onclick="App.views.newsletter.fillAiPrompt('Financiación hipotecaria UCI hasta el 70% para no residentes con rentas del extranjero y tipos europeos')">🏦 Hipotecas UCI 70%</button>
            <button type="button" onclick="App.views.newsletter.fillAiPrompt('Tour VIP de 4-5 días en Alicante: visitas a obra nueva en Costa Blanca y reuniones con Fuster y UCI')">✈️ Tour VIP Alicante</button>
            <button type="button" onclick="App.views.newsletter.fillAiPrompt('Inversión rentable en Costa Blanca con Inmomás Holidays: gestión integral de alquiler turístico y 5-8% rentabilidad neta')">📈 Rentas Inmomás Holidays</button>
            <button type="button" onclick="App.views.newsletter.fillAiPrompt('Seguridad legal, NIE, Visado Nómada Digital y Visado No Lucrativo con Fuster & Associates')">⚖️ Legal &amp; Visados Fuster</button>
            <button type="button" onclick="App.views.newsletter.fillAiPrompt('Programa B2B Beyond Borders: 25% Brokers, 15% Agentes directos, +15% Embajadores, protección 24 meses y Marketing Lab')">🌍 Comisiones B2B 25%</button>
          </div>

          <div class="nl-field-row" style="margin-top:14px;">
            <div class="nl-field">
              <label>Idioma</label>
              <select id="nl-ai-lang">
                <option value="es">🇪🇸 Español</option>
                <option value="en">🇺🇸 English</option>
                <option value="fr">🇫🇷 Français</option>
                <option value="bilingual">🌐 Bilingüe ES / EN</option>
              </select>
            </div>
            <div class="nl-field">
              <label>Tono</label>
              <select id="nl-ai-tone">
                <option value="editorial">✨ Lujo Mediterráneo</option>
                <option value="warm">☀️ Cercano y Cálido</option>
                <option value="investor">📈 Inversión y Datos</option>
                <option value="urgent">🔥 Oportunidad Exclusiva</option>
              </select>
            </div>
          </div>

          <button type="button" id="nl-ai-gen-btn" class="btn nl-btn-ai" style="margin-top:6px;" onclick="App.views.newsletter.generateWithAI()">
            ✨ Diseñar Newsletter con IA
          </button>

          <div class="nl-simple-divider"><span>o elige una plantilla lista</span></div>

          <div class="nl-preset-templates">
            <button type="button" class="nl-preset-btn" onclick="App.views.newsletter.applyStarterTemplate('properties')">
              <strong>🏡 Propiedades Destacadas</strong>
              <span>Ideal para Clientes Calientes y Tipo A</span>
            </button>
            <button type="button" class="nl-preset-btn" onclick="App.views.newsletter.applyStarterTemplate('lifestyle')">
              <strong>☀️ Estilo de Vida Costa Blanca</strong>
              <span>Ideal para Clientes Templados y Fríos</span>
            </button>
            <button type="button" class="nl-preset-btn" onclick="App.views.newsletter.applyStarterTemplate('b2b')">
              <strong>🌍 Novedades Partners B2B</strong>
              <span>Ideal para Realtors, Brokers y Embajadores</span>
            </button>
          </div>
        </div>
      `
      : studioTab === 'edit'
      ? `
        <div class="nl-simple-panel">
          <div class="nl-step-intro">
            <h3>✏️ Edita los textos del correo</h3>
            <p>Cualquier cambio se actualiza al instante en la vista previa de la derecha.</p>
          </div>

          <div class="nl-field">
            <label>Asunto del email</label>
            <input type="text" value="${esc(docState.subject)}" oninput="App.views.newsletter.updateDocField('subject', this.value)">
          </div>

          <div class="nl-field">
            <label>Titular principal</label>
            <input type="text" value="${esc(docState.heroTitle)}" oninput="App.views.newsletter.updateDocField('heroTitle', this.value)">
          </div>

          <div class="nl-field">
            <label>Mensaje de bienvenida</label>
            <textarea rows="3" oninput="App.views.newsletter.updateDocField('intro', this.value)">${esc(docState.intro)}</textarea>
          </div>

          <div class="nl-simple-sections-head">
            <label style="margin:0;font-weight:700;color:#0B1E36;font-size:0.86rem;">Secciones del correo (${docState.blocks.length})</label>
            <div style="display:flex;gap:6px;flex-wrap:wrap;">
              <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.addBlock('card')">+ Propiedad</button>
              <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.addBlock('text')">+ Texto</button>
              <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.addBlock('stats')">+ Datos</button>
              <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.addBlock('quote')">+ Cita</button>
            </div>
          </div>

          <div id="nl-blocks-editor">
            ${docState.blocks.map((blk, idx) => renderBlockEditor(blk, idx)).join('')}
          </div>

          <div class="nl-field-row" style="margin-top:12px;">
            <div class="nl-field">
              <label>Botón principal</label>
              <input type="text" value="${esc(docState.ctaText)}" oninput="App.views.newsletter.updateDocField('ctaText', this.value)">
            </div>
            <div class="nl-field">
              <label>Enlace del botón</label>
              <input type="url" value="${esc(docState.ctaUrl)}" oninput="App.views.newsletter.updateDocField('ctaUrl', this.value)">
            </div>
          </div>
        </div>
      `
      : `
        <div class="nl-simple-panel">
          <div class="nl-step-intro">
            <h3>🎨 Fotos, Dibujitos y Colores</h3>
            <p>Personaliza el estilo visual de <strong>The Spain Connection</strong> con un solo clic.</p>
          </div>

          <div class="nl-field">
            <label>1. Paleta de colores</label>
            <div class="nl-theme-pills">
              ${Object.entries(THEMES).map(([k, t]) => `
                <button type="button" class="nl-theme-pill ${docState.theme === k ? 'active' : ''}" onclick="App.views.newsletter.updateDocField('theme', '${k}', true)">
                  <span class="nl-swatch" style="background:${t.primary};"></span>
                  <span class="nl-swatch" style="background:${t.accent};"></span>
                  ${t.name}
                </button>
              `).join('')}
            </div>
          </div>

          <div class="nl-field" style="margin-top:16px;">
            <label>2. Foto de portada</label>
            <div class="nl-photo-picker nl-photo-picker--simple">
              ${curatedPhotos.map(p => `
                <button type="button" class="nl-photo-thumb ${!docState.heroCustomUrl && docState.heroImageKey === p.key ? 'active' : ''}" onclick="App.views.newsletter.selectHeroPhoto('${p.key}')">
                  <img src="${esc(p.path)}" alt="${esc(p.label)}" loading="lazy">
                  <span>${esc(p.label)}</span>
                </button>
              `).join('')}
            </div>
            <input type="url" style="margin-top:8px;" value="${esc(docState.heroCustomUrl)}" placeholder="O pega la URL de tu propia foto (https://...)" oninput="App.views.newsletter.updateDocField('heroCustomUrl', this.value)">
          </div>

          <div class="nl-field" style="margin-top:16px;">
            <label>3. Dibujito ilustrado del newsletter</label>
            <div class="nl-illus-picker">
              ${Object.entries(ILLUSTRATIONS).map(([k, ill]) => `
                <button type="button" class="nl-illus-btn ${activeIllus && activeIllus.illustrationKey === k ? 'active' : ''}" onclick="App.views.newsletter.selectMainIllustration('${k}')">
                  <div class="nl-illus-btn__svg">${ill.svg}</div>
                  <span>${esc(ill.label)}</span>
                </button>
              `).join('')}
            </div>
          </div>
        </div>
      `;

    root.innerHTML = `
      <!-- Compact Studio Header -->
      <div class="nl-studio-topbar">
        <div class="nl-studio-topbar__left">
          <h1>✨ Crear Newsletter</h1>
          <div class="nl-studio-audience-chip">
            <span>🎯</span>
            <select id="nl-quick-segment" onchange="App.views.newsletter.changeQuickSegment(this.value)" title="Cambiar destinatarios">
              <option value="" selected>${esc(activeSegment.label)} (${activeSegment.emails.length} suscripto${activeSegment.emails.length !== 1 ? 's' : ''})</option>
              <option value="all">🌐 Todos los suscriptores</option>
              <option value="clients_all">🏡 Todos los Clientes</option>
              <option value="clients_hot">🔥 Clientes Calientes (0–6m)</option>
              <option value="clients_warm">🌤️ Clientes Templados (6–12m)</option>
              <option value="clients_cold">❄️ Clientes Fríos (+12m)</option>
              <option value="clients_type_a">⭐ Clientes VIP Tipo A</option>
              <option value="b2b_realtors">🏠 Realtors Internacionales</option>
              <option value="b2b_brokers">🏢 Brokers &amp; Agencias</option>
              <option value="b2b_ambassadors">👑 Embajadores &amp; Colaboradores</option>
            </select>
            <a href="#newsletter/dashboard" class="nl-link-inline">Filtrar lista →</a>
          </div>
        </div>
        <div class="nl-studio-topbar__actions">
          <button type="button" class="btn btn-outline btn-sm" onclick="App.views.newsletter.saveDraft()">💾 Guardar</button>
          <button type="button" class="btn nl-btn-primary btn-sm" onclick="App.views.newsletter.copyNewsletterDesign()">🎨 Copiar Diseño</button>
          <button type="button" id="nl-studio-send-btn" class="btn nl-btn-sun btn-sm" onclick="App.views.newsletter.openManualSendModal()">
            📤 Enviar por Correo / CCO (${activeSegment.emails.length})
          </button>
        </div>
      </div>

      <!-- Clean 2-Column Workspace -->
      <div class="nl-studio-grid nl-studio-grid--simple">
        <!-- LEFT: Guided 3-Tab Panel -->
        <div class="nl-editor-col">
          <div class="nl-studio-tabs">
            <button type="button" class="nl-studio-tab ${studioTab === 'ai' ? 'active' : ''}" onclick="App.views.newsletter.setStudioTab('ai')">
              <span>1</span> ✨ Crear con IA
            </button>
            <button type="button" class="nl-studio-tab ${studioTab === 'edit' ? 'active' : ''}" onclick="App.views.newsletter.setStudioTab('edit')">
              <span>2</span> ✏️ Textos
            </button>
            <button type="button" class="nl-studio-tab ${studioTab === 'visual' ? 'active' : ''}" onclick="App.views.newsletter.setStudioTab('visual')">
              <span>3</span> 🎨 Fotos y Dibujitos
            </button>
          </div>

          <div class="dashboard-section nl-editor-section" style="border-top-left-radius:0;border-top-right-radius:0;margin-top:0;">
            ${tabContentHtml}
          </div>
        </div>

        <!-- RIGHT: Live Preview -->
        <div class="nl-preview-col">
          <div class="nl-preview-shell">
            <div class="nl-preview-toolbar">
              <div>
                <strong>👁️ Vista Previa</strong>
                <div class="nl-preview-subj" id="nl-preview-subject-line">${esc(docState.subject)}</div>
              </div>
              <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
                <div class="nl-preview-modes">
                  <button type="button" class="${previewMode === 'desktop' ? 'active' : ''}" onclick="App.views.newsletter.setPreviewMode('desktop')">🖥️ PC</button>
                  <button type="button" class="${previewMode === 'mobile' ? 'active' : ''}" onclick="App.views.newsletter.setPreviewMode('mobile')">📱 Móvil</button>
                </div>
                <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.copyNewsletterDesign()" title="Copiar diseño visual para pegar en Gmail/Outlook">🎨 Copiar Diseño</button>
                <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.downloadNewsletterHtml()" title="Descargar archivo HTML">⬇️</button>
              </div>
            </div>
            <div class="nl-preview-viewport ${previewMode === 'mobile' ? 'is-mobile' : ''}">
              <iframe id="nl-preview-iframe" title="Newsletter Preview"></iframe>
            </div>
          </div>
        </div>
      </div>
    `;

    refreshLivePreview();
  }

  function renderBlockEditor(blk, idx) {
    const controls = `
      <div class="nl-block-card__controls">
        <button type="button" onclick="App.views.newsletter.moveBlock(${idx}, -1)" title="Subir" ${idx === 0 ? 'disabled' : ''}>▲</button>
        <button type="button" onclick="App.views.newsletter.moveBlock(${idx}, 1)" title="Bajar" ${idx === docState.blocks.length - 1 ? 'disabled' : ''}>▼</button>
        <button type="button" class="is-danger" onclick="App.views.newsletter.removeBlock(${idx})" title="Eliminar">🗑️</button>
      </div>
    `;

    if (blk.type === 'illustration') {
      return `
        <div class="nl-block-card">
          <div class="nl-block-card__head"><span>🎨 Bloque Ilustración / Dibujito</span>${controls}</div>
          <div class="nl-illus-picker">
            ${Object.entries(ILLUSTRATIONS).map(([k, ill]) => `
              <button type="button" class="nl-illus-btn ${blk.illustrationKey === k ? 'active' : ''}" onclick="App.views.newsletter.updateBlock(${idx}, 'illustrationKey', '${k}', true)" title="${esc(ill.label)}">
                <div class="nl-illus-btn__svg">${ill.svg}</div>
                <span>${esc(ill.label)}</span>
              </button>
            `).join('')}
          </div>
          <div class="nl-field"><label>Título</label><input type="text" value="${esc(blk.title)}" oninput="App.views.newsletter.updateBlock(${idx}, 'title', this.value)"></div>
          <div class="nl-field"><label>Descripción</label><textarea rows="2" oninput="App.views.newsletter.updateBlock(${idx}, 'text', this.value)">${esc(blk.text)}</textarea></div>
        </div>
      `;
    }

    if (blk.type === 'stats') {
      const items = Array.isArray(blk.items) ? blk.items : [{ value: '320+', label: 'Días de sol' }, { value: '15 min', label: 'Aeropuerto' }, { value: '6-8%', label: 'ROI' }];
      return `
        <div class="nl-block-card">
          <div class="nl-block-card__head"><span>📊 Bloque 3 Datos Destacados</span>${controls}</div>
          <div class="nl-stats-edit-grid">
            ${items.map((it, sIdx) => `
              <div class="nl-stat-edit-box">
                <input type="text" value="${esc(it.value)}" placeholder="Valor" oninput="App.views.newsletter.updateStatItem(${idx}, ${sIdx}, 'value', this.value)">
                <input type="text" value="${esc(it.label)}" placeholder="Etiqueta" oninput="App.views.newsletter.updateStatItem(${idx}, ${sIdx}, 'label', this.value)">
              </div>
            `).join('')}
          </div>
        </div>
      `;
    }

    if (blk.type === 'card') {
      return `
        <div class="nl-block-card">
          <div class="nl-block-card__head"><span>🏡 Tarjeta Destacada / Propiedad</span>${controls}</div>
          <div class="nl-field-row">
            <div class="nl-field">
              <label>Foto de Galería</label>
              <select onchange="App.views.newsletter.updateBlock(${idx}, 'imageKey', this.value)">
                ${PHOTO_GALLERY.map(p => `<option value="${p.key}" ${blk.imageKey === p.key ? 'selected' : ''}>${esc(p.label)}</option>`).join('')}
              </select>
            </div>
            <div class="nl-field">
              <label>Etiqueta (Badge)</label>
              <input type="text" value="${esc(blk.badge)}" oninput="App.views.newsletter.updateBlock(${idx}, 'badge', this.value)">
            </div>
          </div>
          <div class="nl-field"><label>URL de imagen propia (opcional)</label><input type="url" value="${esc(blk.customImageUrl || '')}" placeholder="https://..." oninput="App.views.newsletter.updateBlock(${idx}, 'customImageUrl', this.value)"></div>
          <div class="nl-field"><label>Título</label><input type="text" value="${esc(blk.title)}" oninput="App.views.newsletter.updateBlock(${idx}, 'title', this.value)"></div>
          <div class="nl-field"><label>Descripción</label><textarea rows="2" oninput="App.views.newsletter.updateBlock(${idx}, 'text', this.value)">${esc(blk.text)}</textarea></div>
          <div class="nl-field"><label>Detalle / Precio / Zona</label><input type="text" value="${esc(blk.meta || '')}" oninput="App.views.newsletter.updateBlock(${idx}, 'meta', this.value)"></div>
          <div class="nl-field-row">
            <div class="nl-field"><label>Botón tarjeta</label><input type="text" value="${esc(blk.ctaText || '')}" oninput="App.views.newsletter.updateBlock(${idx}, 'ctaText', this.value)"></div>
            <div class="nl-field"><label>Enlace</label><input type="url" value="${esc(blk.ctaUrl || '')}" oninput="App.views.newsletter.updateBlock(${idx}, 'ctaUrl', this.value)"></div>
          </div>
        </div>
      `;
    }

    if (blk.type === 'quote') {
      return `
        <div class="nl-block-card">
          <div class="nl-block-card__head"><span>💬 Bloque Cita / Consejo Experto</span>${controls}</div>
          <div class="nl-field"><label>Cita o Consejo</label><textarea rows="2" oninput="App.views.newsletter.updateBlock(${idx}, 'quote', this.value)">${esc(blk.quote)}</textarea></div>
          <div class="nl-field"><label>Autor / Firma</label><input type="text" value="${esc(blk.author || '')}" oninput="App.views.newsletter.updateBlock(${idx}, 'author', this.value)"></div>
        </div>
      `;
    }

    // Default: text block
    return `
      <div class="nl-block-card">
        <div class="nl-block-card__head"><span>📝 Bloque de Texto / Artículo</span>${controls}</div>
        <div class="nl-field"><label>Subtítulo</label><input type="text" value="${esc(blk.heading || '')}" oninput="App.views.newsletter.updateBlock(${idx}, 'heading', this.value)"></div>
        <div class="nl-field"><label>Contenido</label><textarea rows="3" oninput="App.views.newsletter.updateBlock(${idx}, 'body', this.value)">${esc(blk.body || '')}</textarea></div>
      </div>
    `;
  }

  /* ---- Email HTML Compiler (Inline-Styled, Responsive, TSC Branded) ---- */
  function compileNewsletterHtml(doc, forEmailExport = false) {
    const t = THEMES[doc.theme] || THEMES.mediterranean_sun;
    const heroImg = resolvePhotoUrl(doc.heroImageKey, doc.heroCustomUrl, forEmailExport);
    const logoImg = resolveLogoUrl(forEmailExport);

    const blocksHtml = (doc.blocks || []).map(blk => {
      if (blk.type === 'illustration') {
        const ill = ILLUSTRATIONS[blk.illustrationKey] || ILLUSTRATIONS.sun_waves;
        return `
          <tr>
            <td style="padding: 12px 32px;">
              <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background:${t.softBg};border:1px solid ${t.cardBorder};border-radius:14px;">
                <tr>
                  <td width="112" valign="middle" style="padding:20px 8px 20px 20px;text-align:center;">
                    ${ill.svg}
                  </td>
                  <td valign="middle" style="padding:20px 20px 20px 8px;">
                    <div style="font-size:16px;font-weight:800;color:${t.textDark};margin:0 0 6px 0;line-height:1.3;">${esc(blk.title)}</div>
                    <div style="font-size:14px;color:${t.textMuted};line-height:1.6;margin:0;">${esc(blk.text)}</div>
                  </td>
                </tr>
              </table>
            </td>
          </tr>`;
      }

      if (blk.type === 'stats') {
        const items = (blk.items || []).slice(0, 3);
        const cols = items.map(it => `
          <td width="33.3%" align="center" valign="top" style="padding:14px 8px;background:#ffffff;border:1px solid ${t.cardBorder};border-radius:10px;">
            <div style="font-size:22px;font-weight:800;color:${t.accent};line-height:1.2;">${esc(it.value)}</div>
            <div style="font-size:11px;font-weight:600;color:${t.textMuted};margin-top:4px;text-transform:uppercase;letter-spacing:0.4px;">${esc(it.label)}</div>
          </td>
        `).join('<td width="10"></td>');
        return `
          <tr>
            <td style="padding: 12px 32px;">
              <table width="100%" cellpadding="0" cellspacing="0" border="0"><tr>${cols}</tr></table>
            </td>
          </tr>`;
      }

      if (blk.type === 'card') {
        const cardImg = resolvePhotoUrl(blk.imageKey, blk.customImageUrl, forEmailExport);
        return `
          <tr>
            <td style="padding: 14px 32px;">
              <table width="100%" cellpadding="0" cellspacing="0" border="0" style="border:1px solid ${t.cardBorder};border-radius:14px;overflow:hidden;background:#ffffff;">
                <tr>
                  <td style="padding:0;">
                    <img src="${esc(cardImg)}" alt="${esc(blk.title)}" width="536" style="width:100%;max-width:536px;height:220px;object-fit:cover;display:block;border:0;">
                  </td>
                </tr>
                <tr>
                  <td style="padding:20px 22px;">
                    ${blk.badge ? `<span style="display:inline-block;background:${t.accent};color:#ffffff;font-size:10px;font-weight:800;letter-spacing:1px;text-transform:uppercase;padding:4px 10px;border-radius:20px;margin-bottom:10px;">${esc(blk.badge)}</span>` : ''}
                    <div style="font-size:18px;font-weight:800;color:${t.textDark};margin:0 0 8px 0;line-height:1.3;">${esc(blk.title)}</div>
                    <div style="font-size:14px;color:${t.textMuted};line-height:1.6;margin:0 0 12px 0;">${esc(blk.text)}</div>
                    ${blk.meta ? `<div style="font-size:12px;font-weight:700;color:${t.primary};margin-bottom:14px;">${esc(blk.meta)}</div>` : ''}
                    ${blk.ctaText ? `<a href="${esc(blk.ctaUrl || 'https://thespainconnection.com')}" style="display:inline-block;background:${t.primary};color:#ffffff;text-decoration:none;font-size:13px;font-weight:700;padding:10px 20px;border-radius:8px;">${esc(blk.ctaText)} →</a>` : ''}
                  </td>
                </tr>
              </table>
            </td>
          </tr>`;
      }

      if (blk.type === 'quote') {
        return `
          <tr>
            <td style="padding: 12px 32px;">
              <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background:${t.softBg};border-left:4px solid ${t.accent};border-radius:0 12px 12px 0;">
                <tr>
                  <td style="padding:18px 22px;">
                    <div style="font-size:15px;font-style:italic;color:${t.textDark};line-height:1.6;">“${esc(blk.quote)}”</div>
                    ${blk.author ? `<div style="font-size:12px;font-weight:700;color:${t.primary};margin-top:8px;">— ${esc(blk.author)}</div>` : ''}
                  </td>
                </tr>
              </table>
            </td>
          </tr>`;
      }

      return `
        <tr>
          <td style="padding: 12px 32px;">
            ${blk.heading ? `<div style="font-size:17px;font-weight:800;color:${t.textDark};margin:0 0 8px 0;">${esc(blk.heading)}</div>` : ''}
            <div style="font-size:14.5px;color:${t.textMuted};line-height:1.7;margin:0;">${esc(blk.body || '').replace(/\n/g, '<br>')}</div>
          </td>
        </tr>`;
    }).join('');

    return `<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${esc(doc.subject)}</title>
</head>
<body style="margin:0;padding:0;background-color:#EEF3F8;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:${t.textDark};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">${esc(doc.preheader)}</div>
  <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#EEF3F8;padding:24px 12px;">
    <tr>
      <td align="center">
        <table width="600" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:16px;overflow:hidden;box-shadow:0 8px 30px rgba(11,30,54,0.08);">
          <!-- Header Brand Bar -->
          <tr>
            <td align="center" style="background:${t.headerBg};background-image:${t.headerGrad};padding:28px 32px 24px 32px;">
              <img src="${esc(logoImg)}" alt="The Spain Connection" width="190" style="max-width:190px;height:auto;display:block;margin:0 auto 14px auto;border:0;">
              ${doc.eyebrow ? `<div style="display:inline-block;background:rgba(254,137,51,0.18);border:1px solid #FE8933;color:#FFD5B2;font-size:11px;font-weight:800;letter-spacing:1.4px;text-transform:uppercase;padding:4px 14px;border-radius:20px;margin-bottom:14px;">${esc(doc.eyebrow)}</div>` : ''}
              <h1 style="color:#ffffff;font-size:25px;font-weight:800;line-height:1.25;margin:0 0 10px 0;">${esc(doc.heroTitle)}</h1>
              <p style="color:#DCE8F5;font-size:14.5px;line-height:1.55;margin:0;">${esc(doc.heroSubtitle)}</p>
            </td>
          </tr>
          <!-- Orange/Blue Mediterranean Wave Accent -->
          <tr>
            <td style="height:5px;background:linear-gradient(90deg, #FE8933 0%, #0A89F6 55%, #0672C5 100%);font-size:0;line-height:0;">&nbsp;</td>
          </tr>
          <!-- Hero Image -->
          <tr>
            <td style="padding:0;">
              <img src="${esc(heroImg)}" alt="Costa Blanca · The Spain Connection" width="600" style="width:100%;max-width:600px;height:250px;object-fit:cover;display:block;border:0;">
            </td>
          </tr>
          <!-- Intro -->
          <tr>
            <td style="padding:28px 32px 12px 32px;">
              <div style="font-size:16px;font-weight:700;color:${t.textDark};margin:0 0 10px 0;">${esc(doc.greeting)}</div>
              <div style="font-size:14.5px;color:${t.textMuted};line-height:1.7;margin:0;">${esc(doc.intro).replace(/\n/g, '<br>')}</div>
            </td>
          </tr>
          <!-- Dynamic Content Blocks -->
          ${blocksHtml}
          <!-- Primary CTA -->
          ${doc.ctaText ? `
          <tr>
            <td align="center" style="padding:26px 32px 18px 32px;">
              <a href="${esc(doc.ctaUrl || 'https://thespainconnection.com')}" style="display:inline-block;background:${t.accent};color:#ffffff;text-decoration:none;font-size:15px;font-weight:800;padding:15px 32px;border-radius:10px;box-shadow:0 4px 14px rgba(254,137,51,0.35);">
                ${esc(doc.ctaText)} →
              </a>
            </td>
          </tr>` : ''}
          <!-- Footer Note -->
          ${doc.footerNote ? `
          <tr>
            <td style="padding:8px 32px 26px 32px;text-align:center;">
              <div style="font-size:13px;color:${t.textMuted};line-height:1.6;">${esc(doc.footerNote)}</div>
            </td>
          </tr>` : ''}
          <!-- Brand Footer -->
          <tr>
            <td align="center" style="background:#0B1E36;padding:24px 28px;color:#94A3B8;font-size:12px;line-height:1.6;">
              <strong style="color:#ffffff;font-size:13px;">The Spain Connection · RE/MAX Inmomás</strong><br>
              Alicante · Costa Blanca · España<br>
              <a href="https://thespainconnection.com" style="color:#0A89F6;text-decoration:none;">thespainconnection.com</a> ·
              <a href="mailto:dailet.esposito@remax.es" style="color:#FE8933;text-decoration:none;">dailet.esposito@remax.es</a><br>
              <span style="font-size:11px;color:#64748B;display:block;margin-top:8px;">Recibes este correo porque estás suscripto a las comunicaciones de The Spain Connection.</span>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>`;
  }

  function refreshLivePreview() {
    const iframe = document.getElementById('nl-preview-iframe');
    const subjEl = document.getElementById('nl-preview-subject-line');
    if (subjEl) subjEl.textContent = docState.subject || '(Sin asunto)';
    if (!iframe) return;
    const html = compileNewsletterHtml(docState, false);
    iframe.srcdoc = html;
  }

  function updateDocField(field, value, rerender = false) {
    docState[field] = value;
    if (rerender) renderStudioView();
    else refreshLivePreview();
  }

  function selectHeroPhoto(key) {
    docState.heroImageKey = key;
    docState.heroCustomUrl = '';
    renderStudioView();
  }

  function addBlock(type) {
    const id = 'blk-' + Date.now();
    const templates = {
      illustration: { id, type: 'illustration', illustrationKey: 'mediterranean_villa', title: 'Asesoramiento 360° en la Costa Blanca', text: 'Acompañamos a cada comprador desde la primera videollamada hasta la firma en notaría y entrega de llaves.' },
      card: { id, type: 'card', imageKey: 'newbuild', customImageUrl: '', badge: 'OPORTUNIDAD', title: 'Nueva Promoción junto al Mar', text: 'Diseño contemporáneo, amplias terrazas y excelente rentabilidad en una de las zonas más demandadas de Alicante.', meta: '📍 Alicante / Costa Blanca · Consultar disponibilidad', ctaText: 'Ver Detalles', ctaUrl: 'https://thespainconnection.com' },
      stats: { id, type: 'stats', items: [{ value: '320+', label: 'Días de sol' }, { value: '100%', label: 'Gestión integral' }, { value: '+15', label: 'Años experiencia' }] },
      text: { id, type: 'text', heading: 'Novedades del mercado español', body: 'El interés internacional por la Costa Blanca continúa creciendo con fuerza. Contamos con acuerdos directos con promotores y bancos para agilizar cada paso.' },
      quote: { id, type: 'quote', quote: 'Comprar en España con el equipo adecuado convierte un sueño mediterráneo en una inversión segura y sin estrés.', author: 'Equipo The Spain Connection · RE/MAX Inmomás' }
    };
    docState.blocks.push(templates[type] || templates.text);
    renderStudioView();
  }

  function updateBlock(idx, key, val, rerender = false) {
    if (!docState.blocks[idx]) return;
    docState.blocks[idx][key] = val;
    if (rerender) renderStudioView();
    else refreshLivePreview();
  }

  function updateStatItem(idx, sIdx, key, val) {
    if (!docState.blocks[idx] || !docState.blocks[idx].items || !docState.blocks[idx].items[sIdx]) return;
    docState.blocks[idx].items[sIdx][key] = val;
    refreshLivePreview();
  }

  function moveBlock(idx, dir) {
    const target = idx + dir;
    if (target < 0 || target >= docState.blocks.length) return;
    const tmp = docState.blocks[idx];
    docState.blocks[idx] = docState.blocks[target];
    docState.blocks[target] = tmp;
    renderStudioView();
  }

  function removeBlock(idx) {
    docState.blocks.splice(idx, 1);
    renderStudioView();
  }

  function setPreviewMode(mode) {
    previewMode = mode;
    renderStudioView();
  }

  function setStudioTab(tab) {
    studioTab = tab;
    renderStudioView();
  }

  function selectMainIllustration(key) {
    const idx = docState.blocks.findIndex(b => b.type === 'illustration');
    if (idx >= 0) {
      docState.blocks[idx].illustrationKey = key;
    } else {
      docState.blocks.unshift({
        id: 'blk-ill-' + Date.now(),
        type: 'illustration',
        illustrationKey: key,
        title: (ILLUSTRATIONS[key] && ILLUSTRATIONS[key].label) || 'The Spain Connection',
        text: 'Asesoramiento integral y personalizado en Alicante y la Costa Blanca.'
      });
    }
    renderStudioView();
  }

  function applyStarterTemplate(kind) {
    const presets = {
      properties: {
        prompt: 'Selección exclusiva de villas y apartamentos de obra nueva en Alicante, Jávea y Moraira con financiación UCI',
        tone: 'urgent',
        segmentOverride: { ...activeSegment, urgency: 'hot', audienceType: 'client' }
      },
      lifestyle: {
        prompt: 'Estilo de vida mediterráneo en Alicante: más de 320 días de sol, gastronomía, playas y guía paso a paso para comprar en España',
        tone: 'warm',
        segmentOverride: { ...activeSegment, urgency: 'cold', audienceType: 'client' }
      },
      b2b: {
        prompt: 'Oportunidades de referidos internacionales en España para Realtors, Brokers y Embajadores con acuerdos protegidos y herramientas de marketing',
        tone: 'editorial',
        segmentOverride: { ...activeSegment, urgency: '', audienceType: 'realtor' }
      }
    };
    const p = presets[kind] || presets.properties;
    const generated = buildSmartLocalNewsletter({
      prompt: p.prompt,
      language: document.getElementById('nl-ai-lang')?.value || 'es',
      tone: p.tone,
      segment: p.segmentOverride
    });
    docState = {
      ...docState,
      ...generated,
      heroCustomUrl: '',
      blocks: (generated.blocks || []).map((b, i) => ({ id: 'blk-tpl-' + Date.now() + '-' + i, ...b }))
    };
    renderStudioView();
    App.utils.showToast('✨ Plantilla aplicada. Puedes ajustar textos o fotos en las pestañas 2 y 3.', 'success');
  }

  function changeQuickSegment(val) {
    if (!val) return;
    applyPresetSegment(val);
    renderStudioView();
  }

  function fillAiPrompt(text) {
    const el = document.getElementById('nl-ai-prompt');
    if (el) { el.value = text; el.focus(); }
  }

  /* ---- AI Generator (Vercel /api/newsletter-ai + Smart Local Editorial Engine) ---- */
  async function generateWithAI() {
    const prompt = (document.getElementById('nl-ai-prompt')?.value || '').trim();
    const language = document.getElementById('nl-ai-lang')?.value || 'es';
    const tone = document.getElementById('nl-ai-tone')?.value || 'editorial';
    const btn = document.getElementById('nl-ai-gen-btn');

    if (btn) { btn.disabled = true; btn.innerHTML = '<span class="spinner"></span> Generando...'; }

    try {
      let generated = null;
      let usedProvider = 'smart_local';

      try {
        const resp = await fetch('/api/newsletter-ai', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            prompt,
            audience: activeSegment.label,
            urgency: activeSegment.urgency,
            clientType: activeSegment.clientType,
            region: activeSegment.region,
            language,
            tone,
            theme: docState.theme
          })
        });
        if (resp.ok) {
          const data = await resp.json();
          if (data && data.mode === 'ai' && data.newsletter) {
            generated = data.newsletter;
            usedProvider = data.provider || 'ai';
          }
        }
      } catch (_) {}

      if (!generated) {
        generated = buildSmartLocalNewsletter({ prompt, language, tone, segment: activeSegment });
      }

      docState = {
        ...docState,
        subject: generated.subject || docState.subject,
        preheader: generated.preheader || docState.preheader,
        eyebrow: generated.eyebrow || docState.eyebrow,
        heroTitle: generated.heroTitle || docState.heroTitle,
        heroSubtitle: generated.heroSubtitle || docState.heroSubtitle,
        heroImageKey: generated.heroImageKey || docState.heroImageKey,
        heroCustomUrl: '',
        greeting: generated.greeting || docState.greeting,
        intro: generated.intro || docState.intro,
        blocks: Array.isArray(generated.blocks) && generated.blocks.length
          ? generated.blocks.map((b, i) => ({ id: 'blk-ai-' + Date.now() + '-' + i, ...b }))
          : docState.blocks,
        ctaText: generated.ctaText || docState.ctaText,
        ctaUrl: generated.ctaUrl || docState.ctaUrl,
        footerNote: generated.footerNote || docState.footerNote
      };

      renderStudioView();
      App.utils.showToast(
        usedProvider === 'smart_local'
          ? '✨ Newsletter diseñado automáticamente con la estética de The Spain Connection.'
          : `✨ Newsletter generado con IA (${usedProvider.toUpperCase()}) listo para revisar.`,
        'success'
      );
    } catch (err) {
      App.utils.showToast('Error generando newsletter: ' + err.message, 'error');
    } finally {
      const b2 = document.getElementById('nl-ai-gen-btn');
      if (b2) { b2.disabled = false; b2.innerHTML = '✨ Generar con IA'; }
    }
  }

  function buildSmartLocalNewsletter({ prompt, language, tone, segment }) {
    const pLow = String(prompt || '').toLowerCase();
    const isB2B = ['realtor', 'broker', 'colaborador', 'embajador', 'b2b_realtors', 'b2b_brokers', 'b2b_ambassadors'].includes(segment.audienceType)
      || /realtor|broker|embajador|colaborador|b2b|comisi[oó]n|referido|beyond borders|paraguas|umbrella/.test(pLow);
    const isUci = /uci|hipotec|financi|mortgage|loan|70%/.test(pLow);
    const isFuster = /fuster|legal|nie|visado|visa|nomad|lucrativ|abogad|fiscal|notar/.test(pLow);
    const isHolidays = /holiday|renta|alquiler|airbnb|booking|rentabilidad|roi|inversi[oó]n|yield/.test(pLow);
    const isVipTour = /tour|vip|visita|viaje|alicante.*d[ií]as|4.?5 d/.test(pLow);
    const isGuide = /gu[ií]a|guide|paso a paso|coste de vida|sanidad|estilo de vida|lifestyle|vendedor|comprador/.test(pLow);
    const isHot = segment.urgency === 'hot' || segment.clientType === 'A' || tone === 'urgent';
    const isEn = language === 'en';
    const isFr = language === 'fr';

    // English contextual generator
    if (isEn) {
      if (isB2B) {
        return {
          subject: '🌍 Beyond Borders: Earn 15%–25% Referral Fees on Spain Real Estate',
          preheader: '24-month client protection, 360° ecosystem (Fuster, UCI, Inmomás Holidays) & co-branded Marketing Lab.',
          eyebrow: 'THE SPAIN CONNECTION · B2B PARTNER PROGRAM',
          heroTitle: 'Turn your clients’ dream of Spain into effortless commissions',
          heroSubtitle: `Built for ${segment.label}: zero Spanish license needed, 24-month protection, and live portal tracking.`,
          heroImageKey: 'investment',
          greeting: 'Hello {{nombre}},',
          intro: 'More North American and European buyers are relocating or investing in Alicante & Costa Blanca. With The Spain Connection (RE/MAX Inmomás), you make the introduction and our bilingual team manages everything on the ground.',
          blocks: [
            { type: 'illustration', illustrationKey: 'world_bridge', title: 'Transparent Commission Blueprint (5% Buyer Fee)', text: 'Brokers earn 25% gross Broker-to-Broker (€5,000 on a €400k home, €7,500 on €600k); Direct Agents earn 15%; Collaborators earn 10%; Ambassadors earn +15% Umbrella override.' },
            { type: 'stats', items: [{ value: '25%', label: 'Broker Referral' }, { value: '24 mo', label: 'Client Protection' }, { value: '30 days', label: 'Post-Notary Payout' }] },
            { type: 'card', imageKey: 'alicante_explanada', badge: 'MARKETING LAB INCLUDED', title: 'Co-Branded Buyer’s Guide, New-Build Dossier & 1080p Videos', text: 'Download the official "Buying Your Home in Spain" guide and New-Build Dossier customized with your photo and contact details directly from your portal.', meta: '🤝 Ecosystem: Fuster Legal · UCI 70% Mortgages · Inmomás Holidays', ctaText: 'Open Partner Portal', ctaUrl: 'https://thespainconnection.com' },
            { type: 'quote', quote: 'You spend five minutes registering your client in our portal. Our 360° team in Alicante delivers a VIP experience with a >70% tour closing rate.', author: 'The Spain Connection · RE/MAX Inmomás' }
          ],
          ctaText: 'Join Next Beyond Borders Briefing',
          ctaUrl: 'https://thespainconnection.com',
          footerNote: 'Reply directly to this email to activate your agreement or request a strategy session for your office.'
        };
      }
      if (isUci) {
        return {
          subject: '🏦 Non-Resident Mortgages in Spain: Finance up to 70% with UCI',
          preheader: 'Competitive European rates for US, Canadian & international buyers on the Costa Blanca.',
          eyebrow: 'THE SPAIN CONNECTION · UCI FINANCING',
          heroTitle: 'Buy your Mediterranean home with up to 70% financing',
          heroSubtitle: 'Our official mortgage partner UCI evaluates foreign tax returns so you keep your liquidity working for you.',
          heroImageKey: 'villa_luxury',
          greeting: 'Hello {{nombre}},',
          intro: 'Many international buyers don’t realize they can finance their Spanish property at competitive European mortgage rates. Through our partnership with UCI, we coordinate pre-approval before you even fly to Alicante.',
          blocks: [
            { type: 'illustration', illustrationKey: 'investment_growth', title: 'Tailored Financing for International Buyers', text: 'Up to 70% LTV for non-residents, clear documentation using US/Canadian/European tax returns, and bilingual guidance from pre-qualification to notary.' },
            { type: 'stats', items: [{ value: '70%', label: 'Max Financing' }, { value: '100%', label: 'Bilingual Process' }, { value: '360°', label: 'Legal + Mortgage' }] },
            { type: 'card', imageKey: 'newbuild', badge: 'NEW-BUILD OPPORTUNITIES', title: 'Pre-Approve & Lock In Costa Blanca New Builds', text: 'Combine UCI financing with our curated selection of energy-A villas and sea-view apartments in Alicante, Jávea, and Moraira.', meta: '📍 Costa Blanca · Fuster Legal + UCI Mortgage Included', ctaText: 'Request Mortgage Pre-Check', ctaUrl: 'https://thespainconnection.com' }
          ],
          ctaText: 'Schedule Your Financing Call',
          ctaUrl: 'https://thespainconnection.com',
          footerNote: 'Reply to this email with your target budget and we will prepare a personalized UCI financing simulation.'
        };
      }
      return {
        subject: isHot ? '✈️ Your 4–5 Day VIP Property Tour in Alicante Awaits' : '📘 Complete Guide to Buying Your Home in Spain — Costa Blanca',
        preheader: '320+ sunny days, 40–60% lower cost of living, Fuster Legal, UCI 70% mortgages & Inmomás Holidays.',
        eyebrow: 'THE SPAIN CONNECTION · COSTA BLANCA',
        heroTitle: isHot ? 'Curated Costa Blanca homes & your 4–5 Day VIP Tour' : 'Why international buyers are choosing Alicante & Costa Blanca',
        heroSubtitle: '320+ days of sunshine, Top 7 global healthcare, and our 360° turnkey team in Spain.',
        heroImageKey: isHot ? 'villa_luxury' : 'mediterranean_terrace',
        greeting: 'Hello {{nombre}},',
        intro: `At The Spain Connection (RE/MAX Inmomás), we guide you step-by-step from your first video call to key handover—backed by Fuster & Associates (Legal & Visas), UCI (up to 70% mortgages), and Inmomás Holidays (5%–8% rental yields).`,
        blocks: [
          { type: 'illustration', illustrationKey: isHot ? 'golden_keys' : 'sun_waves', title: 'Our 360° Ecosystem Removes Every Risk', text: 'NIE & residency visas (Digital Nomad / Non-Lucrative) with Fuster & Associates, non-resident mortgages up to 70% with UCI, and turnkey vacation rental management with Inmomás Holidays.' },
          { type: 'stats', items: [{ value: '320+', label: 'Sunny Days/Yr' }, { value: '40–60%', label: 'Cost Savings' }, { value: '5–8%', label: 'Net Rental Yield' }] },
          { type: 'card', imageKey: isHot ? 'newbuild' : 'beach', badge: isHot ? 'VIP PROPERTY TOUR' : 'OFFICIAL BUYER’S GUIDE', title: isHot ? '4–5 Day VIP Tour in Alicante (>70% Closing Rate)' : 'Download Our Official Buying Guide & New-Build Dossier', text: isHot ? 'We pick you up at Alicante Airport (15 min away), tour hand-picked properties, and arrange private meetings with Fuster Legal & UCI.' : 'Everything you need to know about zones (Alicante, Playa de San Juan, Jávea, Moraira), taxes, visas, and financing in one clear guide.', meta: '📍 Alicante · Costa Blanca · The Spain Connection', ctaText: isHot ? 'Plan My VIP Tour' : 'Get the Free Buyer’s Guide', ctaUrl: 'https://thespainconnection.com' }
        ],
        ctaText: 'Book Your Private Video Consultation',
        ctaUrl: 'https://thespainconnection.com',
        footerNote: 'Reply directly to this email if you would like our official Buying Guide PDF or a curated property shortlist.'
      };
    }

    // French contextual generator
    if (isFr) {
      return {
        subject: isB2B
          ? '🌍 Beyond Borders : 15% à 25% de rétrocession sur la Costa Blanca'
          : '📘 Guide Complet d’Achat en Espagne · Costa Blanca & Alicante',
        preheader: 'Accompagnement 360° francophone : Fuster (Juridique), UCI (Financement 70%) et Inmomás Holidays (5–8%).',
        eyebrow: 'THE SPAIN CONNECTION · RE/MAX INMOMÁS',
        heroTitle: isB2B ? 'Développez vos revenus internationaux vers l’Espagne' : 'Votre projet immobilier sur la Costa Blanca clé en main',
        heroSubtitle: '320+ jours de soleil, aéroport international d’Alicante à 15 min et écosystème complet 360°.',
        heroImageKey: isB2B ? 'alicante_explanada' : 'mediterranean_terrace',
        greeting: 'Bonjour {{nombre}},',
        intro: 'The Spain Connection (RE/MAX Inmomás) réunit en un seul écosystème nos conseillers locaux, le cabinet Fuster & Associates (NIE, visas, notaire), UCI (financement jusqu’à 70%) et Inmomás Holidays (gestion locative 5% à 8%).',
        blocks: [
          { type: 'illustration', illustrationKey: isB2B ? 'world_bridge' : 'mediterranean_villa', title: isB2B ? 'Accords B2B Protégés 24 Mois' : 'Sérénité Juridique & Financière 360°', text: isB2B ? '25% brut pour les Agences/Brokers, 15% direct pour les Agents, 10% pour les Apporteurs et +15% pour les Ambassadeurs.' : 'De l’obtention du NIE au financement non-résident UCI jusqu’à 70%, chaque étape est encadrée dans votre langue.' },
          { type: 'stats', items: isB2B ? [{ value: '25%', label: 'Rétrocession Agence' }, { value: '24 mois', label: 'Protection Client' }, { value: '360°', label: 'Écosystème Local' }] : [{ value: '320+', label: 'Jours de soleil' }, { value: '70%', label: 'Financement UCI' }, { value: '5–8%', label: 'Rendement Net' }] },
          { type: 'card', imageKey: 'villa_luxury', badge: 'SÉLECTION COSTA BLANCA', title: 'Dossier Programmes Neufs & Guide d’Achat Officiel', text: 'Découvrez nos villas et appartements vue mer à Alicante, Playa de San Juan, Jávea et Moraira.', meta: '📍 Alicante · Costa Blanca · The Spain Connection', ctaText: 'Recevoir le Guide & Dossier', ctaUrl: 'https://thespainconnection.com' }
        ],
        ctaText: 'Planifier un Échange Francophone',
        ctaUrl: 'https://thespainconnection.com',
        footerNote: 'Répondez directement à cet e-mail pour recevoir notre Guide d’Achat PDF en français.'
      };
    }

    // Spanish contextual generator (deeply grounded in The Spain Connection knowledge base)
    if (isB2B) {
      return {
        subject: '🌍 Beyond Borders: Gana hasta un 25% refiriendo compradores a España',
        preheader: 'Protección 24 meses, ecosistema 360° (Fuster, UCI, Inmomás Holidays) y Laboratorio de Marketing con tu marca.',
        eyebrow: 'THE SPAIN CONNECTION · PROGRAMA B2B',
        heroTitle: 'Convierte el interés de tus clientes en España en ingresos sin salir de tu oficina',
        heroSubtitle: `Condiciones oficiales para ${segment.label}: sin licencia española, seguimiento online y pagos garantizados.`,
        heroImageKey: 'investment',
        greeting: 'Hola {{nombre}},',
        intro: 'Cada vez más compradores internacionales eligen Alicante y la Costa Blanca por sus +320 días de sol, ahorro del 40–60% en coste de vida y seguridad. Con The Spain Connection (RE/MAX Inmomás) tú haces la presentación y nuestro equipo 360° cierra la operación.',
        blocks: [
          { type: 'illustration', illustrationKey: 'world_bridge', title: 'Estructura Clara de Comisiones (sobre 5% de compra)', text: '🏢 Brokers: 25% bruto Broker-a-Broker (ej. compra €400k → €5.000; €600k → €7.500). 🏠 Agentes directos: 15%. 🤝 Colaboradores: 10% a éxito. 👑 Embajadores: +15% adicional sobre toda su Red Paraguas.' },
          { type: 'stats', items: [{ value: '25%', label: 'Comisión Broker' }, { value: '24 meses', label: 'Protección Cliente' }, { value: '+70%', label: 'Cierre en Tour VIP' }] },
          { type: 'card', imageKey: 'alicante_explanada', badge: 'LABORATORIO DE MARKETING', title: 'Guía del Comprador, Dossier de Obra Nueva y Vídeos con Tu Marca', text: 'Descarga desde tu portal la Guía Completa para Comprar en España (ES/EN/FR), el Dossier de Propiedades y vídeos 1080p personalizados con tu foto y datos.', meta: '🤝 Ecosistema 360°: Fuster Legal · UCI 70% · Inmomás Holidays', ctaText: 'Acceder a mi Portal B2B', ctaUrl: 'https://thespainconnection.com' },
          { type: 'quote', quote: 'Tú dedicas 5 minutos a registrar al cliente en el portal; nuestro equipo en Alicante gestiona búsqueda, legal, hipoteca y notaría con total transparencia.', author: 'The Spain Connection · RE/MAX Inmomás' }
        ],
        ctaText: 'Agendar Reunión B2B / Webinar Beyond Borders',
        ctaUrl: 'https://thespainconnection.com',
        footerNote: 'Responde a este correo si quieres revisar tu acuerdo oficial o preparar una sesión privada para tu equipo.'
      };
    }

    if (isUci) {
      return {
        subject: '🏦 Hipotecas en España para no residentes: financia hasta el 70% con UCI',
        preheader: 'Tipos europeos competitivos aceptando declaraciones de renta de EE. UU., Canadá y Europa.',
        eyebrow: 'THE SPAIN CONNECTION · FINANCIACIÓN UCI',
        heroTitle: 'Compra tu vivienda en la Costa Blanca financiando hasta el 70%',
        heroSubtitle: 'Con nuestro partner oficial UCI puedes pre-aprobar tu hipoteca desde tu país antes de viajar a Alicante.',
        heroImageKey: 'villa_luxury',
        greeting: 'Hola {{nombre}},',
        intro: 'Muchos compradores internacionales desconocen que pueden acceder a hipotecas en España con tipos europeos muy competitivos. En The Spain Connection coordinamos directamente tu estudio con UCI usando las declaraciones fiscales de tu país.',
        blocks: [
          { type: 'illustration', illustrationKey: 'investment_growth', title: 'Financiación Ágil y Bilingüe con UCI', text: 'Hasta el 70% del valor de la vivienda para no residentes, acompañamiento paso a paso en tu idioma y coordinación total con Fuster & Associates para la firma en notaría.' },
          { type: 'stats', items: [{ value: '70%', label: 'Financiación Máx.' }, { value: '360°', label: 'Legal + Banco' }, { value: '15 min', label: 'Aeropuerto Alicante' }] },
          { type: 'card', imageKey: 'newbuild', badge: 'OBRA NUEVA + HIPOTECA', title: 'Combina Financiación UCI con Obra Nueva en Costa Blanca', text: 'Villas y apartamentos de eficiencia energética A en Alicante, Playa de San Juan, Jávea y Moraira con entrega llave en mano.', meta: '📍 Costa Blanca · Estudio hipotecario UCI sin compromiso', ctaText: 'Solicitar Simulación UCI', ctaUrl: 'https://thespainconnection.com' }
        ],
        ctaText: 'Reservar Videollamada de Financiación',
        ctaUrl: 'https://thespainconnection.com',
        footerNote: 'Responde a este correo con tu presupuesto aproximado y te preparamos una simulación personalizada con UCI.'
      };
    }

    if (isFuster) {
      return {
        subject: '⚖️ Compra segura en España: NIE, Visados y Notaría con Fuster & Associates',
        preheader: 'Visado Nómada Digital, Visado No Lucrativo, due diligence y firma sin estrés en la Costa Blanca.',
        eyebrow: 'THE SPAIN CONNECTION · SEGURIDAD LEGAL 360°',
        heroTitle: 'Tu compra y residencia en España, 100% protegidas desde el primer día',
        heroSubtitle: 'Nuestro partner legal Fuster & Associates se encarga de NIE, contratos, impuestos y visados en tu idioma.',
        heroImageKey: 'alicante_castle',
        greeting: 'Hola {{nombre}},',
        intro: 'El mayor freno al comprar en el extranjero es el miedo a los trámites legales. Por eso en The Spain Connection trabajamos mano a mano con Fuster & Associates, despacho bilingüe especializado en compradores internacionales en la Costa Blanca.',
        blocks: [
          { type: 'illustration', illustrationKey: 'golden_keys', title: 'Trámites Legales y Visados Sin Complicaciones', text: 'Obtención de NIE, apertura de cuenta bancaria, due diligence completa de la propiedad, revisión de contratos, representación en notaría y gestión de Visado Nómada Digital o No Lucrativo.' },
          { type: 'stats', items: [{ value: '100%', label: 'Due Diligence' }, { value: 'Top 10', label: 'País Más Seguro' }, { value: 'Top 7', label: 'Sanidad Mundial' }] },
          { type: 'card', imageKey: 'mediterranean_terrace', badge: 'GUÍA LEGAL & COMPRADOR', title: 'Resuelve Todas tus Dudas Antes de Dar el Paso', text: 'Te enviamos la Guía Completa para Comprar tu Casa en España junto con una consulta legal inicial coordinada con nuestro equipo.', meta: '⚖️ Fuster & Associates · The Spain Connection (RE/MAX Inmomás)', ctaText: 'Solicitar Asesoría Legal', ctaUrl: 'https://thespainconnection.com' }
        ],
        ctaText: 'Agendar Consulta con Nuestro Equipo',
        ctaUrl: 'https://thespainconnection.com',
        footerNote: '¿Tienes dudas sobre NIE, impuestos o visados? Responde a este email y te orientamos hoy mismo.'
      };
    }

    if (isHolidays) {
      return {
        subject: '📈 Rentabiliza tu vivienda en Costa Blanca: 5%–8% neto con Inmomás Holidays',
        preheader: 'Licencia turística, gestión integral en Airbnb/Booking y disfrute personal cuando viajes a España.',
        eyebrow: 'THE SPAIN CONNECTION · INVERSIÓN Y RENTAS',
        heroTitle: 'Disfruta tu casa en Alicante y genera rentabilidad el resto del año',
        heroSubtitle: 'Con Inmomás Holidays convertimos tu vivienda en un activo rentable con gestión 100% llave en mano.',
        heroImageKey: 'beach',
        greeting: 'Hola {{nombre}},',
        intro: 'La Costa Blanca recibe turismo internacional los 12 meses del año gracias a sus más de 320 días de sol y vuelos directos a Alicante. Con Inmomás Holidays te olvidas de la operativa y disfrutas de ingresos recurrentes.',
        blocks: [
          { type: 'illustration', illustrationKey: 'investment_growth', title: 'Gestión Turística Integral Llave en Mano', text: 'Tramitación de licencia turística, fotografía profesional, publicación en Airbnb y Booking, precios dinámicos, check-in/out y mantenimiento completo.' },
          { type: 'stats', items: [{ value: '5–8%', label: 'Rentabilidad Neta' }, { value: '320+', label: 'Días de Sol' }, { value: '100%', label: 'Gestión Delegada' }] },
          { type: 'card', imageKey: 'villa_luxury', badge: 'INVERSIÓN COSTA BLANCA', title: 'Propiedades Seleccionadas con Alto Potencial de Alquiler', text: 'Apartamentos en Playa de San Juan, Alicante centro, Elche y villas en Jávea y Moraira con alta demanda vacacional.', meta: '🏖️ Inmomás Holidays + Financiación UCI hasta 70%', ctaText: 'Ver Oportunidades de Inversión', ctaUrl: 'https://thespainconnection.com' }
        ],
        ctaText: 'Solicitar Estudio de Rentabilidad',
        ctaUrl: 'https://thespainconnection.com',
        footerNote: 'Responde a este correo para recibir el Dossier de Propiedades y Oportunidades con estimación de rentas.'
      };
    }

    if (isVipTour || isHot) {
      return {
        subject: '✈️ Tu Tour VIP de 4–5 días en Alicante: encuentra tu casa en España',
        preheader: 'Visitas privadas a obra nueva, reuniones con Fuster Legal y UCI, y experiencia mediterránea completa.',
        eyebrow: 'THE SPAIN CONNECTION · TOUR VIP COSTA BLANCA',
        heroTitle: 'Ven 4–5 días a Alicante y descubre tu futuro hogar en persona',
        heroSubtitle: 'Organizamos cada detalle de tu visita VIP: recogida en aeropuerto, propiedades filtradas, asesoría legal y bancaria.',
        heroImageKey: 'villa_luxury',
        greeting: 'Hola {{nombre}},',
        intro: 'Cuando ya tienes claro que quieres dar el paso, nada supera sentir la luz de la Costa Blanca en persona. Nuestro Tour VIP de 4 a 5 días está diseñado para aprovechar cada minuto y supera el 70% de cierre exitoso.',
        blocks: [
          { type: 'illustration', illustrationKey: 'vip_calendar', title: 'Agenda VIP a Tu Medida en Alicante', text: 'Recogida en el Aeropuerto de Alicante (a 15 min), ruta privada por propiedades seleccionadas según tu búsqueda, reunión con Fuster & Associates (legal/NIE) y UCI (hipoteca 70%).' },
          { type: 'stats', items: [{ value: '4–5 días', label: 'Tour Privado VIP' }, { value: '+70%', label: 'Tasa de Éxito' }, { value: '360°', label: 'Todo Organizado' }] },
          { type: 'card', imageKey: 'newbuild', badge: 'DOSSIER DE PROPIEDADES', title: 'Obra Nueva Lista para Visitar en Costa Blanca', text: 'Residenciales contemporáneos en Playa de San Juan, Jávea, Moraira y Altea con calificación energética A y piscina.', meta: '📍 Alicante · Costa Blanca · Financiación UCI disponible', ctaText: 'Solicitar Dossier de Obra Nueva', ctaUrl: 'https://thespainconnection.com' }
        ],
        ctaText: 'Reservar Fechas para Mi Tour VIP',
        ctaUrl: 'https://thespainconnection.com',
        footerNote: 'Responde indicándonos qué fechas tienes en mente y preparamos tu itinerario VIP sin compromiso.'
      };
    }

    // Default / Buyer's Guide & Lifestyle (ideal for warm/cold clients)
    const biNote = language === 'bilingual' ? ' / Complete Guide to Buying in Spain' : '';
    return {
      subject: '📘 Guía Completa para Comprar tu Casa en España — The Spain Connection',
      preheader: '+320 días de sol, ahorro del 40–60% en coste de vida, sanidad Top 7 y acompañamiento 360° en Alicante.',
      eyebrow: 'THE SPAIN CONNECTION · GUÍA DEL COMPRADOR',
      heroTitle: 'Todo lo que necesitas saber para comprar tu casa en España' + biNote,
      heroSubtitle: 'Alicante y la Costa Blanca: calidad de vida mediterránea, seguridad jurídica y acompañamiento integral.',
      heroImageKey: isGuide ? 'sunset_walk' : 'mediterranean_terrace',
      greeting: 'Hola {{nombre}},',
      intro: `En The Spain Connection (RE/MAX Inmomás) hemos preparado esta edición con los puntos clave de nuestra Guía Completa para Comprar tu Casa en España${prompt ? ` y sobre ${prompt}` : ''}: zonas, trámites, financiación y estilo de vida en Alicante.`,
      blocks: [
        { type: 'illustration', illustrationKey: 'sun_waves', title: '¿Por qué miles de compradores internacionales eligen Alicante?', text: 'Más de 320 días de sol al año, ahorro del 40% al 60% en coste de vida frente a grandes metrópolis, Top 7 mundial en sanidad, Top 10 en seguridad y aeropuerto internacional a solo 15 minutos.' },
        { type: 'stats', items: [{ value: '320+', label: 'Días de Sol' }, { value: '40–60%', label: 'Ahorro de Vida' }, { value: '70%', label: 'Hipoteca UCI' }] },
        { type: 'card', imageKey: 'alicante_lifestyle', badge: 'ECOSISTEMA 360°', title: 'Te Acompañamos en Cada Paso Hasta la Entrega de Llaves', text: 'Búsqueda personalizada en Alicante, Playa de San Juan, Elche, Jávea y Moraira + Fuster & Associates (NIE y visados) + UCI (hipoteca no residentes) + Inmomás Holidays (5–8% rentabilidad).', meta: '📘 Disponible en Español, Inglés y Francés', ctaText: 'Descargar Guía del Comprador', ctaUrl: 'https://thespainconnection.com' },
        { type: 'quote', quote: 'Comprar en España con el ecosistema adecuado convierte un sueño mediterráneo en una decisión segura, rentable y sin estrés.', author: 'Dailet Espósito · The Spain Connection (RE/MAX Inmomás)' }
      ],
      ctaText: 'Agendar Videollamada Informativa Gratuita',
      ctaUrl: 'https://thespainconnection.com',
      footerNote: 'Responde a este correo y te enviaremos gratis la Guía Completa para Comprar tu Casa en España en tu idioma.'
    };
  }

  /* ---- Studio Actions: Drafts, Export, Send ---- */
  async function saveDraft() {
    try {
      const saved = await App.auth.saveNewsletterDraft({
        id: currentDraftId || undefined,
        title: docState.subject || 'Borrador sin título',
        segmentLabel: activeSegment.label,
        cadenceKey: activeSegment.cadenceKey || '',
        docState: JSON.parse(JSON.stringify(docState))
      });
      currentDraftId = saved.id;
      allDrafts = await App.auth.getNewsletterDrafts();
      App.utils.showToast('💾 Borrador guardado correctamente.', 'success');
    } catch (err) {
      App.utils.showToast('Error guardando borrador: ' + err.message, 'error');
    }
  }

  async function copyNewsletterDesign() {
    const html = compileNewsletterHtml(docState, true);
    const plain = `${docState.subject}\n\n${docState.heroTitle}\n${docState.heroSubtitle}\n\n${docState.greeting}\n${docState.intro}\n\n${docState.ctaText}: ${docState.ctaUrl}`;

    // 1. Modern ClipboardItem API (pastes rendered rich HTML directly into Gmail / Outlook / Apple Mail)
    if (navigator.clipboard && typeof ClipboardItem !== 'undefined') {
      try {
        const htmlBlob = new Blob([html], { type: 'text/html' });
        const textBlob = new Blob([plain], { type: 'text/plain' });
        await navigator.clipboard.write([new ClipboardItem({ 'text/html': htmlBlob, 'text/plain': textBlob })]);
        App.utils.showToast('🎨 ¡Diseño copiado! Abre tu correo (Gmail/Outlook) y pulsa Pegar (Ctrl+V / Cmd+V).', 'success');
        return;
      } catch (_) {}
    }

    // 2. Fallback via offscreen rich selection + execCommand('copy')
    try {
      const container = document.createElement('div');
      container.style.position = 'fixed';
      container.style.left = '-9999px';
      container.style.top = '0';
      container.setAttribute('contenteditable', 'true');
      // Extract body innerHTML so the table pastes cleanly
      const bodyMatch = html.match(/<body[^>]*>([\s\S]*?)<\/body>/i);
      container.innerHTML = bodyMatch ? bodyMatch[1] : html;
      document.body.appendChild(container);
      const range = document.createRange();
      range.selectNodeContents(container);
      const sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(range);
      document.execCommand('copy');
      sel.removeAllRanges();
      document.body.removeChild(container);
      App.utils.showToast('🎨 ¡Diseño copiado! Pega directamente en el cuerpo de tu email (Ctrl+V / Cmd+V).', 'success');
    } catch (err) {
      copyNewsletterHtml();
    }
  }

  function copySubjectText() {
    const subj = docState.subject || '';
    if (!subj) return;
    navigator.clipboard.writeText(subj).then(() => {
      App.utils.showToast('📋 Asunto copiado al portapapeles.', 'success');
    }).catch(() => {});
  }

  function copyBccEmails(separator = ', ') {
    const emails = activeSegment.emails || [];
    if (!emails.length) {
      App.utils.showToast('No hay suscriptores con email en esta categoría.', 'error');
      return;
    }
    const text = emails.join(separator);
    navigator.clipboard.writeText(text).then(() => {
      const appName = separator.includes(';') ? 'Outlook' : 'Gmail';
      App.utils.showToast(`📬 ${emails.length} direcciones copiadas para Copia Oculta (CCO) en ${appName}.`, 'success');
    }).catch(() => {
      App.utils.showToast('No se pudo copiar automáticamente; selecciona el cuadro de emails.', 'error');
    });
  }

  function openManualSendModal() {
    if (!docState.subject || !docState.heroTitle) {
      App.utils.showToast('Completa el asunto y el titular antes de preparar el envío.', 'error');
      return;
    }
    const modal = document.getElementById('modal');
    const overlay = document.getElementById('modal-overlay');
    if (!modal || !overlay) return;

    const emails = activeSegment.emails || [];
    const emailsComma = emails.join(', ');
    const mailtoUrl = emails.length > 0 && emailsComma.length < 1800
      ? `mailto:?bcc=${encodeURIComponent(emailsComma)}&subject=${encodeURIComponent(docState.subject)}`
      : '';

    modal.innerHTML = `
      <div style="padding:24px;max-width:660px;width:94vw;">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:16px;">
          <div>
            <h3 style="margin:0 0 4px;color:#0B1E36;">📤 Enviar desde tu Correo (Copia Oculta · CCO)</h3>
            <p style="margin:0;font-size:0.84rem;color:#64748b;">Envía el newsletter bonito desde tu correo de RE/MAX <strong>sin gastar envíos limitados</strong> de la plataforma.</p>
          </div>
          <button type="button" class="btn btn-outline btn-xs" onclick="document.getElementById('modal-overlay').classList.remove('active')">✕ Cerrar</button>
        </div>

        <!-- Step 1: Subject -->
        <div style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:12px 14px;margin-bottom:12px;">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;">
            <strong style="font-size:0.84rem;color:#0B1E36;">1. Asunto del correo</strong>
            <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.copySubjectText()">📋 Copiar Asunto</button>
          </div>
          <div style="font-size:0.88rem;color:#334155;font-weight:600;">${esc(docState.subject)}</div>
        </div>

        <!-- Step 2: BCC Recipients -->
        <div style="background:#F8FAFC;border:1px solid #E2E8F0;border-radius:12px;padding:12px 14px;margin-bottom:12px;">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
            <div>
              <strong style="font-size:0.84rem;color:#0B1E36;">2. Direcciones en Copia Oculta (CCO / BCC)</strong>
              <span class="nl-pill nl-pill--ok" style="margin-left:6px;">${emails.length} suscripto${emails.length !== 1 ? 's' : ''}</span>
              <div style="font-size:0.76rem;color:#64748b;margin-top:2px;">Categoría: ${esc(activeSegment.label)}</div>
            </div>
            <div style="display:flex;gap:6px;flex-wrap:wrap;">
              <button type="button" class="btn nl-btn-primary btn-xs" onclick="App.views.newsletter.copyBccEmails(', ')">📋 Copiar CCO (Gmail)</button>
              <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.copyBccEmails('; ')">📋 Copiar CCO (Outlook)</button>
            </div>
          </div>
          ${emails.length === 0
            ? `<div style="font-size:0.82rem;color:#b45309;background:#fef3c7;padding:10px;border-radius:8px;">No hay suscriptores con email en este segmento. Cambia la categoría en el selector superior o suscribe contactos en Base de Datos.</div>`
            : `<textarea readonly rows="3" onclick="this.select()" style="width:100%;padding:9px 11px;border:1px solid #CBD5E1;border-radius:8px;font-size:0.8rem;color:#334155;background:#ffffff;resize:vertical;">${esc(emailsComma)}</textarea>`
          }
        </div>

        <!-- Step 3: Copy Visual Design -->
        <div style="background:#FFF8F1;border:1px solid #FED7AA;border-radius:12px;padding:14px;margin-bottom:16px;">
          <strong style="font-size:0.86rem;color:#0B1E36;display:block;margin-bottom:4px;">3. Copia el diseño bonito y pégalo en el correo</strong>
          <p style="margin:0 0 10px;font-size:0.8rem;color:#64748b;">Pulsa el botón naranja y luego pega (<code>Ctrl+V</code> o <code>Cmd+V</code>) directamente en el cuerpo del correo de Gmail u Outlook.</p>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button type="button" class="btn nl-btn-sun btn-sm" onclick="App.views.newsletter.copyNewsletterDesign()">🎨 Copiar Diseño Visual</button>
            ${mailtoUrl ? `<a href="${mailtoUrl}" class="btn btn-outline btn-sm">✉️ Abrir correo con CCO</a>` : ''}
            <button type="button" class="btn btn-outline btn-sm" onclick="App.views.newsletter.downloadNewsletterHtml()">⬇️ Descargar .HTML</button>
          </div>
        </div>

        <!-- Step 4: Log in History without spending quota -->
        <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding-top:12px;border-top:1px solid #E2E8F0;">
          <span style="font-size:0.78rem;color:#64748b;">Cuando ya lo hayas enviado desde tu correo, regístralo aquí para actualizar el planificador de frecuencias (0 envíos consumidos).</span>
          <button type="button" id="nl-manual-log-btn" class="btn nl-btn-primary btn-sm" onclick="App.views.newsletter.markAsManuallySent()">
            ✅ Marcar como Enviada (Guardar en Historial)
          </button>
        </div>
      </div>
    `;
    overlay.classList.add('active');
  }

  async function markAsManuallySent() {
    const btn = document.getElementById('nl-manual-log-btn');
    if (btn) { btn.disabled = true; btn.innerHTML = '<span class="spinner"></span> Guardando...'; }

    try {
      const html = compileNewsletterHtml(docState, true);
      const user = App.auth.getCurrentUser();
      const senderName = user ? `${user.firstName || ''} ${user.lastName || ''}`.trim() : 'Dailet Espósito';

      await App.auth.saveNewsletter({
        subject: docState.subject,
        preheader: docState.preheader,
        body: docState.intro,
        html,
        docState: JSON.parse(JSON.stringify(docState)),
        recipientRole: activeSegment.label,
        cadenceKey: activeSegment.cadenceKey || '',
        recipientCount: (activeSegment.emails || []).length,
        recipientEmails: activeSegment.emails || [],
        sentBy: senderName || 'Dailet Espósito',
        skipServerSend: true,
        skipEmailJS: true,
        manualBcc: true
      });

      allHistory = await App.auth.getNewsletterHistory();
      document.getElementById('modal-overlay')?.classList.remove('active');
      App.utils.showToast(`✅ Campaña registrada en historial (${(activeSegment.emails || []).length} destinatarios CCO · 0 envíos consumidos).`, 'success');
      App.router.navigateTo('newsletter/campaigns');
    } catch (err) {
      App.utils.showToast('Error registrando campaña: ' + err.message, 'error');
    } finally {
      if (btn) { btn.disabled = false; btn.innerHTML = '✅ Marcar como Enviada (Guardar en Historial)'; }
    }
  }

  function copyNewsletterHtml() {
    const html = compileNewsletterHtml(docState, true);
    navigator.clipboard.writeText(html).then(() => {
      App.utils.showToast('📋 Código HTML completo copiado. Listo para pegar en Gmail, Brevo o Mailchimp.', 'success');
    }).catch(() => {
      App.utils.showToast('No se pudo copiar el HTML automáticamente.', 'error');
    });
  }

  function downloadNewsletterHtml() {
    const html = compileNewsletterHtml(docState, true);
    const blob = new Blob([html], { type: 'text/html;charset=utf-8' });
    const a = document.createElement('a');
    const slug = (docState.subject || 'newsletter').toLowerCase().replace(/[^a-z0-9]+/g, '-').slice(0, 40);
    a.href = URL.createObjectURL(blob);
    a.download = `TSC_Newsletter_${slug || 'campana'}.html`;
    a.click();
    App.utils.showToast('⬇️ Archivo .HTML descargado.', 'success');
  }

  async function sendCurrentNewsletter() {
    if (!docState.subject || !docState.heroTitle) {
      App.utils.showToast('Completa el asunto y el titular antes de enviar.', 'error');
      return;
    }
    if (!activeSegment.emails || activeSegment.emails.length === 0) {
      App.utils.showToast('No hay suscriptores en el segmento seleccionado. Selecciona una audiencia con suscriptores.', 'error');
      return;
    }

    const ok = window.confirm(`¿Enviar este newsletter a ${activeSegment.emails.length} suscripto(s) de "${activeSegment.label}"?`);
    if (!ok) return;

    const btn = document.getElementById('nl-studio-send-btn');
    if (btn) { btn.disabled = true; btn.innerHTML = '<span class="spinner"></span> Enviando...'; }

    try {
      const html = compileNewsletterHtml(docState, true);
      const user = App.auth.getCurrentUser();
      const senderName = user ? `${user.firstName || ''} ${user.lastName || ''}`.trim() : 'Dailet Espósito';

      const result = await App.auth.saveNewsletter({
        subject: docState.subject,
        preheader: docState.preheader,
        body: docState.intro,
        html,
        docState: JSON.parse(JSON.stringify(docState)),
        recipientRole: activeSegment.label,
        cadenceKey: activeSegment.cadenceKey || '',
        recipientCount: activeSegment.emails.length,
        recipientEmails: activeSegment.emails,
        sentBy: senderName || 'Dailet Espósito'
      });

      allHistory = await App.auth.getNewsletterHistory();

      if (result.record && result.record.status === 'sent') {
        App.utils.showToast(`🚀 ¡Campaña enviada con éxito a ${activeSegment.emails.length} suscriptores!`, 'success');
      } else {
        App.utils.showToast(`✅ Campaña registrada en historial (${activeSegment.emails.length} suscriptores). Configura RESEND_API_KEY en Vercel para envío automático directo o usa "Copiar HTML".`, 'info');
      }
      App.router.navigateTo('newsletter/campaigns');
    } catch (err) {
      App.utils.showToast('Error al enviar la campaña: ' + err.message, 'error');
    } finally {
      if (btn) { btn.disabled = false; btn.innerHTML = `🚀 Enviar (${activeSegment.emails.length})`; }
    }
  }

  /* ============================================================
     VIEW 3: CAMPAIGNS, DRAFTS & FREQUENCY PLANNER (#newsletter/campaigns)
     ============================================================ */
  async function initCampaigns() {
    const root = document.getElementById('newsletter-campaigns-root');
    if (!root) return;
    root.innerHTML = `<div class="nl-loading"><span class="spinner"></span> Cargando campañas y planificador de frecuencias...</div>`;
    try {
      await loadAllData(true);
      renderCampaignsView();
    } catch (err) {
      root.innerHTML = `<div class="dashboard-section" style="color:#dc2626;padding:24px;">Error cargando campañas: ${esc(err.message)}</div>`;
    }
  }

  function countSubscribersForCadence(cad) {
    const subs = buildUnifiedContacts().filter(r => r.subscribed && r.email && r.email.includes('@'));
    if (cad.audience === 'clients') {
      return subs.filter(r => {
        if (r.role !== 'client') return false;
        if (cad.temp && r.urgency !== cad.temp) return false;
        if (cad.clientType && r.clientType !== cad.clientType) return false;
        return true;
      });
    }
    if (cad.audience === 'amb_col') {
      return subs.filter(r => r.role === 'embajador' || r.role === 'colaborador');
    }
    return subs.filter(r => r.role === cad.audience);
  }

  function getLastSentForCadence(cad) {
    return allHistory.find(h => h.cadenceKey === cad.key) || null;
  }

  function renderCampaignsView() {
    const root = document.getElementById('newsletter-campaigns-root');
    if (!root) return;

    const now = Date.now();

    const cadenceCardsHtml = allCadences.map((cad, idx) => {
      const subs = countSubscribersForCadence(cad);
      const last = getLastSentForCadence(cad);
      const freq = Number(cad.frequencyDays) || 15;
      let statusCls = 'nl-cad--due';
      let statusText = '🔴 Nunca enviado · Toca enviar';
      let lastDateLabel = 'Sin envíos previos';

      if (last && last.sentAt) {
        const daysAgo = Math.floor((now - new Date(last.sentAt).getTime()) / (1000 * 60 * 60 * 24));
        const remaining = freq - daysAgo;
        lastDateLabel = `Último envío hace ${daysAgo} día${daysAgo !== 1 ? 's' : ''}`;
        if (remaining <= 0) {
          statusCls = 'nl-cad--due';
          statusText = `🔴 Toca enviar hoy (vencido hace ${Math.abs(remaining)}d)`;
        } else if (remaining <= 3) {
          statusCls = 'nl-cad--soon';
          statusText = `🟡 Próximo en ${remaining} día${remaining !== 1 ? 's' : ''}`;
        } else {
          statusCls = 'nl-cad--ok';
          statusText = `🟢 Al día · Próximo en ${remaining} días`;
        }
      }

      return `
        <div class="nl-cadence-card ${statusCls}">
          <div class="nl-cadence-card__top">
            <div>
              <h4>${esc(cad.label)}</h4>
              <p>${esc(cad.description || '')}</p>
            </div>
            <span class="nl-pill nl-pill--ok">${subs.length} suscripto${subs.length !== 1 ? 's' : ''}</span>
          </div>
          <div class="nl-cadence-card__status">${statusText}</div>
          <div class="nl-cadence-card__meta">
            <span>📅 ${lastDateLabel}</span>
            <label style="display:inline-flex;align-items:center;gap:6px;font-size:0.8rem;">
              Cada
              <input type="number" min="1" max="180" value="${freq}" style="width:56px;padding:3px 6px;border:1px solid #cbd5e1;border-radius:6px;text-align:center;" onchange="App.views.newsletter.updateCadenceFrequency(${idx}, this.value)">
              días
            </label>
          </div>
          <div class="nl-cadence-card__actions">
            <button type="button" class="btn nl-btn-primary btn-sm" onclick="App.views.newsletter.launchStudioFromCadence('${esc(cad.key)}')">
              ✨ Crear Newsletter para este segmento
            </button>
          </div>
        </div>
      `;
    }).join('');

    root.innerHTML = `
      <div class="nl-hero-banner">
        <div class="nl-hero-banner__left">
          <div class="nl-hero-eyebrow">PLANIFICACIÓN Y SEGUIMIENTO · THE SPAIN CONNECTION</div>
          <h1>📅 Frecuencias, Borradores e Historial</h1>
          <p>Controla cada cuánto envías newsletters a cada perfil (Clientes Calientes, Templados, Fríos, Tipo A, Realtors, Brokers y Embajadores) para un seguimiento exhaustivo.</p>
        </div>
        <div class="nl-hero-banner__actions">
          <a href="#newsletter/studio" class="btn nl-btn-sun">✨ Nuevo Newsletter</a>
          <a href="#newsletter/dashboard" class="btn nl-btn-ghost">🗂️ Base de Datos</a>
        </div>
      </div>

      <!-- Cadence Planner -->
      <div class="dashboard-section" style="margin-bottom:24px;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:16px;">
          <div>
            <h2 style="margin:0;">⏱️ Planificador de Frecuencias por Segmento</h2>
            <p style="margin:4px 0 0;color:var(--text-secondary);font-size:0.88rem;">Ajusta los días de cadencia de cada grupo y el sistema te avisará cuándo toca el siguiente envío.</p>
          </div>
        </div>
        <div class="nl-cadence-grid">${cadenceCardsHtml}</div>
      </div>

      <!-- Saved Drafts -->
      <div class="dashboard-section" style="margin-bottom:24px;">
        <h2 style="margin:0 0 14px;">📝 Borradores y Plantillas Guardadas (${allDrafts.length})</h2>
        ${allDrafts.length === 0
          ? `<p style="color:var(--text-muted);text-align:center;padding:24px;">Aún no tienes borradores guardados. Guarda tus diseños desde el Estudio Visual &amp; IA.</p>`
          : `<div class="nl-drafts-grid">${allDrafts.map(d => `
              <div class="nl-draft-card">
                <div style="font-weight:700;color:#0f172a;">${esc(d.title || 'Sin título')}</div>
                <div style="font-size:0.8rem;color:#64748b;margin:4px 0 12px;">🎯 ${esc(d.segmentLabel || 'General')} · ${new Date(d.updatedAt || d.createdAt).toLocaleDateString('es-ES')}</div>
                <div style="display:flex;gap:8px;">
                  <button type="button" class="btn nl-btn-primary btn-xs" onclick="App.views.newsletter.openDraftInStudio('${esc(d.id)}')">✏️ Editar</button>
                  <button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.removeDraft('${esc(d.id)}')">🗑️ Borrar</button>
                </div>
              </div>
            `).join('')}</div>`
        }
      </div>

      <!-- Campaign History -->
      <div class="dashboard-section">
        <h2 style="margin:0 0 14px;">📨 Historial de Campañas Enviadas (${allHistory.length})</h2>
        ${allHistory.length === 0
          ? `<p style="color:var(--text-muted);text-align:center;padding:28px;">Todavía no se ha enviado ninguna campaña.</p>`
          : `<div style="overflow-x:auto;">
              <table class="data-table">
                <thead>
                  <tr>
                    <th>Asunto</th>
                    <th>Segmento</th>
                    <th>Destinatarios</th>
                    <th>Fecha</th>
                    <th>Estado</th>
                    <th>Acciones</th>
                  </tr>
                </thead>
                <tbody>
                  ${allHistory.map(h => {
                    const dt = h.sentAt ? new Date(h.sentAt).toLocaleString('es-ES', { day: '2-digit', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }) : '—';
                    const isLive = h.status === 'sent' || h.status === 'sent_manual';
                    const statusBadgeText = h.status === 'sent_manual'
                      ? '✅ Enviado (CCO)'
                      : (h.status === 'sent' ? '✅ Enviado' : '📋 Guardado / HTML');
                    return `
                      <tr>
                        <td style="font-weight:600;color:#0f172a;">${esc(h.subject || '(Sin asunto)')}</td>
                        <td>${esc(h.recipientRole || 'Todos')}</td>
                        <td><span class="nl-pill nl-pill--ok">${h.recipientCount || 0}</span></td>
                        <td style="font-size:0.84rem;color:#64748b;">${dt}</td>
                        <td>
                          <span class="nl-pill ${isLive ? 'nl-pill--ok' : 'nl-pill--warn'}">
                            ${statusBadgeText}
                          </span>
                        </td>
                        <td>
                          <div style="display:flex;gap:6px;flex-wrap:wrap;">
                            ${h.html ? `<button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.previewHistoryItem('${esc(h.id)}')">👁️ Ver</button>` : ''}
                            ${h.docState ? `<button type="button" class="btn btn-outline btn-xs" onclick="App.views.newsletter.duplicateHistoryToStudio('${esc(h.id)}')">♻️ Duplicar</button>` : ''}
                          </div>
                        </td>
                      </tr>
                    `;
                  }).join('')}
                </tbody>
              </table>
            </div>`
        }
      </div>
    `;
  }

  async function updateCadenceFrequency(idx, val) {
    const days = Math.max(1, Math.min(180, parseInt(val, 10) || 15));
    if (!allCadences[idx]) return;
    allCadences[idx].frequencyDays = days;
    try {
      await App.auth.saveNewsletterCadences(allCadences);
      App.utils.showToast(`📅 Frecuencia actualizada a cada ${days} días.`, 'success');
      renderCampaignsView();
    } catch (err) {
      App.utils.showToast('Error guardando frecuencia: ' + err.message, 'error');
    }
  }

  function launchStudioFromCadence(cadKey) {
    applyPresetSegment(cadKey);
    App.router.navigateTo('newsletter/studio');
  }

  function openDraftInStudio(draftId) {
    const d = allDrafts.find(x => x.id === draftId);
    if (!d || !d.docState) return;
    docState = JSON.parse(JSON.stringify(d.docState));
    currentDraftId = d.id;
    if (d.cadenceKey) applyPresetSegment(d.cadenceKey);
    App.router.navigateTo('newsletter/studio');
  }

  async function removeDraft(draftId) {
    if (!window.confirm('¿Eliminar este borrador?')) return;
    await App.auth.deleteNewsletterDraft(draftId);
    allDrafts = allDrafts.filter(d => d.id !== draftId);
    renderCampaignsView();
    App.utils.showToast('🗑️ Borrador eliminado.', 'info');
  }

  function previewHistoryItem(historyId) {
    const item = allHistory.find(x => x.id === historyId);
    if (!item || !item.html) return;
    const modal = document.getElementById('modal');
    const overlay = document.getElementById('modal-overlay');
    if (!modal || !overlay) return;
    modal.innerHTML = `
      <div style="padding:20px;max-width:720px;width:92vw;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
          <h3 style="margin:0;">👁️ ${esc(item.subject)}</h3>
          <button type="button" class="btn btn-outline btn-xs" onclick="document.getElementById('modal-overlay').classList.remove('active')">✕ Cerrar</button>
        </div>
        <iframe style="width:100%;height:70vh;border:1px solid #e2e8f0;border-radius:10px;background:#eef3f8;" id="nl-history-preview-frame"></iframe>
      </div>
    `;
    overlay.classList.add('active');
    const frame = document.getElementById('nl-history-preview-frame');
    if (frame) frame.srcdoc = item.html;
  }

  function duplicateHistoryToStudio(historyId) {
    const item = allHistory.find(x => x.id === historyId);
    if (!item || !item.docState) return;
    docState = JSON.parse(JSON.stringify(item.docState));
    currentDraftId = null;
    if (item.cadenceKey) applyPresetSegment(item.cadenceKey);
    App.router.navigateTo('newsletter/studio');
    App.utils.showToast('♻️ Diseño cargado en el Estudio listo para adaptar.', 'success');
  }

  /* ---- Public API ---- */
  return {
    initDatabase,
    initStudio,
    initCampaigns,
    setDbFilter,
    resetDbFilters,
    toggleSubscription,
    copyFilteredEmails,
    exportFilteredExcel,
    launchStudioFromFiltered,
    changeQuickSegment,
    fillAiPrompt,
    generateWithAI,
    updateDocField,
    selectHeroPhoto,
    addBlock,
    updateBlock,
    updateStatItem,
    moveBlock,
    removeBlock,
    setPreviewMode,
    setStudioTab,
    selectMainIllustration,
    applyStarterTemplate,
    saveDraft,
    copyNewsletterDesign,
    copySubjectText,
    copyBccEmails,
    openManualSendModal,
    markAsManuallySent,
    copyNewsletterHtml,
    downloadNewsletterHtml,
    sendCurrentNewsletter,
    updateCadenceFrequency,
    launchStudioFromCadence,
    openDraftInStudio,
    removeDraft,
    previewHistoryItem,
    duplicateHistoryToStudio
  };
})();

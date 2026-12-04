/* ============================================================
   RE/MAX Inmomás — Admin Notification Emails
   Sends alerts to spainconnection0@gmail.com via EmailJS.

   --- HOW TO ACTIVATE ---
   1. Create a free account at https://www.emailjs.com
      (200 emails/month free — no backend needed)
   2. Click "Add New Service" → connect your Gmail or Outlook
      → note the SERVICE ID (e.g. "service_abc123")
   3. Click "Email Templates" → "Create New Template"
      → Crea TRES templates (ver abajo las variables a usar):
        • template_new_registration  → para nuevos registros (Llega al Admin)
        • template_status_update     → para cambios de estado (Llega al Admin)
        • template_user_approved     → para cuando se aprueba al usuario (Llega al Usuario)
      → anota cada TEMPLATE ID
   4. Go to Account → General → copy your PUBLIC KEY
   5. Reemplaza los cinco valores TODO abajo con tus IDs reales.
      El resto del código está listo y funcionará inmediatamente.

   --- TEMPLATE VARIABLES ---

   Template "template_new_registration": (Para el Admin)
     Subject: 🔔 Nuevo registro: {{user_type}} — {{user_name}}
     Body:
       Hola Maia,
       Se ha registrado un nuevo {{user_type}} en el portal:
       • Nombre:   {{user_name}}
       • Email:    {{user_email}}
       • País:     {{user_country}}
       • Agencia:  {{user_agency}}
       • Teléfono: {{user_phone}}
       • Fecha:    {{registered_at}}
       • Fuente:   {{source}}
       → Accede al panel para aprobar:
         {{admin_url}}
       — Sistema RE/MAX Inmomás International

   Template "template_status_update": (Para el Admin)
     Subject: ✅ Usuario {{new_status}}: {{user_name}}
     Body:
       Hola Maia,
       El estado de un usuario ha sido actualizado:
       • Nombre:       {{user_name}}
       • Email:        {{user_email}}
       • Rol:          {{user_role}}
       • Nuevo estado: {{new_status}}
       • Fecha:        {{updated_at}}
       → Accede al panel de administración:
         {{admin_url}}
       — Sistema RE/MAX Inmomás International

   Template "template_user_approved": (Para el Usuario)
     Subject: ¡Felicidades! Tu cuenta ha sido aprobada 🎉
     Body:
       Hola {{user_name}},
       ¡Nos complace informarte que tu cuenta en el portal de RE/MAX Inmomás ha sido aprobada!
       Ya puedes iniciar sesión y acceder a todos los recursos, guías y acuerdos de referidos.
       
       → Inicia sesión aquí:
         {{login_url}}
       
       ¡Bienvenido/a al equipo!
       — Sistema RE/MAX Inmomás International
   ============================================================ */

(function () {
  // ── EmailJS Credentials ────────────────────────────────────────────────────
  // TODO: Reemplaza estos valores con tus credenciales reales de EmailJS.
  const EMAILJS_PUBLIC_KEY        = 'JTCb2ReY646jaDW4r';     // Listo! (Sacado de tu captura)
  const EMAILJS_SERVICE_ID        = 'service_j1ney1s';       // Listo!
  const EMAILJS_TEMPLATE_NEW_REG  = 'template_dr41flj';      // Listo! (Plantilla A)
  const EMAILJS_TEMPLATE_STATUS   = 'YOUR_TEMPLATE_STATUS';  // e.g. 'template_xyz456'
  const EMAILJS_TEMPLATE_USER_APPROVED = 'template_giaoa5e'; // Listo! (Plantilla C)
  // ── Admin Destination ─────────────────────────────────────────────────────
  const ADMIN_EMAIL  = 'spainconnection0@gmail.com';
  const ADMIN_EMAILS = ['spainconnection0@gmail.com', 'maia.honczaryk@remax.es'];
  const ADMIN_URL    = 'https://thespainconnection.com/app.html#admin/users';
  // ──────────────────────────────────────────────────────────────────────────

  function isReady() {
    return (
      typeof emailjs !== 'undefined' &&
      EMAILJS_PUBLIC_KEY       !== 'YOUR_PUBLIC_KEY' &&
      EMAILJS_SERVICE_ID       !== 'YOUR_SERVICE_ID'
    );
  }

  function getActiveTemplate(templateId) {
    if (templateId && !templateId.startsWith('YOUR_TEMPLATE')) {
      return templateId;
    }
    // Fallback to active template_dr41flj for reliable delivery
    return EMAILJS_TEMPLATE_NEW_REG;
  }

  function initEmailJS() {
    if (typeof emailjs !== 'undefined' && EMAILJS_PUBLIC_KEY !== 'YOUR_PUBLIC_KEY') {
      try { 
        if (typeof emailjs.init === 'function') {
          emailjs.init({ publicKey: EMAILJS_PUBLIC_KEY }); 
        }
      } catch (_) {}
    }
  }

  function fmtDate(iso) {
    try {
      return new Date(iso || Date.now()).toLocaleString('es-ES', {
        day: '2-digit', month: '2-digit', year: 'numeric',
        hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Madrid'
      });
    } catch (_) { return iso || new Date().toISOString(); }
  }

  function roleLabel(role) {
    const map = {
      embajador: 'Embajador',
      broker: 'Broker', realtor: 'Realtor',
      agent_inmomas: 'Agente Inmomás', admin: 'Administrador',
      colaborador: 'Colaborador', client: 'Cliente / Comprador'
    };
    return map[role] || role || '—';
  }

  function statusLabel(status) {
    const map = { active: 'Aprobado ✅', pending: 'Pendiente ⏳', rejected: 'Rechazado ❌' };
    return map[status] || status || '—';
  }

  let lastSendTimestamp = 0;

  function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
  }

  async function sendEmail(templateId, params, toEmail = ADMIN_EMAIL) {
    initEmailJS();
    const effectiveTemplate = getActiveTemplate(templateId);
    if (!isReady() || !effectiveTemplate) {
      console.info(
        '[Notifications] EmailJS no configurado o no detectado para este template — notificación simulada.\n' +
        'Se hubiese enviado a:', toEmail, ' con template:', templateId, ' y params:', params
      );
      return;
    }

    // Respect EmailJS 1 request/sec rate limit across consecutive sends
    const now = Date.now();
    const elapsed = now - lastSendTimestamp;
    if (lastSendTimestamp > 0 && elapsed < 1150) {
      await sleep(1150 - elapsed);
    }

    const payload = {
      ...params,
      to_email: toEmail,
      email: toEmail,
      recipient_email: toEmail,
      user_email: params.user_email || toEmail,
      to_name: params.user_name || '',
      name: 'The Spain Connection — RE/MAX Inmomás',
      admin_email: ADMIN_EMAIL
    };

    try {
      lastSendTimestamp = Date.now();
      await emailjs.send(EMAILJS_SERVICE_ID, effectiveTemplate, payload, EMAILJS_PUBLIC_KEY);
      console.info('[Notifications] Email enviado a', toEmail, '— template:', effectiveTemplate);
    } catch (err) {
      console.warn('[Notifications] Primer intento falló para', toEmail, '— reintentando en 1.3s:', err);
      try {
        await sleep(1300);
        lastSendTimestamp = Date.now();
        await emailjs.send(EMAILJS_SERVICE_ID, effectiveTemplate, payload, EMAILJS_PUBLIC_KEY);
        console.info('[Notifications] Email enviado en reintento a', toEmail, '— template:', effectiveTemplate);
      } catch (retryErr) {
        console.warn('[Notifications] Error al enviar email a', toEmail, ':', retryErr);
      }
    }
  }

  // ── Public API ─────────────────────────────────────────────────────────────

  async function onNewUserRegistration(user) {
    const name = `${user.firstName || ''} ${user.lastName || ''}`.trim() || user.email;
    const emailData = {
      user_type:     roleLabel(user.role),
      user_name:     name,
      user_email:    user.email || '—',
      user_country:  user.country || user.currentLocation || '—',
      user_agency:   user.agencyName || user.objective || '—',
      user_phone:    user.phone || '—',
      registered_at: fmtDate(user.createdAt),
      source:        user.source || '—',
      admin_url:     ADMIN_URL
    };
    const targetList = Array.isArray(ADMIN_EMAILS) && ADMIN_EMAILS.length ? ADMIN_EMAILS : [ADMIN_EMAIL];
    for (const target of targetList) {
      await sendEmail(EMAILJS_TEMPLATE_NEW_REG, emailData, target);
    }
  }

  async function onNewReferredCollaborator(newUser, referrerAgent) {
    const isEmbajadorReferrer = Boolean(referrerAgent && String(referrerAgent.role || '').toLowerCase() === 'embajador');
    const isEndClient = String(newUser.role || '').toLowerCase() === 'client';
    const clientFullName = `${newUser.firstName || ''} ${newUser.lastName || ''}`.trim();
    const newUserName = (isEmbajadorReferrer && isEndClient)
      ? (clientFullName || 'Cliente Referido')
      : (clientFullName || newUser.email);
    
    // Si el agente no tiene correo (improbable), no enviamos
    if (!referrerAgent || !referrerAgent.email) return;

    // Evitar duplicar si el referente ya está en ADMIN_EMAILS
    if (ADMIN_EMAILS.includes(referrerAgent.email.toLowerCase().trim())) return;

    // Reutilizamos la plantilla de administrador para la alerta del agente (protegiendo PII si es Embajador + Cliente final)
    await sendEmail(EMAILJS_TEMPLATE_NEW_REG, {
      user_type:     roleLabel(newUser.role),
      user_name:     newUserName,
      user_email:    (isEmbajadorReferrer && isEndClient) ? 'Protegido por privacidad (RE/MAX Inmomás)' : (newUser.email || '—'),
      user_country:  newUser.country || newUser.currentLocation || '—',
      user_agency:   newUser.agencyName || newUser.objective || '—',
      user_phone:    (isEmbajadorReferrer && isEndClient) ? 'Protegido' : (newUser.phone || '—'),
      registered_at: fmtDate(newUser.createdAt),
      source:        newUser.source || '—',
      admin_url:     isEmbajadorReferrer
        ? 'https://thespainconnection.com/app.html#embajador/clients'
        : 'https://thespainconnection.com/app.html#agent/clients'
    }, referrerAgent.email);
  }

  async function onNewDossierLead(lead) {
    const name = `${lead.firstName || ''} ${lead.lastName || ''}`.trim() || lead.email;
    const emailData = {
      user_type:     "Lead — Buyer's Guide",
      user_name:     name,
      user_email:    lead.email || '—',
      user_country:  lead.country || '—',
      user_agency:   '—',
      user_phone:    lead.phone || '—',
      registered_at: fmtDate(lead.createdAt),
      source:        lead.source || 'Dossier Download',
      admin_url:     ADMIN_URL
    };
    const targetList = Array.isArray(ADMIN_EMAILS) && ADMIN_EMAILS.length ? ADMIN_EMAILS : [ADMIN_EMAIL];
    for (const target of targetList) {
      await sendEmail(EMAILJS_TEMPLATE_NEW_REG, emailData, target);
    }
  }

  async function onNewWebinarRegistration(reg, agentEmail = null, agentRole = null) {
    const name = `${reg.firstName || ''} ${reg.lastName || ''}`.trim() || reg.email;
    const emailData = {
      user_type:     `Registro Webinar (${reg.webinarType || 'VIP'})`,
      user_name:     name,
      user_email:    reg.email || '—',
      user_country:  reg.country || '—',
      user_agency:   reg.agency || reg.agencyName || reg.company || '—',
      user_phone:    reg.phone || '—',
      registered_at: fmtDate(reg.createdAt),
      source:        reg.howHeard || reg.source || 'Webinar',
      admin_url:     'https://thespainconnection.com/app.html#admin/webinar'
    };

    // 1. If referred, send a copy to the agent/realtor FIRST (unless already in ADMIN_EMAILS)
    const targetList = Array.isArray(ADMIN_EMAILS) && ADMIN_EMAILS.length ? ADMIN_EMAILS : [ADMIN_EMAIL];
    if (agentEmail && !targetList.includes(agentEmail.toLowerCase().trim())) {
      const isEmbajador = String(agentRole || reg.agentReferrerRole || '').toLowerCase() === 'embajador' ||
        String(reg.referralCode || '').toUpperCase().startsWith('EMB-');
      const isB2C = String(reg.webinarType || '').toLowerCase() === 'b2c' ||
        String(reg.contactType || reg.role || '').toLowerCase() === 'client';
      const regFullName = `${reg.firstName || ''} ${reg.lastName || ''}`.trim();
      const partnerPayload = (isEmbajador && isB2C)
        ? {
            ...emailData,
            user_name: regFullName || 'Cliente Inscrito B2C',
            user_email: 'Protegido por privacidad (RE/MAX Inmomás)',
            user_phone: 'Protegido',
            admin_url: 'https://thespainconnection.com/app.html#embajador/webinar'
          }
        : emailData;
      await sendEmail(EMAILJS_TEMPLATE_NEW_REG, partnerPayload, agentEmail.trim());
    }

    // 2. Send to all Admin emails (1st: The Spain Connection, 2nd: Maia)
    for (const target of targetList) {
      await sendEmail(EMAILJS_TEMPLATE_NEW_REG, emailData, target);
    }
  }

  async function onUserStatusChange(user, newStatus) {
    const name = `${user.firstName || ''} ${user.lastName || ''}`.trim() || user.email;
    const userEmail = (user.email || '').trim();

    // 1. PRIORIDAD: Si el usuario ha sido aprobado ('active'), enviarle correo al Realtor/Usuario PRIMERO
    if (newStatus === 'active' && userEmail) {
      await sendEmail(EMAILJS_TEMPLATE_USER_APPROVED, {
        user_name:  name,
        user_email: userEmail,
        login_url:  'https://thespainconnection.com/index.html#login'
      }, userEmail);
    }

    // 2. Notificar a los Admins (2º: The Spain Connection, 3º: Maia)
    for (const targetEmail of ADMIN_EMAILS) {
      await sendEmail(EMAILJS_TEMPLATE_STATUS, {
        user_type:     `Cambio Estado Usuario (${statusLabel(newStatus)})`,
        user_name:     name,
        user_email:    user.email || '—',
        user_role:     roleLabel(user.role),
        user_country:  user.country || '—',
        user_agency:   user.agencyName || '—',
        user_phone:    user.phone || '—',
        new_status:    statusLabel(newStatus),
        source:        `Estado actualizado a: ${newStatus}`,
        registered_at: fmtDate(new Date().toISOString()),
        updated_at:    fmtDate(new Date().toISOString()),
        admin_url:     ADMIN_URL
      }, targetEmail);
    }
  }

  async function onAdminChangeRequested({ requester, action, details, date }) {
    for (const targetEmail of ADMIN_EMAILS) {
      await sendEmail(EMAILJS_TEMPLATE_STATUS, {
        user_type:   'Solicitud Aprobación Admin',
        user_name:   requester || 'The Spain Connection',
        user_email:  targetEmail,
        user_role:   'Admin Solicitante',
        user_country:'España',
        user_agency: 'RE/MAX Inmomás',
        user_phone:  '—',
        new_status:  `Solicitud: ${action} — ${details || ''}`,
        source:      `ACCIÓN: ${action} | DETALLES: ${details || ''}`,
        registered_at: fmtDate(date || new Date().toISOString()),
        admin_url:   ADMIN_URL
      }, targetEmail);
    }
  }

  async function onNewSurveyFeedback(data) {
    const stars = '⭐'.repeat(data.rating || 5);
    const hasClientsText = (data.has_clients === 'Yes' || data.has_clients === '🔥 Sí') 
      ? `🔥 SÍ (Plazo: ${data.client_timeframe || 'No especificado'})` 
      : (data.has_clients || 'No');
      
    const emailData = {
      user_type:     `Encuesta Webinar (${stars} - ${data.rating}/5)`,
      user_name:     data.name || 'Anónimo',
      user_email:    data.email || '—',
      user_country:  data.location_or_agency || '—',
      user_agency:   `Clientes: ${hasClientsText}`,
      user_phone:    data.phone || '—',
      registered_at: fmtDate(data.submitted_at || new Date().toISOString()),
      source:        `Utilidad: ${data.usefulness || '—'} | Notas: ${data.comments || 'Sin comentarios'}`,
      admin_url:     'https://proyecto-internacional.vercel.app/app.html#admin/webinar'
    };

    const targetList = Array.isArray(ADMIN_EMAILS) && ADMIN_EMAILS.length ? ADMIN_EMAILS : [ADMIN_EMAIL];
    for (const target of targetList) {
      await sendEmail(EMAILJS_TEMPLATE_NEW_REG, emailData, target);
    }
  }

  async function onContractDataSubmitted(user, contractData) {
    const name = `${user.firstName || ''} ${user.lastName || ''}`.trim() || user.email;
    const summarySource = `Tax ID: ${contractData.taxId || '—'} | Banco: ${contractData.bankName || '—'} | Cuenta/IBAN: ${contractData.bankAccountNumber || '—'} | SWIFT/ABA: ${contractData.bankSwiftRouting || '—'} | Dir: ${contractData.fiscalAddress || '—'}`;
    const emailData = {
      user_type:     `📋 Datos Fiscales/Bancarios para Contrato (${roleLabel(user.role)})`,
      user_name:     name,
      user_email:    user.email || contractData.brokerEmail || '—',
      user_country:  contractData.country || user.country || '—',
      user_agency:   `${contractData.companyLegalName || user.agencyName || '—'} (Broker: ${contractData.brokerFullName || name})`,
      user_phone:    contractData.brokerPhone || user.phone || '—',
      registered_at: fmtDate(contractData.submittedAt || new Date().toISOString()),
      source:        summarySource,
      admin_url:     'https://thespainconnection.com/app.html#admin/agreements'
    };

    const targetList = Array.isArray(ADMIN_EMAILS) && ADMIN_EMAILS.length ? ADMIN_EMAILS : [ADMIN_EMAIL];
    for (const target of targetList) {
      await sendEmail(EMAILJS_TEMPLATE_NEW_REG, emailData, target);
    }
  }

  async function onAgreementPartnerSigned(user, signatureRecord, extraRecipientEmail = null) {
    const sig = signatureRecord || {};
    const name = `${user.firstName || ''} ${user.lastName || ''}`.trim() || sig.signerName || user.email;
    const cd = user.contractCompanyData || {};
    const shortHash = sig.sha256 ? String(sig.sha256).slice(0, 16) : '—';
    const emailData = {
      user_type:     `✍️ Acuerdo Firmado Electrónicamente — Validar en 1 Clic (${roleLabel(user.role)})`,
      user_name:     name,
      user_email:    user.email || sig.signerEmail || '—',
      user_country:  cd.country || user.country || '—',
      user_agency:   `${cd.companyLegalName || user.agencyName || '—'} (Firmante: ${sig.signerName || name})`,
      user_phone:    cd.brokerPhone || user.phone || '—',
      registered_at: fmtDate(sig.signedAtUtc || new Date().toISOString()),
      source:        `Ref: ${sig.docRefCode || '—'} | IP: ${sig.ip || '—'} | SHA-256: ${shortHash}... | Listo para validar en 1 clic`,
      admin_url:     'https://thespainconnection.com/app.html#admin/agreements'
    };

    const baseList = Array.isArray(ADMIN_EMAILS) && ADMIN_EMAILS.length ? [...ADMIN_EMAILS] : [ADMIN_EMAIL];
    const normalizedSet = new Set(baseList.map(e => String(e || '').trim().toLowerCase()));
    const extraClean = String(extraRecipientEmail || '').trim();
    if (extraClean && !normalizedSet.has(extraClean.toLowerCase())) {
      baseList.push(extraClean);
    }
    for (const target of baseList) {
      await sendEmail(EMAILJS_TEMPLATE_NEW_REG, emailData, target);
    }
  }

  async function onAgreementValidated(user, signatureRecord) {
    const sig = signatureRecord || {};
    const name = `${user.firstName || ''} ${user.lastName || ''}`.trim() || sig.signerName || user.email;
    const partnerEmail = (user.email || sig.signerEmail || '').trim();
    const cd = user.contractCompanyData || {};

    if (partnerEmail) {
      await sendEmail(EMAILJS_TEMPLATE_USER_APPROVED, {
        user_name:  name,
        user_email: partnerEmail,
        login_url:  'https://thespainconnection.com/app.html#' + (user.role || 'broker') + '/documents'
      }, partnerEmail);
    }

    const emailData = {
      user_type:     `✅ Acuerdo Validado y Activo (${roleLabel(user.role)})`,
      user_name:     name,
      user_email:    partnerEmail || '—',
      user_country:  cd.country || user.country || '—',
      user_agency:   cd.companyLegalName || user.agencyName || '—',
      user_phone:    cd.brokerPhone || user.phone || '—',
      registered_at: fmtDate(sig.validatedAtUtc || new Date().toISOString()),
      source:        `Ref: ${sig.docRefCode || '—'} | Validado por: ${sig.validatedByName || 'Admin'} | Sello Corporativo Activo`,
      admin_url:     'https://thespainconnection.com/app.html#admin/agreements'
    };

    const targetList = Array.isArray(ADMIN_EMAILS) && ADMIN_EMAILS.length ? ADMIN_EMAILS : [ADMIN_EMAIL];
    for (const target of targetList) {
      await sendEmail(EMAILJS_TEMPLATE_NEW_REG, emailData, target);
    }
  }

  // ── Expose on App namespace ────────────────────────────────────────────────
  window.App = window.App || {};
  window.App.notifications = {
    onNewUserRegistration,
    onNewReferredCollaborator,
    onNewDossierLead,
    onNewWebinarRegistration,
    onUserStatusChange,
    onAdminChangeRequested,
    onNewSurveyFeedback,
    onContractDataSubmitted,
    onAgreementPartnerSigned,
    onAgreementValidated
  };
})();


/* ============================================================
   The Spain Connection — Newsletter Delivery Endpoint
   ============================================================
   Sends HTML newsletters via Resend (RESEND_API_KEY) in safe
   batches when configured in Vercel Environment Variables.
   If RESEND_API_KEY is not configured, responds cleanly with
   { ok: true, sent: false, mode: 'not_configured' } so the UI
   still archives the campaign and allows 1-click HTML export.
   ============================================================ */

export default async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('Content-Type', 'application/json; charset=utf-8');

  if (req.method !== 'POST') {
    res.statusCode = 405;
    res.end(JSON.stringify({ ok: false, error: 'Method not allowed' }));
    return;
  }

  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {});
    const {
      subject = '',
      html = '',
      text = '',
      recipients = [],
      senderName = 'The Spain Connection · RE/MAX Inmomás',
      replyTo = 'dailet.esposito@remax.es'
    } = body;

    const cleanRecipients = Array.from(new Set(
      (Array.isArray(recipients) ? recipients : [])
        .map(e => String(e || '').trim().toLowerCase())
        .filter(e => e.includes('@') && e.includes('.'))
    ));

    if (!subject || cleanRecipients.length === 0) {
      res.statusCode = 400;
      res.end(JSON.stringify({ ok: false, error: 'Subject and at least one valid recipient are required.' }));
      return;
    }

    const resendKey = process.env.RESEND_API_KEY || '';
    if (!resendKey) {
      res.statusCode = 200;
      res.end(JSON.stringify({
        ok: true,
        sent: false,
        mode: 'not_configured',
        provider: 'none',
        recipientCount: cleanRecipients.length,
        message: 'RESEND_API_KEY no configurada en Vercel. Campaña guardada en historial y HTML listo para exportar.'
      }));
      return;
    }

    const fromAddress = process.env.NEWSLETTER_FROM_EMAIL || `${senderName} <newsletter@thespainconnection.com>`;
    const batchSize = 50;
    let totalSent = 0;
    const errors = [];

    for (let i = 0; i < cleanRecipients.length; i += batchSize) {
      const chunk = cleanRecipients.slice(i, i + batchSize);
      const batchPayload = chunk.map(email => ({
        from: fromAddress,
        to: [email],
        reply_to: replyTo,
        subject,
        html: html || `<div style="font-family:Arial,sans-serif;line-height:1.6;">${String(text || '').replace(/\n/g, '<br>')}</div>`,
        text: text || subject
      }));

      const resp = await fetch('https://api.resend.com/emails/batch', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${resendKey}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(batchPayload)
      });

      if (resp.ok) {
        totalSent += chunk.length;
      } else {
        const errText = await resp.text().catch(() => '');
        errors.push(`Batch ${Math.floor(i / batchSize) + 1}: HTTP ${resp.status} ${errText.slice(0, 160)}`);
      }
    }

    res.statusCode = 200;
    res.end(JSON.stringify({
      ok: true,
      sent: totalSent > 0,
      mode: 'live',
      provider: 'resend',
      totalSent,
      totalRequested: cleanRecipients.length,
      errors
    }));
  } catch (err) {
    console.error('[api/newsletter-send] Error:', err);
    res.statusCode = 500;
    res.end(JSON.stringify({ ok: false, error: 'Internal server error while sending newsletter.' }));
  }
}

/* ============================================
   The Spain Connection — Electronic Signature Audit Metadata
   ============================================
   Returns authoritative UTC server timestamp, client IP,
   Vercel geo headers, and User-Agent for electronic signature
   audit certificates without caching.
   ============================================ */

export default function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0');
  res.setHeader('Pragma', 'no-cache');
  res.setHeader('Content-Type', 'application/json; charset=utf-8');

  const headers = (req && req.headers) || {};
  const xff = headers['x-forwarded-for'];
  let ip = '';
  if (typeof xff === 'string' && xff.trim()) {
    ip = xff.split(',')[0].trim();
  } else if (Array.isArray(xff) && xff.length > 0) {
    ip = String(xff[0]).split(',')[0].trim();
  } else if (headers['x-real-ip']) {
    ip = String(headers['x-real-ip']).trim();
  } else if (req && req.socket && req.socket.remoteAddress) {
    ip = String(req.socket.remoteAddress).trim();
  } else {
    ip = 'unknown';
  }

  let city = '';
  if (headers['x-vercel-ip-city']) {
    try {
      city = decodeURIComponent(String(headers['x-vercel-ip-city']));
    } catch (_) {
      city = String(headers['x-vercel-ip-city']);
    }
  }

  const payload = {
    serverTimestamp: new Date().toISOString(),
    ip,
    country: headers['x-vercel-ip-country'] ? String(headers['x-vercel-ip-country']) : '',
    city,
    userAgent: headers['user-agent'] ? String(headers['user-agent']) : ''
  };

  res.statusCode = 200;
  res.end(JSON.stringify(payload));
}

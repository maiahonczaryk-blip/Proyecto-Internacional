/* ============================================================
   The Spain Connection — AI Newsletter Generator Endpoint
   ============================================================
   Generates structured, brand-aligned newsletter JSON using
   Gemini (GEMINI_API_KEY) or OpenAI (OPENAI_API_KEY) if
   configured in Vercel Environment Variables.
   Falls back gracefully to { mode: 'local_fallback' } when no
   API key is set so the client-side Smart Editorial Engine
   takes over seamlessly.
   ============================================================ */

const ALLOWED_IMAGE_KEYS = [
  'alicante_premium', 'villa_luxury', 'mediterranean_terrace',
  'alicante_lifestyle', 'alicante_explanada', 'alicante_castle',
  'beach', 'newbuild', 'sunset_walk', 'investment', 'couple', 'keys'
];

const ALLOWED_ILLUSTRATION_KEYS = [
  'sun_waves', 'mediterranean_villa', 'golden_keys',
  'world_bridge', 'investment_growth', 'lifestyle_cheers', 'vip_calendar'
];

function buildSystemPrompt() {
  return `You are the senior editorial designer and copywriter for "The Spain Connection" — the International Division of RE/MAX Inmomás (Alicante & Elche, Costa Blanca, Spain; web: thespainconnection.com).

OFFICIAL KNOWLEDGE BASE — USE THESE REAL FACTS & OFFERINGS:
- Brand & Aesthetic: Mediterranean luxury, international trust, warmth, clarity. Palette: Sun Orange (#FE8933), Bright Wave Blue (#0A89F6), Deep Wave Blue (#0672C5), Slate (#4B5A70), Navy (#0B1E36).
- Core Location: Alicante & Costa Blanca (Playa de San Juan, Elche, Jávea, Moraira, Altea, Calpe, Santa Pola, Benidorm). 320+ days of sunshine/year, 15 min from Alicante-Elche International Airport, 40–60% lower cost of living vs major US/Canada metros, Top 7 global healthcare, Top 10 safest countries.
- What We Sell & Offer to International Buyers (B2C):
  1) Curated New-Build & Luxury Properties (villas, sea-view apartments, Energy Rating A, turnkey delivery) — featured in our "Dossier de Propiedades y Oportunidades" (ES/EN/FR).
  2) Official "Guía Completa para Comprar tu Casa en España" (Buyer's Guide PDF in ES/EN/EN-CA/FR).
  3) 360° Partner Ecosystem:
     • Fuster & Associates (Legal & Tax): bilingual lawyers for NIE, bank account, due diligence, contracts, notary & residency visas (Digital Nomad Visa, Non-Lucrative Visa).
     • UCI (Mortgages): non-resident financing up to 70% LTV at competitive European rates using US/Canadian/foreign tax returns.
     • Inmomás Holidays (Rental Management): tourist license, Airbnb/Booking full management, estimated 5%–8% net annual rental yield.
  4) VIP Property Tour (4–5 days in Alicante): airport pickup, curated viewings, legal & mortgage meetings, lifestyle immersion (>70% closing rate).
  5) Client Webinars ("Spain Unlocked").
- What We Offer to International Partners (B2B — "Beyond Borders"):
  • Comprehensive 5% buyer-side service fee in Spain.
  • Brokers (BRK): 25% gross Broker-to-Broker referral fee (e.g., €400k home → €5,000; €600k → €7,500; €1.2M → €15,000).
  • Direct Realtors / Agents (REA): 15% direct referral fee (or via their Broker at 25% office split), no Spanish license needed.
  • Collaborators (COL — lawyers, tax/visa/relocation advisors): 10% success fee for simple introduction.
  • Ambassadors (EMB — Umbrella Network): +15% additional override on their entire network's closings (without reducing Broker/Agent/Collaborator fees) and 25% on direct clients.
  • 24-month client protection, payout within 30 business days after notary, live portal tracking, and Marketing Lab (co-branded Buyer's Guides, New-Build Dossiers, and 1080p videos).

Return ONLY a valid JSON object (no markdown fences, no commentary) with this exact schema:
{
  "subject": "Compelling email subject line with 1 tasteful emoji",
  "preheader": "Short preview text (60-90 chars)",
  "eyebrow": "Short uppercase badge label (e.g. THE SPAIN CONNECTION · COSTA BLANCA)",
  "heroTitle": "Impactful main headline",
  "heroSubtitle": "Warm 1-2 sentence subtitle",
  "heroImageKey": one of ${JSON.stringify(ALLOWED_IMAGE_KEYS)},
  "greeting": "Personalized greeting (e.g. Hola {{nombre}}, / Hello {{nombre}},)",
  "intro": "2-3 sentence engaging opening paragraph tailored to the audience and urgency",
  "blocks": [
    // Include 3 to 5 visually varied blocks chosen from these types:
    // 1) { "type": "illustration", "illustrationKey": one of ${JSON.stringify(ALLOWED_ILLUSTRATION_KEYS)}, "title": "...", "text": "..." }
    // 2) { "type": "stats", "items": [{ "value": "320+", "label": "..." }, { "value": "70%", "label": "..." }, { "value": "5-8%", "label": "..." }] }
    // 3) { "type": "card", "imageKey": one of ${JSON.stringify(ALLOWED_IMAGE_KEYS)}, "badge": "...", "title": "...", "text": "...", "meta": "...", "ctaText": "...", "ctaUrl": "https://thespainconnection.com" }
    // 4) { "type": "text", "heading": "...", "body": "..." }
    // 5) { "type": "quote", "quote": "...", "author": "Equipo The Spain Connection · RE/MAX Inmomás" }
  ],
  "ctaText": "Action-oriented primary button label",
  "ctaUrl": "https://thespainconnection.com",
  "footerNote": "Short warm closing note before signature"
}

Always ground every claim in the Official Knowledge Base above, include at least ONE "illustration" block, ONE "stats" or "card" block, and write fluently in the requested language.`;
}

function extractJson(rawText) {
  if (!rawText) return null;
  let cleaned = String(rawText).trim();
  cleaned = cleaned.replace(/^```json\s*/i, '').replace(/^```\s*/i, '').replace(/\s*```$/i, '').trim();
  const firstBrace = cleaned.indexOf('{');
  const lastBrace = cleaned.lastIndexOf('}');
  if (firstBrace >= 0 && lastBrace > firstBrace) {
    cleaned = cleaned.slice(firstBrace, lastBrace + 1);
  }
  return JSON.parse(cleaned);
}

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
      prompt = '',
      audience = 'Todos los suscriptores',
      urgency = '',
      clientType = '',
      region = '',
      language = 'es',
      tone = 'editorial'
    } = body;

    const geminiKey = process.env.GEMINI_API_KEY || process.env.GOOGLE_GENERATIVE_AI_API_KEY || '';
    const openaiKey = process.env.OPENAI_API_KEY || '';

    if (!geminiKey && !openaiKey) {
      res.statusCode = 200;
      res.end(JSON.stringify({ ok: true, mode: 'local_fallback', reason: 'no_api_key' }));
      return;
    }

    const langNames = {
      es: 'Spanish (Español neutro/España)',
      en: 'English',
      fr: 'French (Français)',
      bilingual: 'Bilingual Spanish & English (concise sections in both ES and EN)'
    };

    const userPrompt = [
      `Target Audience: ${audience}`,
      urgency ? `Client Urgency/Temperature: ${urgency}` : '',
      clientType ? `Client Type: Tipo ${clientType}` : '',
      region ? `Origin Region/Market: ${region}` : '',
      `Language: ${langNames[language] || 'Spanish'}`,
      `Editorial Tone: ${tone}`,
      `Topic / Instructions from Dailet Espósito: ${prompt || 'Monthly update from The Spain Connection about Mediterranean lifestyle, new-build opportunities on the Costa Blanca, and personalized advisory.'}`
    ].filter(Boolean).join('\n');

    let parsed = null;
    let provider = '';

    if (geminiKey) {
      const model = process.env.GEMINI_MODEL || 'gemini-2.5-flash';
      const url = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(geminiKey)}`;
      const apiRes = await fetch(url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          systemInstruction: { parts: [{ text: buildSystemPrompt() }] },
          contents: [{ role: 'user', parts: [{ text: userPrompt }] }],
          generationConfig: {
            temperature: 0.75,
            responseMimeType: 'application/json'
          }
        })
      });
      if (apiRes.ok) {
        const data = await apiRes.json();
        const text = data?.candidates?.[0]?.content?.parts?.[0]?.text || '';
        parsed = extractJson(text);
        provider = 'gemini';
      }
    }

    if (!parsed && openaiKey) {
      const apiRes = await fetch('https://api.openai.com/v1/chat/completions', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${openaiKey}`
        },
        body: JSON.stringify({
          model: process.env.OPENAI_MODEL || 'gpt-4o-mini',
          temperature: 0.75,
          response_format: { type: 'json_object' },
          messages: [
            { role: 'system', content: buildSystemPrompt() },
            { role: 'user', content: userPrompt }
          ]
        })
      });
      if (apiRes.ok) {
        const data = await apiRes.json();
        const text = data?.choices?.[0]?.message?.content || '';
        parsed = extractJson(text);
        provider = 'openai';
      }
    }

    if (parsed && parsed.subject && parsed.heroTitle) {
      res.statusCode = 200;
      res.end(JSON.stringify({ ok: true, mode: 'ai', provider, newsletter: parsed }));
      return;
    }

    res.statusCode = 200;
    res.end(JSON.stringify({ ok: true, mode: 'local_fallback', reason: 'upstream_empty' }));
  } catch (err) {
    console.error('[api/newsletter-ai] Error:', err);
    res.statusCode = 200;
    res.end(JSON.stringify({ ok: true, mode: 'local_fallback', reason: 'error' }));
  }
}

/* ============================================================
   Synthique — Express Backend
   ============================================================ */
require('dotenv').config();
const express    = require('express');
const cors       = require('cors');
const nodemailer = require('nodemailer');
const rateLimit  = require('express-rate-limit');
const compression = require('compression');
const path       = require('path');
const fs         = require('fs');

const app  = express();
app.set('trust proxy', 1); // Railway sits behind a proxy: needed for correct IPs and rate limiting

// Escape user input before putting it in the notification email
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const PORT = process.env.PORT || 3000;

// ── Middleware ────────────────────────────────────────────────
app.use(cors({ origin: process.env.SITE_URL || '*' }));
app.use(express.json({ limit: '20kb' }));

// Basic security headers
app.use((req, res, next) => {
  res.set('X-Content-Type-Options', 'nosniff');
  res.set('Referrer-Policy', 'strict-origin-when-cross-origin');
  if (req.path === '/social/relay.html') res.set('Content-Security-Policy', "frame-ancestors https://www.linkedin.com");
  else res.set('X-Frame-Options', 'SAMEORIGIN');
  res.set('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
  res.set('Permissions-Policy', 'camera=(), microphone=(), geolocation=()');
  next();
});

// Redirect www and any non-canonical host to https://synthique.xyz (one URL per page for SEO)
app.use((req, res, next) => {
  const host = (req.headers.host || '').toLowerCase();
  if (host === 'www.synthique.xyz') return res.redirect(301, 'https://synthique.xyz' + req.originalUrl);
  next();
});

app.use(compression());
app.use(express.static(path.join(__dirname, 'public'), {
  extensions: ['html'],
  setHeaders: (res, filePath) => {
    if (/\.(png|jpe?g|svg|webp|ico)$/.test(filePath)) res.set('Cache-Control', 'public, max-age=604800');
    else if (/\.html$/.test(filePath)) res.set('Cache-Control', 'public, max-age=300');
  }
}));

// ── Gmail transporter ─────────────────────────────────────────
const transporter = nodemailer.createTransport({
  service: 'gmail',
  connectionTimeout: 10000,
  greetingTimeout: 10000,
  socketTimeout: 15000,
  auth: {
    user: process.env.EMAIL_USER,
    pass: process.env.EMAIL_PASS   // Gmail App Password (16 chars)
  }
});

// Verify SMTP connection on startup (non-blocking)
transporter.verify().then(() => {
  console.log('  ✓ Gmail SMTP ready');
}).catch(() => {
  console.warn('  ⚠  Gmail SMTP not configured — emails will be skipped (check .env)');
});

// ── Leads storage (JSON file fallback) ───────────────────────
const LEADS_FILE = path.join(__dirname, 'leads.json');
function saveLeadToFile(data) {
  let leads = [];
  if (fs.existsSync(LEADS_FILE)) {
    try { leads = JSON.parse(fs.readFileSync(LEADS_FILE, 'utf8')); } catch {}
  }
  leads.push(data);
  fs.writeFileSync(LEADS_FILE, JSON.stringify(leads, null, 2));
}

// ── Rate limiter — 8 submissions / IP / 15 min ───────────────
const contactLimiter = rateLimit({
  windowMs : 15 * 60 * 1000,
  max      : 8,
  message  : { success: false, error: 'Too many requests. Please try again in 15 minutes.' }
});

// ── POST /api/contact ─────────────────────────────────────────
app.post('/api/contact', contactLimiter, async (req, res) => {
  const { name, email, company, interest, budget, timeline, message } = req.body;

  // Validation
  if (!name?.trim() || !email?.trim() || !interest?.trim() || !message?.trim()) {
    return res.status(400).json({ success: false, error: 'name, email, interest and message are required.' });
  }
  if (String(message).length > 5000 || String(name).length > 200) {
    return res.status(400).json({ success: false, error: 'Message too long.' });
  }
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return res.status(400).json({ success: false, error: 'Invalid email address.' });
  }

  const lead = {
    id        : `SYN-${Date.now()}`,
    timestamp : new Date().toISOString(),
    name      : name.trim(),
    email     : email.trim().toLowerCase(),
    company   : company?.trim() || '—',
    interest  : interest.trim(),
    budget    : budget || '—',
    timeline  : timeline || '—',
    message   : message.trim(),
    ip        : req.ip
  };

  // 1) Save to leads.json
  try { saveLeadToFile(lead); } catch (e) { console.error('leads.json write error:', e.message); }

  // 2) Send email notification
  const htmlBody = `
    <div style="font-family:sans-serif;max-width:600px;margin:auto;background:#06060E;color:#EEEEF8;padding:32px;border-radius:12px;">
      <h2 style="color:#9D5CFF;margin-bottom:4px;">New Synthique Lead</h2>
      <p style="color:#8886A8;margin-top:0;">Ref: ${lead.id}</p>
      <table style="width:100%;border-collapse:collapse;margin-top:16px;">
        ${Object.entries({ Name: lead.name, Email: lead.email, Company: lead.company,
            Interest: lead.interest, Budget: lead.budget, Timeline: lead.timeline })
          .map(([k,v]) => `
            <tr style="border-bottom:1px solid #18183A;">
              <td style="padding:10px 0;color:#8886A8;width:120px;">${k}</td>
              <td style="padding:10px 0;font-weight:600;">${esc(v)}</td>
            </tr>`).join('')}
      </table>
      <div style="margin-top:20px;padding:16px;background:#0F0F1E;border-radius:8px;border-left:3px solid #7C3AED;">
        <p style="color:#8886A8;margin:0 0 6px;">Message</p>
        <p style="margin:0;">${esc(lead.message).replace(/\n/g,'<br>')}</p>
      </div>
      <p style="color:#3A3860;font-size:12px;margin-top:24px;">Synthique · synthique.xyz · Casablanca, Morocco</p>
    </div>`;

  // Relay the lead by email through FormSubmit (no SMTP password needed).
  // The first submission sends an activation email to LEAD_EMAIL; click "Activate" once.
  const LEAD_EMAIL = process.env.LEAD_EMAIL || 'hello@synthique.xyz';
  fetch(`https://formsubmit.co/ajax/${encodeURIComponent(LEAD_EMAIL)}`, {
    method : 'POST',
    headers: { 'Content-Type': 'application/json', 'Accept': 'application/json',
               'Origin': process.env.SITE_URL || 'https://synthique.xyz', 'Referer': (process.env.SITE_URL || 'https://synthique.xyz') + '/' },
    body   : JSON.stringify({
      _subject : `[Synthique] New inquiry: ${lead.interest} — ${lead.name}`.slice(0, 200),
      _replyto : lead.email,
      _template: 'table',
      _captcha : 'false',
      Reference: lead.id,
      Name     : lead.name,
      Email    : lead.email,
      Company  : lead.company,
      Interest : lead.interest,
      Message  : lead.message
    }),
    signal: AbortSignal.timeout(15000)
  })
    .then(r => r.json().catch(() => ({})))
    .then(j => console.log(`✓ FormSubmit relay for ${lead.id}: ${JSON.stringify(j).slice(0, 200)}`))
    .catch(e => console.warn(`⚠  FormSubmit relay failed for ${lead.id}: ${e.message}`));

  // Optional: Gmail SMTP as well, only when an app password is configured
  if (process.env.EMAIL_USER && process.env.EMAIL_PASS) transporter.sendMail({
      from    : `"Synthique Website" <${process.env.EMAIL_USER}>`,
      to      : process.env.EMAIL_TO || 'achraf-berrihi@hotmail.com',
      subject : `[Synthique] New inquiry: ${lead.interest} — ${lead.name}`.replace(/[\r\n]/g, ' ').slice(0, 200),
      replyTo : lead.email,
      html    : htmlBody
    })
    .then(() => console.log(`✓ Email sent for lead ${lead.id}`))
    .catch((e) => console.warn(`⚠  Email not sent (${e.message}) — lead saved to leads.json`));

  console.log(`✓ Lead saved: ${lead.id} | ${lead.name} | ${lead.interest}`);
  res.json({ success: true, message: "Thank you! We'll respond within 24 hours.", ref: lead.id });
});

// ── GET /api/health ───────────────────────────────────────────
app.get('/api/health', (req, res) => {
  res.json({ status: 'ok', uptime: Math.round(process.uptime()), ts: new Date().toISOString() });
});

// ── SPA fallback ──────────────────────────────────────────────
// Unknown URLs get a real 404 (avoids soft-404 / duplicate-content issues in Google)
app.use((req, res) => res.status(404).sendFile(path.join(__dirname, 'public', '404.html')));

const server = app.listen(PORT, () => {
  console.log(`\n  🚀 Synthique running → http://localhost:${PORT}\n`);
});

// Social image relay over WebSocket (lets the LinkedIn composer pull our post images).
// Read-only: it only sends the public files in public/social/*.jpg, only to linkedin.com pages.
const { WebSocketServer } = require('ws');
const wss = new WebSocketServer({ noServer: true });
server.on('upgrade', (req, socket, head) => {
  const origin = req.headers.origin || '';
  if (!req.url.startsWith('/social-ws') || !/^https:\/\/([a-z0-9-]+\.)?linkedin\.com$/.test(origin)) { socket.destroy(); return; }
  wss.handleUpgrade(req, socket, head, ws => {
    const fs = require('fs');
    const dir = path.join(__dirname, 'public', 'social');
    for (const f of fs.readdirSync(dir).filter(n => /\.jpg$/.test(n)).sort()) {
      ws.send(JSON.stringify({ name: f }));
      ws.send(fs.readFileSync(path.join(dir, f)));
    }
    ws.send(JSON.stringify({ done: true }));
    setTimeout(() => ws.close(), 1000);
  });
});

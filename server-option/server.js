// SearchJob pilot site: serves the static pages and handles the application form.
// Submissions and CVs are stored on the DATA_DIR volume, never on a public URL.
// Optional email via Resend (RESEND_API_KEY). Admin list at /admin?key=ADMIN_KEY.
import express from 'express';
import multer from 'multer';
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';

const PORT = process.env.PORT || 3000;
const DATA = process.env.DATA_DIR || '/data';
const SITE = path.join(process.cwd(), 'site');
const ADMIN_KEY = process.env.ADMIN_KEY || '';
const OWNER_EMAIL = process.env.OWNER_EMAIL || '';
const FROM_EMAIL = process.env.FROM_EMAIL || 'SearchJob <onboarding@resend.dev>';
const RESEND = process.env.RESEND_API_KEY || '';
const BRAND = process.env.BRAND || 'SearchJob';

for (const d of ['applications', 'cv']) fs.mkdirSync(path.join(DATA, d), { recursive: true });
const app = express();
app.set('trust proxy', 1);
app.disable('x-powered-by');
app.use((req, res, next) => { res.set({ 'X-Frame-Options': 'DENY', 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'strict-origin-when-cross-origin' }); next(); });

const upload = multer({
  storage: multer.diskStorage({ destination: path.join(DATA, 'cv'), filename: (req, file, cb) => { req.appId = crypto.randomBytes(8).toString('hex'); cb(null, req.appId + path.extname(file.originalname).toLowerCase()); } }),
  limits: { fileSize: 5 * 1024 * 1024, files: 1 },
  fileFilter: (req, file, cb) => cb(null, /\.(pdf|docx)$/i.test(file.originalname)),
});

async function sendEmail(to, subject, text) {
  if (!RESEND || !to) return false;
  const r = await fetch('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: `Bearer ${RESEND}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ from: FROM_EMAIL, to: [to], subject, text }) });
  return r.ok;
}

app.post('/apply', (req, res) => {
  upload.single('cv')(req, res, async err => {
    if (err) return res.status(400).send(err.code === 'LIMIT_FILE_SIZE' ? 'CV must be under 5 MB.' : 'Upload failed. Please go back and try again.');
    const b = req.body || {};
    if (b['company-website']) { if (req.file) fs.unlink(req.file.path, () => {}); return res.redirect(303, '/thank-you.html'); } // honeypot: pretend it worked, keep nothing
    if (!b.name || !b.email || !req.file) return res.status(400).send('Name, email and CV are required.');
    const id = req.appId || crypto.randomBytes(8).toString('hex');
    const record = { id, received_at: new Date().toISOString(), status: 'new', ip: req.ip, cv_file: req.file.filename, ...b };
    delete record['company-website'];
    fs.writeFileSync(path.join(DATA, 'applications', id + '.json'), JSON.stringify(record, null, 2));
    const first = String(b.name).trim().split(' ')[0];
    sendEmail(b.email, "We've received your application", `Hi ${first}, thanks for applying to the pilot. We'll review your details and let you know whether we can help. You haven't been charged. Please don't send passwords or ID documents by email.\n\n${BRAND}`).catch(() => {});
    sendEmail(OWNER_EMAIL, `New pilot application: ${b.name}`, Object.entries(record).map(([k, v]) => `${k}: ${v}`).join('\n') + `\n\nCV: ${req.protocol}://${req.get('host')}/admin/cv/${id}?key=${ADMIN_KEY}`).catch(() => {});
    res.redirect(303, '/thank-you.html');
  });
});

const guard = (req, res, next) => (ADMIN_KEY && req.query.key === ADMIN_KEY) ? next() : res.status(401).send('Set ADMIN_KEY and pass ?key=');
app.get('/admin', guard, (req, res) => {
  const rows = fs.readdirSync(path.join(DATA, 'applications')).filter(f => f.endsWith('.json')).map(f => JSON.parse(fs.readFileSync(path.join(DATA, 'applications', f), 'utf8'))).sort((a, b) => b.received_at.localeCompare(a.received_at));
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  res.send(`<!doctype html><meta charset=utf-8><title>Applications</title><style>body{font-family:system-ui;padding:24px;color:#1C2321}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid #ddd;padding:8px;text-align:left;vertical-align:top}th{background:#F2F0E9}a{color:#17443A}</style><h1>${rows.length} applications</h1><table><tr><th>Received</th><th>Name</th><th>Email</th><th>Country</th><th>Field</th><th>Roles</th><th>Mode / radius</th><th>Hardest part</th><th>CV</th></tr>${rows.map(r => `<tr><td>${esc(r.received_at.slice(0, 16).replace('T', ' '))}</td><td>${esc(r.name)}</td><td>${esc(r.email)}</td><td>${esc(r.country)}</td><td>${esc(r.field)}</td><td>${esc(r.target_roles)}</td><td>${esc(r.work_mode)} / ${esc(r.home_city)} ${esc(r.radius_km)} km</td><td>${esc(r.hardest_part)}</td><td><a href="/admin/cv/${r.id}?key=${esc(req.query.key)}">download</a> · <a href="/admin/json/${r.id}?key=${esc(req.query.key)}">all fields</a></td></tr>`).join('')}</table>`);
});
app.get('/admin/json/:id', guard, (req, res) => { const f = path.join(DATA, 'applications', req.params.id.replace(/[^a-f0-9]/g, '') + '.json'); fs.existsSync(f) ? res.type('json').send(fs.readFileSync(f)) : res.sendStatus(404); });
app.get('/admin/cv/:id', guard, (req, res) => { const id = req.params.id.replace(/[^a-f0-9]/g, ''); const f = fs.readdirSync(path.join(DATA, 'cv')).find(x => x.startsWith(id + '.')); f ? res.download(path.join(DATA, 'cv', f)) : res.sendStatus(404); });
app.delete('/admin/:id', guard, (req, res) => { const id = req.params.id.replace(/[^a-f0-9]/g, ''); for (const d of ['applications', 'cv']) fs.readdirSync(path.join(DATA, d)).filter(x => x.startsWith(id + '.')).forEach(x => fs.unlinkSync(path.join(DATA, d, x))); res.sendStatus(204); });

app.get('/health', (req, res) => res.send('ok'));
app.use(express.static(SITE, { extensions: ['html'], maxAge: '1h' }));
app.use((req, res) => res.status(404).sendFile(path.join(SITE, '404.html')));
app.listen(PORT, () => console.log('SearchJob site on :' + PORT + ', data in ' + DATA));

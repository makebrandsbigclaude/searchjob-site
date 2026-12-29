// SearchJob lead intake. Paste into Extensions > Apps Script of the "SearchJob leads" sheet.
// Deploy > New deployment > Web app > Execute as: Me, Who has access: Anyone. Copy the URL into config.js formEndpoint.
const OWNER_EMAIL = Session.getEffectiveUser().getEmail(); // alerts go to the account that deployed this. Replace with a fixed address if you prefer.
const BRAND = 'SearchJob';
const CV_FOLDER = 'SearchJob CVs';

const COLS = ['received_at','status','name','email','country','timezone','link','situation','field','target_roles','years','work_type','home_city','radius_km','work_mode','target_countries','work_rights','salary','notice_period','skills','languages','blocked_companies','hardest_part','applications_30d','package','referral','marketing_optin','cv_url','notes'];

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (d['company-website']) return out({ ok: true }); // honeypot: pretend it worked
    if (!d.name || !d.email) return out({ ok: false, error: 'name and email required' });
    let cvUrl = '';
    if (d.cv_base64 && d.cv_name) {
      const folder = getFolder();
      const blob = Utilities.newBlob(Utilities.base64Decode(d.cv_base64), d.cv_type || 'application/pdf', d.name.replace(/[^\w ]/g, '') + ' - ' + d.cv_name);
      cvUrl = folder.createFile(blob).getUrl();
    }
    const sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Leads');
    d.received_at = new Date(); d.status = 'new'; d.cv_url = cvUrl; d.notes = '';
    d.marketing_optin = d.marketing_optin ? 'yes' : 'no';
    sh.appendRow(COLS.map(k => d[k] === undefined ? '' : d[k]));
    const first = String(d.name).trim().split(' ')[0];
    MailApp.sendEmail({ to: d.email, subject: "We've received your details", name: BRAND,
      body: `Hi ${first},\n\nThanks for telling us about your search. We'll read it and reply within a day with the next step, or an honest no if we can't run your field yet. Nothing has been charged.\n\nPlease don't send passwords or ID documents by email.\n\n${BRAND}` });
    MailApp.sendEmail({ to: OWNER_EMAIL, subject: `New SearchJob lead: ${d.name} (${d.field || 'no field'})`, name: BRAND,
      body: COLS.filter(k => k !== 'notes').map(k => `${k}: ${d[k] === undefined ? '' : d[k]}`).join('\n') + `\n\nSheet: ${SpreadsheetApp.getActiveSpreadsheet().getUrl()}` });
    return out({ ok: true });
  } catch (err) { return out({ ok: false, error: String(err) }); }
}
function doGet() { return out({ ok: true, service: 'SearchJob intake' }); }
function getFolder() { const it = DriveApp.getFoldersByName(CV_FOLDER); return it.hasNext() ? it.next() : DriveApp.createFolder(CV_FOLDER); }
function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

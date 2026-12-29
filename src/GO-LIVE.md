# Putting the pilot site live

Numbered steps, with what each service costs. Prices are from the vendors' public pages as of late December 2026; check the page before you pay, because tiers change.

Total to launch on the free tiers: about **$12 a year** (the domain). Everything else below is free until you pass 100 applications a month.

## 1. Fill in config.js (free, 10 minutes)

Open `config.js` in any text editor and replace every value in [square brackets]:

1. `brand`, `domain`
2. `contactEmail`, `legalName`, `address`
3. `pricesConfirmed`: leave `false` until you have timed a few applications. The pricing page then shows the "shared after we review your application" wording.
4. `supportedCountries` / `acceptAllCountries`: currently US, UK and the Gulf, with the form accepting any country, as you decided. The brief's legal section still says not to take paying UK customers before a UK employment lawyer confirms the model; that is a decision for you, not the website.
5. `founderName`: confirm the spelling.
6. `showPlacesLeft`: set to `true` only if `placesLeft` is a real number you will keep updated.

Open `index.html` in a browser. Any dashed amber box left on the page is a placeholder you missed.

## 2. Buy the domain (about $10 to $15 a year)

1. Go to Cloudflare Registrar or Namecheap and search the domain you chose.
2. Buy it. Cloudflare sells at cost (roughly $10 for a .com); Namecheap is similar in year one and a little more on renewal.
3. Leave the DNS settings alone for now; step 3 tells you what to add.

## 3. Host it on Netlify (free)

1. https://app.netlify.com/signup, "Sign up with GitHub".
2. "Add new site", "Import an existing project", GitHub, pick `searchjob-site`. The repo's `netlify.toml` already points at the `site` folder. Click Deploy.
3. In about a minute you get a `*.netlify.app` link. Open it.
4. Domain: Site configuration, Domain management, "Add a domain", `searchjob.io`. Netlify shows four nameservers; set them at your registrar. HTTPS is automatic.

## 4. The intake form: Google Sheet + email (free, 10 minutes)

The form posts to a Google Apps Script attached to the "SearchJob leads" sheet in your Drive. Every submission becomes a row, the CV goes to a Drive folder called "SearchJob CVs" with its link in the row, you get an email, and the applicant gets a confirmation.

1. Open the sheet "SearchJob leads" in Google Drive (already created, headers in place, Status column has a dropdown).
2. Extensions, Apps Script. Delete the sample code, paste the whole of `src/apps-script.gs`, save.
3. Deploy, New deployment, type "Web app". Execute as: Me. Who has access: Anyone. Deploy. Authorise when asked (it needs Sheets, Drive and Mail for your account).
4. Copy the Web app URL (ends in `/exec`). Send it to Claude, or paste it into `site/config.js` as `formEndpoint`, commit and push. Netlify redeploys.
5. Submit a test from the live site. Check the row, the CV link, and both emails.

Later automation hangs off the Status column: an Apps Script `onEdit` trigger can send the pricing email when you set a row to "priced", or the welcome pack when you set "accepted". Ask Claude when you want it.

## 5. Business email on the domain (about $7 a month)

If you do not have an address on the domain yet, Google Workspace Business Starter is about $7 per user per month. Set it up before the site goes live so the contact email in `config.js` works. A free alternative is Cloudflare Email Routing, which forwards `hello@yourdomain` to a mailbox you already have at no cost, but you then reply from the other address.

## 6. Analytics without tracking people (optional, $9 a month)

The brief asks for apply-button clicks, form starts, completions and drop-off by step, without sending form answers anywhere. Plausible (about $9 a month for 10,000 page views) or Fathom (about $15) do this without cookies, so no cookie banner is needed. Add their one-line script to `build.py` in HEAD and redeploy. Skip this for the first few weeks if you prefer; Netlify's own form count tells you completions.

## 7. The applicant list

The "SearchJob leads" sheet is the applicant list. Status dropdown: new, reviewing, question sent, priced, accepted, declined, waitlist, active, completed.

## 8. A claim you chose to keep

The homepage and the classic homepage say "Expect multiple offers from multiple companies once it is running." The brief's claims rules (section 11) list outcome promises as not allowed, and the FTC case it cites was about an upfront fee combined with a job promise. The FAQ and terms still say no interviews or offers are guaranteed. Have the sentence looked at with the legal pages, and remove it from `pages.py` and `index.html` if the lawyer says so.

## 9. Before you announce it

Work through section 16 of the brief. The ones that need you, not the website:

- Legal pages: `privacy.html`, `terms.html` and `refunds.html` are drafts marked for legal review. Remove the amber "Draft for legal review" banner in `pages.py` (the `DRAFT` line) only after a lawyer has read them.
- The providers list in the privacy policy: Netlify, Zapier, your email provider, your AI provider, and the job-data sources. Add them to the paragraph marked [list providers].
- Governing law in the terms.
- Deletion: test by asking yourself to delete a test applicant. In Netlify Forms, open the submission and click Delete; in Zapier and the Sheet, delete the row.

## Changing the site later

Every page is built from `pages.py` by `python3 build.py` (needs Python 3, already on most computers). Copy lives in `pages.py`; the header and footer live once in `build.py`; the look lives in `assets/site.css`. After a change, run `python3 build.py` and drag the folder onto Netlify again. If you would rather not touch Python, the built `.html` files can also be edited directly, one page at a time.

## Running costs at a glance

| Item | Free tier covers | Paid tier |
|---|---|---|
| Domain | n/a | about $10 to $15 a year |
| Netlify hosting | the whole site | free |
| Google Sheet + Apps Script | unlimited rows, 100 emails a day on a Gmail account, 1,500 on Workspace | free |
| Business email | Cloudflare forwarding, free | Google Workspace about $7 a month |
| Analytics | none needed to launch | Plausible about $9 a month |

Phase 2 (payments, customer login, approval screens) needs a database and a small app, which is a separate build. Nothing in this site has to be thrown away for it; the pages stay and the form points at the new system.

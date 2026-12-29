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

Netlify's free plan hosts a static site like this one at no cost, with HTTPS included. It also runs the form.

1. Create an account at netlify.com (sign up with email, not with a password you use elsewhere).
2. Click "Add new site" then "Deploy manually" and drag the whole site folder (the one containing `index.html`) onto the page. The site is live on a netlify.app address within a minute.
3. Go to Site configuration, then Domain management, then "Add a domain". Type your domain. Netlify shows two DNS records to add at your registrar. Add them, wait up to an hour, and Netlify issues the HTTPS certificate itself.
4. Go to Forms in the left menu and turn on form detection. The application form is already marked for Netlify (`data-netlify="true"`), so it appears there after the next deploy.
5. In `config.js`, set `formEndpoint: "netlify"` and drag the folder onto Netlify again to redeploy.

Netlify Forms, free plan: 100 submissions a month, file uploads up to 10 MB each, submissions and CVs stored privately in your Netlify dashboard. CV files are never on a public link. Past 100 a month it is $19 a month for 1,000.

## 4. Get the owner alert (free)

1. In Netlify, go to Forms, then "Form notifications", then "Add notification", then "Email notification".
2. Enter your contact email. Every application now lands in your inbox with the CV attached as a private link that only you, signed in to Netlify, can open.

## 5. Send the applicant their confirmation email (free)

Netlify emails you, not the applicant. The simplest way to send the "We've received your application" email:

1. Create a free Zapier account (free plan: 100 tasks a month, which is 100 applications).
2. New Zap. Trigger: Netlify, "New form submission", pick `pilot-application`.
3. Action: Gmail (or Outlook), "Send email". To: the `email` field from the trigger. Subject and body from section 10 of the brief:
   Subject: We've received your application
   Body: Hi [first name], thanks for applying to the pilot. We'll review your details and let you know whether we can help. You haven't been charged. Please don't send passwords or ID documents by email.
4. Turn the Zap on and submit a test application to check both emails arrive.

The "Accepted" and "Declined" emails in the brief are sent by you by hand, one applicant at a time. Keep the two drafts in your email client as templates.

## 6. Business email on the domain (about $7 a month)

If you do not have an address on the domain yet, Google Workspace Business Starter is about $7 per user per month. Set it up before the site goes live so the contact email in `config.js` works. A free alternative is Cloudflare Email Routing, which forwards `hello@yourdomain` to a mailbox you already have at no cost, but you then reply from the other address.

## 7. Analytics without tracking people (optional, $9 a month)

The brief asks for apply-button clicks, form starts, completions and drop-off by step, without sending form answers anywhere. Plausible (about $9 a month for 10,000 page views) or Fathom (about $15) do this without cookies, so no cookie banner is needed. Add their one-line script to `build.py` in HEAD and redeploy. Skip this for the first few weeks if you prefer; Netlify's own form count tells you completions.

## 8. The applicant list (free)

Netlify's Forms page is the applicant list for Phase 1. For the statuses in the brief (new, reviewing, question sent, accepted, declined, waitlist, active, completed, deleted), add a Google Sheet with one row per applicant and a status column; Zapier can add the row in the same Zap as step 5 (Google Sheets, "Create spreadsheet row").

## 9. A claim you chose to keep

The homepage and the classic homepage say "Expect multiple offers from multiple companies once it is running." The brief's claims rules (section 11) list outcome promises as not allowed, and the FTC case it cites was about an upfront fee combined with a job promise. The FAQ and terms still say no interviews or offers are guaranteed. Have the sentence looked at with the legal pages, and remove it from `pages.py` and `index.html` if the lawyer says so.

## 10. Before you announce it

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
| Netlify Forms | 100 applications a month, 10 MB uploads | $19 a month for 1,000 |
| Zapier | 100 confirmation emails a month | from about $20 a month |
| Business email | Cloudflare forwarding, free | Google Workspace about $7 a month |
| Analytics | none needed to launch | Plausible about $9 a month |

Phase 2 (payments, customer login, approval screens) needs a database and a small app, which is a separate build. Nothing in this site has to be thrown away for it; the pages stay and the form points at the new system.

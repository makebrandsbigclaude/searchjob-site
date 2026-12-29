PAGES = []
# ---------------- HOME
HOME = '''
<div class="wrap hero">
  <div>
    <p class="eyebrow">A job-search agent, built for you</p>
    <h1>Stop applying. Start choosing between offers.</h1>
    <p class="sub">We build you a second brain and an agent that runs on it: every night it finds roles near your home and remote anywhere, rewrites your CV for each with its ATS keywords, applies in your name and follows up. You touch it when a recruiter replies. Expect multiple offers from multiple companies once it is running.</p>
    <div class="ctas"><a class="btn" href="apply.html">Tell us about your search</a><a class="btn secondary" href="how-it-works.html">See how it works</a></div>
    <p class="fine">Nothing is charged until we confirm we can run your field.</p>
  </div>
  <div class="card" aria-label="Example of a prepared application">
    <div class="bar"><b>Sent last night</b><span class="pill">Fit 86 / 100</span></div>
    <div class="body">
      <dl class="kv"><dt>Role</dt><dd>Amazon Advertising Manager, remote</dd><dt>Company</dt><dd>Northfield Home</dd><dt>Employer</dt><dd>Direct brand</dd><dt>Contact</dt><dd>Careers address on company site</dd><dt>CV</dt><dd>Rewritten for this posting: Sponsored Brands, search term optimisation, monthly reporting</dd></dl>
      <div class="mail"><b>Subject: Amazon Advertising Manager application</b>
        <p>Hi,</p><p>Your post mentions rebuilding the Sponsored Brands structure before the spring range launches. That is close to the work I do now.</p><p>I manage Amazon advertising for a home goods company with 140 products across the US and UK. I plan the campaigns, review search terms each week and report results to the sales team.</p>
      </div>
    </div>
    <div class="actions"><span class="ok">Sent 08:40, recipient's time</span><span>CV + cover letter</span></div>
    <p class="ex">Example. The person and company are fictional.</p>
  </div>
</div>

<section class="quiet"><div class="wrap two">
  <div><h2>Good applications take time you don't have.</h2></div>
  <p class="lead">Finding the role is only the start. You still need to check the employer, find a contact, adjust your CV, write a letter and remember to follow up. Do that properly for ten roles and your week is gone. Skip it and you look like everyone else.</p>
</div></section>

<section><div class="wrap">
  <h2>What we take off your plate</h2>
  <div class="grid3">
    <div class="tile"><h3>Finding roles</h3><p>We search job boards, remote boards and company career pages.</p></div>
    <div class="tile"><h3>Filtering</h3><p>Poor matches, closed locations and duplicate posts are removed.</p></div>
    <div class="tile"><h3>Employer research</h3><p>You know whether you are applying to a brand, an agency or a recruiter.</p></div>
    <div class="tile"><h3>Contacts</h3><p>We look for a published or verified address. If there isn't one, we give you the direct application link.</p></div>
    <div class="tile"><h3>Writing</h3><p>Each email and cover letter is written for that role, using only facts you approved.</p></div>
    <div class="tile"><h3>Follow-up</h3><p>You get up to two short follow-ups, ready at the right time.</p></div>
  </div>
</div></section>

<section class="quiet"><div class="wrap">
  <h2>How it works</h2>
  <ol class="steps">
    <li><b>Share your goals.</b><p>Send your CV and tell us what you want.</p></li>
    <li><b>Approve your second brain.</b><p>The only information we ever use.</p></li>
    <li><b>We apply every night.</b><p>Researched, written and sent for you.</p></li>
    <li><b>You reply to the interest.</b><p>See what went out and who wrote back.</p></li>
  </ol>
  <p style="margin-top:22px"><a href="how-it-works.html">The full seven-step process</a></p>
</div></section>

<section><div class="wrap two">
  <div><h2>Nothing goes out that isn't in your second brain.</h2><p class="lead">It's your name on the application, so every word is written from facts you checked. You see each one in your tracker, can block companies, including your current employer, and can pause at any time.</p></div>
  <div><h2>We won't make things up.</h2><p class="lead">We don't inflate job titles, invent results or claim tools you haven't used. If a role asks for something you don't have, we'll tell you or leave it out.</p></div>
</div></section>

<section class="quiet"><div class="wrap">
  <div class="founder"><h3>Built from a real job search</h3><p class="lead">Our founder built this process for his own remote job search. We're now opening it to a small group so we can test it carefully with other people. That's why places are limited.</p></div>
</div></section>

<section class="green"><div class="wrap">
  <h2>Ready to stop applying?</h2>
  <p class="lead">Tell us what you're looking for. We'll reply within a day and say honestly whether we can build it for you.</p>
  <div class="ctas"><a class="btn" href="apply.html">Tell us about your search</a><a class="btn secondary" data-calendly href="#" hidden style="border-color:rgba(255,255,255,.5);color:#fff">Or book a 15-minute call</a></div>
</div></section>
'''
PAGES.append(('index.html', 'Stop applying, start choosing between offers', 'Approve your second brain once. We find suitable roles every night, research each employer and apply on your behalf.', HOME))

# ---------------- HOW IT WORKS
HOW = '''
<div class="wrap intro"><h1>What we build for you</h1><p>Seven steps from your CV to an agent that applies every night. You approve your second brain once; after that you only touch the replies.</p></div>
<section class="tight"><div class="wrap">
  <ol class="list" style="gap:26px;max-width:72ch">
    <li><b>1. Tell us what you want</b>You share your CV, target roles, salary range, locations and companies to avoid.<br><small style="color:var(--muted)">You'll need your CV, target roles, preferred locations, salary range and a list of companies to avoid.</small></li>
    <li><b>2. We build your second brain</b>We turn your experience into a checked set of facts and you approve it once. Nothing outside it ever goes into an application.<br><small style="color:var(--muted)">It covers your work history, skills, tools, results, qualifications, notice period and work rights. Check it carefully, because every application is written from it.</small></li>
    <li><b>3. We find roles near you and remote anywhere, every night</b>On-site and hybrid roles within your radius, plus remote roles in any country that will consider you, from job boards, remote boards and company career pages.<br><small style="color:var(--muted)">We look at new posts and older listings that are still open.</small></li>
    <li><b>4. We research each employer</b>We check who is really hiring, whether it is direct or through a recruiter, and whether there is a suitable published or verified contact.<br><small style="color:var(--muted)">We don't guess email addresses. If we can't find a suitable contact, we apply through the employer's own application form.</small></li>
    <li><b>5. We rewrite your CV and write the application</b>A fresh CV for this job with the posting's ATS keywords, plus a tailored email and cover letter, from your second brain only.<br><small style="color:var(--muted)">Emails are short. Cover letters stay under a page.</small></li>
    <li><b>6. We send it for you</b>By email to a published or verified contact, or through the employer's own form, within daily limits and at the recipient's morning. One application per company.<br><small style="color:var(--muted)">You can see every application in your tracker, block any company, and pause at any time.</small></li>
    <li><b>7. A reply comes in. Now you touch it.</b>Follow-ups stop and you get an interview pack: the exact CV and letter that went out, the posting, and a summary of the company. The conversation is yours.<br><small style="color:var(--muted)">If someone replies, follow-ups stop and the conversation is yours.</small></li>
  </ol>
</div></section>
<section class="quiet"><div class="wrap two">
  <div class="tile"><h3>What we need from you</h3><p>Accurate information, one careful read of your second brain, and replies to employers when they write back. We don't attend interviews or speak to employers as you.</p></div>
  <div class="tile"><h3>Coming later: a proof-of-work sample</h3><p>Help preparing a genuine work sample for a role, such as an audit, a teardown or a 30-day plan. You do or fully own the work. Not part of the build.</p></div>
</div></section>
<section class="green"><div class="wrap"><h2>Ready to start?</h2><p class="lead">Tell us what you're looking for. We'll reply either way.</p><div class="ctas"><a class="btn" href="apply.html">Tell us about your search</a></div></div></section>
'''
PAGES.append(('how-it-works.html', 'How our job application service works', 'See how we go from your CV to a second brain, and from there to researched, tailored applications sent on your behalf.', HOW))

# ---------------- WHAT YOU GET
GET = '''
<div class="wrap intro"><h1>Everything you need for each role</h1><p>One package per role, sent on your behalf and logged in your tracker.</p></div>
<section class="tight"><div class="wrap two">
  <ul class="list">
    <li><b>A role summary</b>Title, company, location, work type, salary if listed, and why it fits.</li>
    <li><b>An employer note</b>What the company does and who is hiring.</li>
    <li><b>A contact, or an application through the employer's form</b></li>
    <li><b>A tailored email or application note</b></li>
    <li><b>A cover letter in PDF</b></li>
    <li><b>A CV rewritten for this job</b>With the posting's ATS keywords, from your second brain only.</li>
    <li><b>Follow-ups</b>Two at most, sent for you.</li>
    <li><b>A tracker</b>Found, sent, follow-up due, replied, interview, closed.</li>
    <li><b>An interview pack for every reply</b>What you sent, the posting, and a company summary.</li>
  </ul>
  <div class="card" aria-label="Example application">
    <div class="bar"><b>Example. The person and company are fictional.</b><span class="pill green">Sent for Sam</span></div>
    <div class="body">
      <dl class="kv"><dt>Role</dt><dd>Amazon Advertising Manager, Northfield Home, remote</dd><dt>Why it fits</dt><dd>Asks for Sponsored Products and Sponsored Brands experience, a home category background and monthly reporting</dd><dt>Contact</dt><dd>Careers address published on the company website</dd><dt>CV</dt><dd>Rewritten for this posting: Sponsored Brands, search term optimisation, monthly reporting</dd></dl>
      <div class="mail"><b>Subject: Amazon Advertising Manager application</b>
        <p>Hi,</p>
        <p>Your post mentions rebuilding the Sponsored Brands structure before the spring range launches. That is close to the work I do now.</p>
        <p>I manage Amazon advertising for a home goods company with 140 products across the US and UK. I plan the campaigns, review search terms each week and report results to the sales team. I've also handled two seasonal range launches.</p>
        <p>I work remotely and can cover UK hours. My CV and cover letter are attached for your review, and I'm very interested in the position.</p>
        <p>Best regards,<br>Sam Carter</p>
      </div>
    </div>
  </div>
</div></section>
<section class="quiet"><div class="wrap">
  <h2>The tracker</h2>
  <p class="lead">Every role has a status and a next step, so you always know what is waiting on you.</p>
  <table class="tracker"><thead><tr><th>Role</th><th>Company</th><th>Status</th><th>Next step</th></tr></thead><tbody>
    <tr><td>Amazon Advertising Manager</td><td>Northfield Home</td><td><span class="status">Sent last night</span></td><td>Follow-up on day 4</td></tr>
    <tr><td>Marketplace Manager</td><td>Alder &amp; Finch</td><td><span class="status">Sent</span></td><td>Follow-up in 4 days</td></tr>
    <tr><td>E-commerce Manager</td><td>Brightwell Goods</td><td><span class="status">Replied</span></td><td>Reply to recruiter</td></tr>
  </tbody></table>
  <p class="fine">Example. The people and companies are fictional.</p>
</div></section>
<section class="green"><div class="wrap"><h2>Want this for your search?</h2><div class="ctas"><a class="btn" href="apply.html">Tell us about your search</a></div></div></section>
'''
PAGES.append(('what-you-get.html', "What's included with each application", 'Role summary, employer research, tailored email, cover letter, CV version and tracking.', GET))

# ---------------- PRICING
PRICING = '''
<div class="wrap intro"><h1>Pricing</h1><p>Pricing is shared after we read your intake and confirm we can run your field. You'll know the full cost and what's included before you decide. There is no charge to submit.</p></div>
<section class="tight"><div class="wrap">
  <div id="priceUnconfirmed" class="tile" style="max-width:62ch"><h3>What the build includes</h3><ul class="list"><li>Intake call and your second brain, built and approved</li><li>Your agent, configured to your roles, radius, remote countries and blocked companies</li><li>A sending inbox for your search, or your own connected</li><li>Nightly search, employer research and contact finding</li><li>A rewritten CV, email and cover letter for every application</li><li>Sending and two follow-ups, in your name</li><li>A live tracker of every application</li><li>An interview pack for every reply</li><li>First week run together, then handed over</li></ul><div class="ctas"><a class="btn" href="apply.html">Tell us about your search</a><a class="btn secondary" data-calendly href="#" hidden>Book a 15-minute call</a></div></div>
  <div id="priceGrid" class="grid3" style="display:none;margin-top:0">
    <div class="tile"><h3 data-p="foundation.name"></h3><p class="display" style="font-size:2rem;margin:8px 0"><span data-p="foundation.price"></span> <small style="font-size:1rem;color:var(--muted)" data-p="foundation.unit"></small></p><ul class="list"><li>Fact sheet</li><li>One improved CV</li><li>Target-role plan</li></ul></div>
    <div class="tile" style="border-color:var(--green)"><h3 data-p="build.name"></h3><p class="display" style="font-size:2rem;margin:8px 0"><span data-p="build.price"></span> <small style="font-size:1rem;color:var(--muted)" data-p="build.unit"></small></p><ul class="list"><li>Everything in Foundation</li><li>Up to <span data-p="build.limit"></span> researched and tailored applications</li><li>Cover letters and contact search</li><li>Tracker and follow-up drafts</li></ul></div>
    <div class="tile"><h3 data-p="focused.name"></h3><p class="display" style="font-size:2rem;margin:8px 0"><span data-p="focused.price"></span> <small style="font-size:1rem;color:var(--muted)" data-p="focused.unit"></small></p><ul class="list"><li>Up to <span data-p="focused.limit"></span> applications</li><li>Up to three CV versions</li><li>Weekly review by email</li></ul></div>
  </div>
</div></section>
<section class="quiet"><div class="wrap two">
  <div><h2>When do I pay?</h2><p class="lead">After we've read your intake and confirmed we can run your field, we send the price and what's included. If you go ahead, you get an invoice and the build starts. If we can't run your field, we say so and nothing is charged.</p></div>
  <div><h2>What counts as an application?</h2><p class="lead">A role we have researched, a CV rewritten for it, an email and cover letter written from your second brain, and all of it sent on your behalf: by email to a published or verified contact, or through the employer's form. It does not mean answered, and it does not mean an interview.</p></div>
  <div><h2>Refunds</h2><p class="lead" id="refundText">Refund terms are confirmed with your build offer. <a href="refunds.html">Read the refund policy</a>.</p></div>
</div></section>
<script>
(() => { const S = window.SITE; if (!S.pricesConfirmed) return;
  document.getElementById('priceUnconfirmed').style.display = 'none'; document.getElementById('priceGrid').style.display = '';
  document.querySelectorAll('[data-p]').forEach(el => { const [k, f] = el.dataset.p.split('.'); el.textContent = S.prices[k][f]; });
  if (S.refundPolicyConfirmed) document.getElementById('refundText').innerHTML = 'Full refund before your second brain is delivered, then a pro-rata refund for unused applications. <a href="refunds.html">Read the refund policy</a>.';
})();
</script>
'''
PAGES.append(('pricing.html', "Pricing and what's included", 'Clear pricing for job research and application writing. No job or interview guarantees.', PRICING))

# ---------------- FAQ
FAQ_ITEMS = [
 ("What do I get?", "A second brain built from your experience and approved by you, an agent configured to your roles, radius, remote countries, blocked companies and inbox, nightly search and research, a rewritten CV and letter for every application, sending and follow-ups in your name, a live tracker, an interview pack for every reply, and the first week run together with us before handover. Pricing is shared after we read your intake."),
 ("Who is this for?", "People who have applied to hundreds of roles and heard almost nothing back. People in a job who want a better one and don't have evenings to run a search properly. If your field isn't one we can run yet, we tell you before you pay."),
 ("Do you guarantee a job or interview?", "No. Employers make those decisions. What we guarantee is the work: every suitable role, every night, researched, written for and applied to in your name, with follow-ups. That is what has been missing from most people's searches."),
 ("Do you apply for me?", "Yes. Once you have approved your second brain, the system finds roles every night, writes each application from your facts and sends it on your behalf, by email or through the employer's form. You see everything in your tracker and can pause or block a company at any time."),
 ("Where do you look for roles?", "Two places at once. On-site and hybrid roles within the radius you set around your home, and remote roles in any country that will consider you. Posts outside both are filtered out before you see them."),
 ("Do you change my CV?", "Yes, for every job. We pull the terms the employer's applicant tracking system scans for out of the posting and rewrite your summary, skills and bullet points around the ones that are true for you. Every version is written from your second brain and saved in your tracker."),
 ("What is a second brain?", "A checked set of facts about you: work history, skills, tools, results, qualifications, notice period and work rights. We build it from your CV and your answers, you read and approve it once, and every application is written from it and nothing else."),
 ("Which inbox do applications go out from?", "Your choice. We can set up an inbox for your search and forward every reply to you, or you can connect your own Gmail with an app password. Either way we never ask for your main password, and we never log in to LinkedIn or any other account as you."),
 ("Do you use AI?", "Yes, for research, classifying employers and writing. It works from the second brain you approved, and it is not allowed to add anything that isn't in it."),
 ("Will you exaggerate my experience?", "No."),
 ("Which jobs do you cover?", "We started with remote Amazon and e-commerce roles and now take applications from other professions. Each new field is set up and tested before we accept customers in it, so we'll tell you honestly if yours isn't ready yet."),
 ("What does it cost?", "We share pricing after we read your intake and confirm we can run your field, so you know the full cost and what's included before you decide. If a paid data source is worth adding for your field, we tell you the cost before switching it on."),
 ("Which countries do you support?", '<span id="faqCountries"></span> We flag location and work-permit limits when the post states them.'),
 ("How many applications will I get?", "It depends on how many suitable roles are open. Your plan has a maximum, and we won't add poor matches to reach it."),
 ("How do you find contacts?", "We use addresses in job posts, on company websites or from a verification service. We don't guess."),
 ("Could my current employer find out?", "We block any company you list. No one can promise that a recruiter won't recognise you, so tell us about related companies too."),
 ("Can I see or change the applications?", "Every one is in your tracker with the email and cover letter attached. Tell us what to change and the next ones change. You can also block companies or pause the whole thing at any time."),
 ("What happens when someone replies?", "Follow-ups stop and the reply comes to you with an interview pack: the exact CV and letter that went out, the posting, and a summary of the company and the people you're likely to meet. From there the conversation is yours."),
 ("What do you do with my data?", 'We use it to provide the service. You can ask for a copy or for deletion. See the <a href="privacy.html">privacy policy</a>.'),
 ("What if I change my mind?", '<span id="faqCancel">Full refund before your second brain is delivered. After that the build has been done and the fee is used. See the <a href="refunds.html">refund policy</a>.</span>'),
 ("Do you help with visas?", "No. We don't give immigration or legal advice."),
]
FAQ = '<div class="wrap intro"><h1>Questions about the service</h1><p>Short answers. If yours isn\'t here, <a href="contact.html">ask us</a>.</p></div><section class="tight"><div class="wrap" style="max-width:820px">' + ''.join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in FAQ_ITEMS) + '''</div></section>
<script>(() => { const S = window.SITE; const el = document.getElementById('faqCountries'); const list = S.supportedCountries || [];
  el.textContent = S.acceptAllCountries ? (list.length ? `Anywhere. Most of our customers are in ${list.join(', ')}.` : 'Anywhere.') : (list.length ? `${list.join(', ')}.` : ''); if (!el.textContent) el.innerHTML = '<span class="placeholder">[Countries: owner to confirm]</span>';
  if (S.refundPolicyConfirmed) document.getElementById('faqCancel').innerHTML = 'Yes. Full refund before your second brain is delivered, then a pro-rata refund for unused applications. See the <a href="refunds.html">refund policy</a>.'; })();</script>
'''
PAGES.append(('faq.html', 'Questions about our job application service', 'Answers about approvals, AI use, privacy, supported roles and pricing.', FAQ))

# ---------------- ABOUT
ABOUT = '''
<div class="wrap intro"><h1>Built for a real search, not a pitch deck</h1></div>
<section class="tight"><div class="wrap two">
  <div><p class="lead">This service started with one person looking for remote work in e-commerce. Doing each application properly meant hours of searching, checking and writing. So he built a process to handle the repetitive parts and kept a person in charge of the decisions.</p><p class="lead">We use software and AI to research and draft. You check the facts and approve the result.</p></div>
  <div class="tile" id="founderBox"><h3>The founder</h3><p><b data-cfg-text="founderName">The founder</b> built the process for his own remote job search, starting in December 2026, and runs the build personally.</p></div>
</div></section>
<section class="quiet"><div class="wrap"><h2>How we work</h2>
  <ul class="list" style="max-width:72ch">
    <li><b>Every claim comes from a second brain you approved.</b>No invented results, employers, tools or qualifications.</li>
    <li><b>Work-permit, location and visa questions are answered truthfully.</b></li>
    <li><b>Contact emails are published or verified, never guessed.</b></li>
    <li><b>Applications read like a candidate applying, not a sales pitch.</b>They don't push for a "15-minute call".</li>
    <li><b>Plain writing.</b>No filler such as "I am thrilled" or "passionate and dynamic".</li>
    <li><b>Two follow-ups at most, then stop.</b></li>
    <li><b>No duplicate applications to the same job.</b></li>
    <li><b>Roles that ask you for payment or a deposit are rejected.</b></li>
    <li><b>You can reject any role or block any company,</b> including your current employer.</li>
  </ul>
</div></section>
<section class="green"><div class="wrap"><h2>Want help with your search?</h2><div class="ctas"><a class="btn" href="apply.html">Tell us about your search</a></div></div></section>
<script>if (!window.SITE.founderNamed) document.getElementById('founderBox').style.display = 'none';</script>
'''
PAGES.append(('about.html', 'About the service', 'A job application service built from one person\'s real remote job search. Software and AI do the research and drafting; you approve every word.', ABOUT))

# ---------------- CONTACT
CONTACT = '''
<div class="wrap intro"><h1>Ask us anything</h1><p>Questions about the build, your data or whether we cover your type of role? Send a message to <a data-mail href="#"></a>.</p><p><a class="btn" data-calendly href="#" hidden style="margin-top:14px">Book a 15-minute call</a></p><p id="rt" style="display:none">We reply <span data-cfg-text="responseTime"></span>.</p></div>
<section class="tight"><div class="wrap"><div class="notice" style="max-width:62ch">Please don't send passwords, ID documents or bank details by email. We never need them.</div></div></section>
<script>if (window.SITE.responseTime) document.getElementById('rt').style.display = '';</script>
'''
PAGES.append(('contact.html', 'Contact', 'Questions about the build, your data or whether we cover your role.', CONTACT))

# ---------------- THANK YOU
THANKS = '''
<div class="wrap intro"><h1>We've got it</h1><p>We'll read your details and email you within a day: a yes with the next step and the invoice, a no if we can't run your field yet, or a question. Nothing has been charged. Please check your spam folder if you don't hear from us.</p><p id="demoNote" class="notice" style="display:none;margin-top:18px;max-width:62ch">Demo mode: the form is not connected yet, so nothing was sent. Set formEndpoint in config.js (see GO-LIVE.md).</p><div class="ctas"><a class="btn secondary" href="index.html">Back to the homepage</a></div></div>
<script>if (location.hash === '#demo') document.getElementById('demoNote').style.display = '';</script>
'''
PAGES.append(('thank-you.html', 'Thank you', 'Application received.', THANKS, True))

# ---------------- APPLY (multi-step form)
def sel(name, opts, req=True, label=None):
    o = ''.join(f'<option>{x}</option>' for x in opts)
    return f'<select name="{name}" {"required" if req else ""}><option value="">Choose</option>{o}</select>'
APPLY = '''
<div class="wrap intro"><h1>Tell us about your search</h1><p>Five short steps. We read every one and reply within a day with pricing and the next step, or an honest no if we can't run your field. Nothing is saved until you press Send, and nothing is charged.</p></div>
<section class="tight"><div class="wrap" style="max-width:760px">
<form class="form" id="applyForm" method="POST" action="thank-you.html" enctype="multipart/form-data" name="build-application" data-netlify="true" netlify-honeypot="company-website" novalidate>
  <input type="hidden" name="form-name" value="build-application">
  <p style="display:none"><label>Leave this empty <input name="company-website" tabindex="-1" autocomplete="off"></label></p>
  <div class="progress" aria-hidden="true"><span class="now"></span><span></span><span></span><span></span><span></span></div>
  <p class="fine" id="stepLabel" style="margin:0 0 18px">Step 1 of 5: You</p>

  <fieldset class="fstep on" data-step="1"><legend class="display" style="font-size:1.4rem;margin-bottom:16px">You</legend>
    <div class="row"><div class="field"><label for="name">Full name</label><input id="name" name="name" required autocomplete="name"><p class="err">Please enter your name.</p></div>
    <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" required autocomplete="email"><p class="err">Please enter a valid email.</p></div></div>
    <div class="row"><div class="field"><label for="country">Country of residence</label><input id="country" name="country" required autocomplete="country-name"><p class="err">Please enter your country.</p></div>
    <div class="field"><label for="tz">Time zone</label><input id="tz" name="timezone" required placeholder="e.g. GMT+5"><p class="err">Please enter your time zone.</p></div></div>
    <div class="field"><label for="link">LinkedIn or portfolio link <small>(optional)</small></label><input id="link" name="link" type="url" placeholder="https://"></div>
  </fieldset>

  <fieldset class="fstep" data-step="2"><legend class="display" style="font-size:1.4rem;margin-bottom:16px">Your search</legend>
    <div class="row"><div class="field"><label for="situation">Current situation</label>''' + sel('situation', ['Employed','Unemployed','Freelance','Other']).replace('<select','<select id="situation"') + '''<p class="err">Please choose one.</p></div>
    <div class="field"><label for="field">Field</label>''' + sel('field', ['Amazon advertising','Marketplace or account management','Brand management','E-commerce management','Other']).replace('<select','<select id="field"') + '''<p class="err">Please choose one.</p></div></div>
    <div class="field"><label for="roles">Target roles <small>(up to three)</small></label><input id="roles" name="target_roles" required placeholder="e.g. Amazon PPC Manager, Marketplace Manager"><p class="err">Please list at least one role.</p></div>
    <div class="row"><div class="field"><label for="years">Years of relevant experience</label><input id="years" name="years" type="number" min="0" max="60" required><p class="err">Please enter a number.</p></div>
    <div class="field"><label for="worktype">Work type</label>''' + sel('work_type', ['Full-time','Part-time','Contract','Freelance']).replace('<select','<select id="worktype"') + '''<p class="err">Please choose one.</p></div></div>
    <div class="row"><div class="field"><label for="homecity">Home city</label><input id="homecity" name="home_city" required placeholder="e.g. Lahore"><p class="err">Please enter your home city.</p></div>
    <div class="field"><label for="radiuskm">Radius for on-site or hybrid roles, km</label><input id="radiuskm" name="radius_km" type="number" min="0" max="500" value="30" required><p class="err">0 means remote only.</p></div></div>
    <div class="row"><div class="field"><label for="mode">Work mode</label>''' + sel('work_mode', ['Remote and near me','Remote only','Near me only']).replace('<select','<select id="mode"') + '''<p class="err">Please choose one.</p></div>
    <div class="field"><label for="tcountries">Target countries</label><input id="tcountries" name="target_countries" required><p class="err">Please enter at least one country.</p></div></div>
    <div class="field"><label for="rights">Countries where you have the right to work</label><input id="rights" name="work_rights" required><p class="err">Please tell us where you can legally work.</p></div>
    <div class="row"><div class="field"><label for="salary">Salary or rate range and currency <small>(optional)</small></label><input id="salary" name="salary" placeholder="e.g. 60k to 75k USD"></div>
    <div class="field"><label for="notice">Notice period <small>(optional)</small></label><input id="notice" name="notice_period"></div></div>
  </fieldset>

  <fieldset class="fstep" data-step="3"><legend class="display" style="font-size:1.4rem;margin-bottom:16px">Your background</legend>
    <div class="field"><label for="cv">CV upload <small>(PDF or DOCX, 5 MB maximum)</small></label><input id="cv" name="cv" type="file" accept=".pdf,.docx,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document" required><p class="err">Please attach a PDF or DOCX under 5 MB.</p></div>
    <div class="field"><label for="skills">Main skills and tools</label><textarea id="skills" name="skills" rows="3" required></textarea><p class="err">Please list your main skills and tools.</p></div>
    <div class="field"><label for="langs">Languages you can work in</label><input id="langs" name="languages" required><p class="err">Please list at least one language.</p></div>
    <div class="field"><label for="avoid">Companies to avoid, including your current employer <small>(optional)</small></label><textarea id="avoid" name="blocked_companies" rows="2"></textarea></div>
  </fieldset>

  <fieldset class="fstep" data-step="4"><legend class="display" style="font-size:1.4rem;margin-bottom:16px">Fit</legend>
    <div class="field"><label for="hardest">What is the hardest part of your search?</label><textarea id="hardest" name="hardest_part" rows="3" required></textarea><p class="err">A sentence or two is enough.</p></div>
    <div class="row"><div class="field"><label for="sent30">Applications sent in the last 30 days <small>(optional)</small></label><input id="sent30" name="applications_30d" type="number" min="0"></div>
    <div class="field"><label for="pkg">How soon do you want to start? <small>(optional)</small></label>''' + sel('package', ['This week','This month','Just looking'], False).replace('<select','<select id="pkg"') + '''</div></div>
    <div class="field"><label for="heard">How did you hear about us? <small>(optional)</small></label><input id="heard" name="referral"></div>
  </fieldset>

  <fieldset class="fstep" data-step="5"><legend class="display" style="font-size:1.4rem;margin-bottom:16px">Consent</legend>
    <div class="field"><label class="check"><input type="checkbox" name="confirm_accurate" required> I confirm my information is accurate.</label>
    <label class="check"><input type="checkbox" name="consent_data" required> I agree to my data being used to review my application, as described in the <a href="privacy.html" target="_blank">privacy policy</a>.</label>
    <label class="check"><input type="checkbox" name="understand_no_guarantee" required> I understand that interviews and job offers are not guaranteed.</label>
    <label class="check"><input type="checkbox" name="consent_apply" required> I understand that applications will be sent on my behalf, written from a second brain I approve first.</label>
    <label class="check"><input type="checkbox" name="marketing_optin"> Email me about the service. <small>(optional)</small></label>
    <p class="err">Please tick the four required boxes.</p></div>
    <p class="fine">We never ask for passwords, ID documents, bank details, date of birth, religion, health information, marital status or a photo. If a form ever does, it isn't ours.</p>
  </fieldset>

  <div class="fnav"><button type="button" class="btn secondary" id="back" style="visibility:hidden">Back</button><button type="button" class="btn" id="next">Continue</button><button type="submit" class="btn amber" id="submit" style="display:none">Send</button></div>
</form>
</div></section>
<script>
(() => {
  const S = window.SITE, f = document.getElementById('applyForm'), steps = [...f.querySelectorAll('.fstep')], names = ['You','Your search','Your background','Fit','Consent'];
  let i = 0;
  if (S.formEndpoint && S.formEndpoint !== 'netlify') f.action = S.formEndpoint;
  const show = () => { steps.forEach((s, k) => s.classList.toggle('on', k === i)); f.querySelectorAll('.progress span').forEach((p, k) => { p.className = k < i ? 'done' : k === i ? 'now' : ''; });
    document.getElementById('stepLabel').textContent = `Step ${i + 1} of 5: ${names[i]}`; document.getElementById('back').style.visibility = i ? 'visible' : 'hidden';
    document.getElementById('next').style.display = i === 4 ? 'none' : ''; document.getElementById('submit').style.display = i === 4 ? '' : 'none'; f.scrollIntoView({ behavior: 'smooth', block: 'start' }); };
  const valid = () => { let ok = true; steps[i].querySelectorAll('.field').forEach(fl => { let bad = false; fl.querySelectorAll('input,select,textarea').forEach(el => { if (el.type === 'checkbox') { if (el.required && !el.checked) bad = true; }
      else if (el.type === 'file') { const fi = el.files[0]; if (el.required && !fi) bad = true; if (fi && (fi.size > 5 * 1024 * 1024 || !/\\.(pdf|docx)$/i.test(fi.name))) bad = true; }
      else if (!el.checkValidity()) bad = true; }); fl.classList.toggle('invalid', bad); if (bad) ok = false; });
    if (!ok) steps[i].querySelector('.invalid input,.invalid select,.invalid textarea')?.focus(); return ok; };
  document.getElementById('next').onclick = () => { if (valid()) { i++; show(); } };
  document.getElementById('back').onclick = () => { i--; show(); };
  f.addEventListener('submit', e => { if (!valid()) { e.preventDefault(); return; } if (!S.formEndpoint) { e.preventDefault(); location.href = 'thank-you.html#demo'; } });
  f.querySelectorAll('input,select,textarea').forEach(el => el.addEventListener('input', () => el.closest('.field')?.classList.remove('invalid')));
})();
</script>
'''
PAGES.append(('apply.html', 'Tell us about your search', 'Tell us about your search. No payment to apply. We reply either way.', APPLY))

# ---------------- LEGAL (drafts for legal review)
DRAFT = '<div class="notice" style="margin-bottom:22px;max-width:none">Draft for legal review. This page has not been checked by a lawyer.</div>'
PRIVACY = '<div class="wrap intro"><h1>Privacy policy</h1><p>How we handle your information.</p></div><section class="tight"><div class="wrap" style="max-width:760px">' + DRAFT + '''
<h3>Who runs this service</h3><p><span data-cfg="legalName"></span>, <span data-cfg="address"></span>. Contact: <a data-mail href="#"></a>.</p>
<h3 style="margin-top:22px">What we collect</h3><p>What you give us in the application form: name, email, country, time zone, links, your search preferences, your CV, skills, languages, companies to avoid, and your answers about your search. If you become a customer: your approved fact sheet, the applications we prepare, and their status.</p>
<h3 style="margin-top:22px">Why we use it</h3><p>To review your application to the build, to provide the service if accepted, and to contact you about it. We email you about the service beyond that only if you ticked the optional box.</p>
<h3 style="margin-top:22px">Legal basis</h3><p>Performing the contract with you, or taking steps at your request before a contract. Marketing emails rest on your consent, which you can withdraw at any time.</p>
<h3 style="margin-top:22px">AI and providers</h3><p>We use software and AI services to research roles and draft applications from your approved fact sheet. Your data is processed by our hosting, form, email and AI providers: <span class="placeholder">[list providers once chosen, see GO-LIVE.md]</span>. Some are outside your country; we rely on their standard contractual safeguards.</p>
<h3 style="margin-top:22px">Employer contacts</h3><p>We handle names and work email addresses of recruiters and hiring managers to prepare applications. We use published or verified addresses only, respect opt-outs, and delete them on request.</p>
<h3 style="margin-top:22px">Retention</h3><p>Declined applications are deleted after 90 days. Customer files are deleted 12 months after the service ends, or earlier if you ask.</p>
<h3 style="margin-top:22px">Your rights</h3><p>You can ask for a copy of your data, a correction, or deletion. Email <a data-mail href="#"></a>. We never ask for passwords, ID documents or bank details.</p>
<h3 style="margin-top:22px">Cookies</h3><p>This site sets no cookies of its own. If we add privacy-friendly analytics, this section will say which.</p>
</div></section>'''
PAGES.append(('privacy.html', 'Privacy policy', 'How we handle your information.', PRIVACY))
TERMS = '<div class="wrap intro"><h1>Terms of service</h1><p>The agreement between you and us.</p></div><section class="tight"><div class="wrap" style="max-width:760px">' + DRAFT + '''
<h3>What an application is</h3><p>A role we have researched, written for you from your second brain and sent on your behalf, with a cover letter and CV version. It does not mean answered, and it does not mean an interview.</p>
<h3 style="margin-top:22px">Applying on your behalf</h3><p>Once you approve your second brain, we send applications in your name, by email or through employer forms, within daily limits. You can block any company or pause the service at any time. You are responsible for the accuracy of your second brain and for replying to employers.</p>
<h3 style="margin-top:22px">Accuracy</h3><p>Everything we write comes from the second brain you approve. You confirm that it is true. We will not invent or exaggerate experience, qualifications or work rights, and we may decline a request to do so.</p>
<h3 style="margin-top:22px">No guarantee</h3><p>We are not an employer or a recruitment agency. We do not guarantee interviews, replies or job offers. Hiring decisions belong to employers.</p>
<h3 style="margin-top:22px">Acceptable use</h3><p>No passwords or account access are to be shared with us. We do not log in to your email, LinkedIn or any other account, and we do not automate activity on your accounts.</p>
<h3 style="margin-top:22px">Fees and refunds</h3><p>The fee is stated in writing after intake and before the build starts. Refunds follow the <a href="refunds.html">refund policy</a>.</p>
<h3 style="margin-top:22px">Liability</h3><p>Our liability is limited to the fees you paid us for the service. We are not liable for employer decisions, missed opportunities or indirect losses.</p>
<h3 style="margin-top:22px">Governing law</h3><p><span class="placeholder">[Jurisdiction: owner to confirm with a lawyer]</span></p>
</div></section>'''
PAGES.append(('terms.html', 'Terms of service', 'The agreement between you and us.', TERMS))
REFUNDS = '<div class="wrap intro"><h1>Refund policy</h1></div><section class="tight"><div class="wrap" style="max-width:760px">' + DRAFT + '''
<div id="refUnconfirmed"><h3>Before your second brain is delivered</h3><p>Full refund, no questions.</p><h3 style="margin-top:22px">After your second brain is delivered</h3><p>The build has been done and the fee is used. If the agent is not running within 14 days of your approval of the second brain, for reasons on our side, we refund in full.</p><h3 style="margin-top:22px">How to ask</h3><p>Email <a data-mail href="#"></a>. Refunds go back to the original payment method within 10 working days.</p></div>
<div id="refConfirmed" style="display:none"><h3>Before your second brain is delivered</h3><p>Full refund, no questions.</p><h3 style="margin-top:22px">After your second brain is delivered</h3><p>A pro-rata refund for applications not yet sent. Applications already sent are charged.</p><h3 style="margin-top:22px">How to ask</h3><p>Email <a data-mail href="#"></a>. Refunds go back to the original payment method within 10 working days.</p></div>
<script>if (window.SITE.refundPolicyConfirmed) { document.getElementById('refUnconfirmed').style.display = 'none'; document.getElementById('refConfirmed').style.display = ''; }</script>
</div></section>'''
PAGES.append(('refunds.html', 'Refund policy', 'Refund and cancellation terms.', REFUNDS))
NOTFOUND = '<div class="wrap intro"><h1>That page isn\'t here</h1><p>The link may be old or mistyped.</p><div class="ctas"><a class="btn" href="index.html">Go to the homepage</a><a class="btn secondary" href="apply.html">Tell us about your search</a></div></div>'
PAGES.append(('404.html', 'Page not found', 'Page not found.', NOTFOUND, True))

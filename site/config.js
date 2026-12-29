// ============================================================
// SITE CONFIG. Change values here; every page reads this file.
// Anything in [SQUARE BRACKETS] is a placeholder waiting on you.
// ============================================================
window.SITE = {
  brand: "SearchJob",                    // decision 1
  domain: "searchjob.io",                // decision 1 (buy it before launch)
  contactEmail: "[hello@yourdomain.com]",// decision 8
  legalName: "[LEGAL BUSINESS NAME]",    // decision 8
  address: "[Business address]",         // decision 8

  // Pricing. pricesConfirmed:false shows the pilot wording instead of numbers.
  pricesConfirmed: false,                // decision 5
  prices: {
    foundation: { name: "Foundation", price: "$99", unit: "one time", limit: null },
    pilot:      { name: "Pilot month", price: "$199", unit: "for 30 days", limit: 30 },
    focused:    { name: "Focused search", price: "$349", unit: "a month", limit: 60 },
  },


  // Countries you can accept paying customers from. Empty = placeholder shown. decision 4
  supportedCountries: ["United States", "United Kingdom", "United Arab Emirates", "Saudi Arabia", "Qatar", "Kuwait", "Bahrain", "Oman"],
  acceptAllCountries: true,              // true = the form accepts any country; the list above is shown as "where most of our customers are"
  ukAccepted: true,                      // owner decision 30 Dec 2026. Brief section 12 still recommends a UK legal check before taking UK payments

  refundPolicyConfirmed: false,          // decision 5
  responseTime: "",                      // e.g. "within two working days". Empty = not shown.
  founderNamed: true,                    // decision 2
  founderName: "Basil Zaidi",            // confirm spelling

  // Where the application form posts. See GO-LIVE.md. Empty = demo mode (no submission).
  formEndpoint: "https://script.google.com/macros/s/AKfycbz__BxJSvFvr-0gJRWwQyLEJIWROatfMo1Lf67v1RI1r1ZvENTkTM_UKf8ycH1XmXWEEg/exec", // Apps Script web app attached to the SearchJob leads sheet
  calendlyUrl: "",                       // e.g. https://calendly.com/yourname/15min. Empty = no "Book a call" buttons
};

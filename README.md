# SearchJob pilot site

Static site in `site/`, deployed on Netlify (free plan). The application form on `apply.html` is a Netlify Form: submissions and CV files appear under Forms in the Netlify dashboard and are never public.

- `site/config.js`: brand, domain, contact email, prices, Calendly link, countries. Edit this, commit, push; Netlify redeploys in about a minute.
- `src/pages.py` and `src/build.py`: the page copy and the shared header/footer. Run `python3 build.py` inside `src/` and copy the output into `site/`.
- `src/GO-LIVE.md`: setup steps and costs.
- `server-option/`: an optional Node server that does the same form handling on Railway ($5/month) if you ever pass Netlify's free 100 submissions a month.

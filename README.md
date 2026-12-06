# Hemp Building Ventures

Static website for hempbuildingventures.com, served by Cloudflare.

- Site files: `public/` (plain HTML, CSS, JS — no build step)
- Cloudflare config: `wrangler.jsonc` (Workers static assets)

## Edit
Change `public/index.html`. The contact email is set in `public/index.html` and `public/main.js` (`CONTACT_EMAIL`).

## Deploy
Connected to Cloudflare via GitHub: every push to the production branch redeploys.
Manual deploy: `npx wrangler deploy`.

## Saved images
- `assets/originals/` — full-size logo and house photo taken from the old Squarespace site
- `assets/web/` — web-sized house photo, ready to move into `public/images/` when it gets placed on a page

## Content
Resource articles and FAQs live in `scripts/content.py`. After editing, run `python3 scripts/build-pages.py` (regenerates resource pages, homepage FAQ/structured data, sitemap.xml, llms.txt).

## Live deploy (current)
`python3 scripts/build-worker.py` bundles `public/` into `dist/worker.js`, which is uploaded as the
`hempbuildingventures` Worker, attached to hempbuildingventures.com and www (www redirects to the bare domain).

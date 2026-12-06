# Hemp Building Ventures

Static website for hempbuildingventures.com, served by Cloudflare.

- Site files: `public/` (plain HTML, CSS, JS — no build step)
- Cloudflare config: `wrangler.jsonc` (Workers static assets)

## Edit
Change `public/index.html`. The contact email is set in `public/index.html` and `public/main.js` (`CONTACT_EMAIL`).

## Deploy
Connected to Cloudflare via GitHub: every push to the production branch redeploys.
Manual deploy: `npx wrangler deploy`.

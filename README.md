# Mairaj Tech website - SEO build

## 1. Set your domain (REQUIRED before uploading)
Canonicals, sitemap, robots.txt, schema and redirects all need your real domain.
Edit `site.json` -> `"site_url": "https://www.yourdomain.com"` (use the exact version you want Google to index: www or non-www), then:

    pip install pillow        # only needed once
    python3 build.py          # or: SITE_URL=https://www.yourdomain.com python3 build.py

Upload the CONTENTS of the `dist/` folder to your host's public_html (include the hidden `.htaccess`).
Easier: send the domain to Claude and it will rebuild for you.

## 2. Things only you can do (cannot be done from code)
1. Google Search Console -> Add property -> verify (paste the token into `site.json` -> `google_site_verification`, rebuild, upload; or verify by DNS).
2. Search Console -> Sitemaps -> submit `https://yourdomain/sitemap.xml`. Then URL Inspection -> "Request indexing" for the home page and each service page.
3. Bing Webmaster Tools -> import from Search Console (feeds Bing/Copilot/ChatGPT search).
4. Create/claim a Google Business Profile (biggest lead source for local "software house near me" searches).
5. Add your real social profile URLs in `site.json` -> `social` (empty ones are simply not shown).
6. Author bio: replace the placeholder in `site.json` -> `author`. Use `"type": "Person"`, the founder's real name, job title, short bio, LinkedIn URL.
7. Test redirects after upload: `curl -sI http://yourdomain/index.html` should show ONE 301 straight to `https://yourdomain/`.

## 3. Files
- `dist/` upload-ready site (12 pages, robots.txt, sitemap.xml, llms.txt, .htaccess, 404.html)
- `site.json`, `content.py`, `build.py`, `src/` editable source; `tools/check.py` SEO self-test (`python3 tools/check.py`)
- `.htaccess` is for Apache/cPanel. Netlify/Cloudflare Pages use `_redirects` and `_headers` instead (also included).

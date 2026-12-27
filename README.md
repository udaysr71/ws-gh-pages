# Worksheet Maker

Printable maths and phonics worksheets for young children, served by GitHub Pages at **https://ws.kadali.uk**.

## Static and fully local
The site is a single static page with no server code, no sign-up, no analytics and no cookies. Worksheets, answer keys, PDFs and printing are all made in the visitor's browser, and child progress and printed-sheet records stay in that browser's local storage. Nothing is uploaded, and the page's Content-Security-Policy only allows requests to this site itself.

Everything is self-hosted: `index.html` is the app, `sw.js` provides offline mode, `manifest.webmanifest` and `icons/` make it installable, `robots.txt` and `sitemap.xml` help search engines, and `vendor/` holds the PDF library (jsPDF, MIT). The Andika and Fredoka fonts (SIL Open Font License, licences in `vendor/fonts/`) are embedded in `index.html`, so visitors' browsers don't contact any other site.

## Offline mode
After the first visit the site opens without internet. `sw.js` (a service worker) keeps a copy of `index.html` and the PDF library in the visitor's browser. When online, the newest page is always fetched first, so updates arrive as usual; if the network is gone or takes more than 4 seconds, the saved copy is used. It only stores this site's own files and sends nothing anywhere.

## Updates
Every push changes `sw.js` (its cache name is a hash of the files), so browsers fetch the new version. Installed apps check when they open, when they come back to the front, and every hour; when a newer version has downloaded, a bar offers **Reload**. It never reloads by itself, so a sheet being marked is not lost. The version and a **Check for updates** link are at the bottom of the settings panel. Push `index.html` and `sw.js` together.

## Install as an app
Chrome and supported browsers offer to install the site (`manifest.webmanifest` and `icons/`). The **Install app** button in the top bar appears when the browser offers it and opens the browser's own install window. On iPhone and iPad the button explains Safari's **Share → Add to Home Screen**. The installed app uses the same offline copy, so it opens without internet.

## Search engines
`robots.txt` and `sitemap.xml` are included, and `index.html` has a canonical link, sharing tags, a structured description (schema.org WebApplication) and a readable About section. To get the site into Google:
1. Open [Google Search Console](https://search.google.com/search-console) and add the domain `kadali.uk` (verify with the DNS TXT record in Cloudflare) or the URL prefix `https://ws.kadali.uk/`.
2. Sitemaps: submit `https://ws.kadali.uk/sitemap.xml`.
3. URL Inspection: enter `https://ws.kadali.uk/` and select **Request indexing**.
4. On this repo, set **About → Website** to `https://ws.kadali.uk` so the site has a public link.

Indexing usually takes a few days to a couple of weeks.

## Feedback
Feature requests and problems: please [open an issue](https://github.com/udaysr71/ws-gh-pages/issues).

## Publish
1. Upload the contents of this folder to the root of a new public repo (not your existing Pages repo).
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.
3. Cloudflare DNS: CNAME `ws` → `<your-username>.github.io`, Proxy status **DNS only**.
4. When GitHub shows the certificate is ready, tick **Enforce HTTPS**.

## Update
Replace the changed files (usually `index.html` and `sw.js` together) and commit. GitHub Pages updates within about a minute. Visitors who are online get the new version on their next visit; offline visitors keep using their saved copy until they are back online.

Child records are stored only in each visitor's browser. Use **Back up records** / **Restore from backup** in the app to move them to another device.

## Credits
- Pair programmed by [udaysr71](https://github.com/udaysr71) and [Claude](https://claude.ai).
- [jsPDF](https://github.com/parallax/jsPDF) for PDF output (MIT licence).
- [Andika](https://software.sil.org/andika/) by SIL International and [Fredoka](https://fonts.google.com/specimen/Fredoka) by Milena Brandão, both under the SIL Open Font License.
- Pictures are emoji drawn by the visitor's own device.

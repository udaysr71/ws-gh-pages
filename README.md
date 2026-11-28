# Worksheet Maker

Printable maths and phonics worksheets for young children, served by GitHub Pages at **https://ws.kadali.uk**.

## Static and fully local
The site is a single static page with no server code, no sign-up, no analytics and no cookies. Worksheets, answer keys, PDFs and printing are all made in the visitor's browser, and child progress and printed-sheet records stay in that browser's local storage. Nothing is uploaded, and the page's Content-Security-Policy only allows requests to this site itself.

Everything is self-hosted: `index.html` is the app, and `vendor/` holds the PDF library (jsPDF, MIT). The Andika and Fredoka fonts (SIL Open Font License, licences in `vendor/fonts/`) are embedded in `index.html`, so visitors' browsers don't contact any other site.

## Feedback
Feature requests and problems: please [open an issue](https://github.com/udaysr71/ws-gh-pages/issues).

## Publish
1. Upload the contents of this folder to the root of a new public repo (not your existing Pages repo).
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.
3. Cloudflare DNS: CNAME `ws` → `<your-username>.github.io`, Proxy status **DNS only**.
4. When GitHub shows the certificate is ready, tick **Enforce HTTPS**.

## Update
Replace `index.html` and commit. GitHub Pages updates within about a minute; browsers may keep the old copy for up to 10 minutes.

Child records are stored only in each visitor's browser. Use **Back up records** / **Restore from backup** in the app to move them to another device.

## Credits
- Designed, built and tested with [Claude](https://claude.ai) by [Anthropic](https://www.anthropic.com): the worksheet generators, research-based levels and practice modes, sheet codes and marking, and the interface.
- [jsPDF](https://github.com/parallax/jsPDF) for PDF output (MIT licence).
- [Andika](https://software.sil.org/andika/) by SIL International and [Fredoka](https://fonts.google.com/specimen/Fredoka) by Milena Brandão, both under the SIL Open Font License.
- Pictures are emoji drawn by the visitor's own device.

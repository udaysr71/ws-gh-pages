# Worksheet Maker

Printable worksheets for ages 3 to 7: writing, numbers, shapes, time, reading, grammar, Telugu, Hindi, feelings and the world, served by GitHub Pages at **https://ws.kadali.uk**.

## Static and fully local
The site is a single static page with no server code, no sign-up, no analytics and no cookies. Worksheets, answer keys, PDFs and printing are all made in the visitor's browser, and child progress and printed-sheet records stay in that browser's local storage. Nothing is uploaded, and the page's Content-Security-Policy only allows requests to this site itself.

Everything is self-hosted: `index.html` is the app (built from `src/index.html`), `sw.js` provides offline mode, `manifest.webmanifest` and `icons/` make it installable, `robots.txt` and `sitemap.xml` help search engines, and `vendor/` holds the PDF library (jsPDF, MIT). The Andika and Fredoka fonts (SIL Open Font License, licences in `vendor/fonts/`) are embedded in `index.html`, so visitors' browsers don't contact any other site.

## Change the app
Edit the files in `src/`, never the `index.html` in the root: the build overwrites that one. To add a worksheet, copy one of the kinds in `src/sheets.js`, then add a tile to `GALLERY` and ages to `AGES` in `src/index.html`.

| Folder | What it holds |
|---|---|
| `src/` | The app's source: `index.html`, `sheets.js` with the newer worksheets, and `sanskrit.js` with the Sanskrit grammar course, and `pictures.js` with the colouring outlines |
| `tools/` | `build.py`, the template for `sw.js`, `fonts.py`, `pictures.py`, which makes the colouring outlines, and `sanskrit/`, the lessons and word forms of the Sanskrit course (`make.py` writes `src/sanskrit.js`) |
| `tests/` | Checks that run the app in Chrome |

1. Build (Python 3, nothing to install): `python3 tools/build.py`. It writes `index.html`, `sw.js`, `version.json`, `robots.txt` and `sitemap.xml`.
2. Test: `pip install playwright && playwright install chromium`, then `python3 tests/reprint.py` and so on.

| Test | What it checks |
|---|---|
| `reprint.py` | Exact reprints, full storage, backups, the For my child mode, phone layout |
| `theme.py` | Contrast in every window, and one printed page per sheet |
| `everything.py` | Clicks every control on the built site, plus keyboard, offline, blocked storage and small screens |
| `features.py` | Tracing, last setup, next sheet, mixed packs, favourites, progress page |
| `progress.py` | Marking, saving and restoring results |
| `audit.py` | Every sheet type and level: text off the page, overlaps, wrong counts. Known notes: short-a vowel sheets with 10 rows have 12 words, not 20; the "1" and "5" pictures in the Hindi and Telugu letter sheets are reported as overlaps but are not |
| `dots.py` | Dotted tracing letters cover every stroke, and the chosen number of copies is printed |
| `kinds.py` | Works out every answer for the worksheets in `sheets.js`, and checks their sentences and word lists |
| `sanskrit.py` | Derives every Sanskrit noun, number and verb form again from Pāṇini's rules. Needs `pip install vidyut` |
| `answers.py` | Works out every answer again and compares it with the answer key |
| `grammar.py` | a/an, plurals and verbs. Known false alarms: monkeys, keys, octopuses, turkeys |
| `poss.py`, `names.py` | His/her/their sentences and the name boxes |
| `update.py` | Offline mode and the update bar, on the built site |

## Colours
All colours are named at the top of the styles in `src/index.html`. Use the names, not fixed colours. Yellow means selected, navy means an action, and each subject has its own exercise-book colour.

## Reprints
A sheet's saved copy holds everything needed to draw it, so its code prints the same sheet even after the word lists change. The newest 200 are kept in that browser. A sheet *number* gives the same problems only until the word lists or levels change.

## Offline mode
After the first visit the site opens without internet. `sw.js` (a service worker) keeps a copy of `index.html` and the PDF library in the visitor's browser. When online, the newest page is always fetched first, so updates arrive as usual; if the network is gone or takes more than 4 seconds, the saved copy is used. It only stores this site's own files and sends nothing anywhere.

## Updates
Every push changes `sw.js` (its cache name is a hash of the files), so browsers fetch the new version. Installed apps check when they open, when they come back to the front, and every hour; when a newer version has downloaded, a bar offers **Reload**. It never reloads by itself, so a sheet being marked is not lost. The version and a **Check for updates** link are at the bottom of the settings panel. Push `index.html`, `sw.js` and `version.json` together. **Check for updates** compares the open page with `version.json` on the site. After a push, GitHub can take a few minutes to send the new files.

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
Run the build, then commit `src/` together with the files it wrote. GitHub Pages updates within about a minute. Visitors who are online get the new version on their next visit; offline visitors keep using their saved copy until they are back online.

Child records, saved sheets, favourites, mixed packs, your last setup and your own names are stored only in each visitor's browser. Use **Back up records** / **Restore from backup** in the app to move them to another device.

## Credits
- Pair programmed by [udaysr71](https://github.com/udaysr71) and [Claude](https://claude.ai).
- [jsPDF](https://github.com/parallax/jsPDF) for PDF output (MIT licence).
- [Andika](https://software.sil.org/andika/) by SIL International and [Fredoka](https://fonts.google.com/specimen/Fredoka) by Milena Brandão, both under the SIL Open Font License.
- Tracing letters: [Edu SA Beginner](https://fonts.google.com/specimen/Edu+SA+Beginner) made upright, [Mandali](https://fonts.google.com/specimen/Mandali) for Telugu and [Mukta](https://fonts.google.com/specimen/Mukta) for Hindi, all under the SIL Open Font License. `tools/fonts.py` makes the small copies used here.
- Colouring pictures: [Noto Emoji](https://github.com/googlefonts/noto-emoji) by Google, under the Apache License 2.0 (copy in `vendor/noto-emoji-LICENSE.txt`). We changed the artwork into outlines and added some details. The rangoli and the Indian things, such as the damru, thali, rakhi and thela, are our own drawings.
- Sanskrit: letter order and grammar follow the guide at [learnsanskrit.org](https://learnsanskrit.org/guide/) (CC BY 4.0); the words, examples and sheets are our own. Forms are checked with [vidyut](https://github.com/ambuda-org/vidyut).
- Other pictures are emoji drawn by the visitor's own device.

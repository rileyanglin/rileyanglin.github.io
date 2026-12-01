# rileyanglin.github.io

Source for my engineering portfolio: automotive electronics, vehicle repair, fabrication and embedded software.

Live site: https://rileyanglin.github.io

Plain HTML, CSS and a little JavaScript. No build step, no frameworks, no external requests, no tracking. GitHub Pages serves the `main` branch as-is.

## Layout

| Path | What it is |
|---|---|
| `index.html` | Home: featured projects, project index, latest journal entries |
| `about.html`, `journal.html`, `workshop.html` | About and contact, development journal, smaller work |
| `projects/*.html` | One page per project |
| `media/` | Photos, screenshots and video. Provenance in `MEDIA_INDEX.md` |
| `style.css`, `site.js` | All styling and behaviour (search, filters, lightbox, diagrams, replays) |
| `tools/layout.py` | Regenerates the shared `<head>`, header, footer, `sitemap.xml` and `robots.txt` |

## Updating the site

**Quickest way (browser only):** open the file on github.com, press the pencil icon, edit, then "Commit changes". The live site updates in about a minute. Good for journal entries, text fixes and status changes.

**From this PC:** edit the files in `Documents\GitHub\rileyanglin.github.io`, preview with `python -m http.server 8086`, then `git add -A`, `git commit -m "what changed"`, `git push`. Needed for adding photos, new pages or nav changes.

1. **Add a journal entry:** copy the commented template at the top of the entries in `journal.html`, remove the comment markers, put it above the newest entry, and change the date, tags and text. Optionally update the three "Latest from the bench" cards in `index.html`.
2. **Add a project:** copy an existing page in `projects/`, add it to `PAGES` in `tools/layout.py`, add an `archive-item` to `index.html`, then run `python tools/layout.py`.
3. **Change the navigation, footer links or contact details:** edit `NAV` or `CONTACT` in `tools/layout.py` and run it.
4. **Add photos:** use only my own photos. Before adding, strip metadata and blur licence plates, VINs and house numbers. Resize to at most 1600 px. Record the source in `MEDIA_INDEX.md`.
5. Preview locally with `python -m http.server 8086`, then commit and push to `main`. Pages redeploys in about a minute.

Status labels: `status done` (Completed / Built / Prototype / Experience), `status ongoing`, `status concept`. Label anything simulated or illustrative on the page itself.

## Custom domain (later)

All internal links are relative, so the site works unchanged on any domain.

1. Buy the domain, then in the repository's Settings › Pages enter it as the custom domain (GitHub creates a `CNAME` file) and add the DNS records GitHub lists.
2. Change `SITE` in `tools/layout.py` to the new address and run it. That updates canonical links, social previews and the sitemap.
3. Tick "Enforce HTTPS" once the certificate is issued. The old `rileyanglin.github.io` address redirects automatically.

## Licence

Text, photographs and video © Riley Anglin, all rights reserved. Site code (HTML, CSS, JS, `tools/`) may be reused under the MIT licence.

# Manoranjan Lamsal - Portfolio Website

A fast, static portfolio built with plain HTML, CSS and a little JavaScript. No build step, no database, no paid services. It deploys directly on GitHub Pages.

## What is in the folder

```
index.html  about.html  skills.html  case-studies.html
projects.html  blog.html  contact.html  404.html
case-studies/   5 case study templates + _template.html (blank copy)
articles/       3 draft articles + _template.html (blank copy)
css/style.css   all styling
js/main.js      mobile menu, scroll reveal, blog filter
images/         favicon, placeholders, og-default.png (social share image)
assets/         put PDFs and downloads here
tools/set-site-url.py   swaps the placeholder address for your real one
sitemap.xml  robots.txt  .nojekyll
```

## 1. Fill in your content

Everything that still needs your real information is highlighted in yellow on the page and written as `[ADD: ...]`.
To find all of them, search the whole folder for `[ADD` (any code editor has "Find in files").

Do not invent numbers. If a result cannot be verified, leave it out. Do not name your employer; use an anonymized description.

Replace these first:
- **Email**: search for `manoranjanlamsal0@gmail.com` and replace it with your professional email.
- **Photo**: save your photo as `images/profile.webp` (or .jpg), then in `index.html` and `about.html` change `images/profile.webp` to your file and update the alt text. Square, at least 600 px wide.
- **About timeline**: edit the entries in `about.html`.
- **Social image**: `images/og-default.png` (1200x630) is a simple generated card. Replace it with your own if you like.

## 2. Adding your work

**New case study**
1. Copy `case-studies/_template.html` to a new name, for example `case-studies/my-project.html`.
2. Fill it in. Delete the draft notice and the `<meta name="robots" content="noindex, nofollow">` line when it is finished.
3. In `case-studies.html`, copy one `<a class="card ...">` block, then update the link, title and text.
4. Add the URL to `sitemap.xml`.

**New project**: in `projects.html`, copy one `<article class="card">` block into the right section (professional or independent). Keep the badge accurate.

**New article**: copy `articles/_template.html`, write it, then copy a card in `blog.html`. The `data-category` value must match one of the filter buttons. Add the URL to `sitemap.xml` and remove `noindex`.

**Downloads** (CV, reports): put files in `assets/` and link to them with `assets/file-name.pdf`.

Important: the five case studies and three articles ship with `noindex`, so Google does not index empty templates. Remove `noindex` only once a page has real content.

## 3. Site address

The site is already set up for `https://manoranjan-digital.github.io/`, so the repository must be named exactly `manoranjan-digital.github.io`. If you use a different repository name, run `python3 tools/set-site-url.py https://manoranjan-digital.github.io/YOUR-REPO-NAME` after changing the address in the files (or ask me to regenerate them).

## 4. Publish on GitHub Pages (free)

1. Create a free account at github.com if you do not have one.
2. Sign in as `manoranjan-digital`, click **New repository**, and name it exactly `manoranjan-digital.github.io`. This gives the clean address `https://manoranjan-digital.github.io/`. Set it to **Public** and create it.
3. Upload the files: **Add file > Upload files**, drag in the *contents* of this folder (so `index.html` is at the top level of the repo). Include the `css`, `js`, `images`, `case-studies`, `articles`, `assets` and `tools` folders and the hidden `.nojekyll` file if your browser shows it. Commit the changes.
4. Go to **Settings > Pages**. Under **Build and deployment**, set Source to **Deploy from a branch**, Branch **main**, folder **/ (root)**, then Save.
5. Wait one to three minutes. The address appears at the top of the Pages screen.

## 5. Test the live site

- Open every page from the menu and check the mobile menu on your phone.
- Check that images and styles load, and that LinkedIn and email links work.
- Open `/sitemap.xml` and `/robots.txt` on the live address.
- Run **Lighthouse** in Chrome DevTools (Lighthouse tab) on the live URL and fix anything it flags.
- Add the site in Google Search Console and submit the sitemap.
- Share a link in LinkedIn Post Inspector or a chat app to check the preview card.

## 6. Updating later

Edit the file on GitHub (pencil icon) or upload a changed file, then commit. The site refreshes in a minute or two.

## Adding a contact form (optional)

The contact page uses an email link and LinkedIn, so nothing can break. If you want a form, use a free form service such as Formspree or Web3Forms. Create a form there, copy its endpoint address, and add a `<form action="THEIR-ENDPOINT" method="POST">` with `name`, `email` and `message` fields to `contact.html`. Test it by sending yourself a message.

## Notes

- Schema markup contains only your name, title, location and LinkedIn. It has no ratings, reviews or credentials. Add credentials only if they are real.
- Fonts are system fonts, so there are no external requests. Animations respect the reduced-motion setting.
- Use WebP for photos and add `loading="lazy"` to images below the first screen.

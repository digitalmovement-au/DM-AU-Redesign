# Digital Movement – Homepage Redesign

A redesign of https://digitalmovement.com.au/ – homepage plus inner pages.

## Pages
- `index.html` – homepage
- `who-we-are/`, `seo/`, `google-ads/`, `social-media-marketing/`, `web-design/`, `website-development/`, `contact-us/` – inner pages

Shared styles and scripts live in `assets/css/site.css` and `assets/js/site.js`.

## Editing inner pages
Inner pages are generated: header, menu, reviews strip, footer and floating widgets are copied from `index.html`, and each page's copy comes from `tools/content/<page>.md` (taken from the live site). After changing the homepage's shared parts or any content file, run:

    python3 tools/build_pages.py

The build also stamps the CSS/JS links with a version number so browsers always load the latest styles.

Live preview: https://digitalmovement-au.github.io/DM-AU-Redesign/

(`version-1/` redirects to the homepage so older links keep working.)

## Content
All copy, contact details, links and images come from the live site. No testimonials, logos or statistics were added.

## Forms
Field names match the live Contact Form 7 forms:
- Hero form: `FullName`, `BusinessName`, `email`, `PhoneNo`, `service`, `Message`
- Free Audit modal: `yourname`, `email`, `number`

Submits are front-end only in this concept (validation + CF7's default success message). When integrating, point them at the existing CF7 form and keep reCAPTCHA and the honeypot fields.

## Assets
Images are linked from `digitalmovement.com.au/wp-content/uploads/…`. Move them into the theme when building.

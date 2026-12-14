# Digital Movement – Homepage Redesign

A homepage concept for https://digitalmovement.com.au/, built as one self-contained HTML page: `index.html` at the repo root.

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

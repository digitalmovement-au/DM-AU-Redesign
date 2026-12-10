# Digital Movement – Homepage Redesign Concepts

Two homepage concepts for https://digitalmovement.com.au/, built as self-contained HTML pages.

| | Version 1 – Premium Modern Agency | Version 2 – Modern SaaS-Inspired |
|---|---|---|
| File | `version-1/index.html` | `version-2/index.html` |
| Hero | Blue gradient sky, centered oversized headline, horizontal form bar + 3D floating card arc | White / light-blue, dashboard visual, CTA buttons |
| Contact form | In the hero, the promo band and the contact section; "Free Audit" tab opens a modal | All primary CTAs open one modal (Free Proposal / Free Audit tabs) |
| Services | Sticky stacking cards | Interactive tabbed cards |
| Type | Plus Jakarta Sans | Sora + Manrope |

Open `index.html` at the repo root to switch between the two.

## Content
All copy, contact details, links, images and video come from the live site. Service blurbs are the opening lines of each existing service page. No testimonials, logos or statistics were added; the floating UI cards and dashboard are illustrative and carry no figures.

## Forms
Field names match the live Contact Form 7 forms:
- Hero form: `yourname`, `email`, `number`
- Proposal form: `yourname`, `businessname`, `email`, `number`
- Get In Touch / Free Audit: `FullName`, `email`, `PhoneNo`, `BusinessName`, `service`, `Message`

Submits are front-end only in these concepts (validation + CF7's default success message). When integrating, point them at the existing CF7 form and keep reCAPTCHA and the honeypot fields.

## Assets
Images and video are linked from `digitalmovement.com.au/wp-content/uploads/…`. Move them into the theme when building.

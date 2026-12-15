#!/usr/bin/env python3
"""Build the inner pages from the homepage's shared parts + tools/content/*.md.

Run from the repo root:  python3 tools/build_pages.py

Shared parts are copied from index.html each time, so header, menu, reviews
strip, footer and floating widgets always match the homepage. Page copy lives
in tools/content/<slug>.md (taken from digitalmovement.com.au).
"""
import html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UP = 'https://www.digitalmovement.com.au/wp-content/uploads/'
SLUGS = ['who-we-are', 'seo', 'google-ads', 'social-media-marketing', 'web-design', 'website-development', 'contact-us']
NAV_LABEL = {'who-we-are': 'Why Us', 'seo': 'SEO', 'google-ads': 'Google Ads', 'social-media-marketing': 'Socials',
             'web-design': 'Websites', 'website-development': 'Websites', 'contact-us': 'Contact'}
CRUMB = {'who-we-are': 'Who We Are', 'seo': 'SEO', 'google-ads': 'Google Ads', 'social-media-marketing': 'Social Media Marketing',
         'web-design': 'Web Design', 'website-development': 'Website Development', 'contact-us': 'Contact Us'}

# Page-level choices (hero wording comes from each live page's title/description)
PAGES = {
    'who-we-are': dict(kick='Who we are', h1='Digital marketing company <span>Melbourne</span>', side_art='2025/10/who-1.png'),
    'seo': dict(kick='SEO', h1='SEO agency <span>Melbourne</span>', intro_img='2025/11/seo-image.png'),
    'google-ads': dict(kick='Google Ads', h1='Google Ads agency <span>Melbourne</span>', intro_img='2022/03/get-started.png'),
    'social-media-marketing': dict(kick='Social media marketing', h1='Social media marketing <span>agency Melbourne</span>', intro_img='2022/03/semimag.png'),
    'web-design': dict(kick='Web design', h1='Web design agency <span>Melbourne</span>', intro_img='2022/03/webdevlopmentbusiness.png'),
    'website-development': dict(kick='Website development', h1='Website development <span>Melbourne</span>', side_art='2022/03/webdevlopmentbusiness.png', intro_img='2022/03/team-result.jpg'),
    'contact-us': dict(kick='Contact us', h1='Contact us today and start <span>growing your business</span>'),
}
FEATURED_URL = {'seo': 'https://apexaesthetics.com.au/'}

CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
PHONE = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
ICON = {
    'phone': '<svg viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    'mail': '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    'pin': '<svg viewBox="0 0 24 24"><path d="M12 22s7-6.1 7-12a7 7 0 0 0-14 0c0 5.9 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
}

e = lambda t: html.escape(t, quote=False)

_I = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
BEN_ICONS = [
    _I('<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>'),                       # trending up
    _I('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>'),  # target
    _I('<path d="M4 20h16"/><path d="M7 16V10"/><path d="M12 16V6"/><path d="M17 16v-4"/>'),  # chart
    _I('<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.8 6.6 19.5l1.2-6-4.5-4.2 6.1-.7z"/>'),  # star
    _I('<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>'),                # search
    _I('<path d="M3 11v2a1 1 0 0 0 1 1h3l5 4V6L7 10H4a1 1 0 0 0-1 1z"/><path d="M16 9a4 4 0 0 1 0 6"/><path d="M19 6a8 8 0 0 1 0 12"/>'),  # megaphone
    _I('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9"/><path d="M16 3.1a4 4 0 0 1 0 7.8"/>'),  # users
    _I('<path d="M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.2 2.2 0 0 0-2.9-.1z"/><path d="M12 15l-3-3a22 22 0 0 1 2-4A13 13 0 0 1 22 2c0 2.7-.8 7.5-6 11a22 22 0 0 1-4 2z"/>'),  # rocket
]
BADGE_STAR = _I('<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.8 6.6 19.5l1.2-6-4.5-4.2 6.1-.7z"/>')
BADGE_SHIELD = _I('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>')


def tidy(t):
    """Light copy-edit: the live site shouts single words in capitals; keep them but fix spacing."""
    return re.sub(r'\s+', ' ', t).strip()


def parse(slug):
    d = dict(sections=[], featured=None, title='', desc='')
    cur = None
    for raw in open(os.path.join(ROOT, 'tools', 'content', slug + '.md'), encoding='utf-8'):
        line = raw.rstrip('\n')
        if not line.strip():
            continue
        if line.startswith('TITLE:'):
            d['title'] = line[6:].strip()
        elif line.startswith('DESC:'):
            d['desc'] = line[5:].strip()
        elif line.startswith('FEATURED:'):
            m = re.match(r'FEATURED:\s*(.+?) — (.+?) \(logo (U/\S+?)\)(?: url (\S+))?$', line)
            if m:
                d['featured'] = dict(name=m.group(1), text=m.group(2), logo=m.group(3)[2:], url=m.group(4) or FEATURED_URL.get(slug))
            else:
                m = re.match(r'FEATURED:\s*(.+?) — (.+?) \(logo (U/\S+?), image', line)
                d['featured'] = dict(name=m.group(1), text=m.group(2), logo=m.group(3)[2:], url=FEATURED_URL.get(slug))
        elif line.startswith('OTHER IMG') or line.startswith('FORM'):
            continue
        elif line.startswith('## '):
            cur = dict(h=line[3:].strip(), paras=[], bullets=[], steps=[], cta=None)
            d['sections'].append(cur)
        elif line.startswith('### STEP '):
            m = re.match(r'### STEP (.+?)(?: \(img (U/\S+)\))?$', line)
            cur['steps'].append(dict(h=m.group(1), img=(m.group(2) or '')[2:], paras=[], bullets=[], cta=None))
        elif line.startswith('- '):
            (cur['steps'][-1] if cur['steps'] else cur)['bullets'].append(tidy(line[2:]))
        elif line.startswith('CTA:'):
            (cur['steps'][-1] if cur['steps'] else cur)['cta'] = line[4:].strip()
        else:
            tgt = cur['steps'][-1] if cur and cur['steps'] else cur
            if tgt is not None:
                # text that follows a bullet list stays after the list
                (tgt.setdefault('after', []) if tgt['bullets'] else tgt['paras']).append(tidy(line))
    return d


def split_title(h):
    """Wrap the last ~half of a heading in <span> for the gradient."""
    words = h.split()
    k = max(1, len(words) // 2)
    return e(' '.join(words[:k])) + ' <span>' + e(' '.join(words[k:])) + '</span>'


def shared():
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    head_tail = s[s.index('<link rel="preconnect"'):s.index('</head>')]
    top = s[s.index('<header class="nav"'):s.index('<main>')]
    gi = s.index('<div class="gr-pin">')
    gj = s.index('<div class="sv-pin">')
    reviews = s[gi:gj].rstrip()
    # the Industries block sits inside the homepage reviews; inner pages keep reviews only
    reviews = re.sub(r'\n<!--sectors-->.*?<!--/sectors-->\n', '', reviews, flags=re.S)
    reviews = re.sub(r'<!--logos-->.*?<!--/logos-->\n', '', reviews, flags=re.S)
    reviews = reviews.replace('aria-labelledby="cl-title"', 'aria-label="Google reviews"')
    foot = s[s.index('<footer class="ft">'):s.index('</body>')]
    def sect(marker):
        i = s.index(marker)
        return s[i:s.index('</section>', i) + 10]
    why = sect('<section class="why"') + '\n' + sect('<section class="wks"')
    team = open(os.path.join(ROOT, 'tools', 'partials', 'team.html'), encoding='utf-8').read()
    fi = s.index('<form class="dock rv" id="hero-form"')
    form = s[fi:s.index('</form>', fi) + 7]
    icons = re.findall(r'<link rel="(?:icon|apple-touch-icon)"[^>]*>|<meta name="msapplication-TileImage"[^>]*>', s)
    return dict(head_tail=head_tail, top=top, reviews=reviews, foot=foot, form=form, why=why, team=team, icons='\n'.join(icons))


def relink(chunk, slug):
    """Make homepage-relative links work one folder down, and mark the current menu item."""
    chunk = re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|\.\./|data:)([^"]*)"',
                   lambda m: f'{m.group(1)}="../{m.group(2)}"' if m.group(2) not in ('./',) else f'{m.group(1)}="../"', chunk)
    chunk = chunk.replace(' class="cur">Home<', '>Home<')
    label = NAV_LABEL[slug]
    chunk = re.sub(r'(<nav class="mx-links"[^>]*>.*?)(<a href="[^"]*" style="--i:\d+")(>' + re.escape(label) + '<)',
                   lambda m: m.group(1) + m.group(2) + ' class="cur"' + m.group(3), chunk, count=1, flags=re.S)
    return chunk


def btns(primary='Get a free proposal', light=False):
    second = 'btn btn-white' if light else 'btn btn-line'
    return (f'<a class="btn btn-coral" href="#ft-form">{primary} <span class="ar">↗</span></a>'
            f'<a class="{second}" href="tel:1300988161">{PHONE} 1300 988 161</a>')


def lede_for(slug, d):
    if slug == 'who-we-are':
        return d['sections'][1]['paras'][0]
    if slug == 'contact-us':
        return d['sections'][0]['paras'][0]
    return d['desc'] or ''


def meta_desc(t, n=158):
    """First sentence, kept under ~160 characters for search results."""
    first = re.split(r'(?<=[.!?])\s', t)[0]
    return first if len(first) <= n else first[:n - 1].rsplit(' ', 1)[0] + '…'


def hero(slug, d, P, S):
    lede = lede_for(slug, d)
    side = f'<div class="ph-form">{S["form"]}</div>'
    chips = ''
    if slug == 'contact-us':
        chips = ('<div class="ph-chips">'
                f'<a class="ph-chip" href="tel:1300988161"><i>{ICON["phone"]}</i><span><small>Call us</small><b>1300 988 161</b></span></a>'
                f'<a class="ph-chip" href="mailto:office@digitalmovement.com.au"><i>{ICON["mail"]}</i><span><small>Email us</small><b>office@digitalmovement.com.au</b></span></a>'
                f'<a class="ph-chip" href="https://www.google.com/maps/search/?api=1&amp;query=Level+3%2C+480+Collins+Street+Melbourne+VIC+3000" target="_blank" rel="noopener"><i>{ICON["pin"]}</i><span><small>Visit us</small><b>Level 3, 480 Collins Street, Melbourne VIC 3000</b></span></a>'
                '</div>')
    cta = ('<a class="btn btn-coral" href="#ft-form">Get a free proposal <span class="ar">↗</span></a>'
           f'<a class="btn btn-line" href="tel:1300988161">{PHONE} Call 1300 988 161</a>')
    return f'''<section class="ph" aria-labelledby="ph-title">
  <div class="hv" aria-hidden="true"><canvas class="hv-fx"></canvas><span class="hv-tint"></span></div>
  <div class="ip-in">
    <div class="ph-l">
      <nav class="ph-crumbs" aria-label="Breadcrumb"><a href="../">Home</a><span aria-hidden="true">/</span><span aria-current="page">{CRUMB[slug]}</span></nav>
      <span class="ip-kick ph-kick">{e(P["kick"])}</span>
      <h1 id="ph-title" class="ph-h1">{P["h1"]}</h1>
      <p class="ph-lede">{e(lede)}</p>
      <div class="ph-cta">{cta}</div>{chips}
    </div>
    <div class="ph-side">{side}</div>
  </div>
</section>'''


def featured(d):
    f = d.get('featured')
    if not f:
        return ''
    visit = (f'<a class="btn btn-coral" href="{f["url"]}" target="_blank" rel="noopener">Visit website <span class="ar">↗</span></a>' if f.get('url') else '')
    return f'''<section class="ip-feat" aria-label="Featured client">
  <div class="ip-in">
    <div class="ip-feat-card">
      <span class="ip-kick">Featured client</span>
      <div class="ip-feat-logo"><img src="{UP}{f["logo"]}" alt="{e(f["name"])}" loading="lazy" decoding="async"></div>
      <p>{e(f["text"])}</p>
      {visit}
    </div>
  </div>
</section>'''


def prose(paras):
    out = []
    for p in paras:
        out.append(f'<p>{e(p)}</p>')
    return '<div class="ip-prose">' + ''.join(out) + '</div>'


def split(sec, img, rev=False, tint=False, kick='', drop_first=False, bullets_inline=True):
    """Editorial block: big lead paragraph, the rest behind Read more, framed visual with badges."""
    paras = sec['paras'][1:] if drop_first else sec['paras']
    lead, rest = (paras[0], paras[1:]) if paras else ('', [])
    after = sec.get('after', [])
    bl = ''
    if sec['bullets'] and bullets_inline:
        bl = '<ul class="ip-ticks">' + ''.join(f'<li>{e(b)}</li>' for b in sec['bullets']) + '</ul>'
    more_inner = prose(rest) + bl + (prose(after) if after else '')
    more = ''
    if rest or bl or after:
        more = (f'<details class="ip-more"><summary><span class="m-open">Read more</span><span class="m-close">Read less</span>'
                f'<i aria-hidden="true"></i></summary><div class="ip-more-body">{more_inner}</div></details>')
    media = ''
    if img:
        media = (f'<figure class="ip-visual"><div class="ip-visual-frame"><img src="{UP}{img}" alt="" loading="lazy" decoding="async"></div>'
                 f'<span class="ip-badge b1"><i>{BADGE_STAR}</i><b>5-star rated</b><small>agency</small></span>'
                 f'<span class="ip-badge b2"><i>{BADGE_SHIELD}</i><b>Results</b><small>guaranteed</small></span></figure>')
    k = f'<span class="ip-kick">{e(kick)}</span>' if kick else ''
    return f'''<section class="ip-sec ip-ed{' tint' if tint else ''}">
  <div class="ip-in ip-ed-grid{' rev' if rev else ''}">
    <div class="ip-ed-text">
      {k}<h2 class="ip-title">{split_title(sec["h"])}</h2>
      <p class="ip-ed-lead">{e(lead)}</p>
      {more}
      <div class="ip-actions">{btns()}</div>
    </div>
    {media}
  </div>
</section>'''


def _old_split(sec, img, rev=False, tint=False, kick='', drop_first=False, bullets_inline=True):
    paras = sec['paras'][1:] if drop_first else sec['paras']
    bl = ''
    if sec['bullets'] and bullets_inline:
        bl = '<ul class="ip-ticks">' + ''.join(f'<li>{e(b)}</li>' for b in sec['bullets']) + '</ul>'
    media = f'<div class="ip-media"><img src="{UP}{img}" alt="" loading="lazy" decoding="async"></div>' if img else ''
    k = f'<span class="ip-kick">{e(kick)}</span>' if kick else ''
    return f'''<section class="ip-sec{' tint' if tint else ''}">
  <div class="ip-in ip-split{' rev' if rev else ''}">
    <div>
      {k}<h2 class="ip-title">{split_title(sec["h"])}</h2>
      {prose(paras)}{bl}{prose(sec.get('after', [])) if sec.get('after') else ''}
      <div class="ip-actions">{btns()}</div>
    </div>
    {media}
  </div>
</section>'''


def benefits(sec, kick='What you get'):
    lead = ''.join(f'<p>{e(p)}</p>' for p in sec['paras'])
    foot = ''.join(f'<p class="ip-bento-note">{e(t)}</p>' for t in sec.get('after', []) + ([sec['cta']] if sec.get('cta') else []))
    cards = ''.join(f'<li class="ip-bcard"><i>{BEN_ICONS[i % len(BEN_ICONS)]}</i><b class="ip-bnum">{i + 1:02d}</b><span>{e(t)}</span></li>'
                    for i, t in enumerate(sec['bullets']))
    n = len(sec['bullets'])
    return f'''<section class="ip-bento-sec">
  <div class="ip-in ip-bento">
    <div class="ip-bento-feature">
      <span class="ip-kick">{e(kick)}</span>
      <h2 class="ip-title">{split_title(sec["h"])}</h2>
      <div class="ip-bento-lead">{lead}</div>
      {foot}
      <a class="btn btn-white" href="#ft-form">Get a free proposal <span class="ar">↗</span></a>
      <div class="ip-bento-proof"><b>5.0</b><span class="st" aria-hidden="true">★★★★★</span><small>Rated by 100 businesses on Google</small></div>
    </div>
    <ul class="ip-bento-grid n{min(n, 8)}">{cards}</ul>
  </div>
</section>'''


def _old_benefits(sec, kick='What you get'):
    lead = ''.join(f'<p class="ip-lead">{e(p)}</p>' for p in sec['paras'])
    tail = ''
    # a closing sentence after the list on the live site is kept as the footer line
    items = ''.join(f'<li><i>{CHECK}</i><span>{e(b)}</span></li>' for b in sec['bullets'])
    foot_line = ''.join(f'<p>{e(t)}</p>' for t in sec.get('after', []) + ([sec['cta']] if sec.get('cta') else []))
    return f'''<section class="ip-ben">
  <div class="ip-in">
    <div class="ip-head"><span class="ip-kick">{e(kick)}</span><h2 class="ip-title">{split_title(sec["h"])}</h2>{lead}</div>
    <ul class="ip-checks">{items}</ul>
    <div class="ip-ben-foot">{foot_line}<a class="btn btn-coral" href="#ft-form">Get a free proposal <span class="ar">↗</span></a></div>
  </div>
</section>'''


def process(sec, slug):
    lead = ''.join(f'<p class="ip-lead">{e(p)}</p>' for p in sec['paras'])
    rows = []
    for i, st in enumerate(sec['steps']):
        img = f'<div class="ip-step-img"><img src="{UP}{st["img"]}" alt="" loading="lazy" decoding="async"></div>' if st['img'] else ''
        paras = st['paras']
        first, rest = (paras[0], paras[1:]) if paras else ('', [])
        bl = '<ul class="ip-ticks">' + ''.join(f'<li>{e(b)}</li>' for b in st['bullets']) + '</ul>' if st['bullets'] else ''
        extra = prose(rest) + bl + (prose(st['after']) if st.get('after') else '')
        more = (f'<details class="ip-more sm"><summary><span class="m-open">Read more</span><span class="m-close">Read less</span><i aria-hidden="true"></i></summary>'
                f'<div class="ip-more-body">{extra}</div></details>') if (rest or bl or st.get('after')) else ''
        cta = f'<a class="ip-link" href="#ft-form">{e(st["cta"])} <span aria-hidden="true">→</span></a>' if st.get('cta') else ''
        rows.append(f'''<li class="ip-step{' alt' if i % 2 else ''}">
      <div class="ip-step-num" aria-hidden="true">{i + 1:02d}</div>
      <div class="ip-step-card">
        <span class="ip-step-k">Step {i + 1:02d}</span>
        <h3>{e(st["h"])}</h3>
        <p class="ip-step-lead">{e(first)}</p>
        {more}{cta}
      </div>
      {img}
    </li>''')
    return f'''<section class="ip-sec tint ip-proc">
  <div class="ip-in">
    <div class="ip-head"><span class="ip-kick">Our process</span><h2 class="ip-title">{split_title(sec["h"])}</h2>{lead}</div>
    <ol class="ip-timeline">{''.join(rows)}</ol>
  </div>
</section>'''


def _old_process(sec, slug):
    lead = ''.join(f'<p class="ip-lead">{e(p)}</p>' for p in sec['paras'])
    tabs, panels = [], []
    for i, st in enumerate(sec['steps']):
        tid, pid = f'{slug}-t{i}', f'{slug}-p{i}'
        sel = 'true' if i == 0 else 'false'
        tabs.append(f'<button type="button" role="tab" id="{tid}" aria-controls="{pid}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}" class="ip-tab"><b>{i + 1:02d}</b><span>{e(st["h"])}</span></button>')
        img = f'<div class="ip-pimg"><img src="{UP}{st["img"]}" alt="" loading="lazy" decoding="async"></div>' if st['img'] else ''
        bl = '<ul>' + ''.join(f'<li>{e(b)}</li>' for b in st['bullets']) + '</ul>' if st['bullets'] else ''
        bl += prose(st['after']) if st.get('after') else ''
        cta = f'<a class="ip-link" href="#ft-form">{e(st["cta"])} <span aria-hidden="true">→</span></a>' if st.get('cta') else ''
        panels.append(f'<div class="ip-panel{" in" if i == 0 else ""}" role="tabpanel" id="{pid}" aria-labelledby="{tid}"{"" if i == 0 else " hidden"}>{img}<div class="ip-pbody"><h3>{e(st["h"])}</h3>{prose(st["paras"])}{bl}{cta}</div></div>')
    return f'''<section class="ip-sec tint ip-proc">
  <div class="ip-in">
    <div class="ip-head"><span class="ip-kick">Our process</span><h2 class="ip-title">{split_title(sec["h"])}</h2>{lead}</div>
    <div class="ip-tabs">
      <div class="ip-tablist" role="tablist" aria-label="{e(sec["h"])}">{''.join(tabs)}</div>
      <div>{''.join(panels)}</div>
    </div>
  </div>
</section>'''


def cta_band():
    return f'''<section class="ip-ctaw">
  <div class="ip-in">
    <div class="ip-cta">
      <span class="ip-kick">Free consultation</span>
      <h2>Ready to rapidly grow your business? <span>Book a free consultation!</span></h2>
      <p>With the best digital marketing agency in your corner, your growth is guaranteed</p>
      <div class="ip-actions">{btns(light=True)}</div>
    </div>
  </div>
</section>'''


def text_band(sec, kick):
    lead = ''.join(f'<p class="ip-lead">{e(p)}</p>' for p in sec['paras'])
    return f'''<section class="ip-ben">
  <div class="ip-in">
    <div class="ip-head"><span class="ip-kick">{e(kick)}</span><h2 class="ip-title">{split_title(sec["h"])}</h2>{lead}</div>
    <div class="ip-ben-foot"><a class="btn btn-coral" href="#ft-form">Get a free proposal <span class="ar">↗</span></a></div>
  </div>
</section>'''


# ---------------------------------------------------------------------------
# v3 section layouts: calmer, editorial (no numbered cards, badges or labels)
# ---------------------------------------------------------------------------
TICK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'


def _more(paras, bullets=(), after=()):
    inner = prose(list(paras)) if paras else ''
    if bullets:
        inner += '<ul class="ip-ticks">' + ''.join(f'<li>{e(b)}</li>' for b in bullets) + '</ul>'
    if after:
        inner += prose(list(after))
    if not inner:
        return ''
    return (f'<details class="ip-more"><summary><span class="m-open">Read more</span><span class="m-close">Show less</span></summary>'
            f'<div class="ip-more-body">{inner}</div></details>')


def split(sec, img, rev=False, tint=False, kick='', drop_first=False, bullets_inline=True):
    paras = sec['paras'][1:] if drop_first else sec['paras']
    lead, rest = (paras[0], paras[1:]) if paras else ('', [])
    media = f'<figure class="ip-pic"><img src="{UP}{img}" alt="" loading="lazy" decoding="async"></figure>' if img else ''
    return f'''<section class="ip-sec ip-ed{' tint' if tint else ''}">
  <div class="ip-in ip-ed-grid{' rev' if rev else ''}">
    <div class="ip-ed-text">
      <h2 class="ip-title">{split_title(sec["h"])}</h2>
      <p class="ip-ed-lead">{e(lead)}</p>
      {_more(rest, sec['bullets'] if bullets_inline else (), sec.get('after', []))}
      <div class="ip-actions">{btns()}</div>
    </div>
    {media}
  </div>
</section>'''


def benefits(sec, kick=''):
    lead = ''.join(f'<p>{e(p)}</p>' for p in sec['paras'])
    note = ''.join(f'<p class="ip-note">{e(t)}</p>' for t in sec.get('after', []) + ([sec['cta']] if sec.get('cta') else []))
    items = ''.join(f'<li>{TICK}<span>{e(t)}</span></li>' for t in sec['bullets'])
    return f'''<section class="ip-list-sec">
  <div class="ip-in ip-list-grid">
    <div class="ip-list-intro">
      <h2 class="ip-title">{split_title(sec["h"])}</h2>
      <div class="ip-list-lead">{lead}</div>
      {note}
      <div class="ip-actions"><a class="btn btn-coral" href="#ft-form">Get a free proposal <span class="ar">↗</span></a></div>
      <p class="ip-rating"><b>5.0</b> <span aria-hidden="true">★★★★★</span> from 100 Google reviews</p>
    </div>
    <ul class="ip-list">{items}</ul>
  </div>
</section>'''


def process(sec, slug):
    lead = ''.join(f'<p class="ip-lead">{e(p)}</p>' for p in sec['paras'])
    rows = []
    for i, st in enumerate(sec['steps']):
        paras = st['paras']
        first, rest = (paras[0], paras[1:]) if paras else ('', [])
        img = f'<figure class="ip-pic sm"><img src="{UP}{st["img"]}" alt="" loading="lazy" decoding="async"></figure>' if st['img'] else ''
        cta = f'<a class="ip-link" href="#ft-form">{e(st["cta"])} <span aria-hidden="true">→</span></a>' if st.get('cta') else ''
        show_list = st['bullets'] and not rest
        visible_list = ('<ul class="ip-ticks">' + ''.join(f'<li>{e(b)}</li>' for b in st['bullets']) + '</ul>') if show_list else ''
        rows.append(f'''<article class="ip-row{' rev' if i % 2 else ''}">
      {img}
      <div class="ip-row-text">
        <h3>{e(st["h"])}</h3>
        <p>{e(first)}</p>{visible_list}
        {_more(rest, () if show_list else st['bullets'], st.get('after', []))}
        {cta}
      </div>
    </article>''')
    return f'''<section class="ip-sec tint ip-proc">
  <div class="ip-in">
    <div class="ip-head"><h2 class="ip-title">{split_title(sec["h"])}</h2>{lead}</div>
    <div class="ip-rows">{''.join(rows)}</div>
  </div>
</section>'''


def text_band(sec, kick=''):
    paras = ''.join(f'<p>{e(p)}</p>' for p in sec['paras'])
    return f'''<section class="ip-list-sec">
  <div class="ip-in ip-band">
    <h2 class="ip-title">{split_title(sec["h"])}</h2>
    <div class="ip-band-text">{paras}<div class="ip-actions"><a class="btn btn-coral" href="#ft-form">Get a free proposal <span class="ar">↗</span></a></div></div>
  </div>
</section>'''


def cta_band():
    return f'''<section class="ip-ctaw">
  <div class="ip-in">
    <div class="ip-cta">
      <h2>Ready to rapidly grow your business? <span>Book a free consultation!</span></h2>
      <p>With the best digital marketing agency in your corner, your growth is guaranteed</p>
      <div class="ip-actions">{btns(light=True)}</div>
    </div>
  </div>
</section>'''


def main_for(slug, d, P, S):
    parts = [hero(slug, d, P, S)]
    secs = d['sections']
    if slug == 'who-we-are':
        s0, s1, s2 = secs[0], secs[1], secs[2]
        parts.append(split(s0, '2025/10/who-2.png', kick='Why Digital Movement'))
        parts.append(split(s1, '2025/10/who-3.png', rev=True, tint=True, kick='Our team', drop_first=True))
        parts.append(text_band(s2, 'Who we are'))
        parts.append(relink(S['why'], slug))
        parts.append(relink(S['team'], slug))
        parts.append(relink(S['reviews'], slug))
        parts.append(cta_band())
    elif slug == 'contact-us':
        pass  # the footer's Get In Touch block (form, details, map) follows the hero directly
    else:
        intro, ben, proc = secs[0], secs[1], secs[2]
        parts.append(split(intro, P.get('intro_img'), kick='Why choose us'))
        parts.append(benefits(ben))
        parts.append(process(proc, slug))
        parts.append(relink(S['reviews'], slug))
        parts.append(cta_band())
    return '\n\n'.join(parts)


def stamp_assets():
    """Add ?v=<hash> to the shared CSS/JS links so browsers never use stale copies."""
    import hashlib
    h = hashlib.md5()
    for f in ('assets/css/site.css', 'assets/js/site.js'):
        h.update(open(os.path.join(ROOT, f), 'rb').read())
    v = h.hexdigest()[:8]
    ip = os.path.join(ROOT, 'index.html')
    s = open(ip, encoding='utf-8').read()
    s = re.sub(r'(assets/(?:css/site\.css|js/site\.js))(\?v=\w+)?', r'\1?v=' + v, s)
    open(ip, 'w', encoding='utf-8').write(s)
    return v


def build():
    stamp_assets()
    S = shared()
    for slug in SLUGS:
        d, P = parse(slug), PAGES[slug]
        body_cls = 'ip-page' + (' ip-contact' if slug == 'contact-us' else '')
        page = f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{S["icons"]}
<title>{e(d["title"])}</title>
<meta name="description" content="{html.escape(d["desc"] or meta_desc(lede_for(slug, d)))}">
{S["head_tail"].replace('href="assets/', 'href="../assets/')}</head>
<body class="{body_cls}">

{relink(S["top"], slug)}
<main>
{main_for(slug, d, P, S)}
</main>

{relink(S["foot"], slug)}</body>
</html>
'''
        os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
        if slug == 'contact-us':
            page = page.replace('href="#ft-form"', 'href="#hero-form"')
        open(os.path.join(ROOT, slug, 'index.html'), 'w', encoding='utf-8').write(page)
        print('built', slug)


if __name__ == '__main__':
    build()

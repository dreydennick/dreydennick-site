#!/usr/bin/env python3
# Generates cases/<slug>.html from the content base + per-case galleries
import re, os, html

BASE = open('/mnt/user-data/outputs/dreydennick_content_v2.md', encoding='utf-8').read()
OUT = '/home/claude/site-src/cases'
os.makedirs(OUT, exist_ok=True)
WIX = 'https://static.wixstatic.com/media/'
GA = '../assets/img/gallery/'

def wix(f):
    return f'{WIX}{f}'

CASES = [
 dict(slug='chiquititas', og='../assets/img/gallery/chq-live-1.jpg', head='CHIQUITITAS / KTANTANOT', year='2026', venue='toMix · Expo Tel Aviv, Israel / Buenos Aires, Argentina', cat='Musical · LED scenography',
      local='../assets/img/chiquititas-poster.jpg', mode='poster',
      heroVideo='../assets/video/chq-reel.mp4', heroPoster='../assets/img/chq-reel-poster.jpg',
      extra='<figure class="case__figure case__figure--wide"><video src="../assets/video/chq-reel.mp4" poster="../assets/img/chq-reel-poster.jpg" controls loop muted playsinline preload="none"></video></figure>',
      galleryLabel='Concept — The Screen World',
      gallery2Label='On Stage — Expo Tel Aviv',
      gallery2=[('../assets/img/gallery/chq-live-1.jpg', 'Saverio\'s circus — live at Expo'), ('../assets/img/gallery/chq-live-3.jpg', 'The staircase conservatory — LED wall behind the cast'), ('../assets/img/gallery/chq-live-2.jpg', 'Dance on the tables'), ('../assets/img/gallery/chq-live-4.jpg', 'The great window'), ('../assets/img/gallery/chq-live-5.jpg', 'The mansion facade')],
      gallery=[('../assets/img/gallery/chq-1.jpg', 'Show curtain — Chiquititas'), ('../assets/img/gallery/chq-2.jpg', 'Buenos Aires street — Living Interior'), ('../assets/img/gallery/chq-3.jpg', ''), ('../assets/img/gallery/chq-4.jpg', ''), ('../assets/img/gallery/chq-5.jpg', 'Hogar de Niños — night'), ('../assets/img/gallery/chq-6.jpg', 'Rincón de Luz — ruined'), ('../assets/img/gallery/chq-7.jpg', 'Rincón — faded roses (state morph)'), ('../assets/img/gallery/chq-8.jpg', 'Art Nouveau flora — detail'), ('../assets/img/gallery/chq-9.jpg', 'Vertical triptych — factory, staircase, precinct')]),
 dict(slug='exodus-yossi-harel-prize', head='EXODUS — YOSSI HAREL PRIZE', year='2026',
      venue='Beit HaPalmach — Melavei HaShayarot Hall, Tel Aviv, Israel',
      cat='Ceremony · video art & LED scenography',
      local='../assets/img/exodus-hero-v2.jpg', mode='poster',
      galleryLabel='Concept — Stage Mock-ups', galleryLabelHe='קונספט — הדמיות במה', galleryWide=True,
      gallery2Label='At the Ceremony — Beit HaPalmach', gallery2LabelHe='בטקס — בית הפלמ״ח',
      gallery2=[('../assets/img/gallery/exo-live-1.jpg', 'Exodus — the LED set at the ceremony'), ('../assets/img/gallery/exo-live-4.jpg', 'Yossi Harel Prize 2026 — the award on stage'), ('../assets/img/gallery/exo-live-3.jpg', 'Yossi Harel Prize 2026 — the laureate screen'), ('../assets/img/gallery/exo-live-2.jpg', 'Yossi Harel Prize 2026 — laureates')],
      gallery=[('../assets/img/gallery/exo-01.jpg', "The Ceremony Screen"), ('../assets/img/gallery/exo-03.jpg', "Harbour Lights"), ('../assets/img/gallery/exo-04.jpg', "Night Sea and the Lighthouse"), ('../assets/img/gallery/exo-05.jpg', "Eyes in the Dark — the children of 1947"), ('../assets/img/gallery/exo-15.jpg', "Sunrise on Deck"), ('../assets/img/gallery/exo-06.jpg', "Farewell at Night"), ('../assets/img/gallery/exo-07.jpg', "A Flag Afloat"), ('../assets/img/gallery/exo-08.jpg', "Dawn on the Tel Aviv Shore"), ('../assets/img/gallery/exo-09.jpg', "On Their Backs, to the Shore"), ('../assets/img/gallery/exo-10.jpg', "The Ha’apala Mosaic — the stations"), ('../assets/img/gallery/exo-11.jpg', "The Ha’apala Mosaic — the eye"), ('../assets/img/gallery/exo-12.jpg', "The Ha’apala Mosaic — the portrait"), ('../assets/img/gallery/exo-13.jpg', "Setting Out on a Long Road"), ('../assets/img/gallery/exo-14.jpg', "The Missile Boat")]),
 dict(slug='netzach-israel', head='NETZACH ISRAEL', year='2026',
      venue='Jerusalem Theatre — Sherover Hall, Jerusalem, Israel',
      cat='Musical-Theatrical Show · LED scenography',
      local='../assets/img/netzach-poster.jpg', mode='poster'),
 dict(slug='noam-horev-live', head='NOAM HOREV — LIVE', year='2026', venue='Concert season · Israel', cat='Concert video design',
      local='../assets/img/horev-live.jpg',
      gallery=[('../assets/img/horev-poster.jpg', '2026 season poster')]),
 dict(slug='brothers-for-life-18', head='BROTHERS FOR LIFE — 18 YEARS', year='2026', venue='Live Park Rishon LeZion, Israel', cat='Show design · Documentary · VR',
      local='../assets/img/bfl-aerial-hero.jpg', gallery=[('../assets/img/gallery/bfl-3.jpg', 'Aerial — three screens over Live Park'), ('../assets/img/gallery/bfl-4.jpg', 'Aerial — golden plates of the timeline'), ('../assets/img/gallery/bfl-5.jpg', 'The circuit gate — night'), ('../assets/img/gallery/bfl-6.jpg', 'The gate at sunset'), ('../assets/img/gallery/bfl-7.jpg', 'VR gallery — 18 Years'), ('../assets/img/bfl18-tree.jpg', 'Key visual — the tree of brotherhood')],
      extra='<figure class="case__figure case__figure--video"><video controls preload="none" playsinline poster="../assets/img/bfl18-reel-poster.jpg" src="../assets/video/bfl18-reel.mp4"></video></figure>'),
 dict(slug='imagine-festigal', head='IMAGINE FESTIGAL', year='2025', venue='Solan Productions · Israel', cat='Stage video design',
      hero='db1c86_675e79f7617d462e830d3d0164a938fd~mv2.jpg',
      videosLabel='Imagine Festigal Merch 2025 — Campaign Films', videosLabelHe='Imagine Festigal Merch 2025 — סרטי הקמפיין',
      videos=[('../assets/video/fg-hoodies.mp4','../assets/img/fg-hoodies-poster.jpg','Hoodies'),
              ('../assets/video/fg-beauty.mp4','../assets/img/fg-beauty-poster.jpg','Beauty'),
              ('../assets/video/fg-campus.mp4','../assets/img/fg-campus-poster.jpg','Campus')],
      galleryLabel='Campaign — Stills', galleryLabelHe='הקמפיין — סטילס',
      gallery=[('../assets/img/gallery/fgm-01.jpg', 'Hoodies — pink hoodie'), ('../assets/img/gallery/fgm-02.jpg', 'Campus — the Imagine boxes'), ('../assets/img/gallery/fgm-03.jpg', 'Beauty — the heart mirror'), ('../assets/img/gallery/fgm-04.jpg', 'Hoodies — popcorn moment'), ('../assets/img/gallery/fgm-05.jpg', 'Campus — on set'), ('../assets/img/gallery/fgm-06.jpg', 'Beauty — glitter and foam'), ('../assets/img/gallery/fgm-07.jpg', 'Hoodies — couple in hoodies'), ('../assets/img/gallery/fgm-08.jpg', 'Campus — headphones'), ('../assets/img/gallery/fgm-09.jpg', 'Beauty — face masks'), ('../assets/img/gallery/fgm-10.jpg', 'Hoodies — game night'), ('../assets/img/gallery/fgm-11.jpg', 'Campus — bottles'), ('../assets/img/gallery/fgm-12.jpg', 'Beauty — the beauty crew')]),
 dict(slug='frau-marlene-show', head='FRAU MARLENE SHOW', year='2025', venue='Tmuna Theatre, Tel Aviv, Israel', cat='Theatre video design',
      local='../assets/img/frau-poster-v3.jpg', mode='poster',
      videosLabel='Show Trailer', videosLabelHe='טריילר המופע',
      videos=[('../assets/video/frau-film.mp4','../assets/img/frau-film-poster.jpg','Frau Marlene Show — trailer')],
      gallery2Label='On Stage — Tmuna Theatre', gallery2LabelHe='על הבמה — תיאטרון תמונע',
      gallery2=[('../assets/img/gallery/frau-show-01.jpg', 'Frau Marlene Show — Tmuna Theatre'), ('../assets/img/gallery/frau-show-02.jpg', 'Frau Marlene Show — Tmuna Theatre'), ('../assets/img/gallery/frau-show-05.jpg', 'Frau Marlene Show — Tmuna Theatre'), ('../assets/img/gallery/frau-show-09.jpg', 'Frau Marlene Show — Tmuna Theatre'), ('../assets/img/gallery/frau-show-04.jpg', 'Frau Marlene Show — Tmuna Theatre'), ('../assets/img/gallery/frau-show-07.jpg', 'Frau Marlene Show — Tmuna Theatre'), ('../assets/img/gallery/frau-show-11.jpg', 'Frau Marlene Show — Tmuna Theatre'), ('../assets/img/gallery/frau-show-10.jpg', 'Frau Marlene Show — Tmuna Theatre')],
      galleryLabel='Promo Series', galleryLabelHe='סדרת פרומו',
      gallery=[('../assets/img/gallery/frau-3.jpg', 'Frau Marlene — promo series'), ('../assets/img/gallery/frau-5.jpg', ''), ('../assets/img/gallery/frau-6.jpg', '')]),
 dict(slug='the-seagull', head='THE SEAGULL', year='2025', venue='Beit Zvi, Ramat Gan, Israel', cat='Theatre video design',
      hero='db1c86_6677ec706b1748038ea47ba4e2f22d66~mv2.jpg', gallery=[('../assets/img/gallery/sea-3.jpg', 'Video previz — the seagulls'), ('../assets/img/gallery/sea-4.jpg', 'Video previz — the room')]),
 dict(slug='seret-kayitz', head='SERET KAYITZ', year='2025', venue='Orna Porat Theatre, Tel Aviv, Israel', cat='Theatre video design',
      hero='db1c86_0ee641fa497a4f13ab0f847bb0f36717~mv2.jpg',
      gallery=[('../assets/img/gallery/sk-3.jpg', ''), ('../assets/img/gallery/sk-4.jpg', ''), ('../assets/img/gallery/sk-5.jpg', ''), ('../assets/img/gallery/sk-6.jpg', ''), ('../assets/img/gallery/sk-7.jpg', ''), ('../assets/img/seret-still.jpg', '')]),
 dict(slug='beyond-the-light', head='BEYOND THE LIGHT', year='2025', venue='Gesher Theatre, Tel Aviv, Israel', cat='Theatre video design',
      hero='db1c86_e179d2a62a104942b6a05bc4de04cb0b~mv2.jpg',
      gallery=[('../assets/img/gallery/btl-3.jpg', 'Production poster — Ksenia Rappoport & Henry David'), ('../assets/img/gallery/btl-4.jpg', ''), ('../assets/img/gallery/btl-5.jpg', ''), ('../assets/img/gallery/btl-6.jpg', ''), ('../assets/img/gallery/btl-7.jpg', ''), ('../assets/img/gallery/btl-1.jpg', 'Video art — sculpture study'), ('../assets/img/gallery/btl-2.jpg', '')]),
 dict(slug='tzeirei-tel-aviv', head="TZE'IREI TEL AVIV — LO KOLEL SHIRUT", year='2025', venue='Heichal HaTarbut, Tel Aviv, Israel', cat='Concert video design',
      hero='db1c86_612fcf1b20f64bfd87561acb14bf5f5a~mv2.jpg',
      gallery=[('../assets/img/gallery/tz-3.jpg', 'The original cast — 1990s archive'), ('../assets/img/gallery/wed-12.jpg', 'Archive — the original cast, b/w'), ('../assets/img/gallery/tz-4.jpg', ''), ('../assets/img/gallery/tz-5.jpg', ''), ('../assets/img/tzeirei-stage.jpg', '')]),
 dict(slug='run', head='R.U.N.', year='2024', venue='Alef Theatre, Haifa, Israel', cat='Physical theatre · Direction',
      local='../assets/img/run-poster.jpg', mode='poster',
      gallery=[('../assets/img/gallery/run-1.jpg', ''), ('../assets/img/gallery/run-2.jpg', ''), ('../assets/img/gallery/run-3.jpg', ''), ('../assets/img/gallery/run-4.jpg', ''), ('../assets/img/gallery/run-5.jpg', ''), ('../assets/img/gallery/run-6.jpg', 'R.U.N. — flight'), ('../assets/img/gallery/run-7.jpg', ''), ('../assets/img/gallery/run-8.jpg', ''), ('../assets/img/gallery/run-9.jpg', 'Madonna of the road')]),
 dict(slug='julie', head='JULIE', year='2024', venue='Habima National Theatre, Tel Aviv, Israel', cat='Theatre video design',
      local='../assets/img/julie-hero.jpg',
      gallery=[('../assets/img/gallery/jul-3.jpg', ''), ('../assets/img/gallery/jul-4.jpg', ''), ('../assets/img/gallery/jul-5.jpg', 'Video art — water'), ('../assets/img/gallery/jul-6.jpg', ''), ('../assets/img/gallery/jul-7.jpg', ''), ('../assets/img/gallery/jul-8.jpg', 'Julie & Jean')]),
 dict(slug='there-will-be-no-wedding', head='THERE WILL BE NO WEDDING', year='2024', venue='Gesher Theatre & Fulcro, Tel Aviv, Israel', cat='Video art · AI frescoes',
      local='../assets/img/wedding-poster.jpg', mode='poster',
      gallery=[('../assets/img/gallery/wed-3.jpg', ''), ('../assets/img/gallery/wed-4.jpg', 'Fresco dissolve'), ('../assets/img/gallery/wed-5.jpg', ''), ('../assets/img/gallery/wed-7.jpg', ''), ('../assets/img/gallery/wed-8.jpg', ''), ('../assets/img/gallery/wed-9.jpg', 'Handwritten projection'), ('../assets/img/gallery/wed-10.jpg', ''), ('../assets/img/gallery/wed-11.jpg', ''), ('../assets/img/gallery/wed-2.jpg', 'Production visual — Fulcro')]),
 dict(slug='jerusalem-princess', head='THE JERUSALEM PRINCESS', year='2023', venue='ANU Museum, Tel Aviv, Israel', cat='Multimedia performance · Co-direction',
      local='../assets/img/princess-poster.jpg', mode='poster', gallery=[('../assets/img/gallery/jp-3.jpg', ''), ('../assets/img/gallery/jp-4.jpg', 'Projection mapping'), ('../assets/img/gallery/jp-5.jpg', ''), ('../assets/img/gallery/jp-6.jpg', ''), ('../assets/img/gallery/jp-7.jpg', ''), ('../assets/img/gallery/jp-8.jpg', 'Paper-cut creature — lion'), ('../assets/img/gallery/jp-9.jpg', 'Paper-cut creature — fox')]),
 dict(slug='third-cabaret', head='THIRD CABARET: THE BURNING BUSH', year='2023', venue='Gesher / Fulcro, Tel Aviv, Israel', cat='Projection design',
      local='../assets/img/cabaret-hero.jpg',
      gallery=[('../assets/img/gallery/cab-2.jpg', 'Testimonies on skin — projection'), ('../assets/img/gallery/cab-3.jpg', 'Six languages — profile'), ('../assets/img/gallery/cabx-3.jpg', ''), ('../assets/img/gallery/cabx-5.jpg', ''), ('../assets/img/gallery/cabx-6.jpg', ''), ('../assets/img/gallery/cabx-7.jpg', ''), ('../assets/img/gallery/cabx-8.jpg', '')]),
 dict(slug='free-fall', head='FREE FALL', year='2022', venue='Malenky Theatre, Tel Aviv, Israel', cat='Staged reading → performance', local='../assets/img/freefall-hero.jpg', gallery=[('../assets/img/gallery/ff-3.jpg', ''), ('../assets/img/gallery/ff-4.jpg', ''), ('../assets/img/gallery/ff-5.jpg', ''), ('../assets/img/gallery/ff-6.jpg', '')]),
 dict(slug='dead-time', head='DEAD TIME / TEMPUS MORTUUS', year='2022', venue='Jaffa Fest / Gesher Theatre, Tel Aviv, Israel', cat='Conceptual performance · Direction',
      local='../assets/img/deadtime-hero.jpg',
      gallery=[('../assets/img/gallery/dead-3.jpg', ''), ('../assets/img/gallery/dead-4.jpg', ''), ('../assets/img/gallery/dead-5.jpg', '')]),
]

sections = re.split(r'\n### ', BASE)
def find_body(head_key):
    for s in sections[1:]:
        title_line = s.split('\n', 1)[0]
        if head_key.split(' (')[0].upper()[:18] in title_line.upper():
            return s.split('\n', 1)[1]
    return ''

DROP = ('Hero:', '`', '_Статус', '_(', '**Материалы', 'Материалы (')

def clean_inline(t):
    t = re.sub(r'\[[^\]]*\]', '', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return t.strip()

def body_html(md):
    out, in_ul = [], False
    for raw in md.split('\n'):
        line = raw.strip()
        if not line or line.startswith('## ') or line == '---':
            continue
        if any(line.startswith(d) for d in DROP):
            continue
        if any(0x0400 <= ord(ch) <= 0x04FF for ch in line):
            continue
        if line.startswith('**Official') or line.startswith('**Ссылки'):
            continue
        if line.startswith('- '):
            if not in_ul: out.append('<ul>'); in_ul = True
            item = clean_inline(line[2:])
            if item: out.append(f'<li>{item}</li>')
            continue
        if in_ul: out.append('</ul>'); in_ul = False
        if line.startswith('> '):
            out.append(f'<blockquote><p>{clean_inline(line[2:])}</p></blockquote>'); continue
        m = re.match(r'\*\*([^*]+?)\.?\*\*\s*(.*)', line)
        if m:
            label, rest = m.group(1).rstrip('.'), clean_inline(m.group(2))
            out.append(f'<h2 class="case__label mono">{html.escape(label)}</h2>')
            if rest: out.append(f'<p>{rest}</p>')
            continue
        txt = clean_inline(line)
        if txt: out.append(f'<p>{txt}</p>')
    if in_ul: out.append('</ul>')
    return '\n'.join(out)


def videos_html(items, label, prefix='../assets'):
    if not items: return ''
    figs = ''.join(
        f'<figure><video src="{v.replace("../assets", prefix)}" poster="{p.replace("../assets", prefix)}" '
        f'controls playsinline preload="none" aria-label="{html.escape(t)}"></video></figure>'
        for v, p, t in items)
    return f'<h2 class="case__label mono">{html.escape(label)}</h2>\n<div class="case__videos">{figs}</div>'

def gallery_html(items, label='Gallery'):
    if not items: return ''
    figs = ''
    for src, cap in items:
        alt = html.escape(cap) if cap.strip() else ''
        figs += f'<figure><img src="{src}" alt="{alt}" loading="lazy"></figure>'
    return f'<h2 class="case__label mono">{html.escape(label)}</h2>\n<div class="case__gallery">{figs}</div>'


def og_image(c):
    for k in ('og', 'heroPoster', 'local'):
        v = c.get(k)
        if v: break
    else:
        v = wix(c['hero']) if c.get('hero') else (c.get('gallery') or [('',)])[0][0]
    if not v: v = '../assets/img/bfl-aerial-hero.jpg'
    if v.startswith('http'): return v
    return 'https://dreydennick.com/' + v.replace('../', '')


def jsonld(c, lang='en'):
    import json as _json
    creator = {"@type":"Person","name":"Nick Dreyden","url":"https://dreydennick.com/"}
    d = {"@context":"https://schema.org","@type":"CreativeWork",
         "name": c.get('title') or c.get('head'),
         "creator": creator,
         "locationCreated": c.get('venue',''),
         "dateCreated": str(c.get('year','')),
         "inLanguage": lang,
         "url": f"https://dreydennick.com/{'he/' if lang=='he' else ''}cases/{c['slug']}.html",
         "image": og_image(c),
         "genre": "stage video design / video art"}
    return '<script type="application/ld+json">' + _json.dumps(d, ensure_ascii=False) + '</script>'

TPL = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Nick Dreyden</title>
<meta name="description" content="{title} · {venue} · {year}. Case by Nick Dreyden — Visual Artist, Multimedia Director.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62.5..125,100..900&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="icon" type="image/png" href="../assets/img/favicon.png">
<link rel="stylesheet" href="../css/style.css?v=3">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Dreyden Visual Atelier">
<meta property="og:title" content="{title} — Nick Dreyden">
<meta property="og:description" content="{title} · {venue} · {year}. Case by Nick Dreyden — Visual Artist, Multimedia Director.">
<meta property="og:url" content="https://dreydennick.com/cases/{slug}.html">
<meta property="og:image" content="{ogimg}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
{ld}
<script defer src="/js/count.js"></script>
</head>
<body class="case-page">
<div class="cursor" aria-hidden="true"><div class="cursor__lens"></div></div>
<div class="cursor-dot" aria-hidden="true"></div>
<header class="top">
  <div class="top__left">
    <a class="top__logo" href="../index.html" data-magnet><img src="../assets/img/atelier-logo.png" alt="Dreyden Visual Atelier"></a>
    <span class="top__hist mono">
      <button type="button" onclick="history.back()" aria-label="Back" data-magnet>←</button>
      <button type="button" onclick="history.forward()" aria-label="Forward" data-magnet>→</button>
    </span>
  </div>
  <nav class="top__nav mono">
    <a href="../index.html#works" data-magnet>Works</a>
    <a href="../index.html#about" data-magnet>About</a>
    <a href="../filmmaking.html" data-magnet>Filmmaking</a>
    <a href="../index.html#contact" data-magnet>Contact</a>
    <a class="top__lang" href="../he/cases/{slug}.html" data-magnet>עברית</a>
  </nav>
</header>
<main>
  <section class="case__hero">
    {heroblock}
    <p class="case__meta mono">{year} · {venue} · {cat}</p>
    <h1 class="case__title">{title}</h1>
  </section>
  <article class="case__body">
{body}
  </article>
  <nav class="case__nav mono">
    <a href="{prev}" data-magnet>← Prev</a>
    <a href="../index.html#works" data-magnet>Index</a>
    <a href="{next}" data-magnet>Next →</a>
  </nav>
  <footer class="contact case__foot">
    <a class="contact__mail" href="mailto:dreyden.nick@gmail.com" data-magnet>dreyden.nick@gmail.com</a>
    <img class="atelier-mark" src="../assets/img/atelier-logo.png" alt="Dreyden Visual Atelier" loading="lazy">
    <p class="contact__copy mono">© 2026 Nick Dreyden · Dreyden Visual Atelier</p>
  </footer>
</main>
<div class="lightbox" id="lightbox" aria-hidden="true">
  <div class="lightbox__frame">
    <img alt="">
    <button class="lightbox__close mono" aria-label="Close">×</button>
  </div>
  <p class="lightbox__cap mono"></p>
</div>
<script src="../js/main.js"></script>
</body>
</html>'''

n = len(CASES)
for i, c in enumerate(CASES):
    body = body_html(find_body(c['head']))
    if c.get('videos'):
        body += '\n' + videos_html(c['videos'], c.get('videosLabel', 'Films'))
    if c.get('gallery2'):
        body += '\n' + gallery_html(c['gallery2'], c.get('gallery2Label', 'Gallery'))
    body += '\n' + gallery_html(c.get('gallery', []), c.get('galleryLabel', 'Gallery'))
    if c.get('galleryWide'):
        body = body.replace('class="case__gallery"', 'class="case__gallery case__gallery--wide"')
    if c.get('extra'):
        body += '\n' + c['extra']
    mode = ' case__img--' + c['mode'] if c.get('mode') else ''
    if c.get('heroVideo'):
        hero = (f'<div class="case__img case__img--video">'
                f'<video src="{c["heroVideo"]}" poster="{c["heroPoster"]}" autoplay loop muted playsinline preload="metadata"></video></div>')
    elif c.get('local'):
        hero = f'<div class="case__img{mode}"><img src="{c["local"]}" alt="{html.escape(c["head"])}"></div>'
    elif c.get('hero'):
        hero = f'<div class="case__img{mode}"><img src="{wix(c["hero"])}" alt="{html.escape(c["head"])}"></div>'
    else:
        hero = '<div class="case__img case__img--empty mono"><span>Visual materials — coming soon</span></div>'
    page = TPL.format(slug=c['slug'], title=html.escape(c['head']), venue=c['venue'], year=c['year'], cat=c['cat'],
                      heroblock=hero, body=body,
                      prev=CASES[i-1]['slug']+'.html', next=CASES[(i+1) % n]['slug']+'.html', ogimg=og_image(c), ld=jsonld(c))
    open(os.path.join(OUT, c['slug']+'.html'), 'w', encoding='utf-8').write(page)
    print(c['slug'], 'gallery:', len(c.get('gallery', [])))

#!/usr/bin/env python3
"""Builds the Player Performance website pages from one shared header/footer."""
import html, json, pathlib

import os
OUT = pathlib.Path(os.environ.get("SITE_OUT") or (pathlib.Path(__file__).parent / "_site"))
OUT.mkdir(parents=True, exist_ok=True)
SITE = "https://playerperformance.uk"
STYLE_V = "20261124e"
PORTAL = "https://pp-portal.azurewebsites.net"
SIGNIN = PORTAL + "/signin"
EMAIL = "inquiries@playerperformance.uk"
INSTA = "https://www.instagram.com/playerperformanceuk/"
FACEBOOK = "https://www.facebook.com/share/1E9Ee1qiNa/"
TIKTOK = "https://www.tiktok.com/@playerperformanceuk"
SOCIALS = [("Facebook", FACEBOOK, '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21h3z"/></svg>'), ("Instagram", INSTA, '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.2" fill="currentColor"/></svg>'), ("TikTok", TIKTOK, '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.6 3c.4 2.1 1.8 3.6 3.9 3.8v3a7 7 0 0 1-3.9-1.2v6.1A5.8 5.8 0 1 1 10.8 9v3.1a2.8 2.8 0 1 0 2.8 2.8V3h3z"/></svg>')]
SOCIAL_ICONS = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="Player Performance on {n}">{svg}</a>' for n, u, svg in SOCIALS)

NAV = [("index.html", "Home"), ("group-sessions.html", "Group sessions"), ("1-2-1.html", "1-2-1 coaching"),
       ("goalkeeping.html", "Goalkeeping"), ("camps.html", "Camps"), ("tournaments.html", "International"), ("mindset.html", "Mindset"), ("shop.html", "Club shop"), ("news.html", "News"), ("about.html", "About"), ("careers.html", "Careers"), ("reviews.html", "Reviews"), ("faqs.html", "FAQs"),
       ("contact.html", "Contact")]


def photo(label, note="Your photo here", wide=False, src=None, alt=None, pos="center"):
    if src:
        return f'<div class="photo has-img{" wide" if wide else ""}"><img src="{src}" alt="{html.escape(alt or label)}" loading="lazy" style="object-position:{pos}"></div>'
    return f'<div class="photo{" wide" if wide else ""}" aria-hidden="true"></div>'


def todo(text="Placeholder: tell Claude what this should say"):
    # Placeholder notes are for drafting only and never appear on the public site.
    return ""


AVAIL_JS = """<style>.avail{display:contents}</style>
<script>
(function () {
  var els = document.querySelectorAll('[data-avail]');
  if (!els.length || !window.fetch) return;
  var SL = {'1': '1 space left', '2': '2 spaces left', '3': '3 spaces left', 'open': 'Spaces available'};
  var CL = {soon: 'Dates coming soon', open: 'Booking open', few: 'Few spaces left', full: 'Full'};
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  fetch('__PORTAL__/api/public/website-availability', {cache: 'no-store'}).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    var st = (d && d.statuses) || {};
    els.forEach(function (el) {
      var s = st[el.dataset.avail]; if (!s) return;
      if (el.tagName === 'P') { if (CL[s]) el.textContent = CL[s]; return; }
      var g = el.dataset.label || '';
      if (s === 'full') el.innerHTML = '<button type="button" class="pill full js-full" data-group="' + esc(g) + '" aria-label="' + esc(g) + ' is full. Join the waiting list">Full</button>';
      else if (SL[s]) el.innerHTML = '<a class="pill ' + (s === 'open' ? 'open' : 'few') + ' pill-book" href="contact.html?group=' + encodeURIComponent(g) + '" aria-label="Book ' + esc(g) + ': ' + SL[s] + '">' + SL[s] + ' · Book</a>';
    });
  }).catch(function () {});
})();
</script>""".replace("__PORTAL__", PORTAL)


def page(file, title, desc, body, extra_head=""):
    nav = "".join(f'<a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{n}</a>' for f, n in NAV)
    foot_links = "".join(f'<a href="{f}">{n}</a>' for f, n in NAV[1:4])
    doc = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}/{"" if file == "index.html" else file}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Player Performance">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}/{"" if file == "index.html" else file}">
<meta property="og:image" content="{SITE}/hero-player.jpg">
<meta name="theme-color" content="#0B0B0D">{extra_head}
<link rel="icon" href="img/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v={STYLE_V}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>Youth football development · Ages 4–16 · Sutton-in-Ashfield</span><span class="topbar-right"><span class="socials">{SOCIAL_ICONS}</span><a class="hide-sm" href="{SIGNIN}">Parent portal login</a></span></div></div>
<header class="header" id="top"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Player Performance home"><img src="img/logo-white.png" alt="Player Performance"></a>
  <button class="menu-btn" aria-expanded="false" aria-controls="site-nav">Menu</button>
  <nav class="nav" id="site-nav" aria-label="Main">{nav}</nav>
  <div class="actions"><a class="btn btn-ghost btn-sm" href="{SIGNIN}">Portal login</a><a class="btn btn-pink btn-sm" href="group-sessions.html#timetable">Book a session</a></div>
</div></header>
<main id="main">
{body}
</main>
<footer class="footer"><div class="wrap">
  <div class="cols">
    <div><a class="logo" href="index.html"><img src="img/logo-white.png" alt="Player Performance"></a><p>Built for players who want more. Football development for 4 to 16 year olds at PP HQ, Sutton-in-Ashfield.</p></div>
    <div><h4>Coaching</h4>{foot_links}<a href="{PORTAL}/parent/spaces">Spare spaces this week</a></div>
    <div><h4>Parents</h4><a href="{SIGNIN}">Portal login</a><a href="reviews.html">Parent reviews</a><a href="faqs.html">FAQs</a><a href="contact.html">Contact us</a></div>
    <div><h4>Find us</h4><p>PP HQ, Units 2 &amp; 3, Springbank House,<br>2 Craster Street, Sutton-in-Ashfield NG17 5AG</p><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{INSTA}">Instagram @playerperformanceuk</a></div>
  </div>
  <div class="legal"><span>© 2026 Player Performance</span><span><a href="contact.html" style="display:inline">Privacy</a> · <a href="contact.html" style="display:inline">Terms</a></span></div>
</div></footer>
<dialog class="lightbox" aria-label="Photo"><img alt=""><button type="button" class="lb-close" aria-label="Close">Close</button></dialog>
<script>
  (function () {{
    var h = document.querySelector('.header'), b = document.querySelector('.menu-btn');
    if (b) b.addEventListener('click', function () {{ var o = h.classList.toggle('open'); b.setAttribute('aria-expanded', o ? 'true' : 'false'); b.textContent = o ? 'Close' : 'Menu'; }});
    var f = document.querySelector('form[data-enquiry]');
    if (f) f.addEventListener('submit', function (e) {{
      e.preventDefault();
      var ok = f.querySelector('.notice.ok'), bad = f.querySelector('.notice.bad'), btn = f.querySelector('button[type=submit]');
      ok.style.display = 'none'; bad.style.display = 'none';
      if (!f.contact_name.value.trim() || (!f.contact_email.value.trim() && !f.contact_phone.value.trim())) {{ bad.textContent = 'Please add your name and an email address or phone number.'; bad.style.display = 'block'; return; }}
      var d = {{}}; ['contact_name','contact_email','contact_phone','message','experience','interest','group','company_website'].forEach(function (k) {{ if (f[k] && f[k].value.trim()) d[k] = f[k].value.trim(); }});
      var age = parseInt(f.child_age.value, 10); if (age >= 3 && age <= 18) d.child_age = age;
      if (f.waitlist.value) d.waitlist = true;
      btn.disabled = true; btn.textContent = 'Sending...';
      fetch('{PORTAL}/api/leads/enquiry', {{ method: 'POST', headers: {{ 'content-type': 'application/json' }}, body: JSON.stringify(d) }})
        .then(function (r) {{ if (!r.ok) throw new Error(r.status); ok.style.display = 'block'; f.reset(); }})
        .catch(function () {{ bad.textContent = "Sorry, that didn't send. Please try again, or email us at {EMAIL}."; bad.style.display = 'block'; }})
        .then(function () {{ btn.disabled = false; btn.textContent = 'Send message'; }});
    }});
    var tabs = document.querySelectorAll('.tt-tab');
    function showTab(k) {{ tabs.forEach(function (t) {{ var on = t.id === 'tab-' + k; t.setAttribute('aria-selected', on ? 'true' : 'false'); document.getElementById(t.getAttribute('aria-controls')).hidden = !on; }}); document.querySelectorAll('.price-panel').forEach(function (p) {{ p.hidden = p.dataset.for !== k; }}); }}
    tabs.forEach(function (t) {{ t.addEventListener('click', function () {{ showTab(t.id.slice(4)); }}); }});
    if (tabs.length && /^#tt-(debdale|goalkeeping)$/.test(location.hash)) showTab(location.hash.slice(4));
    var fd = document.querySelector('.full-dialog');
    document.addEventListener('click', function (e) {{ var b = e.target.closest && e.target.closest('.js-full'); if (!b || !fd) return; var g = b.dataset.group; fd.querySelector('.full-group').textContent = g; fd.querySelector('.full-link').href = 'contact.html?waitlist=1&group=' + encodeURIComponent(g); fd.showModal(); }});
    if (fd) {{ fd.querySelector('.full-close').addEventListener('click', function () {{ fd.close(); }}); fd.addEventListener('click', function (e) {{ if (e.target === fd) fd.close(); }}); }}
    var qs = new URLSearchParams(location.search), grp = qs.get('group'), form = document.querySelector('.form');
    if (form && grp) {{
      var msg = form.querySelector('[name=message]'), sel = form.querySelector('[name=interest]');
      if (msg) msg.value = qs.get('waitlist') ? 'Please add my child to the waiting list for: ' + grp + '.' : (/1-2-1/.test(grp) ? "I'd like to ask about " + grp + '.' : "I'd like to book a place for my child in: " + grp + '.');
      if (sel) sel.value = /goalkeep/i.test(grp) ? 'Goalkeeping' : (/1-2-1/.test(grp) ? '1-2-1 coaching' : 'Group sessions');
      if (form.group) form.group.value = grp; if (form.waitlist && qs.get('waitlist')) form.waitlist.value = '1';
      var nm = form.querySelector('[name=contact_name]'); if (nm) nm.focus();
    }}
    var dlg = document.querySelector('.lightbox');
    document.querySelectorAll('.g-tile[data-full]').forEach(function (t) {{ t.addEventListener('click', function () {{ if (!dlg) return; var i = dlg.querySelector('img'); i.src = t.dataset.full; i.alt = t.querySelector('img').alt; dlg.showModal(); }}); }});
    if (dlg) dlg.addEventListener('click', function () {{ dlg.close(); }});
  }})();
</script>
{AVAIL_JS}
<div class="pp-popup" id="pp-popup" hidden>
  <div class="pp-popup-overlay" onclick="document.getElementById('pp-popup').hidden=true"></div>
  <div class="pp-popup-box">
    <button class="pp-popup-close" onclick="document.getElementById('pp-popup').hidden=true;try{{localStorage.setItem('pp_popup_seen','1')}}catch(e){{}}" aria-label="Close">&times;</button>
    <p class="pp-popup-tag">FREE GUIDE</p>
    <h3 class="pp-popup-title">Across the White Line</h3>
    <p class="pp-popup-text">Does your child train brilliantly but freeze on match day? Our free 12-page mindset guide for players aged 10–16 shows you why, and what to do about it.</p>
    <a class="btn btn-pink arrow" href="mindset.html#guide" onclick="try{{localStorage.setItem('pp_popup_seen','1')}}catch(e){{}}">Get the free guide </a>
    <p class="pp-popup-sub">Takes 30 seconds. We send it straight to your inbox.</p>
  </div>
</div>
<style>
  .pp-popup {{ position:fixed; inset:0; z-index:9999; display:flex; align-items:center; justify-content:center; padding:20px; }}
  .pp-popup[hidden] {{ display:none; }}
  .pp-popup-overlay {{ position:absolute; inset:0; background:rgba(11,11,13,.6); }}
  .pp-popup-box {{ position:relative; background:#fff; border-radius:14px; padding:36px 32px 28px; max-width:420px; width:100%; text-align:center; box-shadow:0 20px 60px rgba(0,0,0,.25); }}
  .pp-popup-close {{ position:absolute; top:12px; right:16px; background:none; border:none; font-size:28px; cursor:pointer; color:#999; line-height:1; }}
  .pp-popup-close:hover {{ color:#0B0B0D; }}
  .pp-popup-tag {{ font-size:11px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; color:#FA0059; margin:0 0 8px; }}
  .pp-popup-title {{ font-family:Anton,Impact,sans-serif; text-transform:uppercase; font-size:28px; margin:0 0 12px; color:#0B0B0D; }}
  .pp-popup-text {{ font-size:15px; line-height:1.6; color:#5C5B63; margin:0 0 20px; }}
  .pp-popup-sub {{ font-size:12px; color:#999; margin:12px 0 0; }}
</style>
<script>
(function(){{
  try {{ if (localStorage.getItem('pp_popup_seen')) return; }} catch(e){{}}
  var p = document.getElementById('pp-popup');
  if (!p || location.pathname.indexOf('mindset') > -1) return;
  setTimeout(function(){{ p.hidden = false; try{{localStorage.setItem('pp_popup_seen','1')}}catch(e){{}} }}, 4000);
}})();
</script>
</body>
</html>
"""
    for a in ("img/barcelona/", "img/paris/", "img/"):
        doc = doc.replace(a, "")
    (OUT / file).write_text(doc, encoding="utf-8")


# Photo galleries: add (file, description) pairs and the page fills itself in.
GALLERIES = {"barcelona": [('img/barcelona/bcn-1.jpg', 'The team with their medals on the Barcelona Girls Cup stage'), ('img/barcelona/bcn-2.jpg', "The older girls' team with their medals and trophy on the Barcelona Girls Cup stage"), ('img/barcelona/bcn-3.jpg', 'Players celebrating with the trophy on the Barcelona Girls Cup stage'), ('img/barcelona/bcn-4.jpg', 'The girls lifting the trophy at the Barcelona Girls Cup'), ('img/barcelona/bcn-5.jpg', 'The squad and coaches with the PP On Tour banner in Barcelona'), ('img/barcelona/bcn-6.jpg', 'The younger girls and coaches with the PP On Tour banner in Barcelona')], "paris": [('img/paris/paris-1.jpg', 'The squad and coaches with their medals, trophies and the PP On Tour banner in Paris'), ('img/paris/paris-2.jpg', "The boys' team lined up arm in arm in Paris"), ('img/paris/paris-3.jpg', 'Players on the pitch at the Paris International Tournament'), ('img/paris/paris-4.jpg', 'The team in the evening sun at the Paris International Tournament'), ('img/paris/paris-5.jpg', 'Four players with the PP On Tour banner at the airport on the way to Paris'), ('img/paris/paris-6.jpg', 'The team with their medals at the Paris International Tournament')]}


def gallery(key, title, empty_note):
    items = GALLERIES.get(key, [])
    if not items:
        tiles = "".join(f'<div class="g-tile">{photo(f"{title} photo {i}", empty_note)}</div>' for i in range(1, 7))
    else:
        tiles = "".join(f'<button type="button" class="g-tile" data-full="{src}" aria-label="Open photo: {html.escape(alt)}"><img src="{src}" alt="{html.escape(alt)}" loading="lazy"></button>' for src, alt in items)
    return f'<div class="gallery" aria-label="{html.escape(title)} photo gallery">{tiles}</div>'


def cta_band(title="Ready to get better?", text="Book your child's first session or ask us anything."):
    return f"""<section class="cta-band"><div class="wrap"><div><h2>{title}</h2><p style="margin:0;opacity:.9">{text}</p></div>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-dark arrow" href="group-sessions.html#timetable">See the timetable </a><a class="btn btn-ghost" href="contact.html">Contact us</a></div></div></section>"""


# ---------------------------------------------------------------- Home
home = f"""
<section class="hero"><div class="wrap">
  <div>
    <p class="eyebrow">Football development · Ages 4–16</p>
    <h1>Built for players <span class="pink">who want more.</span></h1>
    <p class="lead">We offer group development sessions, small group training and 1-2-1 football coaching, along with our goalkeeper sessions. Based in Sutton-in-Ashfield and Mansfield Woodhouse, we help young players of all ages find their potential and build the confidence to use it on match day.</p>
    <div class="cta"><a class="btn btn-pink arrow" href="group-sessions.html#timetable">Book a session </a><a class="btn btn-line" href="{SIGNIN}">Parent portal</a></div>
    <p class="tagline">Detail · Intensity · Results</p>
  </div>
  {photo("Hero photo", src="img/hero-player.jpg", alt="A Player Performance player in PP kit dribbling the ball on the 4G pitch at PP HQ", pos="center 40%")}
</div></section>

<section class="dark"><div class="wrap">
  <div class="stats">
    <div class="stat"><b>4–16+</b><span>Ages we coach</span></div>
    <div class="stat"><b>250+</b><span>Children attending weekly</span></div>
    <div class="stat"><b>Indoor 4G</b><span>All-weather pitch at PP HQ</span></div>
    <div class="stat"><b>FA &amp; UEFA</b><span>Qualified coaches</span></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">What we offer</p><h2>Train with us</h2></div><p class="lead">Pick the way that suits your child. All abilities welcome.</p></div>
  <div class="grid g4">
    <a class="card card-link" href="group-sessions.html">{photo("Group session photo", wide=True, src="img/group-session.jpg", alt="Two players racing for the ball during a session on the 4G pitch at PP HQ, with parents watching", pos="40% 60%")}<h3>Group sessions</h3><p>Weekly small-group sessions by age and level, Monday to Friday, 4:30pm to 9:30pm.</p><span class="btn btn-line btn-sm arrow">See the timetable </span></a>
    <a class="card card-link" href="1-2-1.html">{photo("1-2-1 photo", wide=True, src="img/one-to-one.jpg", alt="A Player Performance player in PP kit, focused and ready to move, at PP HQ", pos="center 30%")}<h3>1-2-1 coaching</h3><p>Private sessions built around exactly what your child needs to work on.</p><span class="btn btn-line btn-sm arrow">Find out more </span></a>
    <a class="card card-link" href="goalkeeping.html">{photo("Goalkeeping photo", wide=True, src="img/goalkeeping.jpg", alt="A young goalkeeper crouched by the post, holding the ball safely in her gloves", pos="center 42%")}<h3>Goalkeeping coaching</h3><p>Specialist goalkeeper sessions on Fridays at Debdale Park: handling, diving, footwork and distribution for U9s to U13s.</p><span class="btn btn-line btn-sm arrow">Find out more </span></a>
    <a class="card card-link" href="camps.html">{photo("Camp photo", wide=True, src="img/camp.jpg", alt="Players on the indoor 4G pitch at PP HQ during a camp, with footballs ready for the next drill", pos="center 60%")}<h3>Camps</h3><p>Technical camps for children who want to improve over half term.</p><span class="btn btn-line btn-sm arrow">See camp dates </span></a>
  </div>
</div></section>

<section class="white"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">The PP way</p><h2>Four things we work on</h2></div><p class="lead">Every session builds the whole player, not just the drills.</p></div>
  <div class="grid g4">
    <div class="card"><span class="num">01</span><h3>Technical</h3><p>First touch, passing, dribbling, 1v1s and overload scenarios. Lots of touches on the ball in small and big spaces.</p></div>
    <div class="card"><span class="num">02</span><h3>Tactical</h3><p>Knowing where to be, when to pass and how to make good decisions under pressure.</p></div>
    <div class="card"><span class="num">03</span><h3>Physical</h3><p>Speed, agility, balance and strength, matched to your child's age.</p></div>
    <div class="card"><span class="num">04</span><h3>Psychological</h3><p>Confidence, focus and a never-give-up attitude, so players can perform when it matters.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="grid g2" style="align-items:center;gap:48px">
    <div class="phone-shot"><img src="img/portal-phone.jpg" alt="The Player Performance parent portal on a phone, showing My bookings, Progress, Offers and Camps" loading="lazy"></div>
    <div><p class="eyebrow">For parents</p><h2>Everything in one place</h2><p class="lead">Our parent portal keeps it simple: tell us if your child is coming, see their next sessions, book spare spaces and follow their progress from their coaches.</p>
    <ul class="ticks"><li>Attending or not, in one tap</li><li>Spare spaces offered first to our families</li><li>Monthly progress reports from your coaches</li><li>Notifications straight to your phone</li></ul>
    <a class="btn btn-dark arrow" href="{SIGNIN}">Go to the parent portal </a></div>
  </div>
</div></section>

<section class="white"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Parents say</p><h2>Reviews</h2></div><a class="btn btn-line arrow" href="reviews.html">More about our reviews </a></div>
  <div class="tp-card">
    <div class="tp-score"><span class="tp-stars" aria-hidden="true">★★★★★</span><b>Excellent</b><span>Rated <strong>4.7 out of 5</strong> from <strong>41+ reviews</strong> on Trustpilot</span></div>
    <div class="tp-actions"><a class="btn arrow" href="https://uk.trustpilot.com/review/playerperformance.uk" target="_blank" rel="noopener">Read our reviews </a><a class="btn btn-line arrow" href="https://uk.trustpilot.com/evaluate/playerperformance.uk" target="_blank" rel="noopener">Leave a review </a></div>
  </div>
  <div class="grid g2" style="margin-top:24px">
    <div class="review"><div class="stars">★★★★★</div><p>The best place we have found to develop our boys ⚽️ Top coaches that bring out the absolute best in the children that attend no matter their ability! Wouldn't want them anywhere else.</p><cite>Emily · Google review</cite></div>
    <div class="review"><div class="stars">★★★★★</div><p>Excellent football coaching! The sessions are well organised, engaging and enjoyable. The coach is supportive and encouraging, helping the children build their confidence, improve their skills and develop a real love for football. It's great to see the progress the children are making. Highly recommended</p><cite>EB · Trustpilot review</cite></div>
    <div class="review"><div class="stars">★★★★★</div><p>The best place to be! Dev absolutely loves his sessions at Player Performance... The coaches Jaz, Tomo, Ty, everyone is super friendly. They give every child their attention and work with them through their strengths and weaknesses. The sessions are intense and fun at the same time... I am so grateful to the team for how much support they have given to Dev and would recommend to anyone looking for a place where their child can truly feel supported, can grow in skills and confidence and come out feeling very happy.</p><cite>Payel · Trustpilot review</cite></div>
    <div class="review"><div class="stars">★★★★★</div><p>Great coaches and great set up for kids that want to get their football skills to that next level! All coaches are brilliant with the kids and make the sessions challenging but still fun! My son loves it and would highly recommend them.</p><cite>Mrs S. C · Trustpilot review</cite></div>
  </div>
</div></section>
{cta_band()}
"""
page("index.html", "Player Performance | Youth football coaching in Sutton-in-Ashfield",
     "Football development coaching for 4 to 16 year olds at PP HQ, Sutton-in-Ashfield: weekly group sessions, 1-2-1 coaching, goalkeeping and half term camps.", home)

# ---------------------------------------------------------------- Group sessions
TT = {
 "Monday": [("4:30–6pm", "U8s & U9s", "", "few"), ("5:30–7pm", "U10s & U11s", "", "full"), ("6:30–8pm", "U12s & U13s", "High level", "few"), ("7:30–9pm", "U14+", "High level", "full")],
 "Tuesday": [("4:30–6pm", "U9s & U10s", "", "full"), ("5:30–7pm", "U10s & U11s", "High level", "full"), ("6:30–8pm", "U12s & U13s", "High level", "few"), ("7:30–9pm", "U14+", "High level", "full")],
 "Wednesday": [("4–5pm", "Minis ages 4 to 6", "", "full"), ("4:30–6pm", "U7s & U8s", "", "few"), ("5:30–7pm", "U9s & U10s", "", "few"), ("6:30–8pm", "U10s & U11s", "", "few"), ("7:30–9pm", "U12s & U13s", "", "few"), ("8:15–9:30pm", "U14+", "High level", "full")],
 "Thursday": [("4:30–6pm", "U9s & U10s", "", "full"), ("5:30–7pm", "U10s & U11s", "High level", "few"), ("6:30–8pm", "U11s & U12s", "High level", "full"), ("7:30–9pm", "U14+", "High level", "full")],
 "Friday": [("4:30–6pm", "U9s & U10s", "High level", "few"), ("5:30–7pm", "U9s & U10s", "High level", "full"), ("6:30–8pm", "All Girls U10s & U11s", "Girls only", "few"), ("7:30–9pm", "U14+", "High level", "full")],
 "Sunday": [("10:30–11:30am", "U9s & U10s", "Football Foundations", "open")],
}
DAY_SUB = {"Sunday": "Football Foundations", "Monday": "Group development", "Tuesday": "Group development", "Wednesday": "Minis &amp; group development",
           "Thursday": "Group development", "Friday": "Group development"}
DAY_NOTE = {
 "Monday": ("1-2-1 sessions", "Ask us for available times"),
 "Tuesday": ("1-2-1s / small groups with Coach Jaz Goundry", "Ask us for available times"),
 "Wednesday": ("1-2-1 sessions", "Ask us for available times"),
 "Thursday": ("1-2-1s / small groups with Coach Jaz Goundry", "Ask us for available times"),
}
DEBDALE = [
 ("Debdale sessions", [("6:30–7:30pm", "U8s & U9s", "Mixed", 2), ("7:30–8:30pm", "All Girls U12s & U13s", "Girls only", "full")]),
 ("Goalkeeping with Coach Joe Marson", [("6:30–7:30pm", "U9s & U10s", "Goalkeepers", 2), ("7:30–8:30pm", "U11s, U12s & U13s", "Goalkeepers", "full")]),
]
LABEL = {"full": "Full", "few": "1 space left", "open": "Spaces available"}


def status(s):
    if isinstance(s, int):
        return ("few", f"{s} spaces left" if s != 1 else "1 space left")
    return (s, LABEL[s])


def start_key(t):
    s = t.split("–")[0]
    hh, _, mm = s.partition(":")
    h = int("".join(ch for ch in hh if ch.isdigit()))
    if "am" in t.lower():
        h = 0 if h == 12 else h
    elif h < 12:
        h += 12
    return f"{h:02d}{int("".join(ch for ch in mm if ch.isdigit()) or 0):02d}"


def slot_rows(slots, where="", key=""):
    from urllib.parse import quote
    out = ""
    for t, g, n, s in slots:
        cls, lab = status(s)
        label = f"{where} {t} {g}".strip()
        q = quote(label)
        if cls == "full":
            btn = f'<button type="button" class="pill full js-full" data-group="{html.escape(label)}" aria-label="{html.escape(label)} is full. Join the waiting list">Full</button>'
        else:
            btn = f'<a class="pill {cls} pill-book" href="contact.html?group={q}" aria-label="Book {html.escape(label)}: {lab}">{lab} · Book</a>'
        wrap = f'<span class="avail" data-avail="{key}-{start_key(t)}" data-label="{html.escape(label)}">{btn}</span>' if key else btn
        out += f'<div class="slot"><span class="time">{t}</span><span class="group">{g}{f"<small>{n}</small>" if n else ""}</span>{wrap}</div>'
    return out


hq = '<div class="venue-head"><h3>PP HQ</h3><p>Springbank House, 2 Craster Street, Sutton-in-Ashfield NG17 5AG · Monday to Friday and Sunday mornings</p></div><div class="days">'
for d, slots in TT.items():
    note = DAY_NOTE.get(d)
    if note:
        from urllib.parse import quote
        nq = quote(f"{d} (PP HQ) {note[0]}")
        note_html = f'<div class="day-note"><div>{note[0]}<small>{note[1]}</small></div><a class="btn btn-pink btn-sm arrow" href="contact.html?group={nq}">Contact us </a></div>'
    else:
        note_html = ""
    hq += f'<div class="day"><h3>{d}</h3><div class="day-sub">{DAY_SUB[d]}</div>{slot_rows(slots, f"{d} (PP HQ)", "hq-" + d[:3].lower())}{note_html}</div>'
hq += '</div>'
deb_head = '<div class="venue-head"><h3>Debdale Park Sports Club</h3><p>Mansfield Woodhouse, NG19 7NS · Fridays</p></div>'
deb_panels = []
for title, slots in DEBDALE:
    deb_panels.append(deb_head + f'<div class="days"><div class="day"><h3>Friday</h3><div class="day-sub">{title}</div>{slot_rows(slots, "Friday (Debdale)" + (" Goalkeeping" if "Goalkeeping" in title else ""), "gk-fri" if "Goalkeeping" in title else "deb-fri")}</div></div>')
TABS = [("hq", "PP HQ", hq), ("debdale", "Debdale group sessions", deb_panels[0]), ("goalkeeping", "Debdale goalkeeping", deb_panels[1])]
days = '<div class="tt-tabs" role="tablist" aria-label="Choose a venue">' + "".join(
    f'<button type="button" role="tab" id="tab-{k}" aria-controls="tt-{k}" aria-selected="{"true" if n == 0 else "false"}" class="tt-tab">{lab}</button>'
    for n, (k, lab, _) in enumerate(TABS)) + '</div>'
days += "".join(f'<div class="tt-panel" role="tabpanel" id="tt-{k}" aria-labelledby="tab-{k}"{"" if n == 0 else " hidden"}>{body}</div>' for n, (k, _, body) in enumerate(TABS))

def price_card(title, price, ticks, featured=False):
    lis = "".join(f"<li>{t}</li>" for t in ticks)
    return (f'<div class="card{" featured" if featured else ""}"><h3>{title}</h3><div class="price">£{price}<small>a month</small></div>'
            f'<ul class="ticks">{lis}</ul><a class="btn {"btn-pink" if featured else "btn-line"} btn-sm arrow" href="contact.html">Ask about a place </a></div>')
PRICES = {
 "hq": [price_card("Minis", 32, ["1 session a week", "Wednesday 4–5pm", "Ages 4 to 6"]),
        price_card("90 minute session", 77, ["1 session a week", "90 minutes", "Monthly progress report"], True),
        price_card("60 minute session", 65, ["1 session a week", "60 minutes", "Monthly progress report"])],
 "debdale": [price_card("Debdale group sessions", 65, ["1 session a week", "Fridays, 60 minutes", "Debdale Park, Mansfield Woodhouse"], True)],
 "goalkeeping": [price_card("Debdale goalkeeping", 60, ["1 session a week", "Fridays, 60 minutes", "With Coach Joe Marson"], True)],
}
price_panels = "".join(
    f'<div class="price-panel" data-for="{k}"{"" if n == 0 else " hidden"}><div class="grid g3">{"".join(cards)}</div></div>'
    for n, (k, cards) in enumerate(PRICES.items()))

groups = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Group sessions</p><h1>Weekly group<br>development</h1>
<p class="lead">Small groups by age and level, Monday to Friday and Sunday mornings at PP HQ. 60 and 90 minute sessions available. Indoor venue, so weather cancellations are never an issue.</p>
<a class="btn btn-pink arrow" href="#timetable">See the timetable </a></div></section>

<section><div class="wrap">
  <div class="grid g3">
    <div class="card"><h3>Small groups</h3><p>A maximum of 10 players per group, so every child gets coached, not just supervised.</p></div>
    <div class="card"><h3>Right level</h3><p>Groups by age, with High Level groups for players ready for more challenge.</p></div>
    <div class="card"><h3>All weather</h3><p>Indoor 4G pitch at PP HQ, so sessions go ahead in the rain and the dark.</p></div>
  </div>
</div></section>

<section class="white" id="timetable"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">This term</p><h2>Timetable</h2></div><p class="lead">Spaces go quickly. Once your child is signed up, you'll manage everything in the parent portal.</p></div>
  <div class="legend"><span class="pill full">Full</span><span class="pill few">1 space left</span><span class="pill open">Spaces available</span></div>
  {days}
</div></section>
<dialog class="full-dialog" aria-labelledby="full-title">
  <h3 id="full-title">This group is full</h3>
  <p class="full-group"></p>
  <p>To join the waiting list, please contact us and we'll let you know as soon as a place comes up.</p>
  <div class="full-actions"><a class="btn btn-pink arrow full-link" href="contact.html">Contact us </a><button type="button" class="btn btn-line full-close">Close</button></div>
</dialog>

<section><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Monthly membership</p><h2>Prices</h2></div><p class="lead">Paid monthly by card through Square. Cancel any time with a month's notice.</p></div>
  {price_panels}
</div></section>

<section class="dark" id="girls"><div class="wrap">
  <div class="grid g2" style="align-items:center;gap:48px">
    <div><p class="eyebrow">Girls football</p><h2>All Girls group</h2><p class="lead">Fridays 6:30–8pm for U10s and U11s. A group built for girls, with the same high standards as every PP session. Girls are welcome in all our mixed groups too.</p>
    {todo()}
    <a class="btn btn-pink arrow" href="contact.html">Ask about a place </a></div>
    {photo("Girls group photo", wide=True, src="img/barcelona-girls.jpg", alt="The Player Performance girls squad in their pink and black kit", pos="center 55%")}
  </div>
</div></section>

<section class="white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Already with us?</p><h2>Spare spaces</h2></div></div>
<p class="lead">When a child can't make it, we offer the space to other PP families as a one-off: £15 for 60 minutes, £17.50 for 90 minutes. Offers go out at 10am on session days through the parent portal.</p>
<a class="btn btn-dark arrow" href="{PORTAL}/parent/spaces">See spare spaces </a></div></section>
{cta_band("Find the right group", "Not sure which group fits? Tell us your child's age and we'll help.")}
"""
page("group-sessions.html", "Group sessions | Player Performance",
     "Weekly small-group football development for ages 4 to 16 at PP HQ, Sutton-in-Ashfield. Timetable, groups and prices.", groups)

# ---------------------------------------------------------------- 1-2-1
one = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">1-2-1 coaching · Ages 6+</p><h1>Individual<br>development</h1>
<p class="lead">Private sessions built around your child's age, ability and goals. We focus on the details that make the biggest difference to their game.</p>
<a class="btn btn-pink arrow" href="contact.html">Ask about availability </a></div></section>

<section><div class="wrap"><div class="grid g2" style="align-items:center;gap:48px">
  {photo("1-2-1 photo", src="img/one-to-one.jpg", alt="A Player Performance player in PP kit, focused and ready to move, at PP HQ", pos="center 35%")}
  <div><p class="eyebrow">Why 1-2-1</p><h2>Work on what matters most</h2>
  {todo()}
  <p class="lead">Every 1-2-1 starts with what your child wants to get better at. Then we build sessions to get them there, and track it in their progress report.</p>
  <ul class="ticks"><li>First touch, weak foot and ball mastery</li><li>1v1 attacking and defending</li><li>Position-specific work</li><li>Confidence and decision making</li></ul></div>
</div></div></section>

<section class="white"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Prices</p><h2>1-2-1 packages</h2></div></div>
  {todo("Placeholder: check prices")}
  <div class="grid g2">
    <div class="card"><h3>Block of 4</h3><div class="price">£120</div><ul class="ticks"><li>Four 1-2-1 sessions</li><li>Plan built for your child</li><li>Progress notes after each block</li></ul><a class="btn btn-line btn-sm arrow" href="contact.html">Enquire </a></div>
    <div class="card featured"><span class="badge">Best value</span><h3>Quarter (12 sessions)</h3><div class="price">£330</div><ul class="ticks"><li>Twelve 1-2-1 sessions</li><li>Longer-term plan and goals</li><li>Progress report every month</li></ul><a class="btn btn-pink btn-sm arrow" href="contact.html">Enquire </a></div>
  </div>
</div></section>
{cta_band("Book a 1-2-1", "Tell us what your child wants to work on and we'll find a time.")}
"""
page("1-2-1.html", "1-2-1 football coaching | Player Performance",
     "Private 1-2-1 football coaching for ages 6+ at PP HQ, Sutton-in-Ashfield, built around your child's goals.", one)

# ---------------------------------------------------------------- Goalkeeping
gk = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Goalkeeping · U9s to U13s</p><h1>Goalkeeper<br>coaching</h1>
<p class="lead">Specialist sessions just for goalkeepers, every Friday at Debdale Park Sports Club in Mansfield Woodhouse. Small groups, lots of saves, and the confidence to command their box on match day.</p>
<a class="btn btn-pink arrow" href="contact.html">Ask about a place </a></div></section>

<section><div class="wrap"><div class="grid g2" style="align-items:center;gap:48px">
  {photo("Goalkeeping photo", src="img/goalkeeping.jpg", alt="A young goalkeeper crouched by the post, holding the ball safely in her gloves", pos="center 35%")}
  <div><p class="eyebrow">What we work on</p><h2>Everything a keeper needs</h2>
  <p class="lead">Goalkeeping is a position of its own, so it gets its own coaching. Every session is planned around the age and level of the group.</p>
  <ul class="ticks"><li><b>Handling:</b> catching, holding and dealing with crosses</li><li><b>Diving:</b> technique, getting up quickly and staying safe</li><li><b>Footwork:</b> set position, moving across goal and angles</li><li><b>Distribution:</b> throwing, kicking and playing out from the back</li><li><b>Communication:</b> organising the defence and calling for the ball</li></ul></div>
</div></div></section>

<section><div class="wrap"><div style="max-width:760px">
  <div><p class="eyebrow">Meet the coach</p><h2>Joe Marson</h2>
  <p class="lead">We are delighted to bring Joe Marson in as our new goalkeeper coach. A former Mansfield Town goalkeeper, Joe brings first-hand experience from the game and will now be helping the next generation of aspiring goalkeepers.</p></div>
</div></div></section>

<section class="white"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">Timetable</p><h2>Fridays at Debdale</h2></div><p class="lead">Debdale Park Sports Club, Mansfield Woodhouse, NG19 7NS.</p></div>
  <div class="grid g2">
    <div class="card"><h3>U9s &amp; U10s</h3><div class="price">6:30<small>to 7:30pm</small></div><ul class="ticks"><li>Every Friday</li><li>60 minutes</li><li>Boys and girls</li></ul></div>
    <div class="card"><h3>U11s, U12s &amp; U13s</h3><div class="price">7:30<small>to 8:30pm</small></div><ul class="ticks"><li>Every Friday</li><li>60 minutes</li><li>Boys and girls</li></ul></div>
  </div>
  <div class="card featured" style="margin-top:24px"><h3>Price</h3><div class="price">£60<small>a month</small></div><p>One goalkeeping session a week, paid monthly.</p><a class="btn btn-pink btn-sm arrow" href="contact.html">Book a place </a></div>
</div></section>
{cta_band("Got a keeper?", "Ask us about a place in Friday's goalkeeping sessions.")}
"""
page("goalkeeping.html", "Goalkeeper coaching | Player Performance",
     "Specialist goalkeeper coaching for U9s to U13s, Fridays at Debdale Park Sports Club, Mansfield Woodhouse. £60 a month.", gk)

# ---------------------------------------------------------------- Camps
camps = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Camps</p><h1>Half term camps</h1>
<p class="lead">Full days of high-intensity football over half term. Technical and tactical sessions, possession games, tournaments and much more, led by our coaches at PP HQ.</p>
<a class="btn btn-pink arrow" href="#dates">See camp dates </a></div></section>
<section><div class="wrap"><div class="grid g2" style="align-items:center;gap:48px">
  <div><p class="eyebrow">What's it like</p><h2>Fun, full-on days</h2>{todo()}
  <ul class="ticks"><li>Ages 5 to 14, grouped by age</li><li>Skills sessions, matches and competitions</li><li>Indoor 4G pitch, whatever the weather</li><li>Bring a packed lunch and water bottle</li></ul></div>
  {photo("Camp photo", wide=True, src="img/camp.jpg", alt="Players on the indoor 4G pitch at PP HQ during a camp, with footballs ready for the next drill", pos="center 55%")}
</div></div></section>
<section class="white" id="dates"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Coming up</p><h2>Camp dates</h2></div></div>
{todo("Placeholder: send Claude your next camp dates and prices")}
<div class="grid g2">
  <div class="card"><h3>February half term</h3><p data-avail="camp-feb">Dates coming soon</p><a class="btn btn-line btn-sm arrow" href="contact.html">Register interest </a></div>
  <div class="card"><h3>Easter camp</h3><p data-avail="camp-easter">Dates coming soon</p><a class="btn btn-line btn-sm arrow" href="contact.html">Register interest </a></div>
</div></div></section>
{cta_band("Don't miss a camp", "Camps fill up fast. Register your interest and we'll tell you first.")}
"""
page("camps.html", "Half term camps | Player Performance", "Half term football camps at PP HQ, Sutton-in-Ashfield.", camps)

# ---------------------------------------------------------------- Tournaments
tour = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">International experiences</p><h1>Taking PP<br>abroad</h1>
<p class="lead">Playing in international tournaments gives our players a taste of the game at the next level: new opponents, new styles of football and memories that last for ever.</p>
<a class="btn btn-pink arrow" href="#next-year">See next year's trips </a></div></section>

<section><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">2026</p><h2>This year</h2></div><p class="lead">Where our players went this year.</p></div>
  <div class="grid g2">
    <div class="card">{photo("Barcelona Girls Cup photo", wide=True, src="img/barcelona-girls.jpg", alt="The Player Performance girls squad in their pink and black kit, lined up for a team photo", pos="center 55%")}<span class="tag">Girls</span><h3>Barcelona Girls Cup</h3><p>Our girls travelled to Barcelona to take on teams from across Europe at the Barcelona Girls Cup.</p>{todo("Optional: add a line on how it went")}</div>
    <div class="card">{photo("Paris tournament photo", wide=True, src="img/paris/paris-1.jpg", alt="The squad and coaches with their medals, trophies and the PP On Tour banner in Paris", pos="center 72%")}<span class="tag">Boys &amp; girls</span><h3>Paris International Tournament</h3><p>Our boys' and girls' teams headed to Paris to compete at the Paris International Tournament.</p>{todo("Optional: add a line on how it went")}</div>
  </div>
  <h3 class="gallery-title" id="barcelona-video">Barcelona Girls Cup video</h3>
  <div class="reel"><iframe src="https://www.instagram.com/reel/DZZjYyttnZN/embed" title="Barcelona Girls Cup video on Instagram" loading="lazy" allowtransparency="true" allowfullscreen scrolling="no"></iframe></div>
  <h3 class="gallery-title" id="barcelona-gallery">Barcelona Girls Cup gallery</h3>
  {gallery("barcelona", "Barcelona Girls Cup", "Photo from Barcelona")}
  <h3 class="gallery-title" id="paris-gallery">Paris International Tournament gallery</h3>
  {gallery("paris", "Paris International Tournament", "Photo from Paris")}
</div></section>

<section class="white" id="next-year"><div class="wrap">
  <div class="section-head"><div><p class="eyebrow">2027</p><h2>Next year</h2></div><p class="lead">Two trips confirmed. Both fully booked.</p></div>
  <div class="grid g2">
    <div class="card featured"><span class="badge">Coming back</span>{photo("Barcelona photo", wide=True, src="img/barcelona-girls.jpg", alt="The Player Performance girls squad", pos="center 55%")}<span class="tag">Girls</span><h3>Barcelona Girls Cup</h3><p>We're going back to the Barcelona Girls Cup, and this time it's bigger, with more of our girls getting the chance to go.</p>{todo("Dates, ages and price")}<span class="booked">Fully booked</span> <a class="btn btn-line btn-sm arrow" href="contact.html">Join the waiting list </a></div>
    <div class="card featured"><span class="badge">New for 2027</span><h3>Benfica trip</h3><p>A new trip to Lisbon to experience Benfica, one of Europe's most famous clubs.</p>{todo("Who it's for, dates and price")}<span class="booked">Fully booked</span> <a class="btn btn-line btn-sm arrow" href="contact.html">Join the waiting list </a></div>
  </div>
</div></section>
{cta_band("Want your child on the next trip?", "Get in touch and we'll let you know as soon as places open.")}
"""
page("tournaments.html", "International experiences | Player Performance",
     "Player Performance international experiences: the Barcelona Girls Cup, the Paris International Tournament and our 2027 trip to Benfica.", tour)

# ---------------------------------------------------------------- About
about = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">About us</p><h1>Player<br>Performance</h1>
<p class="lead">A football development business in Sutton-in-Ashfield, built to give local players the coaching we wish we'd had.</p></div></section>
<section><div class="wrap"><div class="grid g2" style="align-items:center;gap:48px">
  <div><p class="eyebrow">Our story</p><h2>Why we started</h2>{todo("Placeholder: tell Claude your story")}
  <p class="lead">Player Performance was set up to give young players in Ashfield detailed, high-intensity coaching in a positive environment, so they can find their potential and take it onto the pitch on match day.</p>
  
  <p><b>Winner, Best Start Up</b> at the Discover Ashfield Awards 2026.</p></div>
  {photo("Team photo", src="img/team.jpg", alt="Three Player Performance coaches in PP kit at PP HQ, the one in the middle holding the Discover Ashfield Best Start Up award", pos="center 70%")}
</div></div></section>
<section class="white"><div class="wrap"><div class="section-head"><div><p class="eyebrow">The team</p><h2>Our coaches</h2></div></div>
<div class="grid g4">
  <div class="card"><h3>Jaz Goundry</h3></div>
  <div class="card"><h3>Tomo Usher</h3></div>
  <div class="card"><h3>Joe Marson</h3></div>
</div></div></section>
<section class="dark"><div class="wrap"><div style="max-width:760px">
  <div><p class="eyebrow">Our home</p><h2>PP HQ</h2><p class="lead">Our own indoor 4G facility at Springbank House, Sutton-in-Ashfield. Sessions go ahead all year round, whatever the weather.</p>
  <p style="color:rgba(255,255,255,.7)">Units 2 &amp; 3, Springbank House, 2 Craster Street, Sutton-in-Ashfield NG17 5AG</p></div>
</div></div></section>
{cta_band()}
"""
page("about.html", "About us | Player Performance", "About Player Performance, our coaches and PP HQ in Sutton-in-Ashfield.", about)

# ------------------------------------------------------------------ Careers
careers = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Careers</p><h1>We're growing our team</h1>
<p class="lead">Join us. Make a difference.</p></div></section>

<section class="white"><div class="wrap" style="max-width:720px">
  <figure style="margin:0 0 16px"><img src="img/careers-coaching.jpg" alt="A Player Performance coach working with a group of young players at PP HQ" loading="lazy" style="width:100%;border-radius:12px"></figure>
  <p>Player Performance is looking to add to our coaching team. We coach children aged 4–16, Monday to Friday, from 1-to-1 sessions to groups of 10. Holding a high standard for every player to find their potential and show it on match day.</p>
  <p style="text-align:center;color:var(--ink-50);font-size:.95rem;margin-bottom:48px">Coaching the next generation at PP HQ, Sutton-in-Ashfield.</p>
  <p style="font-size:1.15rem;line-height:1.7">As a coach with us, you'll deliver engaging sessions, develop players and help build an environment where young people genuinely get better. If you think you'd be a good fit, fill in the form below.</p>
</div></section>

<section><div class="wrap"><div class="grid g2" style="gap:48px">
  <div>
    <h2>Requirements</h2>
    <ul class="ticks">
      <li>Experience coaching football</li>
      <li>Have or working towards FA Level 2 / UEFA C qualification or equivalent</li>
      <li>Energetic, enthusiastic and passionate about the game</li>
      <li>Committed to making a positive difference to young players</li>
      <li>Reliable, professional and able to work independently</li>
    </ul>
    <h2 style="margin-top:40px">What you get</h2>
    <ul class="ticks">
      <li>1–3 evenings of coaching per week, with flexible opportunities</li>
      <li>Competitive pay</li>
      <li>Opportunities to develop your coaching career and gain valuable experience</li>
      <li>Be part of an ambitious, growing football programme</li>
    </ul>
    <p style="margin-top:32px"><b>Any questions?</b><br>Email us at <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
  <form class="form card" id="careers-form" novalidate>
    <div class="hp" aria-hidden="true"><label>Leave this empty<input name="company_website" tabindex="-1" autocomplete="off"></label></div>
    <h3>Your details</h3>
    <label>Full name<input name="contact_name" autocomplete="name" required maxlength="120"></label>
    <label>Email<input name="contact_email" type="email" autocomplete="email" required maxlength="254"></label>
    <label>Phone<input name="contact_phone" type="tel" autocomplete="tel" maxlength="30"></label>
    <label>Age<input name="applicant_age" inputmode="numeric" maxlength="2"></label>
    <label>Location<input name="applicant_location" maxlength="120" placeholder="e.g. Sutton-in-Ashfield"></label>

    <h3 style="margin-top:24px">Football background</h3>
    <label>Playing experience<textarea name="playing_exp" rows="3" maxlength="1000" placeholder="Where have you played, at what level?"></textarea></label>
    <label>Coaching experience<textarea name="coaching_exp" rows="3" maxlength="1000" placeholder="Where have you coached, age groups, how long?"></textarea></label>
    <label>Qualifications<select name="qualifications"><option value="">Choose one</option><option>FA Level 1</option><option>FA Level 2 / UEFA C</option><option>FA Level 3 / UEFA B or higher</option><option>Working towards a qualification</option><option>Other</option></select></label>

    <h3 style="margin-top:24px">Safeguarding</h3>
    <label>DBS check<select name="dbs_status"><option value="">Choose one</option><option>Yes — Enhanced DBS on the update service</option><option>Yes — Enhanced DBS (not on the update service)</option><option>Yes — Basic DBS</option><option>No — willing to get one</option><option>No</option></select></label>
    <label>First aid certificate<select name="first_aid"><option value="">Choose one</option><option>Yes — in date</option><option>Yes — expired, willing to renew</option><option>No — willing to get one</option><option>No</option></select></label>

    <h3 style="margin-top:24px">Availability</h3>
    <label>Which days and times can you commit to?<textarea name="availability" rows="3" maxlength="500" placeholder="e.g. Monday and Wednesday evenings, flexible on Fridays"></textarea></label>

    <label>Anything else you'd like us to know?<textarea name="extra" rows="3" maxlength="1000"></textarea></label>

    <button class="btn btn-pink" type="submit">Send application</button>
    <p class="notice ok" role="status">Thanks for your application. We'll be in touch soon.</p>
    <p class="notice bad" role="alert">Sorry, that didn't send. Please try again, or email us at {EMAIL}.</p>
  </form>
</div></div></section>
<script>
(function(){{
  var f=document.getElementById('careers-form');if(!f)return;
  f.addEventListener('submit',function(e){{
    e.preventDefault();
    var ok=f.querySelector('.notice.ok'),bad=f.querySelector('.notice.bad'),btn=f.querySelector('button[type="submit"]');
    if(ok)ok.hidden=true;if(bad)bad.hidden=true;
    var v=function(n){{var el=f.querySelector('[name="'+n+'"]');return el?el.value.trim():''}};
    if(v('company_website')){{return}}
    if(!v('contact_name')||(!v('contact_email')&&!v('contact_phone'))){{if(bad){{bad.textContent='Please fill in your name and either email or phone.';bad.hidden=false}}return}}
    btn.disabled=true;btn.textContent='Sending...';
    var d={{name:v('contact_name'),email:v('contact_email'),phone:v('contact_phone'),age:v('applicant_age'),location:v('applicant_location'),playing_experience:v('playing_exp'),coaching_experience:v('coaching_exp'),qualifications:v('qualifications'),dbs_check:v('dbs_status'),first_aid:v('first_aid'),availability:v('availability'),anything_else:v('extra')}};
    fetch('https://app.windmill.dev/api/r/player-performance/careers/apply',{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify(d)}})
    .then(function(r){{if(!r.ok)throw new Error(r.status);return r.json()}})
    .then(function(){{if(ok){{ok.hidden=false}}f.reset()}})
    .catch(function(){{if(bad){{bad.hidden=false}}}})
    .then(function(){{btn.disabled=false;btn.textContent='Send application'}});
  }});
}})();
</script>
"""
page("careers.html", "Careers | Player Performance", "Join the Player Performance coaching team. We're looking for committed, qualified football coaches in Sutton-in-Ashfield.", careers)

# ---------------------------------------------------------------- Reviews
reviews = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Parent reviews</p><h1>What parents say</h1>
<p class="lead">Don't just take our word for it. Take a look at what the parents think.</p></div></section>
<section><div class="wrap">
  <div class="tp-card">
    <div class="tp-score"><span class="tp-stars" aria-hidden="true">★★★★★</span><b>Excellent</b><span>Rated <strong>4.7 out of 5</strong> from <strong>41+ reviews</strong> on Trustpilot</span></div>
    <div class="tp-actions"><a class="btn arrow" href="https://uk.trustpilot.com/review/playerperformance.uk" target="_blank" rel="noopener">Read our reviews </a><a class="btn btn-line arrow" href="https://uk.trustpilot.com/evaluate/playerperformance.uk" target="_blank" rel="noopener">Leave a review </a></div>
  </div>
  <div class="grid g2" style="margin-top:32px">
    <div class="review"><div class="stars">★★★★★</div><p>The best place we have found to develop our boys ⚽️ Top coaches that bring out the absolute best in the children that attend no matter their ability! Wouldn't want them anywhere else.</p><cite>Emily · Google review</cite></div>
    <div class="review"><div class="stars">★★★★★</div><p>Excellent football coaching! The sessions are well organised, engaging and enjoyable. The coach is supportive and encouraging, helping the children build their confidence, improve their skills and develop a real love for football. It's great to see the progress the children are making. Highly recommended</p><cite>EB · Trustpilot review</cite></div>
    <div class="review"><div class="stars">★★★★★</div><p>The best place to be! Dev absolutely loves his sessions at Player Performance... The coaches Jaz, Tomo, Ty, everyone is super friendly. They give every child their attention and work with them through their strengths and weaknesses. The sessions are intense and fun at the same time... I am so grateful to the team for how much support they have given to Dev and would recommend to anyone looking for a place where their child can truly feel supported, can grow in skills and confidence and come out feeling very happy.</p><cite>Payel · Trustpilot review</cite></div>
    <div class="review"><div class="stars">★★★★★</div><p>Great coaches and great set up for kids that want to get their football skills to that next level! All coaches are brilliant with the kids and make the sessions challenging but still fun! My son loves it and would highly recommend them.</p><cite>Mrs S. C · Trustpilot review</cite></div>
  </div>
  <div class="grid g2" style="margin-top:32px">
    <div class="card"><h3>Had a session with us?</h3><p>We'd love to hear what you think, good or bad. It helps other parents choose and helps us get better.</p><a class="btn btn-line arrow" href="https://uk.trustpilot.com/evaluate/playerperformance.uk" target="_blank" rel="noopener">Review us on Trustpilot </a></div>
    <div class="card"><h3>Prefer Google?</h3><p>You can also read our reviews or leave one on Google.</p><div class="tp-actions"><a class="btn btn-line arrow" href="https://search.google.com/local/writereview?placeid=ChIJN_UokyiVeUgRQ6IYcfJpFl0" target="_blank" rel="noopener">Review us on Google </a><a class="btn btn-line arrow" href="https://search.google.com/local/reviews?placeid=ChIJN_UokyiVeUgRQ6IYcfJpFl0" target="_blank" rel="noopener">Read Google reviews </a></div></div>
  </div>
</div></section>
{cta_band()}
"""
page("reviews.html", "Parent reviews | Player Performance", "Reviews from Player Performance parents.", reviews)

# ---------------------------------------------------------------- FAQs
QA = [
 ("What ages do you coach?", "We coach children from 4 to 16. Our Minis group is for 4 to 6 year olds, and our groups go up to U14+."),
 ("Where are sessions?", "Most sessions are at PP HQ, our indoor 4G pitch at Springbank House, 2 Craster Street, Sutton-in-Ashfield NG17 5AG. Our Friday groups and goalkeeping sessions are at Debdale Park Sports Club, Mansfield Woodhouse, NG19 7NS."),
 ("How do I pay?", "Group sessions are a monthly membership paid by card through Square. 1-2-1s are paid in blocks."),
 ("What should my child bring?", "Football boots or astro trainers, shin pads, a water bottle and comfortable sportswear."),
 ("What if my child can't make a session?", "Tap Not attending in the parent portal. If you know in advance, we can offer the space to another family."),
 ("Do you run girls-only sessions?", "Yes. Our All Girls U10s & U11s group runs on Fridays, 6:30 to 8pm. Girls are welcome in every group too."),
]
faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in QA)
faqs = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">FAQs</p><h1>Your questions</h1>
<p class="lead">Everything parents usually ask before their child's first session.</p></div></section>
<section><div class="wrap">{todo("Placeholder: check every answer")}<div class="faq">{faq}</div></div></section>
{cta_band("Still got a question?", "Send us a message and we'll get back to you.")}
"""
page("faqs.html", "FAQs | Player Performance", "Answers to common questions about Player Performance coaching.", faqs)

# ---------------------------------------------------------------- Contact
contact = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Contact</p><h1>Get in touch</h1>
<p class="lead">Ask about a place, a 1-2-1 or a camp. We usually reply within a day.</p></div></section>
<section><div class="wrap"><div class="grid g2" style="gap:48px">
  <form class="form card" data-enquiry novalidate>
    <div class="hp" aria-hidden="true"><label>Leave this empty<input name="company_website" tabindex="-1" autocomplete="off"></label></div>
    <label>Your name<input name="contact_name" autocomplete="name" required maxlength="120"></label>
    <label>Email<input name="contact_email" type="email" autocomplete="email" required maxlength="254"></label>
    <label>Phone (optional)<input name="contact_phone" type="tel" autocomplete="tel" maxlength="30"></label>
    <label>Child's age<input name="child_age" inputmode="numeric" maxlength="2"></label>
    <label>Playing experience<select name="experience"><option value="">Choose one</option><option>New to football</option><option>Plays for fun (school, garden, park)</option><option>Plays for a grassroots team</option><option>Plays at academy or development centre level</option></select></label>
    <label>I'm interested in<select name="interest"><option>Group sessions</option><option>1-2-1 coaching</option><option>Goalkeeping</option><option>Camps</option><option>Something else</option></select></label>
    <label>Message<textarea name="message" rows="5" maxlength="2000"></textarea><input type="hidden" name="group"><input type="hidden" name="waitlist"></label>
    <button class="btn btn-pink" type="submit">Send message</button>
    <p class="notice ok" role="status">Thanks, your message has been sent. We usually reply within a day.</p>
    <p class="notice bad" role="alert">Sorry, that didn't send. Please try again, or email us at {EMAIL}.</p>
  </form>
  <div><h2>Find us</h2><p class="lead">PP HQ, Units 2 &amp; 3, Springbank House, 2 Craster Street, Sutton-in-Ashfield NG17 5AG</p>
  <p><b>Email</b><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <p><b>Instagram</b><br><a href="{INSTA}">@playerperformanceuk</a></p>
  <p><b>Facebook</b><br><a href="{FACEBOOK}" target="_blank" rel="noopener">Player Performance on Facebook</a></p>
  <p><b>TikTok</b><br><a href="{TIKTOK}" target="_blank" rel="noopener">@playerperformanceuk</a></p></div>
</div></div></section>
"""
page("contact.html", "Contact | Player Performance", "Contact Player Performance, PP HQ, Sutton-in-Ashfield.", contact)

# ---------------------------------------------------------------- Mindset check-up
MINDSET_Q = [
 ("Making mistakes", "Gets upset or stops trying after a mistake", "Recovers, but it takes a while", "Shakes it off and goes again straight away"),
 ("Confidence on the ball", "Avoids the ball or gets rid of it quickly", "Confident sometimes, depends on the game", "Wants the ball and is happy to take players on"),
 ("Effort when tired", "Drops off when it gets hard", "Keeps going most of the time", "Works hard right to the final whistle"),
 ("Listening to coaches", "Finds it hard to take on feedback", "Listens, but doesn't always try it", "Listens, asks questions and tries new things"),
 ("Bouncing back after a loss", "Stays down for a long time", "Gets over it after a day or so", "Learns from it and looks forward to the next game"),
 ("Nerves before games", "Nerves stop them playing their best", "Nervous, but copes once the game starts", "Calm and excited to play"),
 ("Talking on the pitch", "Very quiet with teammates", "Talks sometimes", "Communicates and encourages others"),
 ("Under pressure", "Panics or hides when pressed", "Copes in some situations", "Stays calm and makes good decisions"),
 ("Practising at home", "Rarely practises outside sessions", "Practises now and then", "Practises regularly on their own"),
 ("Enjoyment", "Often doesn't enjoy football", "Enjoys it most of the time", "Loves playing and can't wait for the next session"),
]
_mq = json.dumps([{"q": q, "red": r, "amber": a, "green": g} for q, r, a, g in MINDSET_Q])
mindset = f"""
<section class="page-hero ms-hero"><div class="wrap">
<div class="ms-top"><a class="btn btn-pink arrow" href="#questionnaire">Mindset questionnaire </a></div>
<p class="eyebrow">Mindset</p><h1>Shines in training.<br>A different player on match day?</h1>
<p class="lead">You're not alone. It's the thing we hear from parents more than anything else, and it's the part of the game nobody teaches.</p></div></section>

<section class="white" id="guide"><div class="wrap"><div class="grid g2 gd-grid">
  <div class="gd-cover"><img src="guide-cover.jpg" alt="Cover of the free guide Across the White Line: a mindset guide for players aged 10 to 16" loading="lazy"></div>
  <div>
    <p class="eyebrow">Free guide · Players aged 10–16</p><h2>Across the White Line</h2>
    <p class="lead">Our free 12-page guide for parents and players: why confident trainers freeze on match day, and simple tools to help them take their best self across the white line.</p>
    <form class="form gd-form" novalidate>
      <h3 style="margin:0">Get the free guide</h3>
      <div class="hp" aria-hidden="true"><label>Leave this empty<input name="company_website" tabindex="-1" autocomplete="off"></label></div>
      <label>Parent's name<input name="parent_name" autocomplete="name" required maxlength="120"></label>
      <label>Email<input name="parent_email" type="email" autocomplete="email" required maxlength="254"></label>
      <label>Phone number<input name="phone" type="tel" autocomplete="tel" required maxlength="20"></label>
      <label class="ms-consent"><span><input type="checkbox" name="consent"> I'm happy for Player Performance to email me the guide and contact me about mindset mentoring.</span></label>
      <p class="notice bad" role="alert"></p>
      <p class="notice ok" role="status">Check your inbox, the guide is on its way.</p>
      <button class="btn btn-pink arrow" type="submit">Get the free guide </button>
      <p class="gd-privacy">We only ask for a parent's details, never your child's. We use them to send you the guide, a few short follow-up emails and to talk to you about mindset mentoring. We never share them. Reply STOP to any email to stop them, and ask us any time to delete your details.</p>
    </form>
  </div>
</div></div></section>

<section id="workbook"><div class="wrap"><div class="grid g2 gd-grid wb-grid">
  <div>
    <p class="eyebrow">Workbook · £20</p><h2>The Mindset Workbook</h2>
    <p class="lead">6 tools, 6 weeks, for players and parents to work through together. Mistakes, big-game nerves, bad form, comparing yourself, being dropped and injury.</p>
    <p class="ms-price">£20. Instant download.</p>
    <a class="btn btn-pink arrow" href="https://square.link/u/DS4wdDvq" target="_blank" rel="noopener">Get the workbook </a>
  </div>
  <div class="gd-cover"><div class="wb-cover" role="img" aria-label="Cover of The Mindset Workbook by Jaz Goundry, Player Performance">
    <div class="wb-top"><img src="logo-white.png" alt=""><p>Mindset workbook<br>Player + parent</p></div>
    <div class="wb-mid">
      <p class="wb-kicker">6 tools · 6 weeks · work through it together</p>
      <p class="wb-title">The mindset<br>workbook</p>
      <div class="wb-bar"></div>
      <p class="wb-blurb">Six tools for the moments that knock players off their game. One tool a week, three simple steps each, and a task to try on the pitch.</p>
    </div>
    <div class="wb-foot"><div><div class="wb-bar" style="margin:0 0 1.8cqw"></div><p class="wb-tag">From the training pitch to match day</p></div><p class="wb-by">by Jaz Goundry<br>playerperformance.uk</p></div>
  </div></div>
</div></div></section>

<section class="dark" id="mentoring"><div class="wrap" style="max-width:820px">
  <p class="eyebrow">1-1 mindset mentoring</p><h2>Mindset mentoring, built by an ex-player for players.</h2>
  <p class="lead" style="color:rgba(255,255,255,.75)">A complete platform to help your child get past the things holding them back on match day.</p>
  <ul class="ticks">
    <li>A weekly traffic-light check for your child and for you</li>
    <li>A 20-minute 1-1 call with Jaz every month</li>
    <li>Messaging support between calls</li>
    <li>A monthly score so you can see the progress</li>
  </ul>
  <p class="ms-price" style="color:#fff">£45 a month.</p>
  <!-- Founding offer: one sentence on its own. It also hides itself from 1 Jan 2027 (see MINDSET_JS). -->
  <p class="ms-founding" id="founding-offer">Founding families who join before 1 January pay £35 a month, locked in. Only 10 spaces.</p>
  <div class="ms-chat" style="margin-top:28px">
    <a class="btn btn-pink arrow" href="https://calendar.app.google/1MHHw9Zh9tF6z9im8" target="_blank" rel="noopener">Book a free chat </a><br>
    <a class="ms-small-link" href="https://wa.me/447955722914?text=Hi%20Jaz%2C%20I%27ve%20read%20Across%20the%20White%20Line%20and%20I%27d%20like%20to%20book%20a%20free%20chat%20about%20my%20child." target="_blank" rel="noopener">Or message Jaz on WhatsApp</a>
  </div>
</div></section>

<section class="white" id="questionnaire"><div class="wrap" style="max-width:820px">
  <p class="eyebrow">Free check-up</p><h2>Mindset questionnaire</h2>
  <p class="lead">Ten quick questions about how your child thinks and feels on the pitch. Choose the colour that fits best and get their mindset score straight away.</p>
  <form class="form ms-start" novalidate>
    <h2 style="margin:0">Before you start</h2>
    <div class="hp" aria-hidden="true"><label>Leave this empty<input name="company_website" tabindex="-1" autocomplete="off"></label></div>
    <label>Your name<input name="parent_name" autocomplete="name" required maxlength="120"></label>
    <label>Your email<input name="parent_email" type="email" autocomplete="email" required maxlength="254"></label>
    <label>Child's first name<input name="child_name" required maxlength="80"></label>
    <label>Child's age<input name="child_age" inputmode="numeric" maxlength="2"></label>
    <label class="ms-consent"><span><input type="checkbox" name="consent"> I'm happy for Player Performance to keep these answers and contact me about them.</span></label>
    <p class="notice bad" role="alert"></p>
    <button class="btn btn-pink arrow" type="submit">Start the check-up </button>
  </form>
  <div class="ms-quiz" hidden>
    <div class="ms-key"><span class="ms-dot red"></span> Needs work <span class="ms-dot amber"></span> Getting there <span class="ms-dot green"></span> Strong</div>
    <ol class="ms-list"></ol>
    <p class="notice bad ms-err" role="alert"></p>
    <button class="btn btn-pink arrow ms-submit" type="button">See my score </button>
  </div>
  <div class="ms-result" hidden>
    <p class="eyebrow">Your result</p><h2 class="ms-score"></h2><p class="lead ms-msg"></p>
    <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-pink arrow" href="group-sessions.html#timetable">See the timetable </a><a class="btn btn-line" href="contact.html">Talk to a coach</a></div>
  </div>
</div></section>
"""
MINDSET_JS = """
<script>
(function () {
  var Q = __MQ__, API = '__PORTAL__/api/mindset';
  var GUIDE_API = 'https://app.windmill.dev/api/r/player-performance/mindset/guide';
  var fo = document.getElementById('founding-offer');
  if (fo && new Date() >= new Date('2027-01-01T00:00:00Z')) fo.remove();
  var gf = document.querySelector('.gd-form');
  if (gf) gf.addEventListener('submit', function (e) {
    e.preventDefault();
    var bad = gf.querySelector('.notice.bad'), ok = gf.querySelector('.notice.ok'), btn = gf.querySelector('button[type=submit]');
    bad.style.display = 'none'; ok.style.display = 'none';
    var em = gf.parent_email.value.trim(), ph = gf.phone.value.trim();
    if (!gf.parent_name.value.trim() || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(em) || !/^[0-9 +()-]{7,20}$/.test(ph)) { bad.textContent = 'Please add your name, a valid email and a phone number.'; bad.style.display = 'block'; return; }
    if (!gf.consent.checked) { bad.textContent = 'Please tick the box so we can send you the guide.'; bad.style.display = 'block'; return; }
    btn.disabled = true; btn.textContent = 'Sending...';
    fetch(GUIDE_API, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ parent_name: gf.parent_name.value.trim(), parent_email: em, phone: ph, consent: true, company_website: gf.company_website.value }) })
      .then(function (r) { if (!r.ok) throw new Error(r.status); ok.style.display = 'block'; gf.reset(); })
      .catch(function () { bad.textContent = "Sorry, that didn't send. Please try again, or email inquiries@playerperformance.uk."; bad.style.display = 'block'; })
      .then(function () { btn.disabled = false; btn.textContent = 'Get the free guide'; });
  });
  var start = document.querySelector('.ms-start'), quiz = document.querySelector('.ms-quiz'), res = document.querySelector('.ms-result');
  if (!start) return;
  var who = {};
  var list = quiz.querySelector('.ms-list');
  Q.forEach(function (item, i) {
    var li = document.createElement('li'); li.className = 'ms-q';
    var h = document.createElement('h3'); h.textContent = item.q; li.appendChild(h);
    ['red', 'amber', 'green'].forEach(function (c) {
      var lab = document.createElement('label'); lab.className = 'ms-opt ' + c;
      var inp = document.createElement('input'); inp.type = 'radio'; inp.name = 'q' + i; inp.value = c;
      var sp = document.createElement('span'); sp.textContent = item[c];
      lab.appendChild(inp); lab.appendChild(sp); li.appendChild(lab);
    });
    list.appendChild(li);
  });
  start.addEventListener('submit', function (e) {
    e.preventDefault();
    var bad = start.querySelector('.notice.bad'); bad.style.display = 'none';
    var f = start, email = f.parent_email.value.trim();
    if (!f.parent_name.value.trim() || !/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email) || !f.child_name.value.trim()) { bad.textContent = 'Please add your name, a valid email and your child\\'s name.'; bad.style.display = 'block'; return; }
    if (!f.consent.checked) { bad.textContent = 'Please tick the box so we can keep your answers.'; bad.style.display = 'block'; return; }
    who = { parent_name: f.parent_name.value.trim(), parent_email: email, child_name: f.child_name.value.trim(), consent: true, company_website: f.company_website.value };
    var age = parseInt(f.child_age.value, 10); if (age >= 3 && age <= 18) who.child_age = age;
    start.hidden = true; quiz.hidden = false; quiz.scrollIntoView({ behavior: 'smooth' });
  });
  quiz.querySelector('.ms-submit').addEventListener('click', function () {
    var err = quiz.querySelector('.ms-err'); err.style.display = 'none';
    var answers = [];
    for (var i = 0; i < Q.length; i++) { var c = quiz.querySelector('input[name=q' + i + ']:checked'); if (!c) { err.textContent = 'Please choose a colour for every question.'; err.style.display = 'block'; return; } answers.push({ question: Q[i].q, colour: c.value }); }
    var pts = { red: 0, amber: 1, green: 2 }, score = 0; answers.forEach(function (a) { score += pts[a.colour]; });
    var max = answers.length * 2, pct = score / max, band = pct >= 0.75 ? 'green' : pct >= 0.45 ? 'amber' : 'red';
    var btn = this; btn.disabled = true; btn.textContent = 'Working it out...';
    var body = Object.assign({}, who, { answers: answers });
    fetch(API, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })
      .then(function (d) {
        if (d && d.score != null) { score = d.score; max = d.max_score; band = d.band; }
        var msg = { green: 'A strong mindset. Our sessions will keep pushing ' + who.child_name + ' and build on what is already there.', amber: who.child_name + ' is getting there. Regular sessions with lots of encouragement will help turn ambers into greens.', red: 'There is real room to grow, and that is exactly what we are here for. Small groups or 1-2-1 coaching can make a big difference to ' + who.child_name + '\\'s confidence.' };
        res.querySelector('.ms-score').innerHTML = '<span class="ms-dot big ' + band + '"></span>' + score + ' / ' + max;
        res.querySelector('.ms-msg').textContent = msg[band];
        quiz.hidden = true; res.hidden = false; res.scrollIntoView({ behavior: 'smooth' });
      });
  });
})();
</script>"""
# Styles only the Mindset page uses (hero centring, prices, workbook cover drawn in code from the workbook's own cover page)
MINDSET_CSS = """<style>
  .ms-top { text-align:center; margin-bottom:28px; }
  .ms-hero { text-align:center; }
  .ms-hero .lead { margin-left:auto; margin-right:auto; }
  .ms-price { font-family:Anton, Impact, sans-serif; font-size:28px; letter-spacing:.01em; margin:4px 0 18px; }
  .ms-small-link { display:inline-block; margin-top:14px; font-size:14px; color:rgba(255,255,255,.8); text-decoration:underline; }
  .ms-founding { font-weight:600; color:#fff; }
  .ms-chat { text-align:center; }
  .wb-cover { container-type:inline-size; width:100%; max-width:380px; aspect-ratio:794/1123; margin:0 auto; box-sizing:border-box; background:#0B0B0D; color:#fff; font-family:Poppins, sans-serif; padding:7.05cqw 8.06cqw; display:flex; flex-direction:column; overflow:hidden; border-radius:var(--radius); box-shadow:0 18px 40px rgba(11,11,13,.25); }
  .wb-cover p { margin:0; }
  .wb-top { display:flex; justify-content:space-between; align-items:flex-start; }
  .wb-top img { width:21.4cqw; height:auto; box-shadow:none; border-radius:0; margin:0; max-width:none; }
  .wb-top p, .wb-by { font-size:1.64cqw; font-weight:600; letter-spacing:.06em; text-transform:uppercase; text-align:right; line-height:1.5; }
  .wb-by { text-transform:none; letter-spacing:0; font-weight:400; opacity:.8; }
  .wb-mid { margin-top:17.6cqw; }
  .wb-kicker { font-size:2.27cqw; font-weight:500; color:#FA0059; margin-bottom:2.27cqw !important; }
  .wb-title { font-family:Anton, Impact, sans-serif; text-transform:uppercase; font-size:15.6cqw; line-height:.96; letter-spacing:.01em; }
  .wb-bar { width:5.04cqw; height:.5cqw; background:#FA0059; margin-top:2.77cqw; }
  .wb-blurb { margin-top:2.77cqw !important; font-size:2.27cqw; line-height:1.6; max-width:73cqw; opacity:.9; }
  .wb-foot { margin-top:auto; display:flex; justify-content:space-between; align-items:flex-end; gap:3cqw; }
  .wb-tag { font-family:Anton, Impact, sans-serif; text-transform:uppercase; font-size:3.53cqw; letter-spacing:.01em; }
  @media (max-width: 760px) { .wb-grid .gd-cover { order:-1; } }
</style>"""
page("mindset.html", "Mindset | Player Performance", "Free mindset guide Across the White Line, The Mindset Workbook, 1-1 mindset mentoring with Jaz and a free 10-question mindset check-up for young footballers aged 10 to 16.",
     mindset + MINDSET_JS.replace("__MQ__", _mq).replace("__PORTAL__", PORTAL), MINDSET_CSS)


# ---------------------------------------------------------------- Club shop
SHOP_CSS = """<style>
  .shop-grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(300px, 1fr)); gap:28px; }
  .shop-card { background:#fff; border-radius:10px; border:1px solid #E3E1DD; overflow:hidden; }
  .shop-card img { width:100%; height:220px; object-fit:contain; background:#fff; padding:12px; }
  .shop-card-body { padding:20px; }
  .shop-card h3 { font-family:Anton, Impact, sans-serif; text-transform:uppercase; font-size:22px; letter-spacing:.01em; margin:0 0 4px; }
  .shop-price { font-family:Poppins, sans-serif; font-weight:600; color:#FA0059; font-size:16px; margin:0 0 8px; }
  .shop-card p.desc { font-size:14px; color:#5C5B63; margin:0 0 14px; line-height:1.5; }
  .shop-dots { display:flex; gap:8px; margin:0 0 14px; }
  .shop-dot { width:28px; height:28px; border-radius:50%; cursor:pointer; border:3px solid transparent; transition:border-color .2s; }
  .shop-dot.active { border-color:#FA0059; }
  .shop-dot[data-c="pink-black"] { background:linear-gradient(135deg, #FA0059 50%, #0B0B0D 50%); }
  .shop-dot[data-c="grey-pink"] { background:linear-gradient(135deg, #888 50%, #FA0059 50%); }
  .shop-dot[data-c="black-white"] { background:linear-gradient(135deg, #0B0B0D 50%, #fff 50%); }
  .shop-field { margin-bottom:10px; }
  .shop-field label { display:block; font-weight:600; font-size:13px; margin-bottom:3px; }
  .shop-field select, .shop-field input { width:100%; padding:8px 10px; border:1px solid #E3E1DD; border-radius:6px; font-size:14px; font-family:Poppins,sans-serif; box-sizing:border-box; }
  .shop-field select { appearance:auto; }
  .shop-row { display:grid; grid-template-columns:1fr 1fr; gap:8px; }
  .shop-coming { display:flex; flex-wrap:wrap; gap:12px; margin-top:20px; }
  .shop-coming span { background:#1B1B20; color:#fff; padding:8px 18px; border-radius:20px; font-size:14px; font-weight:500; }
  .shop-window { background:#FA0059; color:#fff; padding:16px 24px; border-radius:10px; margin-bottom:28px; text-align:center; }
  .shop-window.closed { background:#1B1B20; }
  .shop-notice { padding:10px; border-radius:6px; text-align:center; font-size:13px; margin-top:8px; display:none; }
  .shop-notice.ok { background:#e8f5e9; color:#1b5e20; font-weight:600; }
  .shop-notice.bad { background:#fce4ec; color:#c62828; }
  .shop-toggle { display:none; }
  .shop-toggle + .shop-order-form { max-height:0; overflow:hidden; transition:max-height .3s; }
  .shop-toggle:checked + .shop-order-form { max-height:600px; }
  .shop-expand { display:block; width:100%; text-align:center; padding:10px; font-weight:600; cursor:pointer; color:#FA0059; border:2px solid #FA0059; border-radius:6px; font-size:14px; margin-top:10px; }
  .shop-toggle:checked ~ .shop-expand { display:none; }
  .size-help { background:#fff; border:1px solid #E3E1DD; border-radius:10px; margin:0 0 24px; }
  .size-help summary { cursor:pointer; padding:14px 18px; font-weight:600; list-style:none; display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; min-height:44px; align-items:center; }
  .size-help summary::-webkit-details-marker { display:none; }
  .size-help summary span { color:#C70046; text-decoration:underline; }
  .size-help[open] summary span { text-decoration:none; }
  .size-chart-img { display:block; padding:0 18px; }
  .size-chart-img img { display:block; width:100%; height:auto; border-radius:6px; }
  .size-note { margin:12px 18px 18px; font-size:14px; color:#5C5B63; }
  .size-mini { margin:0 0 8px; font-size:13px; }
  .size-mini a { color:#C70046; font-weight:600; }
</style>"""


shop = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Player Performance</p><h1>CLUB SHOP</h1>
<p class="lead">Official Player Performance training kit. Pick your product, choose your size and pay online.</p></div></section>

<section class="section bg-paper"><div class="wrap">
<div id="shop-window"></div>
<details class="size-help" id="size-help">
<summary>Not sure on sizing? <span>View the size chart</span></summary>
<a href="img/size-chart.webp" target="_blank" rel="noopener" class="size-chart-img"><img src="img/size-chart.webp" alt="Size chart for kids and adult training kit: chest, length and height for each size, and shorts length" loading="lazy" width="1200" height="796"></a>
<p class="size-note">Measure a top that fits well and compare it with the chart. All measurements are in inches. Tap the chart to open it full size. Still not sure? Message Jaz on 07955 722914.</p>
</details>

<div class="shop-grid">

<div class="shop-card">
<img id="img-kit" src="img/top-pink-black.jpg" alt="Training Kit">
<div class="shop-card-body">
<h3>Training Kit</h3>
<p class="shop-price">Youth £35 / Adult £40</p>
<p class="desc">Top, shorts and socks in your chosen colourway.</p>
<div class="shop-dots">
<span class="shop-dot active" data-c="pink-black" data-imgs="top-pink-black.jpg" onclick="swapImg(this,'img-kit')"></span>
<span class="shop-dot" data-c="grey-pink" data-imgs="top-grey-pink.jpg" onclick="swapImg(this,'img-kit')"></span>
<span class="shop-dot" data-c="black-white" data-imgs="top-black-white.jpg" onclick="swapImg(this,'img-kit')"></span>
</div>
<form class="shop-form" data-product="Training Kit" data-youth-link="https://square.link/u/UejR0zmH" data-adult-link="https://square.link/u/mdkwrKji" data-youth-price="35" data-adult-price="40">
<div class="shop-field"><label>Your name</label><input name="parent_name" required placeholder="Parent / carer name"></div>
<div class="shop-field"><label>Email</label><input name="email" type="email" required></div>
<div class="shop-row">
<div class="shop-field"><label>Player name</label><input name="player_name" required></div>
<div class="shop-field"><label>Initials</label><input name="player_initials" maxlength="4" placeholder="e.g. JG" required></div>
</div>
<div class="shop-field"><label>Colourway</label><select name="colourway" required><option value="">Choose colourway</option><option value="Pink / Black">Pink / Black</option><option value="Grey / Pink">Grey / Pink</option><option value="Black / White">Black / White</option></select></div>
<p class="size-mini"><a href="#size-help" onclick="document.getElementById('size-help').open=true">Not sure on sizing? See the size chart</a></p>
<div class="shop-field"><label>Age group</label><select name="age_group" required onchange="this.form.dataset.ageGroup=this.value"><option value="">Youth or Adult?</option><option value="youth">Youth (£35)</option><option value="adult">Adult (£40)</option></select></div>
<div class="shop-field"><label>Top size</label><select name="top_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div class="shop-field"><label>Shorts size</label><select name="shorts_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div class="shop-field"><label>Socks size</label><select name="socks_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div style="display:none"><input name="hp_field" tabindex="-1" autocomplete="off"></div>
<p class="shop-notice ok"></p>
<p class="shop-notice bad"></p>
<button class="btn btn-pink" type="submit" style="width:100%;margin-top:6px;">Order &amp; pay</button>
</form>
</div></div>

<div class="shop-card">
<img id="img-kitplus" src="img/top-pink-black.jpg" alt="Training Kit+">
<div class="shop-card-body">
<h3>Training Kit+</h3>
<p class="shop-price">Youth £65 / Adult £75</p>
<p class="desc">Top, shorts, socks and 1/4 zip in your chosen colourway.</p>
<div class="shop-dots">
<span class="shop-dot active" data-c="pink-black" data-imgs="top-pink-black.jpg" onclick="swapImg(this,'img-kitplus')"></span>
<span class="shop-dot" data-c="grey-pink" data-imgs="top-grey-pink.jpg" onclick="swapImg(this,'img-kitplus')"></span>
<span class="shop-dot" data-c="black-white" data-imgs="top-black-white.jpg" onclick="swapImg(this,'img-kitplus')"></span>
</div>
<form class="shop-form" data-product="Training Kit+" data-youth-link="https://square.link/u/9LWSMPFg" data-adult-link="https://square.link/u/70tYZEPJ" data-youth-price="65" data-adult-price="75">
<div class="shop-field"><label>Your name</label><input name="parent_name" required placeholder="Parent / carer name"></div>
<div class="shop-field"><label>Email</label><input name="email" type="email" required></div>
<div class="shop-row">
<div class="shop-field"><label>Player name</label><input name="player_name" required></div>
<div class="shop-field"><label>Initials</label><input name="player_initials" maxlength="4" placeholder="e.g. JG" required></div>
</div>
<div class="shop-field"><label>Colourway</label><select name="colourway" required><option value="">Choose colourway</option><option value="Pink / Black">Pink / Black</option><option value="Grey / Pink">Grey / Pink</option><option value="Black / White">Black / White</option></select></div>
<p class="size-mini"><a href="#size-help" onclick="document.getElementById('size-help').open=true">Not sure on sizing? See the size chart</a></p>
<div class="shop-field"><label>Age group</label><select name="age_group" required onchange="this.form.dataset.ageGroup=this.value"><option value="">Youth or Adult?</option><option value="youth">Youth (£65)</option><option value="adult">Adult (£75)</option></select></div>
<div class="shop-field"><label>Top size</label><select name="top_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div class="shop-field"><label>Shorts size</label><select name="shorts_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div class="shop-field"><label>Socks size</label><select name="socks_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div class="shop-field"><label>1/4 Zip size</label><select name="zip_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div style="display:none"><input name="hp_field" tabindex="-1" autocomplete="off"></div>
<p class="shop-notice ok"></p>
<p class="shop-notice bad"></p>
<button class="btn btn-pink" type="submit" style="width:100%;margin-top:6px;">Order &amp; pay</button>
</form>
</div></div>

<div class="shop-card">
<img id="img-top" src="img/top-pink-black.jpg" alt="Training Top">
<div class="shop-card-body">
<h3>Training Top</h3>
<p class="shop-price">Youth £20 / Adult £25</p>
<p class="desc">Training top on its own in your chosen colourway.</p>
<div class="shop-dots">
<span class="shop-dot active" data-c="pink-black" data-imgs="top-pink-black.jpg" onclick="swapImg(this,'img-top')"></span>
<span class="shop-dot" data-c="grey-pink" data-imgs="top-grey-pink.jpg" onclick="swapImg(this,'img-top')"></span>
<span class="shop-dot" data-c="black-white" data-imgs="top-black-white.jpg" onclick="swapImg(this,'img-top')"></span>
</div>
<form class="shop-form" data-product="Training Top" data-youth-link="https://square.link/u/Fnhmox0A" data-adult-link="https://square.link/u/nqoJvt7D" data-youth-price="20" data-adult-price="25">
<div class="shop-field"><label>Your name</label><input name="parent_name" required placeholder="Parent / carer name"></div>
<div class="shop-field"><label>Email</label><input name="email" type="email" required></div>
<div class="shop-row">
<div class="shop-field"><label>Player name</label><input name="player_name" required></div>
<div class="shop-field"><label>Initials</label><input name="player_initials" maxlength="4" placeholder="e.g. JG" required></div>
</div>
<div class="shop-field"><label>Colourway</label><select name="colourway" required><option value="">Choose colourway</option><option value="Pink / Black">Pink / Black</option><option value="Grey / Pink">Grey / Pink</option><option value="Black / White">Black / White</option></select></div>
<p class="size-mini"><a href="#size-help" onclick="document.getElementById('size-help').open=true">Not sure on sizing? See the size chart</a></p>
<div class="shop-field"><label>Age group</label><select name="age_group" required onchange="this.form.dataset.ageGroup=this.value"><option value="">Youth or Adult?</option><option value="youth">Youth (£20)</option><option value="adult">Adult (£25)</option></select></div>
<div class="shop-field"><label>Top size</label><select name="top_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div style="display:none"><input name="hp_field" tabindex="-1" autocomplete="off"></div>
<p class="shop-notice ok"></p>
<p class="shop-notice bad"></p>
<button class="btn btn-pink" type="submit" style="width:100%;margin-top:6px;">Order &amp; pay</button>
</form>
</div></div>

<div class="shop-card">
<img id="img-jacket" src="img/jacket-pink-black.jpg" alt="Rain Jacket">
<div class="shop-card-body">
<h3>Rain Jacket</h3>
<p class="shop-price">Youth £35 / Adult £40</p>
<p class="desc">Lightweight rain jacket in your chosen colourway.</p>
<div class="shop-dots">
<span class="shop-dot active" data-c="pink-black" data-imgs="jacket-pink-black.jpg" onclick="swapImg(this,'img-jacket')"></span>
<span class="shop-dot" data-c="grey-pink" data-imgs="jacket-grey-pink.jpg" onclick="swapImg(this,'img-jacket')"></span>
<span class="shop-dot" data-c="black-white" data-imgs="jacket-black-white.jpg" onclick="swapImg(this,'img-jacket')"></span>
</div>
<form class="shop-form" data-product="Rain Jacket" data-youth-link="https://square.link/u/Jb23YY4K" data-adult-link="https://square.link/u/5895ok8u" data-youth-price="35" data-adult-price="40">
<div class="shop-field"><label>Your name</label><input name="parent_name" required placeholder="Parent / carer name"></div>
<div class="shop-field"><label>Email</label><input name="email" type="email" required></div>
<div class="shop-row">
<div class="shop-field"><label>Player name</label><input name="player_name" required></div>
<div class="shop-field"><label>Initials</label><input name="player_initials" maxlength="4" placeholder="e.g. JG" required></div>
</div>
<div class="shop-field"><label>Colourway</label><select name="colourway" required><option value="">Choose colourway</option><option value="Pink / Black">Pink / Black</option><option value="Grey / Pink">Grey / Pink</option><option value="Black / White">Black / White</option></select></div>
<p class="size-mini"><a href="#size-help" onclick="document.getElementById('size-help').open=true">Not sure on sizing? See the size chart</a></p>
<div class="shop-field"><label>Age group</label><select name="age_group" required onchange="this.form.dataset.ageGroup=this.value"><option value="">Youth or Adult?</option><option value="youth">Youth (£35)</option><option value="adult">Adult (£40)</option></select></div>
<div class="shop-field"><label>Jacket size</label><select name="jacket_size" required><option value="">Choose size</option><option>XS Youth</option><option>S Youth</option><option>M Youth</option><option>L Youth</option><option>XL Youth</option><option>S Mens</option><option>M Mens</option><option>L Mens</option><option>XL Mens</option></select></div>
<div style="display:none"><input name="hp_field" tabindex="-1" autocomplete="off"></div>
<p class="shop-notice ok"></p>
<p class="shop-notice bad"></p>
<button class="btn btn-pink" type="submit" style="width:100%;margin-top:6px;">Order &amp; pay</button>
</form>
</div></div>
</div>

<h3 style="font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-size:22px;margin:40px 0 12px;">Coming soon</h3>
<div class="shop-coming">
<span>Grip socks</span><span>Bottles</span><span>Rucksacks</span><span>Beanies</span><span>Gloves</span><span>Snoods</span>
</div>
</div></section>
"""


SHOP_JS = """<script>
function swapImg(dot, imgId) {
  dot.parentElement.querySelectorAll('.shop-dot').forEach(function(d) { d.classList.remove('active'); });
  dot.classList.add('active');
  var imgPath = dot.dataset.imgs;
  document.getElementById(imgId).src = imgPath;
}
function showShopError(o) {
  var sizes = [o.top_size, o.shorts_size, o.socks_size, o.zip_size, o.jacket_size].filter(Boolean).join(' / ');
  var summary = 'Hi Jaz, my kit order on the website did not go through. ' + o.parent_name + ', player ' + o.player_name +
    (o.player_initials ? ' (' + o.player_initials + ')' : '') + ': ' + o.order + ' (' + o.age_group + '), ' + o.colourway + (sizes ? ', sizes ' + sizes : '') + '.';
  var old = document.getElementById('shop-error'); if (old) old.remove();
  var box = document.createElement('div');
  box.id = 'shop-error';
  box.setAttribute('role', 'alertdialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-labelledby', 'shop-error-title');
  box.style.cssText = 'position:fixed;inset:0;z-index:9999;background:rgba(11,11,13,.72);display:flex;align-items:center;justify-content:center;padding:20px';
  box.innerHTML =
    '<div style="background:#fff;color:#0B0B0D;max-width:440px;width:100%;border-radius:10px;overflow:hidden;font-family:Poppins,Arial,sans-serif;box-shadow:0 18px 40px rgba(0,0,0,.35)">' +
      '<div style="background:#0B0B0D;padding:18px 22px;border-bottom:4px solid #FA0059">' +
        '<p id="shop-error-title" style="margin:0;color:#fff;font-family:Anton,Impact,sans-serif;font-size:24px;text-transform:uppercase;letter-spacing:.01em">Order not received</p>' +
      '</div>' +
      '<div style="padding:20px 22px;font-size:15px;line-height:1.55">' +
        '<p style="margin:0 0 12px">Sorry, something went wrong and your order details did not reach us.</p>' +
        '<p style="margin:0 0 18px">Please message Jaz on <strong><a href="tel:07955722914" style="color:#0B0B0D">07955 722914</a></strong> with your order. If you have already paid, do not worry: just send the message and we will sort it.</p>' +
        '<a id="shop-error-wa" target="_blank" rel="noopener" style="display:block;text-align:center;background:#E0004F;color:#fff;text-decoration:none;font-weight:600;text-transform:uppercase;letter-spacing:.05em;font-size:14px;padding:13px 16px;border-radius:6px;margin-bottom:10px">Message Jaz on WhatsApp</a>' +
        '<a href="sms:07955722914" style="display:block;text-align:center;border:1px solid #E3E1DD;color:#0B0B0D;text-decoration:none;font-weight:600;font-size:14px;padding:12px 16px;border-radius:6px;margin-bottom:10px">Text 07955 722914</a>' +
        '<button type="button" id="shop-error-close" style="display:block;width:100%;background:none;border:0;color:#5C5B63;font:inherit;font-size:14px;padding:10px;cursor:pointer">Close</button>' +
      '</div>' +
    '</div>';
  document.body.appendChild(box);
  document.getElementById('shop-error-wa').href = 'https://wa.me/447955722914?text=' + encodeURIComponent(summary);
  var close = function () { box.remove(); };
  document.getElementById('shop-error-close').addEventListener('click', close);
  box.addEventListener('click', function (e) { if (e.target === box) close(); });
  document.getElementById('shop-error-wa').focus();
}
(function () {
  var now = new Date(), d = now.getDate();
  var w = document.getElementById('shop-window');
  if (w) {
    if (d >= 1 && d <= 6) {
      w.className = 'shop-window';
      w.innerHTML = '<strong>Orders are open!</strong> Place your order by the 6th and we will get it to you as soon as possible.';
    } else {
      w.className = 'shop-window closed';
      w.innerHTML = '<strong>Orders open on the 1st of each month.</strong> You can still order now and it will be processed when the window opens.';
    }
  }
  document.querySelectorAll('form.shop-form').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = f.querySelector('.shop-notice.ok'), bad = f.querySelector('.shop-notice.bad'), btn = f.querySelector('button[type=submit]');
      ok.style.display = 'none'; bad.style.display = 'none';
      if (f.hp_field && f.hp_field.value) return;
      if (!f.parent_name.value.trim() || !f.email.value.trim() || !f.player_name.value.trim()) {
        bad.textContent = 'Please fill in your name, email and player name.'; bad.style.display = 'block'; return;
      }
      if (!f.age_group.value) {
        bad.textContent = 'Please choose Youth or Adult.'; bad.style.display = 'block'; return;
      }
      if (!f.colourway.value) {
        bad.textContent = 'Please choose a colourway.'; bad.style.display = 'block'; return;
      }
      var selects = f.querySelectorAll('select[name$=_size]');
      var allSized = true;
      selects.forEach(function(s) { if (!s.value) allSized = false; });
      if (!allSized) {
        bad.textContent = 'Please choose a size for each item.'; bad.style.display = 'block'; return;
      }
      var colourway = f.colourway.value;
      var sizes = {};
      selects.forEach(function(s) { sizes[s.name] = s.value; });
      var data = {
        parent_name: f.parent_name.value.trim(),
        email: f.email.value.trim(),
        player_name: f.player_name.value.trim(),
        player_initials: f.player_initials.value.trim(),
        order: f.dataset.product,
        age_group: f.age_group.value,
        colourway: colourway,
        top_size: sizes.top_size || '',
        shorts_size: sizes.shorts_size || '',
        socks_size: sizes.socks_size || '',
        zip_size: sizes.zip_size || '',
        jacket_size: sizes.jacket_size || ''
      };
      btn.disabled = true; btn.textContent = 'Processing...';
      var payLink = f.age_group.value === 'youth' ? f.dataset.youthLink : f.dataset.adultLink;
      window.open(payLink, '_blank');
      fetch('https://app.windmill.dev/api/r/player-performance/shop/order', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify(data)
      })
      .then(function (r) {
        if (!r.ok) throw new Error('save failed ' + r.status);
        ok.textContent = 'Order placed! Payment page opened.';
        ok.style.display = 'block';
        f.reset();
      })
      .catch(function () {
        showShopError(data);
      })
      .then(function () { btn.disabled = false; btn.textContent = 'Order & pay'; });
    });
  });
})();
</script>"""
page("shop.html", "Club Shop | Player Performance", "Official Player Performance training kit. Tops, shorts, socks, quarter zips and rain jackets in three colourways.",
     shop + SHOP_JS, SHOP_CSS)


# ---------------------------------------------------------------- News / Articles
ARTICLES_CSS = """<style>
  .article-grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(320px, 1fr)); gap:24px; }
  .article-card { background:var(--white); border:1px solid var(--line); border-radius:var(--radius); overflow:hidden; text-decoration:none; color:inherit; display:flex; flex-direction:column; transition:transform .15s, box-shadow .15s; }
  .article-card:hover { transform:translateY(-3px); box-shadow:0 14px 30px rgba(11,11,13,.08); }
  .article-card-body { padding:24px; display:flex; flex-direction:column; gap:8px; flex:1; }
  .article-card h3 { font-family:Anton,Impact,sans-serif; text-transform:uppercase; font-size:20px; letter-spacing:.01em; margin:0; }
  .article-card .meta { font-size:13px; color:var(--muted); }
  .article-card .excerpt { font-size:14px; color:var(--muted); line-height:1.6; margin:0; flex:1; }
  .article-card .read-more { font-size:14px; font-weight:600; color:var(--pink); margin-top:auto; }
  .article-tag { display:inline-block; font-size:11px; font-weight:700; letter-spacing:.08em; text-transform:uppercase; padding:4px 10px; border-radius:20px; background:var(--pink); color:#fff; }
  .article-tag.green { background:#1b5e20; }
  .article-tag.blue { background:#1565c0; }
  .article-tag.purple { background:#6a1b9a; }
  .article-body { max-width:760px; margin:0 auto; }
  .article-body h2 { font-family:Anton,Impact,sans-serif; text-transform:uppercase; font-size:26px; margin:40px 0 16px; }
  .article-body h3 { font-size:18px; font-weight:700; margin:32px 0 12px; }
  .article-body p { font-size:16px; line-height:1.75; color:var(--muted); margin:0 0 20px; }
  .article-body ul, .article-body ol { color:var(--muted); font-size:16px; line-height:1.75; margin:0 0 20px; padding-left:24px; }
  .article-body li { margin-bottom:8px; }
  .article-body blockquote { border-left:4px solid var(--pink); margin:28px 0; padding:16px 24px; background:rgba(250,0,89,.04); border-radius:0 8px 8px 0; }
  .article-body blockquote p { margin:0; font-style:italic; color:var(--ink); }
  .article-back { display:inline-flex; align-items:center; gap:6px; font-size:14px; font-weight:600; color:var(--pink); text-decoration:none; margin-bottom:24px; }
  .article-back:hover { text-decoration:underline; }
  .article-share { display:flex; gap:12px; margin-top:40px; padding-top:24px; border-top:1px solid var(--line); }
  .article-share a { font-size:14px; font-weight:600; color:var(--pink); text-decoration:none; }
  .article-share a:hover { text-decoration:underline; }
</style>"""

TAG_COLOURS = {"News": "", "Coaching": "green", "Mindset": "purple", "Guide": "blue"}

ARTICLES = [
    {
        "slug": "barcelona-girls-cup-2026",
        "title": "Barcelona Girls Cup 2026: Our girls take on Europe",
        "date": "2026-07-15",
        "tag": "News",
        "excerpt": "Our girls travelled to Barcelona to compete in one of Europe's biggest youth girls football tournaments. Here's how they got on.",
        "body": """
<p>In the summer of 2026, Player Performance took a squad of girls to Barcelona for the Barcelona Girls Cup, one of Europe's most prestigious youth girls football tournaments.</p>

<p>For many of the girls, it was their first time representing PP abroad, and the experience was something none of them will forget.</p>

<h2>The tournament</h2>

<p>The Barcelona Girls Cup brings together teams from across Europe and beyond. Our girls were up against squads from Spain, France, Germany and Scandinavia, each with different styles of play and levels of intensity.</p>

<p>What stood out most wasn't just the football — it was how our players adapted. They were organised, they competed, and they showed exactly what PP coaching is about: detail, intensity and results.</p>

<h2>What the girls gained</h2>

<p>International tournaments give young players something you can't replicate in weekly sessions:</p>

<ul>
<li><strong>Playing against unfamiliar styles</strong> — different formations, different speeds, different approaches to the game</li>
<li><strong>Performing under pressure</strong> — representing your club in front of new crowds in a new country</li>
<li><strong>Independence and teamwork</strong> — being away from home, relying on each other, growing up together</li>
<li><strong>Memories that last</strong> — these are the experiences that make young players fall in love with the game</li>
</ul>

<h2>Looking ahead</h2>

<p>The Barcelona Girls Cup is coming back in 2027, and this time we're taking an even bigger squad. Tournament trips are invite-only for our players &mdash; just one of the perks of being part of the Player Performance family.</p>

<p>For every player who went, Barcelona wasn't just a tournament — it was proof of how far they've come. And we couldn't be prouder of them.</p>
""",
    },
    {
        "slug": "paris-international-tournament-2026",
        "title": "Paris International Tournament 2026: PP on tour",
        "date": "2026-06-20",
        "tag": "News",
        "excerpt": "Player Performance took boys' and girls' teams to the Paris International Tournament. Medals, memories and a whole lot of football.",
        "body": """
<p>Player Performance headed to Paris in the summer of 2026 for the Paris International Tournament, taking both boys' and girls' teams to compete against clubs from across Europe.</p>

<p>It was our biggest international trip yet, and the players delivered.</p>

<h2>The experience</h2>

<p>Paris was about more than the matches. The players trained together, explored together and competed together — and you could see the bonds getting stronger with every game.</p>

<p>Playing against international opposition tests everything: your technique under pressure, your ability to adapt, your mental toughness when things aren't going your way. Our players handled it all.</p>

<h2>Results</h2>

<p>Both teams came home with medals and, more importantly, with the kind of experience that changes how a young player sees the game. When you've competed in Paris, your local league feels that bit more manageable.</p>

<h2>What's next</h2>

<p>International tournaments are a core part of what we do at Player Performance. In 2027, we're heading to Lisbon for a new trip to Benfica, one of Europe's most famous football clubs. Tournament trips are invite-only for our players &mdash; check out our <a href="../tournaments.html">International page</a> for more on what's coming.</p>
""",
    },
    {
        "slug": "parent-portal-launch",
        "title": "Our new parent portal is live",
        "date": "2026-11-29",
        "tag": "News",
        "excerpt": "Everything in one place: bookings, attendance, progress reports and spare spaces. The Player Performance parent portal is now live for all families.",
        "body": """
<p>We've launched the Player Performance parent portal — a dedicated space for PP families to manage everything in one place.</p>

<p>Every family now has their own login, and it's already being used by over 160 families across all our sessions.</p>

<h2>What you can do in the portal</h2>

<ul>
<li><strong>Mark attendance</strong> — tell us if your child is coming to their session, in one tap</li>
<li><strong>See your bookings</strong> — all your child's sessions in one place</li>
<li><strong>Spare spaces</strong> — when someone can't make a session, the space is offered to other PP families first at a reduced one-off price</li>
<li><strong>Progress reports</strong> — monthly reports from your child's coaches on how they're developing</li>
</ul>

<h2>Why we built it</h2>

<p>As Player Performance has grown to over 250 children attending every week, we needed a better way to keep families connected to what's happening. WhatsApp messages and word of mouth only go so far.</p>

<p>The portal means every parent has the same access to information, whether your child has been with us for two years or two weeks.</p>

<h2>How to sign in</h2>

<p>Every family has been sent a welcome email with their login details. If you haven't received yours, <a href="../contact.html">get in touch</a> and we'll sort it out.</p>

<p><a href="https://pp-portal.azurewebsites.net/signin" class="btn btn-pink arrow">Go to the parent portal</a></p>
""",
    },
    {
        "slug": "why-mindset-matters-youth-football",
        "title": "Why mindset matters in youth football",
        "date": "2026-12-10",
        "tag": "Mindset",
        "excerpt": "Football isn't just physical. How your child thinks on the pitch affects everything — their confidence, their decisions and their enjoyment of the game.",
        "body": """
<p>Ask most parents what their child needs to improve at football and you'll hear the same things: first touch, passing, shooting. And those are important — we work on them every session.</p>

<p>But there's something else that affects every single one of those skills, and it's the one thing most coaching programmes ignore: <strong>mindset</strong>.</p>

<h2>What do we mean by mindset?</h2>

<p>Mindset is how your child thinks and feels when they're playing football. It's what happens in their head when they miss a chance, when they're losing, when the other team is bigger or faster, or when the coach puts them in a position they're not used to.</p>

<p>A player with a strong mindset bounces back from mistakes. They stay focused when things go wrong. They make better decisions because they're not overthinking or panicking.</p>

<p>A player without it? They go quiet. They hide from the ball. They give up when things get hard. And all the technical ability in the world doesn't help if your head isn't in the game.</p>

<h2>Why we coach it at Player Performance</h2>

<p>At Player Performance, mindset isn't an afterthought — it's one of the four pillars of everything we do, alongside technical, tactical and physical development.</p>

<p>We've built a dedicated mindset programme that helps young players understand how they think on the pitch. It includes:</p>

<ul>
<li><strong>The PP Mindset Score</strong> — a simple traffic-light assessment that helps players and parents see where they are mentally</li>
<li><strong>Practical tools</strong> — not just theory, but things players can actually use before, during and after a game</li>
<li><strong>Ongoing support</strong> — mindset isn't a one-off workshop, it's something we build into coaching every week</li>
</ul>

<h2>What parents can do</h2>

<p>The biggest thing parents can do is change how they talk about football at home. Instead of "Did you win?" try:</p>

<ul>
<li>"Did you enjoy it?"</li>
<li>"What did you try today that was new?"</li>
<li>"What's one thing you did well?"</li>
</ul>

<p>These small shifts help your child see football as something they're developing at, not something they're being judged on. That's where real confidence comes from.</p>

<h2>Try the mindset score</h2>

<p>Want to see where your child is at? Our free mindset workbook is available on our <a href="../mindset.html">Mindset page</a> — ten quick questions that give you an instant score and a starting point for the conversation.</p>
""",
    },
    {
        "slug": "what-to-look-for-football-coaching",
        "title": "What to look for in youth football coaching",
        "date": "2026-12-08",
        "tag": "Guide",
        "excerpt": "Not all football coaching is the same. Here's what to look for when choosing where your child trains — and what questions to ask.",
        "body": """
<p>There are more options than ever for youth football coaching. After-school clubs, grassroots teams, private academies, holiday camps — it can be hard to know what's actually good and what's just well-marketed.</p>

<p>As coaches who run sessions every day of the week, here's what we think matters most.</p>

<h2>Small group sizes</h2>

<p>This is the single biggest factor. If your child is in a group of 30, they're not getting coached — they're being supervised. Look for sessions where the coach can actually see your child, correct their technique and give them individual feedback.</p>

<p>At Player Performance, we cap our groups at 10 players. That means every child gets attention in every session.</p>

<h2>Qualified, DBS-checked coaches</h2>

<p>It sounds obvious, but always ask. Every coach working with your child should hold at minimum an FA Level 2 or UEFA C qualification, have an enhanced DBS check and a first aid certificate. These aren't optional extras — they're the baseline.</p>

<h2>Structure and progression</h2>

<p>Good coaching isn't just turning up and playing games. Look for a programme that has a plan: sessions built around specific skills, grouped by age and ability, with a clear sense of what your child is working towards.</p>

<p>Ask: "What will my child be working on this term?" If the coach can't answer that, it's a red flag.</p>

<h2>All-weather facilities</h2>

<p>Sessions cancelled because of rain are sessions your child misses. Indoor or covered facilities mean training goes ahead every week, all year round. Consistency is how children improve.</p>

<h2>Communication with parents</h2>

<p>You should know what's happening. Good programmes keep parents in the loop — whether that's through an app, a portal, regular updates or progress reports. If you're dropping your child off and picking them up with no idea what happened in between, that's a gap.</p>

<h2>The right environment</h2>

<p>Watch a session before you commit. Is it intense but positive? Are the coaches encouraging? Are the children engaged and challenged, or standing around waiting for a turn? The best coaching pushes players out of their comfort zone in a way that makes them want to come back.</p>

<h2>What we do at Player Performance</h2>

<p>We built Player Performance around all of these principles. Small groups, qualified coaches, indoor 4G training, a parent portal, monthly progress reports and a programme that develops the whole player — technical, tactical, physical and psychological.</p>

<p>If you'd like to find out more, <a href="../contact.html">get in touch</a> or <a href="../group-sessions.html#timetable">check the timetable</a> for available sessions.</p>
""",
    },
    {
        "slug": "discover-ashfield-best-start-up-2026",
        "title": "Player Performance wins Best Start Up at Discover Ashfield Awards",
        "date": "2026-10-15",
        "tag": "News",
        "excerpt": "We're proud to announce that Player Performance has won Best Start Up at the 2026 Discover Ashfield Awards.",
        "body": """
<p>Player Performance has been named Best Start Up at the 2026 Discover Ashfield Awards.</p>

<p>The Discover Ashfield Awards recognise local businesses making a difference in the Ashfield area, and winning Best Start Up means a lot to us — because everything we've built has been built right here.</p>

<h2>From one session to 250+ players</h2>

<p>Player Performance started with a simple idea: give young players in Sutton-in-Ashfield the kind of detailed, high-intensity coaching that actually makes them better.</p>

<p>What started as a handful of sessions has grown into a full programme running Monday to Friday, with over 250 children attending every week. We've got our own indoor 4G facility at PP HQ, a team of qualified coaches, and international tournament trips to Barcelona and Paris.</p>

<h2>What this means</h2>

<p>Winning this award isn't about the trophy — it's recognition that what we're doing matters. Every session, every player, every parent who trusts us with their child's development has been part of getting us here.</p>

<p>We're not stopping. Player Performance is growing, and the best is still to come.</p>

<p>Thank you to Discover Ashfield for the recognition, and to every PP family for being part of it.</p>
""",
    },
    {
        "slug": "what-age-start-football-coaching",
        "title": "What age should my child start football coaching?",
        "date": "2026-12-08",
        "tag": "Guide",
        "excerpt": "One of the most common questions we hear from parents. The short answer: earlier than you might think.",
        "body": """
<p>A common question we hear from parents is: when should my child start football coaching? The short answer is: earlier than you might think.</p>

<p>At Player Performance, we work with children from age 4 upwards. At that age, it&rsquo;s not about tactics or formations &mdash; it&rsquo;s about helping children enjoy playing football whilst learning fundamental skills.</p>

<h2>The golden age of learning</h2>

<p>Between 4 and 7, children are in what coaches call the &ldquo;golden age of learning.&rdquo; Their brains are wired to pick up new movement patterns fast. The earlier they start, the more natural those patterns become.</p>

<p>By 8 or 9, children who&rsquo;ve had a couple of years of quality coaching already have a head start &mdash; not just technically, but in how they think about the game, how they move off the ball, and how they handle pressure.</p>

<h2>Quality matters</h2>

<p>The key word is quality. A good coaching environment at a young age builds habits that last. A poor one can put children off the game altogether.</p>

<p>At Player Performance, our sessions are small groups, age-appropriate, and built around what each age group actually needs &mdash; not just letting them kick a ball around.</p>

<h2>Don&rsquo;t wait</h2>

<p>If your child is interested in football, don&rsquo;t wait. The best time to start is now. Have a look at our <a href="../group-sessions.html">group sessions</a> to find the right fit, or <a href="../contact.html">get in touch</a> and we&rsquo;ll point you in the right direction.</p>
""",
    },
    {
        "slug": "why-small-group-coaching-beats-big-squads",
        "title": "Why small group coaching beats big squads",
        "date": "2026-12-06",
        "tag": "Coaching",
        "excerpt": "If your child is standing in line more than they're touching the ball, something needs to change. Here's why small groups make all the difference.",
        "body": """
<p>If you&rsquo;ve ever watched your child at a football session with 25 or 30 other kids, you&rsquo;ll know the problem. They touch the ball five times in an hour. They stand in line waiting for a turn. They don&rsquo;t get noticed.</p>

<p>At Player Performance, we coach in small groups &mdash; deliberately. Here&rsquo;s why it makes a difference.</p>

<h2>More touches, more learning</h2>

<p>In a group of 8 to 10, every child is involved constantly. They&rsquo;re making decisions, receiving the ball, being corrected and encouraged in real time. In a group of 30, they&rsquo;re waiting.</p>

<h2>Coaches can actually coach</h2>

<p>In a small group, the coach sees everything. They can correct a first touch, adjust body shape, praise a good decision &mdash; in the moment, not after the session when the child has already forgotten.</p>

<h2>Confidence grows faster</h2>

<p>Children who get regular, specific feedback improve faster and feel more confident. They&rsquo;re not anonymous in a crowd &mdash; they&rsquo;re seen, known and developed.</p>

<h2>It&rsquo;s not just about football</h2>

<p>Small groups build communication, leadership and resilience. Children learn to be vocal, to take responsibility, and to push each other.</p>

<p>Big squads have their place. But if your child wants to actually improve &mdash; to get better technically, tactically and mentally &mdash; small group coaching is where it happens. Check out our <a href="../group-sessions.html">group sessions</a> to see how we do it.</p>
""",
    },
    {
        "slug": "pp-fc-u13s-season-to-remember",
        "title": "Player Performance FC U13s: A season to remember",
        "date": "2026-12-10",
        "tag": "News",
        "excerpt": "Top of the league, unbeaten all season, and a chance to win the title on Saturday. Matt and his coaching team have built something special with our U13 girls.",
        "body": """
<p>2026 has been a year of firsts for Player Performance &mdash; and none bigger than the launch of Player Performance FC, the grassroots girls team that has taken the Derbyshire Girls &amp; Ladies League by storm.</p>

<img src="../ppfc-celebrating.jpg" alt="Player Performance FC U13s celebrating together on the pitch in their pink and black kit" style="width:100%;border-radius:10px;margin:24px 0;" loading="lazy">

<p>Sitting top of the U13 Division 2 Autumn table with 25 points, a goal difference of +33 and not a single defeat all season, Matt and his coaching team have built something outstanding. 37 goals scored. Just 4 conceded. That is dominance.</p>

<h2>The season so far</h2>

<p>The stats tell a story, but the journey has been even better. September saw the girls hit the ground running &mdash; unbeaten from the very first whistle. October brought even more: every single game, a win. Every away trip, three points in the bag. This team does not just turn up &mdash; they deliver, week in, week out, home or away.</p>

<h2>Matt and the coaching team</h2>

<p>A huge amount of credit goes to Matt and his coaching team, the people behind it all. Matt first linked up with Player Performance over the summer, travelling out to Barcelona to help coach at the Barcelona Girls Cup &mdash; one of Europe&rsquo;s biggest youth tournaments. He was a fantastic addition to the coaching team out there, and it was a no-brainer to bring him on board to lead the U13s girls when the opportunity came.</p>

<p>Together, the coaching team have built something special &mdash; a squad with real fight, real quality, and a togetherness you can see from the touchline. The way they have developed these girls both individually and as a unit has been remarkable to watch.</p>

<img src="../ppfc-player-of-match.jpg" alt="Four Player Performance FC players holding their Player of the Match trophies in pink and black PP kit" style="width:100%;border-radius:10px;margin:24px 0;" loading="lazy">

<h2>Title decider: Saturday 19th December</h2>

<p>Now it all comes down to one game. <strong>Saturday 19th December, Player Performance FC U13s face Woodlands Women U13 Warriors &mdash; and a draw or a win seals the league title.</strong> One result. A whole season&rsquo;s work on the line.</p>

<p>From coaching sessions at PP HQ to a potential league title in their very first season &mdash; this is what Player Performance is all about. Hard work pays off.</p>

""",
    },
]

# Sort articles newest first
ARTICLES.sort(key=lambda a: a["date"], reverse=True)


def article_card(a):
    tag_cls = TAG_COLOURS.get(a["tag"], "")
    tag_html = f'<span class="article-tag{" " + tag_cls if tag_cls else ""}">{a["tag"]}</span>'
    # Format date nicely
    from datetime import datetime
    dt = datetime.strptime(a["date"], "%Y-%m-%d")
    nice_date = dt.strftime("%-d %B %Y")
    return f'''<a class="article-card" href="news/{a["slug"]}.html">
<div class="article-card-body">
{tag_html}
<h3>{a["title"]}</h3>
<p class="meta">{nice_date}</p>
<p class="excerpt">{a["excerpt"]}</p>
<span class="read-more">Read article →</span>
</div></a>'''


# News listing page
news_cards = "\n".join(article_card(a) for a in ARTICLES)
news_page = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Player Performance</p><h1>News &amp;<br>articles</h1>
<p class="lead">Tournament reports, coaching guides, mindset tips and updates from Player Performance.</p></div></section>

<section class="white"><div class="wrap">
<div class="article-grid">
{news_cards}
</div>
</div></section>
{cta_band()}
"""
page("news.html", "News & articles | Player Performance",
     "News, coaching guides and updates from Player Performance — youth football development in Sutton-in-Ashfield.",
     news_page, ARTICLES_CSS)


# Individual article pages
import os
news_dir = OUT / "news"
news_dir.mkdir(parents=True, exist_ok=True)

for a in ARTICLES:
    from datetime import datetime
    dt = datetime.strptime(a["date"], "%Y-%m-%d")
    nice_date = dt.strftime("%-d %B %Y")
    tag_cls = TAG_COLOURS.get(a["tag"], "")
    tag_html = f'<span class="article-tag{" " + tag_cls if tag_cls else ""}">{a["tag"]}</span>'

    article_body = f"""
<section class="white" style="padding-top:48px;padding-bottom:64px"><div class="wrap">
<div class="article-body">
<a class="article-back" href="../news.html">← Back to all articles</a>
{tag_html}
<h1 style="font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-size:clamp(28px,4vw,42px);margin:12px 0 8px;">{a["title"]}</h1>
<p class="meta" style="font-size:14px;color:var(--muted);margin:0 0 32px;">{nice_date}</p>
{a["body"]}
<div class="article-share">
<span style="font-size:14px;color:var(--muted);">Share:</span>
<a href="https://www.facebook.com/sharer/sharer.php?u={SITE}/news/{a["slug"]}.html" target="_blank" rel="noopener">Facebook</a>
<a href="https://twitter.com/intent/tweet?url={SITE}/news/{a["slug"]}.html&text={html.escape(a["title"])}" target="_blank" rel="noopener">X</a>
<a href="https://wa.me/?text={html.escape(a["title"])}%20{SITE}/news/{a["slug"]}.html" target="_blank" rel="noopener">WhatsApp</a>
</div>
</div>
</div></section>
{cta_band()}
"""
    # Article pages need ../ paths for assets
    article_html = page.__code__  # We need to call page() but with adjusted paths
    # Actually, let's write article pages directly with the template
    nav_html = "".join(f'<a href="../{f}">{n}</a>' for f, n in NAV)
    foot_links = "".join(f'<a href="../{f}">{n}</a>' for f, n in NAV[1:4])
    article_doc = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(a["title"])} | Player Performance</title>
<meta name="description" content="{html.escape(a["excerpt"])}">
<link rel="canonical" href="{SITE}/news/{a["slug"]}.html">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Player Performance">
<meta property="og:title" content="{html.escape(a["title"])}">
<meta property="og:description" content="{html.escape(a["excerpt"])}">
<meta property="og:url" content="{SITE}/news/{a["slug"]}.html">
<meta property="og:image" content="{SITE}/hero-player.jpg">
<meta name="theme-color" content="#0B0B0D">
{ARTICLES_CSS}
<link rel="icon" href="../icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css?v={STYLE_V}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>Youth football development · Ages 4–16 · Sutton-in-Ashfield</span><span class="topbar-right"><span class="socials">{SOCIAL_ICONS}</span><a class="hide-sm" href="{SIGNIN}">Parent portal login</a></span></div></div>
<header class="header" id="top"><div class="wrap">
  <a class="logo" href="../index.html" aria-label="Player Performance home"><img src="../logo-white.png" alt="Player Performance"></a>
  <button class="menu-btn" aria-expanded="false" aria-controls="site-nav">Menu</button>
  <nav class="nav" id="site-nav" aria-label="Main">{nav_html}</nav>
  <div class="actions"><a class="btn btn-ghost btn-sm" href="{SIGNIN}">Portal login</a><a class="btn btn-pink btn-sm" href="../group-sessions.html#timetable">Book a session</a></div>
</div></header>
<main id="main">
{article_body}
</main>
<footer class="footer"><div class="wrap">
  <div class="cols">
    <div><a class="logo" href="../index.html"><img src="../logo-white.png" alt="Player Performance"></a><p>Built for players who want more. Football development for 4 to 16 year olds at PP HQ, Sutton-in-Ashfield.</p></div>
    <div><h4>Coaching</h4>{foot_links}<a href="{PORTAL}/parent/spaces">Spare spaces this week</a></div>
    <div><h4>Parents</h4><a href="{SIGNIN}">Portal login</a><a href="../reviews.html">Parent reviews</a><a href="../faqs.html">FAQs</a><a href="../contact.html">Contact us</a></div>
    <div><h4>Find us</h4><p>PP HQ, Units 2 &amp; 3, Springbank House,<br>2 Craster Street, Sutton-in-Ashfield NG17 5AG</p><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{INSTA}">Instagram @playerperformanceuk</a></div>
  </div>
  <div class="legal"><span>© 2026 Player Performance</span><span><a href="../contact.html" style="display:inline">Privacy</a> · <a href="../contact.html" style="display:inline">Terms</a></span></div>
</div></footer>
<dialog class="lightbox" aria-label="Photo"><img alt=""><button type="button" class="lb-close" aria-label="Close">Close</button></dialog>
<script>
  (function () {{
    var h = document.querySelector('.header'), b = document.querySelector('.menu-btn');
    if (b) b.addEventListener('click', function () {{ var o = h.classList.toggle('open'); b.setAttribute('aria-expanded', o ? 'true' : 'false'); b.textContent = o ? 'Close' : 'Menu'; }});
  }})();
</script>
</body>
</html>
"""
    (news_dir / f"{a['slug']}.html").write_text(article_doc, encoding="utf-8")


# ---------------------------------------------------------------- Google: old Square links, sitemap, robots
OLD_LINKS = """
<script>
  (function () {
    var p = location.pathname.toLowerCase(), to = '/';
    if (/1-2-1|one-to-one|private/.test(p)) to = '/1-2-1.html';
    else if (/camp|half-term|holiday/.test(p)) to = '/camps.html';
    else if (/goal/.test(p)) to = '/goalkeeping.html';
    else if (/tour|barcelona|paris|abroad/.test(p)) to = '/tournaments.html';
    else if (/pro-training|about/.test(p)) to = '/about.html';
    else if (/training|session|product|shop|group|development/.test(p)) to = '/group-sessions.html';
    else if (/contact/.test(p)) to = '/contact.html';
    else if (/review/.test(p)) to = '/reviews.html';
    else if (/faq/.test(p)) to = '/faqs.html';
    location.replace(to);
  })();
</script>"""
notfound = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow">Page moved</p><h1>We've got<br>a new website</h1>
<p class="lead">This page has moved. Taking you to the right place now. If nothing happens, use the buttons below.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-pink arrow" href="/group-sessions.html#timetable">See the timetable </a><a class="btn btn-line" href="/">Home</a></div></div></section>
"""
page("404.html", "Page moved | Player Performance", "Player Performance has a new website.", notfound,
     extra_head='\n<base href="/">\n<meta name="robots" content="noindex">' + OLD_LINKS)
pages = [f for f, _ in NAV] + [f"news/{a['slug']}.html" for a in ARTICLES]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f'  <url><loc>{SITE}/{"" if f == "index.html" else f}</loc></url>\n' for f in pages) + '</urlset>\n', encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
print("built", len(NAV), "pages")

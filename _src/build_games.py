#!/usr/bin/env python3
"""Builds the BOTG Games pages on barcoeonthego.org.

    python3 _src/build_games.py

It expects the game repositories to be cloned next to this one:
    ../pearl-hop             (lvch13/Pearl-Hop, uses www/ - run `npm run build` there first)
    ../dizzy-donuts          (lvch13/Dizzy-Donuts, uses www/)
    ../galactictowerdefence  (lvch13/Galactictowerdefence, uses preview/ - run `npm run build` there first)

What it writes:
    games/index.html                  the games hub
    games/<slug>/index.html           each game's page (playable on desktop, "Play now" on phones)
    games/<slug>/play/                the playable web version of the game

The games themselves have no ads (the Galactic Tower Defence page shows site ads around the game). Wording that mentions ads ("Watch an ad...") is changed to
plain bonus wording, and each play page points search engines back to its game page.
The script stops with an error if a game's text has changed and a replacement no longer matches,
so a page is never published half-edited.
"""
import html
import json
import os
import shutil
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(SITE)
BASE = "https://barcoeonthego.org"


def die(msg):
    sys.exit("build_games: " + msg)


def patch(text, pairs, name):
    for old, new, count in pairs:
        n = text.count(old)
        if n != count:
            die(f"{name}: expected {count} x {old!r}, found {n}")
        text = text.replace(old, new)
    return text


def head_extra(slug, title):
    return (
        f'\n<link rel="canonical" href="{BASE}/games/{slug}/">'
        f'\n<meta name="description" content="Play {html.escape(title)} free in your browser. A BOTG Games game by Barcoe On The Go.">'
    )


def copy_game(g):
    src = os.path.join(ROOT, g["repo"], g["web_dir"])
    if not os.path.isdir(src):
        die(f"can't find {src}. Clone {g['repo']} next to this repo (and run its build).")
    dst = os.path.join(SITE, "games", g["slug"], "play")
    shutil.rmtree(dst, ignore_errors=True)
    os.makedirs(dst)
    for item in g["files"]:
        s = os.path.join(src, item)
        if not os.path.exists(s):
            die(f"{g['name']}: missing {s}")
        if os.path.isdir(s):
            shutil.copytree(s, os.path.join(dst, item))
        else:
            shutil.copy2(s, os.path.join(dst, item))
    page = os.path.join(dst, "index.html")
    text = open(page, encoding="utf-8").read()
    text = patch(text, g["patches"], g["name"])
    anchor = text.find("<meta charset")
    end = text.find(">", anchor) + 1
    if anchor < 0:
        die(f"{g['name']}: no <meta charset> in play page")
    text = text[:end] + head_extra(g["slug"], g["name"]) + text[end:]
    open(page, "w", encoding="utf-8").write(text)


GAMES = [
    {
        "slug": "pearl-hop",
        "name": "Pearl Hop",
        "repo": "pearl-hop",
        "web_dir": "www",
        "files": ["index.html", "native.js", "capacitor.js", "fonts", "botg-games-logo.png"],
        "patches": [
            ("Watch an ad to keep swimming", "Keep swimming (one free try)", 1),
            ("Watch an ad to double your pearls", "Double your pearls", 1),
            ("Watch an ad for a bonus chest", "Open a bonus chest", 1),
            ('id="adTag">Ad placeholder<', 'id="adTag">Bonus<', 1),
            ("In the iPhone app, a real AdMob rewarded ad plays here.", "Your bonus is on its way…", 1),
        ],
        "theme": {"accent": "#0e7b86", "soft": "#d8f5f7", "deep": "#06283d"},
        "tagline": "A bright ocean game for kids and families.",
        "intro": "Pick your sea creature, from a turtle to a narwhal, and swim through the ocean. Switch lanes to dodge "
        "jellyfish, crabs and sharks, collect pearls, and spend them on hats and outfits in the Wardrobe.",
        "genre": ["Arcade", "Casual", "Family"],
        "audience": "Made for kids and families, ages 4 and up",
        "how": [
            "Pick a swimmer with the arrows on the home screen, then tap <strong>Swim!</strong>",
            "Tap the left or right side of the screen to switch lanes. On a computer, the arrow keys work too.",
            "Dodge the red dangers: jellyfish, crabs, pufferfish, fishing nets and sharks.",
            "Grab pearls, power-ups and rainbow sticker bubbles as you swim.",
            "Spend your pearls on new swimmers and outfits in the <strong>Wardrobe</strong>.",
        ],
        "features": [
            "12 swimmers to collect, from a turtle to the rare narwhal",
            "23 outfits: try them on before you buy",
            "Three ocean zones: the Coral Reef, the Kelp Forest and the Deep Sea",
            "Bubble shields, pearl magnets, speed dashes and golden pearls",
            "Missions, medals and a sticker book of 23 sea creatures with fun facts",
            "A daily treasure chest and a slower Little Swimmer mode",
        ],
        "support": "support.html#pearl-hop",
        "ads": False,  # made for young children: no ads (COPPA)
    },
    {
        "slug": "dizzy-donuts",
        "name": "Dizzy Donuts",
        "repo": "dizzy-donuts",
        "web_dir": "www",
        "files": ["index.html", "config.js", "ads.js"],
        "patches": [
            ("▶ Watch ad to continue", "▶ Continue", 1),
        ],
        "theme": {"accent": "#c2306f", "soft": "#ffe1ee", "deep": "#5a1238"},
        "tagline": "A one-tap candy arcade game.",
        "intro": "Tap, spin and dodge the sour lemons! Guide your candy around the donut through 100 levels across "
        "10 candy worlds, then keep going in Endless mode and collect all 18 awards.",
        "genre": ["Arcade", "Casual"],
        "audience": "Made for kids and grown-ups",
        "how": [
            "Choose your candy name. Tap a word to change it, then tap <strong>This is me!</strong>",
            "Tap to send your candy spinning around the frosted donut.",
            "Grab the sweets and dodge the sour lemons.",
            "Clear 100 levels across 10 candy worlds, then see how long you last in Endless mode.",
        ],
        "features": [
            "100 levels across 10 candy worlds",
            "Endless mode, with your top 5 runs saved",
            "18 awards to collect",
            "Your own silly candy name",
            "One tap to play, hard to put down",
        ],
        "support": "support.html#dizzy-donuts",
        "ads": False,  # made for young children: no ads (COPPA)
    },
    {
        "slug": "galactic-tower-defence",
        "name": "Galactic Tower Defence",
        "repo": "galactictowerdefence",
        "web_dir": "preview",
        "files": ["index.html"],
        "patches": [
            ("▶ Watch ad: +2 shield", "▶ Bonus: +2 shield", 2),
            ('<div class="ad-tag">Ad placeholder</div>', '<div class="ad-tag">Bonus</div>', 1),
            ("In the iPhone app, a real rewarded ad plays here.", "Your bonus is on its way…", 1),
        ],
        "theme": {"accent": "#4b3fb0", "soft": "#e7e6fb", "deep": "#1b1f4a"},
        "tagline": "Defend your space station from alien waves.",
        "intro": "Build Plasma, Cryo, Gravity and Ion turrets, upgrade them as you go, and hold back wave after wave "
        "of invaders from deep space. Every turret beats one kind of alien, so plan ahead.",
        "genre": ["Strategy", "Tower defense"],
        "audience": "For anyone who likes a bit of strategy",
        "how": [
            "Tap a turret at the bottom to buy it, then tap the map to place it. You can also drag it straight on.",
            "Every turret is strong against one kind of alien and does double damage to it: Plasma melts Rock, "
            "Cryo freezes Magma, Gravity traps Ion and Ion shatters Crystal.",
            "Check <strong>Next</strong> at the top to see which aliens are coming, then build what beats them.",
            "Tap a turret to upgrade or sell it. At Mk III, pick one of two specialisations.",
            "Send the next wave early for bonus credits. Every 5th wave brings a giant boss.",
        ],
        "features": [
            "Four elemental turrets: Plasma, Cryo, Gravity and Ion",
            "Four kinds of alien, plus a giant boss every 5th wave",
            "Mk III specialisations for every turret",
            "Bonus credits for sending waves early",
            "Progress saves after every cleared wave",
        ],
        "support": "support.html#galactic-tower-defence",
        "ads": True,  # general audience: Adsterra ads around the game (not inside it)
    },
]

AD_BANNER = """  <div class="ad-slot ad-banner"><span class="ad-label">Advertisement</span>
<script>(function(){var w=window.innerWidth>=760,k=w?'b71de96cac301440b40b6bf1b6af8c91':'f5642f9bc7aa5d897b330ddbd08e6b05';
window.atOptions={'key':k,'format':'iframe','height':w?90:50,'width':w?728:320,'params':{}};
document.write('<scr'+'ipt data-cfasync="false" src="https://bauval.org/22/'+k+'"></scr'+'ipt>');})();</script></div>
"""

AD_NATIVE = """  <div class="ad-slot ad-native"><span class="ad-label">Advertisement</span>
<script async data-cfasync="false" src="https://bauval.org/21/fcf95ac475138bc773e3b43254137fb1"></script>
<div id="container-fcf95ac475138bc773e3b43254137fb1"></div></div>
"""

CSS = """
  :root {
    --bg: #f7f6f0; --ink: #1f2a21; --muted: #5c675d; --card: #ffffff; --line: #e2e5d8;
    --green: #2f5d3a; --sage-soft: #e4ebdd; --sage: #8aa37b; --pink: #ff5fa2; --radius: 22px;
    --accent: #2f5d3a; --soft: #e4ebdd; --deep: #1f2a21;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; background: var(--bg); color: var(--ink); line-height: 1.6; }
  a { color: inherit; }
  img { max-width: 100%; }
  .wrap { max-width: 1040px; margin: 0 auto; padding-left: max(20px, env(safe-area-inset-left, 0px)); padding-right: max(20px, env(safe-area-inset-right, 0px)); }
  header { padding: 22px 0; }
  .nav { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
  .brand { font-weight: 700; font-size: 1.45rem; text-decoration: none; color: var(--green); }
  .brand span { color: var(--sage); }
  .nav-links { display: flex; gap: 22px; font-weight: 700; flex-wrap: wrap; }
  .nav-links a { text-decoration: none; color: var(--muted); }
  .nav-links a:hover, .nav-links a[aria-current] { color: var(--green); }
  a:focus-visible, button:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; border-radius: 6px; }

  .crumbs { font-size: .9rem; color: var(--muted); margin: 6px 0 22px; }
  .crumbs a { color: var(--muted); }

  .hero { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 48px; align-items: center; padding: 10px 0 40px; }
  .hero > div { min-width: 0; }
  .eyebrow { display: inline-block; font-weight: 700; font-size: .78rem; letter-spacing: .8px; text-transform: uppercase;
    color: var(--accent); background: var(--soft); padding: 6px 14px; border-radius: 999px; margin-bottom: 18px; }
  h1 { font-size: clamp(2.3rem, 6vw, 3.6rem); line-height: 1.05; color: var(--deep); margin-bottom: 12px; text-wrap: balance; }
  .tagline { font-size: 1.25rem; font-weight: 700; color: var(--accent); margin-bottom: 14px; }
  .intro { color: var(--muted); font-size: 1.08rem; max-width: 52ch; margin-bottom: 24px; }
  .actions { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; margin-bottom: 18px; }
  .btn { display: inline-block; background: var(--accent); color: #fff; text-decoration: none; font-weight: 700;
    padding: 14px 28px; border-radius: 999px; transition: transform .15s; }
  .btn:hover { transform: translateY(-2px); }
  .btn.ghost { background: transparent; color: var(--accent); border: 2px solid var(--accent); padding: 12px 24px; }
  .soon { font-size: .92rem; color: var(--muted); }
  .soon strong { color: var(--ink); }

  .device { width: 390px; height: min(780px, calc(100vh - 80px)); min-height: 560px; border-radius: 44px; padding: 12px;
    background: var(--deep); box-shadow: 0 30px 60px -20px rgba(31, 42, 33, .45); }
  .device iframe { width: 100%; height: 100%; border: 0; border-radius: 32px; display: block; background: var(--deep); }
  .device-note { text-align: center; font-size: .85rem; color: var(--muted); margin-top: 10px; }
  .mobile-art { display: none; border-radius: var(--radius); overflow: hidden; margin-bottom: 22px; background: var(--soft); aspect-ratio: 16 / 9; }
  .mobile-art img { width: 100%; height: 100%; object-fit: cover; display: block; }

  section { padding: 36px 0; }
  h2 { font-size: 1.7rem; margin-bottom: 16px; color: var(--deep); }
  .cols { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; }
  .panel { background: var(--card); border: 2px solid var(--line); border-radius: var(--radius); padding: 28px; }
  ol.how { list-style: none; counter-reset: s; display: grid; gap: 14px; }
  ol.how li { counter-increment: s; display: grid; grid-template-columns: 34px minmax(0, 1fr); gap: 12px; align-items: start; }
  ol.how li::before { content: counter(s); width: 34px; height: 34px; border-radius: 50%; background: var(--soft); color: var(--accent);
    font-weight: 700; display: grid; place-items: center; }
  ul.feat { list-style: none; display: grid; gap: 10px; }
  ul.feat li { padding-left: 24px; position: relative; }
  ul.feat li::before { content: ""; position: absolute; left: 2px; top: .5em; width: 11px; height: 11px; border-radius: 50%; background: var(--accent); }

  .facts { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }
  .fact { background: var(--soft); border-radius: 18px; padding: 18px 18px 20px; }
  .fact b { display: block; color: var(--deep); margin-bottom: 4px; }
  .fact span { color: var(--muted); font-size: .95rem; }
  .art-wide { border-radius: var(--radius); overflow: hidden; border: 2px solid var(--line); aspect-ratio: 16 / 9; background: var(--soft); }
  .art-wide img { width: 100%; height: 100%; object-fit: cover; display: block; }

  .more { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px; }
  .card { background: var(--card); border: 2px solid var(--line); border-radius: var(--radius); overflow: hidden; text-decoration: none;
    display: flex; flex-direction: column; transition: transform .15s; }
  .card:hover { transform: translateY(-3px); }
  .card .pic { aspect-ratio: 16 / 9; background: var(--soft); }
  .card .pic img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .card .txt { padding: 18px 20px 22px; display: grid; gap: 6px; }
  .card h3 { font-size: 1.3rem; }
  .card p { color: var(--muted); font-size: .97rem; }
  .card .go { color: var(--green); font-weight: 700; }
  .botg-logo { height: 58px; width: auto; display: block; margin-bottom: 10px; }
  .hub-intro { color: var(--muted); max-width: 60ch; margin-bottom: 28px; font-size: 1.08rem; }

  .ad-slot { text-align: center; margin: 0 auto; padding: 10px 0; overflow: hidden; max-width: 100%; }
  .ad-slot iframe { max-width: 100%; }
  .ad-label { display: block; font-size: 11px; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); margin-bottom: 6px; }
  .ad-banner { min-height: 116px; }
  @media (max-width: 759px) { .ad-banner { min-height: 76px; } }
  footer { border-top: 2px solid var(--line); padding: 26px 0 40px; margin-top: 30px; font-size: .92rem; color: var(--muted); }
  .foot { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 14px; }
  .foot nav { display: flex; flex-wrap: wrap; gap: 16px; }
  .foot a { color: var(--muted); }

  @media (max-width: 860px) {
    .hero { grid-template-columns: minmax(0, 1fr); gap: 0; }
    .device-wrap { display: none; }
    .mobile-art { display: block; }
    .cols { grid-template-columns: minmax(0, 1fr); }
    .facts { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  }
  @media (max-width: 480px) { .facts { grid-template-columns: minmax(0, 1fr); } .panel { padding: 22px 20px; } }
  @media (prefers-reduced-motion: reduce) { .btn, .card { transition: none; } .btn:hover, .card:hover { transform: none; } }
"""


def header(prefix):
    return f"""<header>
  <div class="wrap nav">
    <a class="brand" href="{prefix}">Barcoe <span>On The Go</span></a>
    <nav class="nav-links" aria-label="Main">
      <a href="{prefix}#flarewell">Flarewell</a>
      <a href="{prefix}games/" aria-current="page">Games</a>
      <a href="{prefix}#tools">Free Tools</a>
      <a href="{prefix}about/">Our Story</a>
      <a href="{prefix}blog/">Blog</a>
      <a href="{prefix}#contact">Contact</a>
    </nav>
  </div>
</header>"""


def footer(prefix):
    return f"""<footer>
  <div class="wrap foot">
    <span>© 2026 Barcoe On The Go LLC. All rights reserved.</span>
    <nav aria-label="Footer">
      <a href="{prefix}games/">BOTG Games</a>
      <a href="{prefix}support.html">BOTG Games Support</a>
      <a href="{prefix}privacy.html">BOTG Games Privacy Policy</a>
      <a href="{prefix}about/">Our Story</a>
    </nav>
  </div>
</footer>"""


def card(g, prefix):
    return f"""      <a class="card" href="{prefix}games/{g['slug']}/" style="--soft:{g['theme']['soft']}">
        <div class="pic"><img src="{prefix}games/{g['slug']}/art.webp" alt="{html.escape(g['name'])} artwork" width="900" height="506" loading="lazy"></div>
        <div class="txt">
          <h3>{html.escape(g['name'])}</h3>
          <p>{html.escape(g['tagline'])}</p>
          <span class="go">Play free →</span>
        </div>
      </a>"""


def game_page(g):
    url = f"{BASE}/games/{g['slug']}/"
    t = g["theme"]
    name = html.escape(g["name"])
    title = f"{g['name']}: play free in your browser | BOTG Games"
    desc = f"{g['name']}: {g['tagline'][:-1].lower() if g['tagline'].endswith('.') else g['tagline']}. {g['intro']}"
    desc = desc[:300]
    ld = {
        "@context": "https://schema.org",
        "@type": "VideoGame",
        "name": g["name"],
        "url": url,
        "description": g["intro"],
        "image": f"{url}share.jpg",
        "genre": g["genre"],
        "gamePlatform": ["Web browser", "iOS", "Android"],
        "applicationCategory": "Game",
        "playMode": "SinglePlayer",
        "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": "Barcoe On The Go LLC", "url": BASE + "/"},
        "author": {"@type": "Organization", "name": "BOTG Games"},
    }
    how = "\n".join(f"          <li><span>{s}</span></li>" for s in g["how"])
    feats = "\n".join(f"          <li>{html.escape(f)}</li>" for f in g["features"])
    others = "\n".join(card(o, "../../") for o in GAMES if o["slug"] != g["slug"])
    banner = AD_BANNER if g["ads"] else ""
    native = AD_NATIVE if g["ads"] else ""
    free_note = ("Free to play. Ads on this page help keep it free; the game itself has no ads." if g["ads"] else "The web version is free to play, with no ads.")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<link rel="canonical" href="{url}">
<meta name="description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BOTG Games by Barcoe On The Go">
<meta property="og:title" content="{name}: play free in your browser">
<meta property="og:description" content="{html.escape(g['intro'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}
  :root {{ --accent: {t['accent']}; --soft: {t['soft']}; --deep: {t['deep']}; }}
</style>
</head>
<body>
{header("../../")}

<main class="wrap">
  <p class="crumbs"><a href="../">BOTG Games</a> / {name}</p>

  <div class="hero">
    <div>
      <span class="eyebrow">Free to play in your browser</span>
      <h1>{name}</h1>
      <p class="tagline">{html.escape(g['tagline'])}</p>
      <div class="mobile-art"><img src="art.webp" alt="{name} artwork" width="900" height="506"></div>
      <p class="intro">{html.escape(g['intro'])}</p>
      <div class="actions">
        <a class="btn" href="play/">Play now</a>
        <a class="btn ghost" href="#how">How to play</a>
      </div>
      <p class="soon"><strong>Coming soon to the App Store and Google Play.</strong> No sign-up, no downloads: just press play.</p>
    </div>
    <div class="device-wrap">
      <div class="device"><iframe src="play/" title="{name}, playable game" allow="autoplay; fullscreen"></iframe></div>
      <p class="device-note">Click the game to play · <a href="play/">Play full screen</a></p>
    </div>
  </div>
{banner}
  <section id="how">
    <div class="cols">
      <div class="panel">
        <h2>How to play</h2>
        <ol class="how">
{how}
        </ol>
      </div>
      <div class="panel">
        <h2>What's inside</h2>
        <ul class="feat">
{feats}
        </ul>
      </div>
    </div>
  </section>

  <section aria-label="Good to know">
    <div class="facts">
      <div class="fact"><b>Free</b><span>{free_note}</span></div>
      <div class="fact"><b>No sign-up</b><span>No account and no email. Just press play.</span></div>
      <div class="fact"><b>Saves as you go</b><span>Progress is kept in this browser on this device.</span></div>
      <div class="fact"><b>Who it's for</b><span>{html.escape(g['audience'])}.</span></div>
    </div>
  </section>

  <section>
    <div class="art-wide"><img src="art.webp" alt="{name} artwork" width="900" height="506" loading="lazy"></div>
    <p class="soon" style="margin-top:14px">Questions or something not working? See <a href="../../{g['support']}">{name} support</a> · <a href="../../privacy.html">Privacy policy</a></p>
  </section>

{native}  <section>
    <h2>More BOTG Games</h2>
    <div class="more">
{others}
    </div>
  </section>
</main>

{footer("../../")}
</body>
</html>
"""


def hub_page():
    cards = "\n".join(card(g, "../") for g in GAMES)
    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "BOTG Games",
        "url": f"{BASE}/games/",
        "hasPart": [{"@type": "VideoGame", "name": g["name"], "url": f"{BASE}/games/{g['slug']}/"} for g in GAMES],
    }
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>BOTG Games: free games to play in your browser</title>
<link rel="canonical" href="{BASE}/games/">
<meta name="description" content="Play Pearl Hop, Dizzy Donuts and Galactic Tower Defence free in your browser. Simple, bright games for kids and grown-ups from BOTG Games, the games studio of Barcoe On The Go.">
<meta property="og:type" content="website">
<meta property="og:title" content="BOTG Games: free games to play in your browser">
<meta property="og:url" content="{BASE}/games/">
<meta property="og:image" content="{BASE}/games/pearl-hop/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
{header("../")}

<main class="wrap">
  <img class="botg-logo" src="assets/botg-games-logo.webp" alt="BOTG Games" width="420" height="201">
  <h1>Play free in your browser</h1>
  <p class="hub-intro">Barcoe On The Go Games makes simple, bright games for kids and grown-ups. Every game here plays free in your browser, with no sign-up, and the games themselves have no ads. They're coming to the App Store and Google Play too.</p>
  <div class="more">
{cards}
  </div>
</main>

{footer("../")}
</body>
</html>
"""


def main():
    for g in GAMES:
        copy_game(g)
        for need in ("art.webp", "share.jpg"):
            if not os.path.exists(os.path.join(SITE, "games", g["slug"], need)):
                die(f"{g['name']}: missing games/{g['slug']}/{need}")
        open(os.path.join(SITE, "games", g["slug"], "index.html"), "w", encoding="utf-8").write(game_page(g))
        print("built games/" + g["slug"] + "/")
    open(os.path.join(SITE, "games", "index.html"), "w", encoding="utf-8").write(hub_page())
    print("built games/")


if __name__ == "__main__":
    main()

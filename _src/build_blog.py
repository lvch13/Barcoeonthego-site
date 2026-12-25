import os, json, html
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://barcoeonthego.org"
DATE = "2026-11-26"
DATE_H = "November 26, 2026"

CSS = """
  :root { --bg:#f7f6f0; --ink:#1f2a21; --muted:#5c675d; --line:#e2e5d8; --card:#fff; --green:#2f5d3a; --sage:#8aa37b; --sage-soft:#e4ebdd; }
  * { box-sizing:border-box; margin:0; padding:0; }
  body { font-family:"Helvetica Neue",Helvetica,Arial,sans-serif; background:var(--bg); color:var(--ink); line-height:1.7; }
  a { color:var(--green); text-underline-offset:3px; }
  .wrap { max-width:1040px; margin:0 auto; padding:0 20px; }
  header { padding:22px 0; }
  .nav { display:flex; align-items:center; justify-content:space-between; gap:16px; flex-wrap:wrap; }
  .brand { font-weight:700; font-size:1.45rem; text-decoration:none; color:var(--green); }
  .brand span { color:var(--sage); }
  .nav-links { display:flex; gap:20px; font-weight:700; flex-wrap:wrap; }
  .nav-links a { text-decoration:none; color:var(--muted); }
  .nav-links a:hover, .nav-links a[aria-current] { color:var(--green); }
  main.wrap { padding:30px 20px 80px; }
  .post { max-width:700px; margin:0 auto; }
  .crumb { font-size:.92rem; color:var(--muted); margin-bottom:14px; }
  .crumb a { color:var(--muted); }
  h1 { font-size:clamp(2rem,5vw,2.7rem); line-height:1.15; color:var(--green); margin-bottom:12px; letter-spacing:-.01em; }
  .meta { color:var(--muted); font-size:.95rem; margin-bottom:30px; }
  .lede { font-size:1.2rem; color:var(--ink); margin-bottom:22px; }
  .post h2 { font-size:1.4rem; color:var(--ink); margin:34px 0 10px; }
  .post p { margin-bottom:16px; color:#33403a; }
  .post ul { margin:0 0 18px 22px; color:#33403a; }
  .post li { margin-bottom:8px; }
  .callout { background:var(--card); border:2px solid var(--line); border-radius:18px; padding:20px 22px; margin:28px 0; }
  .callout p:last-child { margin-bottom:0; }
  .btn { display:inline-block; background:var(--green); color:#fff; text-decoration:none; font-weight:700; padding:12px 22px; border-radius:999px; margin-top:6px; }
  .more { margin-top:44px; padding-top:24px; border-top:2px solid var(--line); }
  .more h2 { margin-top:0; font-size:1.1rem; }
  .list { list-style:none; display:grid; gap:16px; max-width:700px; margin:0 auto; padding:0; }
  .list li { background:var(--card); border:2px solid var(--line); border-radius:18px; padding:22px 24px; }
  .list a.t { font-size:1.3rem; font-weight:700; color:var(--ink); text-decoration:none; line-height:1.3; display:block; margin-bottom:6px; }
  .list a.t:hover { color:var(--green); }
  .list p { color:var(--muted); }
  .list .d { font-size:.85rem; color:var(--muted); margin-top:8px; }
  .founder-head { display:flex; align-items:center; gap:26px; margin-bottom:8px; }
  .founder-head .meta { margin-bottom:0; }
  .portrait { width:150px; height:150px; border-radius:50%; object-fit:cover; flex:none; border:4px solid #fff; box-shadow:0 0 0 2px var(--line); }
  @media (max-width:600px) { .founder-head { flex-direction:column; align-items:flex-start; gap:16px; } .portrait { width:120px; height:120px; } }
  .founder-head + .lede { margin-top:22px; }
  .sign { margin-top:30px; font-weight:700; color:var(--green); }
  .sign span { display:block; font-weight:400; color:var(--muted); font-size:.95rem; }
  .promise { background:var(--green); color:#fff; border-radius:18px; padding:22px 24px; margin:26px 0; }
  .promise h2 { color:#fff; margin-top:0; }
  .promise p, .promise li { color:#e9f0e4; }
  .promise ul { margin-bottom:0; }
  /* Ad slots (Adsterra) */
  .ad-slot { text-align: center; margin: 0 auto; padding: 10px 0; overflow: hidden; max-width: 100%; }
  .ad-slot iframe { max-width: 100%; }
  .ad-label { display: block; font-size: 11px; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); margin-bottom: 6px; }
  .ad-banner { min-height: 116px; }
  @media (max-width: 759px) { .ad-banner { min-height: 76px; } }
  .ad-box { min-height: 276px; }
  footer { border-top:2px solid var(--line); padding:28px 0 40px; color:var(--muted); font-size:.95rem; }
  .foot { display:flex; justify-content:space-between; gap:16px; flex-wrap:wrap; }
  .foot nav { display:flex; gap:18px; flex-wrap:wrap; }
  .foot a { color:var(--muted); }
"""

def page(title, desc, path, body, ld=None, depth=1):
    up = "../" * depth
    ldtag = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n' if ld else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<!-- Google tag (Google Tag Manager) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-PM876N64"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="canonical" href="{SITE}{path}">
<meta name="description" content="{html.escape(desc)}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{path}">
{ldtag}<style>{CSS}</style>
</head>
<body>
<header>
  <div class="wrap nav">
    <a class="brand" href="{up}">Barcoe <span>On The Go</span></a>
    <nav class="nav-links">
      <a href="{up}#flarewell">Flarewell</a>
      <a href="{up}#games">Games</a>
      <a href="{up}#tools">Free Tools</a>
      <a href="{up}about/" {'aria-current="page"' if path.startswith("/about/") else ""}>Our Story</a>
      <a href="{up}blog/" {'aria-current="page"' if path=="/blog/" else ""}>Blog</a>
      <a href="{up}#contact">Contact</a>
    </nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer>
  <div class="wrap foot">
    <span>© 2026 Barcoe On The Go LLC. All rights reserved.</span>
    <nav>
      <a href="https://flarewell.org" rel="noopener">Flarewell</a>
      <a href="https://freeholdqr.com" rel="noopener">Freehold QR</a>
      <a href="https://pennypassport.org" rel="noopener">Penny Passport</a>
      <a href="https://paidandproper.org" rel="noopener">Paid &amp; Proper</a>
      <a href="{up}support.html">BOTG Games Support</a>
      <a href="{up}privacy.html">BOTG Games Privacy Policy</a>
    </nav>
  </div>
</footer>
</body>
</html>
"""

POSTS = [
 {
  "slug": "paid-and-proper-is-live",
  "date": "2026-12-17",
  "date_h": "December 17, 2026",
  "title": "Paid & Proper is live: free invoices, receipts and estimates with no sign-up",
  "desc": "Our third free web tool, Paid & Proper, makes professional invoices, receipts and estimates in your browser, with no account, no limits and no watermark.",
  "summary": "Most free invoice makers want an account, cap your invoices or stamp a watermark on the PDF. Ours doesn't, so freelancers and tradespeople can just get paid.",
  "body": """
<p class="lede">Paid &amp; Proper, our third free web tool, is now live at <a href="https://paidandproper.org" rel="noopener">paidandproper.org</a>. It makes clean, professional invoices, receipts and estimates in your browser, and you can download them as a PDF in a couple of minutes.</p>
<h2>Why we built it</h2>
<p>A lot of people who need an invoice aren't running a big business. They're cleaners, handymen, dog walkers, lawn crews, freelancers and people doing gig work on the side. They need one professional PDF to send a client, not an accounting subscription. Yet most "free" invoice makers ask you to create an account, limit you to a few invoices a month, or put a watermark on the PDF until you pay. We wanted one that does the job and stays out of the way.</p>
<h2>What it does</h2>
<ul>
  <li><strong>Invoices, receipts and estimates</strong> from the same form. Switch between them without retyping anything.</li>
  <li><strong>Paid invoice to receipt in one tap</strong>, including part payments and deposits.</li>
  <li><strong>Automatic totals:</strong> discounts, shipping, sales tax or VAT, prices with or without tax, and dozens of currencies.</li>
  <li><strong>Your logo and color</strong> on four layouts, from classic to one built for trades.</li>
  <li><strong>19 languages</strong>, for the site and for the documents themselves, so you can bill a client in their own language.</li>
  <li><strong>Plain-English guides</strong> on writing an invoice, numbering, payment terms, and what to do when a client won't pay.</li>
</ul>
<h2>Your business details stay with you</h2>
<p>Like all our tools, Paid &amp; Proper runs in your browser. Your business details, your customers' names and your invoices are never uploaded to us. If you save a document, it's kept on your own device. There's no account, no limit and nothing to pay. The site is supported by ads, which never see what you type.</p>
<div class="callout">
  <p><strong>Need to send an invoice?</strong> Fill in your details and your customer's, add the work line by line, and download the PDF.</p>
  <a class="btn" href="https://paidandproper.org" rel="noopener">Make an invoice</a>
</div>
<p>Something missing for your kind of work? Tell us at <a href="mailto:hello@barcoeonthego.org">hello@barcoeonthego.org</a>.</p>
"""
 },
 {
  "slug": "penny-passport-is-live",
  "date": "2026-12-17",
  "date_h": "December 17, 2026",
  "title": "Penny Passport is live: free passport and visa photos you print for pennies",
  "desc": "Our second free web tool, Penny Passport, makes passport and visa photos from a phone picture and lays out several on one 4x6 print. Here's what it does.",
  "summary": "Passport photos cost several dollars at a store. Our new free tool lets you make them at home and print a whole sheet for the price of one 4x6.",
  "body": """
<p class="lede">Penny Passport, our second free web tool, is now live at <a href="https://pennypassport.org" rel="noopener">pennypassport.org</a>. It turns a photo from your phone into a passport or visa photo at exactly the right size, then lays out several copies on one ordinary 4x6 print.</p>
<h2>Why we built it</h2>
<p>A passport photo is a small square of normal photo paper, yet a set from a store photo counter costs several dollars. Most of that is convenience. A 4x6 print, one of the cheapest things a photo counter sells, holds six 2x2 passport photos. The only hard part is getting the size exactly right, and that's the part we built a tool for.</p>
<h2>What it does</h2>
<ul>
  <li><strong>Sizes your photo for the document you need:</strong> US passport, US visa (including the strict 240 KB file for the DS-160), green card and USCIS forms, China visa and Schengen visa, or any custom size.</li>
  <li><strong>Two taps to fit:</strong> tap the top of your head and your chin, and it sizes and centers your head to the official measurements.</li>
  <li><strong>A full print sheet:</strong> six US photos, nine China visa photos or eight Schengen photos on one 4x6 (10x15 cm) print, with cut lines.</li>
  <li><strong>A digital file</strong> for online passport renewal and visa applications.</li>
  <li><strong>Six languages:</strong> English, Spanish, Portuguese, French, German and Chinese.</li>
  <li><strong>Step-by-step guides</strong> on taking the photo at home, lighting, and why photos get rejected.</li>
</ul>
<h2>Your photo stays on your phone</h2>
<p>Like all our tools, Penny Passport runs in your browser. Your photo is never uploaded to us, and it's gone when you close the page. There's no sign-up and nothing to pay. The site is supported by ads, which never see your photos.</p>
<h2>Honest about what home photos can't do</h2>
<p>Some countries no longer accept photos you take yourself. Canada needs a commercial photographer, and Germany only accepts digital photos sent by a studio. Rather than offer a tool that would get your application rejected, Penny Passport explains which documents accept home-made photos and which don't.</p>
<div class="callout">
  <p><strong>Need a passport photo?</strong> Take one against a white wall, open it in Penny Passport, and print the sheet as a regular 4x6 at Walmart, CVS or Walgreens.</p>
  <a class="btn" href="https://pennypassport.org" rel="noopener">Make a passport photo</a>
</div>
<p>Ideas for another document or country? Tell us at <a href="mailto:hello@barcoeonthego.org">hello@barcoeonthego.org</a>.</p>
"""
 },
 {
  "slug": "why-we-built-freehold-qr",
  "title": "Why we built Freehold QR: free tools shouldn't come with a trial clock",
  "desc": "Most free QR code generators are free until you print. Here's why we built Freehold QR to make codes you own outright, and what that means for you.",
  "summary": "Most “free” QR code generators are free until you print. We wanted one that's free for good, so we built it.",
  "body": """
<p class="lede">A lot of things online are called free. Fewer of them stay that way. QR code generators are one of the clearest examples, and that's why Freehold QR was the first free tool we built.</p>

<h2>The problem: free until you print</h2>
<p>Search for a free QR code generator and you'll find plenty. Many of them make the same kind of code by default. Instead of putting your website address in the pattern, they put in a short link on their own domain. When someone scans it, the phone goes to that company first, and they forward the visitor on to you.</p>
<p>That setup lets them count scans and change where the code points. It also means your code only works while they keep that forwarding running. When a free trial ends or a plan lapses, the forwarding can stop, and every printed copy stops working at the same time.</p>
<p>The people this catches out are usually small businesses and organizers: a restaurant with codes on every table, a shop with a sign in the window, someone who has just ordered 500 business cards. They tend to find out when a customer says the code goes to an error page.</p>

<h2>What we wanted instead</h2>
<p>A QR code is just a pattern of squares. It can hold your link, your Wi-Fi details or your contact card directly, with nothing in between. That kind of code, a static code, has no account behind it and no clock on it, so there's nothing that can run out.</p>
<p>We wanted a generator that makes that kind of code, makes it look good, and doesn't ask for anything in return. No sign-up, no watermark, no scan limits and no upgrade screen waiting at the download button.</p>

<h2>Why “Freehold”</h2>
<p>Freehold means owning something outright: no rent, no landlord and no renewal date. That's how we think a QR code should work. Once you've made it, it's yours, and it keeps working for as long as the place it points to does.</p>

<h2>What we built</h2>
<p>Freehold QR started as a single generator and grew into a small set of tools that all work the same way:</p>
<ul>
  <li><strong>A generator</strong> for links, Wi-Fi, contact cards, email, texts, phone calls, WhatsApp, map locations, calendar events and plain text, with your own colors, dot styles and logo.</li>
  <li><strong>A scan check</strong> that reads every code back before you download it and warns you if it won't scan.</li>
  <li><strong>A QR code expiry checker</strong> that tells you whether a code you already have goes straight to its destination or through a service that could switch it off.</li>
  <li><strong>Printable signs</strong> for Wi-Fi, menus, review requests and wedding photos, ready to download as a PDF.</li>
  <li><strong>A bulk generator and a scanner</strong> for when you need lots of codes or want to see what one says.</li>
</ul>
<p>Everything runs in your browser. Nothing you type is uploaded, and once the page has loaded it even works offline.</p>

<h2>The honest trade-off</h2>
<p>Because the code holds your content directly, you can't edit it after it's printed, and we can't count how many times it's scanned. If you need either of those, the simple fix is to point the code at a page you control, like your own website, and change that page whenever you like.</p>

<div class="callout">
  <p><strong>Already printed some codes?</strong> Run them through the free <a href="https://freeholdqr.com/qr-code-expiry-checker/" rel="noopener">QR code expiry checker</a> to see whether they could stop working.</p>
  <a class="btn" href="https://freeholdqr.com" rel="noopener">Try Freehold QR</a>
</div>

<p>If you have an idea for Freehold QR, or something that didn't work the way you expected, we'd love to hear it at <a href="mailto:hello@barcoeonthego.org">hello@barcoeonthego.org</a>.</p>
"""
 },
 {
  "slug": "how-we-keep-our-web-tools-free",
  "title": "How we keep our web tools free forever",
  "desc": "No servers to run, no accounts, and what you type stays on your device. How Barcoe On The Go builds web tools that can stay free for good.",
  "summary": "“Free” usually means free for now. Here's how we build our tools so they can stay free for good.",
  "body": """
<p class="lede">When a web tool is free, it's fair to ask how long that will last. Plenty of tools start free and then add limits, trials or paywalls once people rely on them. We build ours differently, so that staying free is the easy part.</p>

<h2>Why free tools usually stop being free</h2>
<p>Most web tools cost real money to run every month. They have servers doing the work, databases storing everyone's data, user accounts to manage and security to keep up with. The more people use them, the more they cost. Sooner or later, that bill has to be paid by someone, and it usually ends up being the user.</p>
<p>So we started from a different question: what if a tool didn't need any of that?</p>

<h2>1. The work happens on your device</h2>
<p>Our tools are static websites. When you open one, your browser downloads a handful of files, and from then on your own phone or computer does the work. When you make a QR code on Freehold QR, it's drawn right there in your browser. There's no server of ours doing it for you.</p>
<p>That keeps our running costs tiny, and it means the tool doesn't slow down or get more expensive as more people use it.</p>

<h2>2. No accounts and no database</h2>
<p>We don't ask you to sign up, so there's no account system to build, secure or pay for. And because nothing you make is stored on our side, there's no database full of your information either.</p>

<h2>3. What you type stays on your device</h2>
<p>What you type into our tools stays on your device. We don't upload it, store it or sell it. That's better for your privacy, and it's one less thing for us to run and protect.</p>

<h2>4. Small tools that do one job well</h2>
<p>We'd rather build a focused tool that does one job properly than a big platform with a free tier. Small tools are quicker to build, easier to keep working and much cheaper to host.</p>

<h2>5. Standing on open-source shoulders</h2>
<p>We build on excellent open-source libraries, and we credit them on every tool. For example, Freehold QR uses qr-code-styling, jsQR, JSZip and jsPDF. Their authors made it possible for a small team to build something genuinely useful, and we're grateful for that.</p>

<h2>So what does it actually cost?</h2>
<p>Very little. Each tool needs a domain name, which costs a few dollars a year, and simple hosting for static files, which is often free. The biggest cost is our time. Our free tools are supported by ads, which pay for hosting and our time and let us keep building new tools, alongside the rest of what we do at Barcoe On The Go, including our <a href="https://flarewell.org" rel="noopener">Flarewell</a> app and our games.</p>

<div class="callout">
  <p><strong>Our promise for every free tool:</strong> no sign-up, no trial clock, no features locked behind a paywall, and nothing you make held hostage. If something you make with our tools works today, it keeps working.</p>
</div>

<p>Freehold QR is the first of these tools, and more are on the way. You can see them all in the <a href="../../#tools">Free Tools</a> section of our site.</p>
"""
 },
 {
  "slug": "freehold-qr-is-live",
  "title": "Freehold QR is live: free QR codes, an expiry checker and printable signs",
  "desc": "Our first free web tool, Freehold QR, is now live at freeholdqr.com. Here's what's in it.",
  "summary": "Our first free web tool is live. Here's everything it can do, with no sign-up and nothing to pay.",
  "body": """
<p class="lede">Freehold QR, the first of our free web tools, is now live at <a href="https://freeholdqr.com" rel="noopener">freeholdqr.com</a>. It makes QR codes you own outright: no sign-up, no watermark, no scan limits and no expiry date.</p>

<h2>What's in it</h2>
<ul>
  <li><strong>QR codes for almost anything:</strong> links, Wi-Fi, contact cards, email, texts, phone calls, WhatsApp, map locations, calendar events and plain text.</li>
  <li><strong>Your own style:</strong> colors, dot and corner styles, round or square codes, and your logo in the middle.</li>
  <li><strong>Downloads that print well:</strong> PNG, SVG or JPG, up to 4096 pixels, with a transparent background if you want one.</li>
  <li><strong>A scan check</strong> that tests every code before you download it.</li>
  <li><strong>A QR code expiry checker</strong> for codes you already have.</li>
  <li><strong>Printable signs</strong> for Wi-Fi, menus, reviews and wedding photos.</li>
  <li><strong>A bulk generator and a scanner.</strong></li>
  <li><strong>Plain-English guides</strong> on things like QR code sizes and why some codes stop working.</li>
  <li><strong>Spanish and French versions</strong> of the site.</li>
</ul>
<p>It all runs in your browser, nothing you type is uploaded, and it keeps working offline once the page has loaded. You can even add it to your phone's home screen like an app.</p>

<h2>Why we made it</h2>
<p>We got tired of seeing “free” QR codes stop working once a trial ran out. We wrote more about that in <a href="../why-we-built-freehold-qr/">Why we built Freehold QR</a>.</p>

<h2>What's next</h2>
<p>Freehold QR is the first of a set of free tools from Barcoe On The Go, all built the same way: free to use, with no accounts and nothing you type uploaded. We'll post here each time a new one launches.</p>

<div class="callout">
  <p>Try it out, and tell us what you think at <a href="mailto:hello@barcoeonthego.org">hello@barcoeonthego.org</a>.</p>
  <a class="btn" href="https://freeholdqr.com" rel="noopener">Open Freehold QR</a>
</div>
"""
 },
]

org = {"@type":"Organization","name":"Barcoe On The Go LLC","url":SITE+"/"}
for i,p in enumerate(POSTS):
    path=f"/blog/{p['slug']}/"
    others=[q for q in POSTS if q is not p]
    more="".join(f'<li><a href="../{q["slug"]}/">{html.escape(q["title"])}</a></li>' for q in others)
    body=f"""<article class="post">
  <p class="crumb"><a href="../">Blog</a></p>
  <h1>{html.escape(p['title'])}</h1>
  <p class="meta">By Laura, Barcoe On The Go · {p.get('date_h', DATE_H)}</p>
  {p['body']}
  <div class="ad-slot ad-box"><span class="ad-label">Advertisement</span>
<script>window.atOptions={{'key':'ee227803a0b55ccbee22226c447df5fc','format':'iframe','height':250,'width':300,'params':{{}}}};</script>
<script data-cfasync="false" src="https://bauval.org/22/ee227803a0b55ccbee22226c447df5fc"></script></div>
  <div class="more">
    <h2>More from the blog</h2>
    <ul>{more}</ul>
  </div>
</article>"""
    ld={"@context":"https://schema.org","@type":"BlogPosting","headline":p["title"],"description":p["desc"],
        "datePublished":p.get("date",DATE),"dateModified":p.get("date",DATE),"author":{"@type":"Person","name":"Laura"},"publisher":org,
        "mainEntityOfPage":SITE+path}
    os.makedirs(f"{OUT}/blog/{p['slug']}",exist_ok=True)
    open(f"{OUT}/blog/{p['slug']}/index.html","w").write(page(p["title"]+" · Barcoe On The Go",p["desc"],path,body,ld,depth=2))

items="".join(f"""<li><a class="t" href="{p['slug']}/">{html.escape(p['title'])}</a><p>{html.escape(p['summary'])}</p><p class="d">{p.get('date_h', DATE_H)}</p></li>""" for p in POSTS)
idx=f"""<div class="post">
  <h1>Blog</h1>
  <p class="meta">Notes on what we're building at Barcoe On The Go, and why.</p>
</div>
<ul class="list">{items}</ul>"""
os.makedirs(f"{OUT}/blog",exist_ok=True)
open(f"{OUT}/blog/index.html","w").write(page("Blog · Barcoe On The Go","Notes from Barcoe On The Go on building free web tools, apps and games.","/blog/",idx,
  {"@context":"https://schema.org","@type":"Blog","name":"Barcoe On The Go Blog","url":SITE+"/blog/","publisher":org},depth=1))

# about page
ABOUT = """<article class="post">
  <p class="crumb"><a href="../">Our Story</a></p>
  <div class="founder-head">
    <img class="portrait" src="laura.webp" alt="Laura, founder of Barcoe On The Go" width="480" height="480">
    <div>
      <h1>Hi, I'm Laura.</h1>
      <p class="meta">Founder of Barcoe On The Go, a small family-owned, woman-owned and LGBTQ+-owned company in Wilmington, North Carolina.</p>
    </div>
  </div>

  <p class="lede">I build apps, games and web tools that make life a little easier and a lot more affordable. Here's why.</p>

  <h2>Why I built Flarewell</h2>
  <p>I know so many people living with autoimmune diseases and inflammation. So many symptoms overlap that it's incredibly hard to pin down triggers and causes. Flarewell is designed to turn what you track into clear information your doctor can review, so together you can spot patterns and possible triggers.</p>
  <p>It's personal for me, too. I live with autoimmune issues and inflammation myself. I know what the brain fog and fatigue feel like, and how hard it can be to remember appointments and medication. I also wanted to track my fluids and fitness without juggling a handful of different apps. So I made Flarewell an all-in-one, comprehensive tracker, and I plan to keep making it better over time.</p>
  <p>Flarewell is my biggest project to date, and it's the only app I make with a premium tier, which helps cover its running costs.</p>

  <h2>What I believe</h2>
  <p>My goal is to make the most affordable, genuinely useful tools I can. I don't want to gatekeep. I don't want to store and sell your data; there's enough of that in the world already.</p>
  <p>Wherever I can, I want to offer tools that don't need sign-ups, data fishing or hoops to jump through. To fund my builds and keep everything free, some of our products are supported by ads.</p>
  <p>I don't know about you, but I get enough spam emails as it is, and I've lost far too much time signing up for tools only to hit a paywall afterward. Slowly but surely, I hope we can replace the tools that make you sign up and then sell your data for a quick buck.</p>

  <div class="promise">
    <h2>My promise to you</h2>
    <ul>
      <li>I'll never make you sign up for a tool only to hit a paywall.</li>
      <li>I'll never sell your data.</li>
      <li>If something I build needs an account to work, like Flarewell, which saves your health history so you can come back to it, I'll tell you why.</li>
    </ul>
  </div>

  <h2>Your ideas are welcome</h2>
  <p>I'm always open to feedback and ideas from the community. If there's a tool you wish existed without the sign-up and the catch, or something I've made could work better, I'd love to hear from you at <a href="mailto:hello@barcoeonthego.org">hello@barcoeonthego.org</a>.</p>

  <p class="sign">Laura<span>Founder, Barcoe On The Go</span></p>

  <div class="more">
    <h2>See what I'm building</h2>
    <ul>
      <li><a href="https://flarewell.org" rel="noopener">Flarewell</a>, our flare and symptom tracker</li>
      <li><a href="../../#games">BOTG Games</a>, our mobile games</li>
      <li><a href="../../#tools">Free Tools</a>, including Freehold QR, Penny Passport and Paid &amp; Proper</li>
      <li><a href="../">The story of Barcoe On The Go</a></li>
      <li><a href="../../blog/">The blog</a></li>
    </ul>
  </div>
</article>"""
os.makedirs(f"{OUT}/about/laura",exist_ok=True)
open(f"{OUT}/about/laura/index.html","w").write(page("Meet Laura · Barcoe On The Go",
  "Meet Laura, founder of Barcoe On The Go: why she built Flarewell and why she makes affordable tools without sign-ups or data selling.",
  "/about/laura/",ABOUT,{"@context":"https://schema.org","@type":"ProfilePage","name":"Meet Laura","url":SITE+"/about/laura/",
  "mainEntity":{"@type":"Person","name":"Laura","jobTitle":"Founder","worksFor":org}},depth=2))

COMPANY = """<article class="post">
  <h1>What is Barcoe On The Go?</h1>
  <p class="meta">A small family-run, woman-owned and LGBTQ+-owned company building useful, affordable apps, games and web tools.</p>

  <p class="lede">Barcoe On The Go is the home for all of my passion projects. Here's where the name comes from, who's behind it, and where we hope it's going.</p>

  <h2>About us</h2>
  <p>Barcoe On The Go LLC is a small, family-owned, woman-owned and LGBTQ+-owned software company in Wilmington, North Carolina. We design, build and publish mobile apps for iOS and Android, and free tools for the web.</p>
  <p>Our work spans three areas: <a href="https://flarewell.org" rel="noopener">Flarewell</a>, our health-tracking app; Barcoe On The Go Games (<a href="../#games">BOTG Games</a>), our division for casual mobile games; and our <a href="../#tools">Free Tools</a>, including Freehold QR, Penny Passport and Paid &amp; Proper.</p>

  <h2>The name</h2>
  <p><strong>Barcoe</strong> represents my family name. <strong>On The Go</strong> represents me and my constant desire to keep learning, helping others and building things. I'm always on the go.</p>

  <h2>Why it exists</h2>
  <p>I created Barcoe On The Go as the company behind all of my passion projects, starting with Flarewell. I have many more ideas in the works. Some of them will take a little more time to build, but I promise they'll be useful.</p>

  <h2>A family team</h2>
  <p>I build a lot of these apps with my brother. We brainstorm ideas together, and he keeps me from running away with my thoughts. We make a good team and balance each other out, so I guess you could say we're a well-oiled, family-run business.</p>

  <h2>Where we're from</h2>
  <p>Barcoe On The Go is based in Wilmington, North Carolina, because that's where I live right now. I'm actually a British expat, born and raised in Gloucester, England. Barcoe On The Go is also proudly woman-owned and LGBTQ+-owned.</p>

  <div class="promise">
    <h2>Built for community</h2>
    <p>I'm all about community, and I want to build things that help mine in any way I can. One day, I hope Barcoe On The Go:</p>
    <ul>
      <li>offers jobs to local people</li>
      <li>is known for helping others</li>
      <li>funds community projects</li>
      <li>supports people who are oppressed</li>
      <li>inspires others to do the same</li>
    </ul>
  </div>

  <p>We have a road ahead of us before we get there, and with your help, I'd love to make Barcoe On The Go successful in all of it. Using our tools, sharing them with someone who needs them, and sending us your ideas all help more than you'd think.</p>

  <div class="callout">
    <p><strong>Want to know more about why I build what I build?</strong> Read my founder story, including why Flarewell matters so much to me and my promise to you.</p>
    <a class="btn" href="laura/">Meet Laura</a>
  </div>

  <p>Ideas, feedback or just want to say hello? Email <a href="mailto:hello@barcoeonthego.org">hello@barcoeonthego.org</a>.</p>
</article>"""
open(f"{OUT}/about/index.html","w").write(page("Our Story · Barcoe On The Go",
  "What is Barcoe On The Go? A small family-run, woman-owned and LGBTQ+-owned company founded by a British expat in Wilmington, NC, building useful, affordable apps, games and free web tools.",
  "/about/",COMPANY,{"@context":"https://schema.org","@type":"AboutPage","name":"Our Story","url":SITE+"/about/","publisher":org},depth=1))

# sitemap
urls=["/","/about/","/about/laura/","/blog/"]+[f"/blog/{p['slug']}/" for p in POSTS]+["/support.html","/privacy.html"]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{DATE}</lastmod></url>\n" for u in urls)+"</urlset>\n"
open(f"{OUT}/sitemap.xml","w").write(sm)
print("ok", urls)

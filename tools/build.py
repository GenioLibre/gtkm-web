"""Genera las páginas HTML de GTKM con cabecera y pie compartidos."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])

NAV = [
    ("discover.html", "Discover Yourself"),
    ("grow.html", "Grow With Intention"),
    ("community.html", "Our Community"),
    ("learn.html", "Learn &amp; Explore"),
    ("shop.html", "Shop"),
    ("resources.html", "Free Resources"),
]

ICON_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
ICON_USER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg>'
ICON_BAG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 8h14l-1 13H6L5 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>'
FB = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8Z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="9"/><path d="M11 8c3-1 6 1 5 4s-4 3-5 1m0-5-2 10"/></svg>'


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
</head>
<body>
<div class="announce">A little closer to yourself, every day.</div>
<header class="header">
  <div class="wrap">
    <a href="index.html" class="logo" aria-label="GTKM home"><img src="assets/logo.png" alt="GTKM — Getting to Know Me Project"></a>
    <nav class="nav" aria-label="Main">
      {''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}
    </nav>
    <div class="header-icons">
      <button class="icon-btn" data-search aria-label="Search">{ICON_SEARCH}</button>
      <a class="icon-btn hide-sm" href="#" aria-label="Account">{ICON_USER}</a>
      <button class="icon-btn" data-cart aria-label="Cart">{ICON_BAG}<span class="cart-count">0</span></button>
      <button class="icon-btn menu-toggle" aria-label="Menu">{ICON_MENU}</button>
    </div>
  </div>
  <div class="search-bar"><div class="wrap"><input type="search" placeholder="Search articles, resources, products…" aria-label="Search"></div></div>
</header>
<main>
"""


FOOT = f"""</main>
<section class="section section--rose newsletter" id="newsletter">
  <div class="wrap">
    <span class="eyebrow">Let's grow together</span>
    <h2>Good things grow in community.</h2>
    <p>Thoughtful reflections, fresh articles, monthly challenges and free resources — delivered to your inbox.</p>
    <form class="nl-form" data-demo="Thank you. Welcome to the journey.">
      <input type="email" placeholder="Your email address" required aria-label="Email">
      <button class="btn" type="submit">Subscribe</button>
    </form>
    <p class="nl-note">No spam. Unsubscribe anytime.</p>
  </div>
</section>
<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a href="index.html" class="logo"><img src="assets/logo.png" alt="GTKM"></a>
        <p>A space to discover, reflect and grow.</p>
        <div class="social">
          <a href="#" aria-label="Instagram">{IG}</a>
          <a href="#" aria-label="Facebook">{FB}</a>
          <a href="#" aria-label="Pinterest">{PIN}</a>
        </div>
      </div>
      <div><h4>Explore</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
      <div><h4>About</h4><ul><li><a href="index.html#story">Our Story</a></li><li><a href="#">Contact</a></li><li><a href="#">Write for Us</a></li><li><a href="#newsletter">Newsletter</a></li></ul></div>
      <div><h4>Support</h4><ul><li><a href="#">Shipping</a></li><li><a href="#">Returns &amp; Refunds</a></li><li><a href="#">FAQ</a></li><li><a href="#">Order Status</a></li></ul></div>
      <div><h4>Policies</h4><ul><li><a href="#">Privacy Policy</a></li><li><a href="#">Terms of Use</a></li><li><a href="#">Cookie Policy</a></li></ul></div>
    </div>
    <div class="footer-bottom"><span>© <span id="year"></span> Getting to Know Me Project</span><span>Made for the journey.</span></div>
  </div>
</footer>
<aside class="drawer" aria-label="Cart">
  <div class="drawer-head"><h3>Your cart</h3><button class="icon-btn" data-close aria-label="Close">✕</button></div>
  <div class="drawer-items"></div>
  <div class="drawer-foot">
    <div class="total"><span>Total</span><span>$0.00</span></div>
    <a class="btn" href="#">Checkout</a>
  </div>
</aside>
<div class="drawer-bg"></div>
<script src="js/main.js"></script>
</body>
</html>
"""


IMG = {1: "02_self_discovery.png", 2: "04_personal_growth.png", 3: "03_emotional_wellbeing.webp",
       4: "10_writing.png", 5: "09_lake.png", 6: "07_mindful_living.png"}


def ph(n, label, extra="", img=None):
    inner = f'<img src="assets/{img}" alt="{label}" loading="lazy">' if img else ""
    return f'<div class="ph ph--{n} {extra}" data-label="{label}">{inner}</div>'


def page_hero(num, eyebrow, title, lead, n=1, label="Editorial image"):
    return f"""<section class="page-hero">
  <div class="wrap">
    <div><span class="num">{num}</span><span class="eyebrow">{eyebrow}</span><h1>{title}</h1></div>
    <p class="lead">{lead}</p>
  </div>
</section>"""


def topics(items):
    return '<div class="topics">' + ''.join(f'<a class="topic" href="#">{t}<span class="arrow">↗</span></a>' for t in items) + '</div>'


def post(n, cat, title, text, catkey="", label="Article image", img="default"):
    img = IMG.get(n) if img == "default" else img
    return f"""<a class="post-card reveal" href="#" data-cat="{catkey}">
  {ph(n, title, img=img)}
  <span class="cat">{cat}</span>
  <h3>{title}</h3>
  <p>{text}</p>
  <span class="link">Read more →</span>
</a>"""


PIMG = {"Intention Journal": "journal", "90-Day Planner": "planner", "Vision Board Kit": "vision",
        "Word of the Month Hat": "hat", "GTKM Tote Bag": "tote", "Affirmation Cards": "cards",
        "Bookmarks &amp; Stickers Set": "bookmarks", "Desk Reminder": "desk", "Self-Care Gift Box": "gift"}


def product(n, name, price, why, tag="", cat=""):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    img = f'<img src="assets/generic/{PIMG[name]}.svg" alt="{name}" loading="lazy">' if name in PIMG else ""
    return f"""<div class="product-card reveal" data-cat="{cat}">
  <div class="ph ph--{n}" data-label="Product photo">{img}{t}</div>
  <h3>{name}</h3>
  <p class="why">{why}</p>
  <div class="row"><span class="price price--tbc">Price TBC</span><button class="btn" data-add="{name}" data-price="0">Add to Cart</button></div>
</div>"""


def resource(typ, title, text, access="Free download · email required"):
    return f"""<a class="resource reveal" href="#">
  <span class="type">{typ}</span>
  <h3>{title}</h3>
  <p>{text}</p>
  <span class="access">{access} →</span>
</a>"""


AREAS = [
    ("discover.html", "Discover Yourself", "Get to know the person you are becoming.", 1, "10_writing.png"),
    ("grow.html", "Grow With Intention", "Small, practical steps for meaningful change.", 2, "05_purpose_direction.png"),
    ("community.html", "Our Community", "Share, converse and learn together.", 3, "06_relationships.png"),
    ("learn.html", "Learn &amp; Explore", "Articles, interviews, books and guides.", 4, "04_personal_growth.png"),
    ("shop.html", "Tools for Your Journey", "Thoughtful products to walk with you.", 5, "08_books.png"),
    ("resources.html", "Free Resources", "Worksheets and guides to download.", 6, "11_resources.png"),
]

# ---------------- HOME ----------------
home = head("GTKM — Getting to Know Me Project", "Your journey starts with you. Discover who you are, understand what matters, find your direction and grow together.") + f"""
<section class="hero">
  <div class="wrap">
    <div class="hero-text">
      <span class="eyebrow">The Getting to Know Me Project</span>
      <h1>Your journey starts with <em>you.</em></h1>
      <p class="lead">Discover who you are. Understand what matters. Find your direction. Grow together.</p>
      <div class="btn-row">
        <a class="btn" href="#areas">Start Exploring →</a>
        <a class="btn btn--ghost" href="#story">Our Story</a>
      </div>
    </div>
    <div class="hero-media">{ph(1, "Notebook and pen — your journey starts with you", "ph--tall", "01_banner_hero.png")}</div>
  </div>
</section>

<section class="section" id="areas">
  <div class="wrap">
    <div class="center" style="margin-bottom:56px">
      <span class="eyebrow">Where would you like to begin?</span>
      <h2>Explore your journey</h2>
      <p class="lead">Six paths to a deeper connection with yourself and the world around you.</p>
    </div>
    <div class="grid grid-3">
      {''.join(f'''<a class="area-card reveal" href="{h}">{ph(n, t, img=im)}<div class="meta"><div><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p></div><span class="arrow">↗</span></div></a>''' for i, (h, t, d, n, im) in enumerate(AREAS))}
    </div>
  </div>
</section>

<section class="section section--burgundy word-band">
  <div class="wrap">
    <div>
      <span class="eyebrow">Word of the month</span>
      <p class="big">Intention.</p>
      <span class="phon">/ɪnˈtɛn.ʃən/ · noun</span>
    </div>
    <div>
      <blockquote>“A meaningful life begins with choosing what matters.”</blockquote>
      <p style="margin-top:18px;opacity:.85">This month, take a moment to reflect on what you want to welcome into your life — and what you are ready to leave behind.</p>
      <a class="link" href="community.html">Join the monthly challenge →</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div><span class="eyebrow">The GTKM Journal</span><h2>Notes for the journey</h2></div><a class="link" href="learn.html">View all articles →</a></div>
    <div class="grid grid-3">
      {post(4, "Self-Discovery", "The art of getting to know yourself", "Why self-knowledge is the quiet foundation of every meaningful change.", img="02_self_discovery.png")}
      {post(5, "Mindful Living", "Finding clarity in the quiet moments", "Simple practices to slow down and listen to what matters.", img="09_lake.png")}
      {post(2, "Personal Growth", "Small habits, meaningful change", "How tiny daily choices shape the person you are becoming.", img="07_mindful_living.png")}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="split reveal">
      {ph(6, "Writing in a worksheet", img="11_resources.png")}
      <div class="split-text">
        <span class="eyebrow">Free resource</span>
        <h2>Discover your core values.</h2>
        <p class="lead">A guided worksheet to help you name what truly matters — and start making decisions that feel like you.</p>
        <div class="btn-row"><a class="btn" href="resources.html">Download free →</a><a class="btn btn--ghost" href="resources.html">All resources</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--ivory" id="community">
  <div class="wrap grid grid-2" style="align-items:center">
    {ph(3, "A quiet moment of reflection", "ph--tall", "03_emotional_wellbeing.webp")}
    <div>
      <span class="eyebrow">Our Community · Question of the month</span>
      <h2>What does living with intention look like for you?</h2>
      <p class="lead">This is a space to share experiences, read other reflections and support each other. Tell us your answer — every story helps someone else on their journey.</p>
      <div class="btn-row"><a class="btn" href="community.html">Join the Conversation →</a></div>
      <p style="margin-top:28px;font-size:13px;color:var(--muted)">This month's challenge: <a class="link" href="community.html">30 days of gratitude →</a></p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><div><span class="eyebrow">Tools for your journey</span><h2>From the shop</h2></div><a class="link" href="shop.html">Explore products →</a></div>
    <div class="featured-product reveal">
      <div class="ph ph--3" data-label="Getting to Know Me Book"><img src="assets/generic/book.svg" alt="Getting to Know Me Book"><span class="tag" style="position:absolute;top:14px;left:14px;background:var(--ivory-light);color:var(--burgundy);font-size:10px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;padding:6px 10px">Bestseller</span></div>
      <div>
        <span class="eyebrow">The book</span>
        <h2>Getting to Know Me</h2>
        <p class="lead">The heart of the project: guided questions and reflections to discover who you are, what you value and where you want to go.</p>
        <p class="price price--tbc" style="font-size:22px">Price TBC</p>
        <div class="btn-row"><button class="btn" data-add="Getting to Know Me Book" data-price="0">Shop Now →</button><a class="btn btn--ghost" href="shop.html">Learn more</a></div>
      </div>
    </div>
    <div class="grid grid-3">
      {product(2, "Intention Journal", 28, "A daily space to write, reflect and track your growth.")}
      {product(4, "Affirmation Cards", 18, "52 gentle reminders to keep you close to yourself.")}
      {product(6, "Word of the Month Hat", 32, "Wear your intention. A new word every month.", "New")}
    </div>
  </div>
</section>

<section class="section section--ivory" id="story">
  <div class="wrap grid grid-2" style="align-items:center">
    {ph(5, "Our story", "ph--tall", "generic/story.svg")}
    <div>
      <span class="eyebrow">Our story</span>
      <h2>A project born from one simple question: who am I?</h2>
      <p class="lead">Getting to Know Me Project is a place to pause, reflect and grow — with tools, stories and a community that walks alongside you.</p>
      <div class="btn-row"><a class="btn btn--ghost" href="#">Read our story →</a></div>
    </div>
  </div>
</section>
""" + FOOT

# ---------------- DISCOVER ----------------
discover = head("Discover Yourself — GTKM", "Self-knowledge and personal discovery.") + page_hero("01", "Discover Yourself", "Get to know the person you are <em>becoming.</em>", "Identity, values, strengths, dreams and emotional intelligence — articles, exercises and reflection questions to understand yourself more deeply.") + f"""
<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Explore by topic</h2></div>
    {topics(["Personal identity", "Values &amp; beliefs", "Strengths &amp; growth areas", "Dreams &amp; aspirations", "Self-awareness", "Emotional intelligence", "Personal needs", "Life transitions", "Finding direction"])}
  </div>
</section>
<section class="section section--ivory">
  <div class="wrap">
    <div class="prompt-box reveal">
      <span class="eyebrow">Reflection of the week</span>
      <q>When do you feel most like yourself?</q>
      <form data-demo="Thank you for reflecting. Keep this answer close.">
        <textarea placeholder="Write your reflection (only you can see it)…" aria-label="Reflection"></textarea><br>
        <button class="btn" type="submit">Save my reflection</button>
      </form>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><div><span class="eyebrow">Read &amp; reflect</span><h2>Latest in Discover Yourself</h2></div></div>
    <div class="grid grid-3">
      {post(1, "Values", "How to find your core values in 5 questions", "A simple exercise to name what truly matters to you.")}
      {post(3, "Identity", "Who are you when no one is watching?", "Exploring the quiet parts of who we are.")}
      {post(6, "Life transitions", "Finding direction in seasons of change", "What to do when the old map no longer fits.")}
    </div>
  </div>
</section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="split reveal">{ph(4, "Writing in a worksheet", img="11_resources.png")}<div class="split-text"><span class="eyebrow">Related free resource</span><h2>Discover Your Core Values Worksheet</h2><p class="lead">Print it, fill it in, keep it close.</p><div class="btn-row"><a class="btn" href="resources.html">Download free →</a></div></div></div></div></section>
""" + FOOT

# ---------------- GROW ----------------
grow = head("Grow With Intention — GTKM", "Personal growth and practical tools.") + page_hero("02", "Grow With Intention", "Small steps. <em>Meaningful</em> change.", "Self-esteem, gratitude, habits, goals, boundaries and relationships — practical challenges and exercises you can bring into your everyday life.") + f"""
<section class="section">
  <div class="wrap">
    <div class="chips" data-target="#grow-posts">
      <button class="chip active" data-filter="all">All</button>
      <button class="chip" data-filter="confidence">Self-esteem &amp; confidence</button>
      <button class="chip" data-filter="gratitude">Gratitude</button>
      <button class="chip" data-filter="habits">Healthy habits</button>
      <button class="chip" data-filter="goals">Goals &amp; motivation</button>
      <button class="chip" data-filter="boundaries">Boundaries</button>
      <button class="chip" data-filter="relationships">Relationships</button>
      <button class="chip" data-filter="wellbeing">Emotional wellbeing</button>
    </div>
    <div class="grid grid-3" id="grow-posts">
      {post(2, "Confidence", "Building confidence from the inside out", "Why confidence is a practice, not a personality trait.", "confidence")}
      {post(4, "Gratitude", "The 30-day gratitude practice", "How a daily habit of noticing changes the way you see.", "gratitude")}
      {post(5, "Habits", "Designing a morning that feels like you", "Gentle routines that set the tone for your day.", "habits")}
      {post(1, "Goals", "Setting goals that actually fit your life", "Let your values lead your goals — not the other way around.", "goals")}
      {post(3, "Boundaries", "Saying no without guilt", "A kind guide to protecting your time and energy.", "boundaries")}
      {post(6, "Relationships", "Showing up fully for the people you love", "Presence, listening and honest connection.", "relationships")}
    </div>
  </div>
</section>
<section class="section section--burgundy">
  <div class="wrap grid grid-2" style="align-items:center">
    <div><span class="eyebrow">Practical challenge</span><h2>Live with intention for 7 days.</h2><p style="opacity:.85">One small action a day, designed to fit into real life. No pressure, just presence.</p><div class="btn-row"><a class="btn btn--light" href="community.html">Start the challenge →</a></div></div>
    <ol style="font-family:var(--serif);font-size:22px;line-height:1.9;margin:0">
      <li>Write one intention for the day</li><li>Notice three things you're grateful for</li><li>Move your body for 20 minutes</li><li>Say one honest no</li><li>Reach out to someone you love</li><li>Unplug for one hour</li><li>Reflect: what did you learn?</li>
    </ol>
  </div>
</section>
""" + FOOT

# ---------------- COMMUNITY ----------------
threads = [
    ("Question of the month", "What does living with intention look like for you?", "Started by GTKM · 3 days ago", 48),
    ("Personal story", "How journaling helped me through a big life change", "Guest post by Ana M. · 1 week ago", 21),
    ("Open question", "What's one boundary that changed your life?", "Started by Laura · 2 weeks ago", 35),
    ("Gratitude challenge", "Day 12: something small that made you smile", "Monthly challenge · today", 62),
]
community = head("Our Community — GTKM", "A space to share, converse and learn together.") + page_hero("03", "Our Community", "Good things grow <em>together.</em>", "Conversations, open questions, personal stories, guest articles and monthly challenges — a kind space to share experiences and support each other.") + f"""
<section class="section">
  <div class="wrap grid grid-2">
    <div>
      <div class="section-head"><h2>Conversations</h2></div>
      {''.join(f'<a class="thread" href="#"><div><span class="eyebrow" style="margin-bottom:6px">{e}</span><h3>{t}</h3><span class="meta">{m}</span></div><div class="count">{c}<small>replies</small></div></a>' for e, t, m, c in threads)}
      <div class="btn-row"><a class="btn btn--ghost" href="#">Start a conversation</a></div>
    </div>
    <div>
      <div class="challenge reveal">
        <span class="eyebrow">Monthly challenge</span>
        <h3>30 days of gratitude</h3>
        <p style="opacity:.85">Write one thing you're grateful for each day. Share it below if you wish.</p>
        <div class="days">{''.join(f'<span class="{"done" if i < 12 else ""}">{i+1}</span>' for i in range(30))}</div>
        <a class="btn btn--light" href="#">Join the challenge →</a>
      </div>
      <div class="prompt-box reveal" style="margin-top:32px">
        <span class="eyebrow">Share your story</span>
        <q>Have a story that could help someone?</q>
        <p style="color:var(--muted)">We welcome guest articles and personal stories.</p>
        <a class="link" href="#">Submit your story →</a>
      </div>
    </div>
  </div>
</section>
<section class="section section--ivory">
  <div class="wrap">
    <div class="section-head"><div><span class="eyebrow">From our readers</span><h2>Guest stories</h2></div></div>
    <div class="grid grid-3">
      {post(6, "Guest story", "Learning to start over at 40", "A reader shares how she rediscovered herself after a big change.")}
      {post(2, "Guest story", "The year I chose myself", "On boundaries, healing and gentle courage.")}
      {post(5, "Guest story", "What my grandmother taught me about gratitude", "Lessons that last a lifetime.")}
    </div>
  </div>
</section>
""" + FOOT

# ---------------- LEARN ----------------
learn = head("Learn & Explore — GTKM", "Articles, interviews, expert perspectives, books and guides.") + page_hero("04", "Learn &amp; Explore", "Curious minds grow <em>deeper.</em>", "Educational articles, interviews, expert perspectives, book recommendations, practical guides and videos — organized so you can easily find what you need.") + f"""
<section class="section">
  <div class="wrap">
    <div class="chips" data-target="#learn-posts">
      <button class="chip active" data-filter="all">All</button>
      <button class="chip" data-filter="article">Articles</button>
      <button class="chip" data-filter="interview">Interviews</button>
      <button class="chip" data-filter="guide">Guides</button>
      <button class="chip" data-filter="video">Videos</button>
    </div>
    <div class="grid grid-3" id="learn-posts">
      {post(3, "Interview", "A psychologist on self-compassion", "Expert perspective on being kinder to yourself.", "interview")}
      {post(1, "Guide", "How to start a reflection journal", "Everything you need to begin, step by step.", "guide")}
      {post(4, "Article", "The science of gratitude", "What research says about noticing the good.", "article")}
      {post(6, "Video", "5-minute grounding practice", "A short guided video for anxious days.", "video")}
      {post(2, "Article", "Understanding emotional intelligence", "The five skills that shape how we relate.", "article")}
      {post(5, "Guide", "Preparing for your annual checkup", "Questions and tips to make the most of it.", "guide")}
    </div>
  </div>
</section>
<section class="section section--ivory">
  <div class="wrap">
    <div class="section-head"><div><span class="eyebrow">On our bookshelf</span><h2>Book recommendations</h2></div></div>
    <div class="grid grid-3">
      <div class="book reveal">{ph(3, "Book cover", img="generic/cover1.svg")}<div><h3>Book title</h3><span class="by">Author name</span><p>A short note on why this book belongs on your journey.</p></div></div>
      <div class="book reveal">{ph(2, "Book cover", img="generic/cover2.svg")}<div><h3>Book title</h3><span class="by">Author name</span><p>A short note on why this book belongs on your journey.</p></div></div>
      <div class="book reveal">{ph(5, "Book cover", img="generic/cover3.svg")}<div><h3>Book title</h3><span class="by">Author name</span><p>A short note on why this book belongs on your journey.</p></div></div>
    </div>
  </div>
</section>
""" + FOOT

# ---------------- SHOP ----------------
shop = head("Tools for Your Journey | Shop — GTKM", "Thoughtful products to accompany your journey.") + page_hero("05", "Tools for Your Journey", "Thoughtful tools for your <em>journey.</em>", "Every product is designed to help you pause, reflect and grow — an extension of the GTKM mission.") + f"""
<section class="section">
  <div class="wrap">
    <div class="featured-product reveal">
      <div class="ph ph--3" data-label="Getting to Know Me Book"><img src="assets/generic/book.svg" alt="Getting to Know Me Book"></div>
      <div>
        <span class="eyebrow">Featured · The book</span>
        <h2>Getting to Know Me</h2>
        <p class="lead">Guided questions and reflections to discover who you are, what you value and where you want to go.</p>
        <p style="font-size:14px;color:var(--muted)"><strong style="color:var(--burgundy)">Why it matters:</strong> it's the foundation of the whole project — a companion for honest self-discovery.</p>
        <p class="price price--tbc" style="font-size:22px">Price TBC</p>
        <div class="btn-row"><button class="btn" data-add="Getting to Know Me Book" data-price="0">Add to Cart</button></div>
      </div>
    </div>
    <div class="chips" data-target="#products">
      <button class="chip active" data-filter="all">All</button>
      <button class="chip" data-filter="paper">Journals &amp; planners</button>
      <button class="chip" data-filter="cards">Cards &amp; stationery</button>
      <button class="chip" data-filter="wear">Hats &amp; totes</button>
      <button class="chip" data-filter="gifts">Gifts</button>
    </div>
    <div class="grid grid-3" id="products">
      {product(2, "Intention Journal", 28, "A daily space to write, reflect and track your growth.", "", "paper")}
      {product(4, "90-Day Planner", 32, "Plan your goals with your values at the center.", "", "paper")}
      {product(1, "Vision Board Kit", 26, "Everything you need to picture the life you want.", "", "paper")}
      {product(6, "Word of the Month Hat", 32, "Wear your intention. A new word every month.", "New", "wear")}
      {product(5, "GTKM Tote Bag", 22, "Carry a gentle reminder wherever you go.", "", "wear")}
      {product(4, "Affirmation Cards", 18, "52 gentle reminders to keep you close to yourself.", "", "cards")}
      {product(2, "Bookmarks &amp; Stickers Set", 10, "Little words of encouragement for every page.", "", "cards")}
      {product(3, "Desk Reminder", 16, "A daily intention, right where you work.", "", "cards")}
      {product(6, "Self-Care Gift Box", 58, "A curated box to gift reflection and care.", "Gift", "gifts")}
    </div>
  </div>
</section>
<section class="section section--ivory center">
  <div class="wrap">
    <span class="eyebrow">Secure checkout</span>
    <h2>Shop with confidence.</h2>
    <p class="lead">Secure payment with PayPal · Order confirmation by email · Easy returns.</p>
  </div>
</section>
""" + FOOT

# ---------------- RESOURCES ----------------
res = [
    ("Health", "Questions to Ask at Your Annual Doctor Checkup", "Walk in prepared and walk out informed."),
    ("Health", "How to Prepare for a Doctor's Appointment", "A simple checklist to feel calm and ready."),
    ("Challenge", "The Power of Gratitude: 30-Day Challenge", "One reflection a day for a month."),
    ("Worksheet", "Discover Your Core Values Worksheet", "Name what matters most to you."),
    ("Guide", "Create Your Personal Vision Board", "Step by step, from dream to picture."),
    ("Planner", "90-Day Personal Growth Plan", "Turn intentions into gentle, steady action."),
    ("Guide", "Reconnecting With Yourself", "Practices for when you feel far from you."),
    ("Prompts", "Self-Reflection Questions", "Questions to go deeper, one page at a time."),
    ("Worksheet", "Personal Goal-Setting Worksheets", "Goals that fit your life and values."),
]
resources = head("Free Resources — GTKM", "A library of free downloadable worksheets and guides.") + page_hero("06", "Free Resources", "A free library for your <em>journey.</em>", "Printable worksheets, guides and challenges. Download them for free — some just ask for your email so we can stay in touch.") + f"""
<section class="section">
  <div class="wrap">
    <div class="grid grid-3">
      {''.join(resource(t, ti, d, "Free download" if i % 3 == 1 else "Free download · email required") for i, (t, ti, d) in enumerate(res))}
    </div>
  </div>
</section>
<section class="section section--burgundy center">
  <div class="wrap">
    <span class="eyebrow">Get them all</span>
    <h2>Join and unlock the full library.</h2>
    <p style="opacity:.85;max-width:560px;margin-inline:auto">Subscribe once and get every new resource as soon as it's published.</p>
    <form class="nl-form" data-demo="You're in. Check your inbox." style="margin-top:28px">
      <input type="email" placeholder="Your email address" required aria-label="Email">
      <button class="btn" type="submit" style="background:var(--charcoal);border-color:var(--charcoal)">Get access</button>
    </form>
  </div>
</section>
""" + FOOT

for name, html in {
    "index.html": home, "discover.html": discover, "grow.html": grow, "community.html": community,
    "learn.html": learn, "shop.html": shop, "resources.html": resources,
}.items():
    (OUT / name).write_text(html, encoding="utf-8")
print("ok")

# 🎌 AniWorld — সম্পূর্ণ প্রজেক্ট ডিটেইলস

এই ডকুমেন্টে আপনার অ্যানিমে সাইট বানাতে কোন ফাইলে কী কী টেকনোলজি, ভাষা, লাইব্রেরি ব্যবহার হয়েছে তার **A-Z সব ডিটেইলস** দেওয়া হলো।

---

## 📁 প্রজেক্ট স্ট্রাকচার (৪টি ফাইল)

```
anime-site/
├── index.html      ← ওয়েবসাইটের মূল পেজ (HTML)
├── style.css       ← পুরো ডিজাইন ও থিম (CSS)
├── app.js          ← ফ্রন্টএন্ড লজিক (JavaScript)
└── server.py       ← ব্যাকএন্ড সার্ভার/বট (Python)
```

---

## 📄 ফাইল ১: `index.html` — ওয়েবসাইটের কঙ্কাল

| বিষয় | ডিটেইলস |
|---|---|
| **ভাষা** | HTML5 |
| **সাইজ** | ~7 KB, 177 লাইন |

### এই ফাইলে যা যা আছে:

| সেকশন | HTML Element | কী কাজ করে |
|---|---|---|
| **Navbar** | `<nav>`, `<input>`, `<button>` | উপরের মেনু বার + সার্চ বক্স |
| **Hero Section** | `<section class="hero">` | হোমপেজের বড় ব্যানার — ট্রেন্ডিং অ্যানিমে দেখায় |
| **Search Results** | `<section id="searchSection">` | সার্চ করলে রেজাল্ট দেখায় |
| **Trending Grid** | `<div id="trendingGrid">` | 🔥 ট্রেন্ডিং অ্যানিমে কার্ড গ্রিড |
| **Latest Grid** | `<div id="latestGrid">` | 🆕 লেটেস্ট এপিসোড কার্ড গ্রিড |
| **Top Rated Grid** | `<div id="topRatedGrid">` | ⭐ টপ রেটেড অ্যানিমে কার্ড গ্রিড |
| **Watch Modal** | `<div class="modal-overlay">` | অ্যানিমেতে ক্লিক করলে পপআপ প্লেয়ার খোলে |
| **Video Player** | `<iframe id="videoFrame">` | ভিডিও স্ট্রিম প্লে করে (iframe) |
| **Episode List** | `<div id="episodeList">` | এপিসোড বাটনগুলো দেখায় |
| **Footer** | `<footer>` | নিচের তথ্য সেকশন |
| **Back to Top** | `<button id="backTop">` | উপরে যাওয়ার বাটন |

### বাহ্যিক রিসোর্স:
| রিসোর্স | কেন ব্যবহার হয়েছে |
|---|---|
| **Google Fonts (Outfit)** | সুন্দর, মডার্ন টাইপোগ্রাফি — ডিফল্ট ফন্টের বদলে প্রিমিয়াম লুক দেয় |

---

## 🎨 ফাইল ২: `style.css` — পুরো ডিজাইন

| বিষয় | ডিটেইলস |
|---|---|
| **ভাষা** | CSS3 (Vanilla CSS) |
| **সাইজ** | ~17 KB |

### এই ফাইলে যেসব CSS টেকনিক ব্যবহার হয়েছে:

| টেকনিক | কোথায় ব্যবহার হয়েছে | কী কাজ করে |
|---|---|---|
| **CSS Variables (Custom Properties)** | `:root { --primary, --bg-dark... }` | পুরো সাইটের রং একটি জায়গা থেকে কন্ট্রোল করা |
| **Dark Theme** | `background: var(--bg-dark)` | সম্পূর্ণ ডার্ক মোড ডিজাইন |
| **CSS Grid** | `.anime-grid { display: grid }` | অ্যানিমে কার্ডগুলো সুন্দর গ্রিড লেআউটে সাজানো |
| **Flexbox** | `.navbar { display: flex }` | Navbar, বাটন, কার্ড ইনার লেআউট |
| **Glassmorphism** | `backdrop-filter: blur()` | কাচের মতো ঝাপসা ইফেক্ট (মডার্ন UI লুক) |
| **Gradient** | `linear-gradient()` | হিরো সেকশনের ব্যাকগ্রাউন্ড, বাটন, ওভারলে |
| **Box Shadow** | `box-shadow: 0 8px 32px...` | কার্ড, মডালে ছায়া ইফেক্ট — 3D ফিল |
| **Hover Animations** | `transform: translateY(-8px)` | কার্ডে মাউস রাখলে উপরে ওঠে |
| **Transitions** | `transition: all 0.3s ease` | সব অ্যানিমেশন স্মুথ করে |
| **Keyframe Animations** | `@keyframes skeleton-pulse` | লোডিং স্কেলেটন পালস ইফেক্ট |
| **Media Queries** | `@media (max-width: 768px)` | মোবাইল/ট্যাবলেটে রেসপন্সিভ ডিজাইন |
| **Overflow Scroll** | `.episode-list { overflow-y: auto }` | এপিসোড লিস্টে স্ক্রল |
| **Position Sticky** | `.navbar { position: sticky }` | স্ক্রল করলেও Navbar উপরে থাকে |
| **Z-Index Layering** | `z-index: 1000` | মডাল, navbar সবার উপরে দেখায় |

---

## ⚡ ফাইল ৩: `app.js` — ফ্রন্টএন্ড লজিক (মস্তিষ্ক)

| বিষয় | ডিটেইলস |
|---|---|
| **ভাষা** | JavaScript (ES6+, Vanilla — কোনো ফ্রেমওয়ার্ক নেই) |
| **সাইজ** | ~13 KB |

### এই ফাইলে যেসব JavaScript ফিচার ব্যবহার হয়েছে:

| ফিচার/টেকনিক | কোথায় | কী কাজ করে |
|---|---|---|
| **Fetch API** | `fetch(API_BASE + '/api/recent')` | ব্যাকএন্ড সার্ভারে HTTP রিকোয়েস্ট পাঠায় এবং JSON ডাটা নিয়ে আসে |
| **Async/Await** | `async function loadHero()` | API কল গুলো অ্যাসিঙ্ক্রোনাসভাবে হ্যান্ডেল করে (পেজ জ্যাম হয় না) |
| **DOM Manipulation** | `document.getElementById()`, `createElement()` | HTML এলিমেন্ট তৈরি, পরিবর্তন ও আপডেট করে |
| **Event Listeners** | `addEventListener('click')` | বাটনে ক্লিক, সার্চে টাইপ, স্ক্রল — সব ইভেন্ট ধরে |
| **Template Literals** | `` `<div>${title}</div>` `` | ডায়নামিকভাবে HTML তৈরি করে |
| **Optional Chaining** | `anime.images?.jpg?.large_image_url` | ডাটা না থাকলে এরর না দিয়ে সেফলি হ্যান্ডেল করে |
| **Array Methods** | `.forEach()`, `.find()` | অ্যানিমে লিস্ট লুপ করে কার্ড বানায় |
| **setInterval** | `setInterval(nextHero, 8000)` | প্রতি ৮ সেকেন্ডে হিরো ব্যানার অটো-চেঞ্জ করে |
| **Scroll Events** | `window.addEventListener('scroll')` | স্ক্রল করলে Navbar স্টাইল চেঞ্জ + Back-to-Top বাটন দেখায় |
| **Iframe Control** | `videoFrame.src = embedUrl` | ভিডিও প্লেয়ারে এমবেড URL সেট করে স্ট্রিম শুরু করে |

### app.js এর মূল ফাংশনগুলো:

| ফাংশন | কী করে |
|---|---|
| `loadHero()` | হোমপেজের বড় ব্যানারে ট্রেন্ডিং অ্যানিমে লোড করে |
| `setHero(anime)` | হিরো সেকশনে একটি নির্দিষ্ট অ্যানিমের ডাটা সেট করে |
| `loadTrending()` | ট্রেন্ডিং গ্রিডে অ্যানিমে কার্ড লোড করে |
| `loadLatest()` | লেটেস্ট এপিসোড গ্রিডে কার্ড লোড করে |
| `loadTopRated()` | টপ রেটেড গ্রিডে কার্ড লোড করে |
| `fetchSearchResults()` | সার্চ বক্সে টাইপ করলে রেজাল্ট দেখায় |
| `createCard(anime)` | প্রতিটি অ্যানিমের জন্য কার্ড HTML তৈরি করে |
| `openModal(anime)` | অ্যানিমেতে ক্লিক করলে ভিডিও প্লেয়ার মডাল খোলে |
| `loadEpisodes(anime)` | Anikoto API থেকে এপিসোড লিস্ট নিয়ে এসে বাটন বানায় |
| `playEpisode(ep, num)` | এপিসোড বাটনে ক্লিক করলে ভিডিও স্ট্রিম শুরু করে |
| `showVideo(url)` | iframe-এ embed URL বসিয়ে ভিডিও দেখায় |

---

## 🐍 ফাইল ৪: `server.py` — ব্যাকএন্ড সার্ভার/বট

| বিষয় | ডিটেইলস |
|---|---|
| **ভাষা** | Python 3 |
| **সাইজ** | ~3 KB, 82 লাইন |

### এই ফাইলে যেসব লাইব্রেরি ও টেকনিক ব্যবহার হয়েছে:

| লাইব্রেরি/টেকনিক | কী কাজ করে |
|---|---|
| **Flask** | লোকাল ওয়েব সার্ভার চালায় (`localhost:3000`), API রাউটিং করে |
| **Flask-CORS** | ব্রাউজার ↔ সার্ভার CORS সিকিউরিটি পারমিশন দেয় |
| **Requests** | Python থেকে `anikotoapi.site`-এ HTTP রিকোয়েস্ট পাঠায় |
| **send_from_directory** | HTML, CSS, JS ফাইলগুলো ব্রাউজারে সার্ভ করে |
| **In-Memory Cache** | ৫ মিনিটের জন্য ডাটা মেমোরিতে জমিয়ে রাখে (API লিমিট থেকে বাঁচতে) |
| **Blocked Words Filter** | নির্দিষ্ট অ্যানিমে (যেমন nakamura) ফিল্টার করে বাদ দেয় |

### server.py এর API রাউটগুলো:

| রাউট | কী করে |
|---|---|
| `GET /` | `index.html` সার্ভ করে (হোমপেজ) |
| `GET /api/recent?page=1&per_page=12` | Anikoto থেকে রিসেন্ট অ্যানিমে লিস্ট নিয়ে আসে |
| `GET /api/series/<id>` | নির্দিষ্ট অ্যানিমের এপিসোড + embed URL নিয়ে আসে |
| `GET /api/search?q=naruto` | অ্যানিমে সার্চ করে |

---

## 🔄 সম্পূর্ণ ডাটা ফ্লো (শুরু থেকে শেষ)

```
ইউজার ব্রাউজারে localhost:3000 ওপেন করে
         │
         ▼
   Flask সার্ভার index.html + style.css + app.js পাঠায়
         │
         ▼
   app.js লোড হয়ে ব্যাকএন্ডে রিকোয়েস্ট পাঠায়
   (fetch → localhost:3000/api/recent)
         │
         ▼
   server.py সেই রিকোয়েস্ট পায় এবং
   Anikoto API-তে (anikotoapi.site) ফরওয়ার্ড করে
         │
         ▼
   Anikoto API → JSON ডাটা রিটার্ন করে
   (অ্যানিমে title, poster, id, episodes, embed_url)
         │
         ▼
   server.py → ব্লক্ড অ্যানিমে ফিল্টার করে
   → ক্যাশে জমায় → ব্রাউজারে JSON পাঠায়
         │
         ▼
   app.js → JSON থেকে কার্ড বানায় → পেজে দেখায়
         │
         ▼
   ইউজার অ্যানিমেতে ক্লিক করলে → মডাল খোলে
   → /api/series/<id> থেকে এপিসোড লোড করে
         │
         ▼
   ইউজার এপিসোডে ক্লিক করলে → embed_url নেয়
   → iframe.src = embed_url সেট করে
   → ভিডিও সরাসরি Anikoto-র সার্ভার থেকে স্ট্রিম হয়
```

---

## 📦 ডিপেন্ডেন্সি সামারি (কী কী ইনস্টল লাগে)

| প্যাকেজ | ইনস্টল কমান্ড | কেন লাগে |
|---|---|---|
| Python 3 | আলাদাভাবে ইনস্টল | সার্ভার চালাতে |
| Flask | `pip install flask` | ওয়েব সার্ভার ফ্রেমওয়ার্ক |
| Flask-CORS | `pip install flask-cors` | CORS পারমিশন |
| Requests | `pip install requests` | API কল করতে |
| BeautifulSoup4 | `pip install beautifulsoup4` | ভবিষ্যতে HTML স্ক্র্যাপিংয়ের জন্য |

> **ওয়ান-লাইন ইনস্টল:** `pip install flask flask-cors requests beautifulsoup4`

---

## 🏃 কীভাবে চালাবেন

```bash
# ১. প্রজেক্ট ফোল্ডারে যান
cd anime-site

# ২. ডিপেন্ডেন্সি ইনস্টল
pip install flask flask-cors requests beautifulsoup4

# ৩. সার্ভার চালু
python server.py

# ৪. ব্রাউজারে যান
# http://localhoast:3000
```

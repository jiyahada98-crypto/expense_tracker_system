# ગુજરાતી ફૂડવિવા (Gujarati FoodViva) — Recipe Website

અસલ ગુજરાતી સ્વાદ અને રસોઈની કળા — a complete, working Gujarati recipe website
(HTML + CSS + JavaScript). No server or internet needed: every page, style,
script and photo is inside the package.

## How to open

**Option 1 — directly (offline):** Unzip `gujarati-foodviva.zip`, open the
`gujarati-foodviva` folder and double-click **`index.html`**. Done — the whole
site works in your browser.

**Option 2 — XAMPP:** Copy the `gujarati-foodviva` folder into
`C:\xampp\htdocs\`, start Apache in the XAMPP control panel, then open
`http://localhost/gujarati-foodviva/` in your browser.

## Pages — 43 total

| Page | Count |
|---|---|
| Home (`index.html`) — hero + 12 popular recipes (4 per row) + search/favourites results | 1 |
| Category pages (breakfast, paneer, curries, sweets, thali, dal-kadhi, pickles-chutneys) | 7 |
| Recipe detail pages (`recipes/*.html`) | 33 |
| About (`about.html`) + Contact (`contact.html`) | 2 |
| **Total** | **43** |

## Recipes by category (33)


### નાસ્તો (Breakfast) — 8
- અમદાવાદી ખમણ ઢોકળા (Amdavadi Khaman Dhokla) — `recipes/khaman-dhokla.html`
- મેથીના ગોટા (Methi Na Gota) — `recipes/methi-na-gota.html`
- પાતરા (ગુજરાતી સ્પેશિયલ) (Patra (Gujarati Special)) — `recipes/patra.html`
- ખંડવી (પાતળી & સોફ્ટ) (Khandvi (Thin & Soft)) — `recipes/khandvi.html`
- મેથીના થેપલા (Methi Thepla) — `recipes/methi-thepla.html`
- ફાફડા (Fafda) — `recipes/fafda.html`
- હાંડવો (Handvo) — `recipes/handvo.html`
- દૂધીના મુઠિયા (Dudhi Muthiya) — `recipes/dudhi-muthiya.html`

### પનીર વાનગીઓ (Paneer Recipes) — 7
- શાહી કાજુ પનીર મસાલા (Shahi Kaju Paneer Masala) — `recipes/shahi-kaju-paneer.html`
- પનીર ટીક્કા મસાલા (Paneer Tikka Masala) — `recipes/paneer-tikka-masala.html`
- ટેસ્ટી પનીર ભુરજી (Paneer Bhurji) — `recipes/paneer-bhurji.html`
- પનીર પરાઠા (Paneer Paratha) — `recipes/paneer-paratha.html`
- પનીર પકોડા (Paneer Pakoda) — `recipes/paneer-pakoda.html`
- પનીર પુલાવ (Paneer Pulao) — `recipes/paneer-pulao.html`
- પાલક પનીર (Palak Paneer) — `recipes/palak-paneer.html`

### શાક & કરી (Curries & Sabji) — 4
- ઉંધિયું (Undhiyu) — `recipes/undhiyu.html`
- સેવ ટામેટાનું શાક (Sev Tameta Nu Shaak) — `recipes/sev-tameta.html`
- રીંગણ બટાકાનું શાક (Ringan Bataka Nu Shaak) — `recipes/ringan-bataka.html`
- ભીંડાનું શાક (Bhinda Nu Shaak) — `recipes/bhinda-nu-shaak.html`

### મીઠાઈઓ (Sweets) — 4
- જલેબી (Jalebi) — `recipes/jalebi.html`
- મોહનથાળ (Mohanthal) — `recipes/mohanthal.html`
- શ્રીખંડ (Shrikhand) — `recipes/shrikhand.html`
- બાસુંદી (Basundi) — `recipes/basundi.html`

### ગુજરાતી થાળી (Gujarati Thali) — 4
- ગુજરાતી વઘારેલો રોટલો (Vagharelo Rotlo) — `recipes/vagharelo-rotlo.html`
- ગુજરાતી થાળી (Gujarati Thali) — `recipes/gujarati-thali.html`
- બાજરીનો રોટલો (Bajri No Rotlo) — `recipes/bajri-no-rotlo.html`
- વઘારેલી ખીચડી (Vaghareli Khichdi) — `recipes/vaghareli-khichdi.html`

### દાળ & કઢી (Dal & Kadhi) — 3
- ગુજરાતી દાળ-ઢોકળી (Gujarati Dal Dhokli) — `recipes/dal-dhokli.html`
- ગુજરાતી દાળ (Gujarati Dal) — `recipes/gujarati-dal.html`
- ગુજરાતી કઢી (Gujarati Kadhi) — `recipes/gujarati-kadhi.html`

### અથાણાં & ચટણી (Pickles & Chutneys) — 3
- કેરીનું અથાણું (Keri Nu Athanu (Mango Pickle)) — `recipes/keri-nu-athanu.html`
- લીંબુનું અથાણું (Limbu Nu Athanu (Lemon Pickle)) — `recipes/limbu-nu-athanu.html`
- લીલી ચટણી (Hari Chutney (Green Chutney)) — `recipes/hari-chutney.html`

## Features

- Common ocean-blue navigation menu on **every** page, with active-page highlight
- Header search that really searches all 33 recipes — Gujarati or English
  (try `ઢોકળા`, `paneer`, `મીઠાઈ`), live as you type on the home page
- Every recipe: photo, rating, prep/cook/total time, ingredients in Gujarati
  with English names, step-by-step method, and a special tip
- **Servings scaler** — press + / − and ingredient quantities recalculate
  (with ¼ ½ ¾ fractions)
- **Favourites** — heart button on cards and recipe pages, saved in the
  browser (localStorage); view them via the ♡ icon in the header
- Print button on every recipe (clean print layout)
- Contact form with validation and success message (no backend — nothing is sent)
- Fully responsive: 4 cards per row on desktop, 3 / 2 / 1 on smaller screens
- Design: soft cyan `#E0F7FA` background, ocean blue `#006699`–`#0B4F6C`,
  saffron/terracotta highlights, Gujarati typography with English subtitles

## Project structure

```
gujarati-foodviva/
├── index.html            Home page
├── breakfast.html        Category pages (7)
├── paneer.html  curries.html  sweets.html  thali.html
├── dal-kadhi.html  pickles-chutneys.html
├── about.html  contact.html
├── recipes/              33 recipe detail pages
├── images/               33 dish photos (local, works offline)
├── style.css             One shared stylesheet
├── script.js             Search, favourites, servings scaler, contact form
└── source/               recipes_data.py + build.py (edit data, re-run to regenerate)
```

To change a recipe, edit `source/recipes_data.py` and run
`python3 source/build.py` — all 43 pages regenerate consistently.

## Image credits

Dish photos were found with image search and downloaded into `images/`
(resized to 800×600). Source pages:

- બાજરીનો રોટલો (Bajri No Rotlo): https://www.jcookingodyssey.com/bajri-na-rotlakem-cho-seriesgujarati/
- બાસુંદી (Basundi): https://pathareprabhu.org/parbhi-kitchen/
- ભીંડાનું શાક (Bhinda Nu Shaak): https://indiancookingrecipes.com/easy-veg-recipes-indian/
- ગુજરાતી દાળ-ઢોકળી (Gujarati Dal Dhokli): https://hard-wired.astralis.gg/en/dal-dhokli-recipe-gujarati-comfort-food/
- દૂધીના મુઠિયા (Dudhi Muthiya): https://www.jcookingodyssey.com/all-recipes/page/8/
- ફાફડા (Fafda): https://gujaratifoodrecipes.in/fafda-recipe/
- ગુજરાતી દાળ (Gujarati Dal): https://gujaratifoodrecipes.in/category/dinner/
- ગુજરાતી કઢી (Gujarati Kadhi): https://gujaratifoodrecipes.in/gujarati-kadhi-recipe/
- ગુજરાતી થાળી (Gujarati Thali): https://www.driverindiatour.com/blog-details/gujarat-famous-food
- હાંડવો (Handvo): https://binjalsvegkitchen.com/gujarati-handvo/
- લીલી ચટણી (Hari Chutney (Green Chutney)): https://natureetscience.com/health/other/health-tips-eat-coriander-chutney-daily-top-benefits-and-easy-ways-to-include-it-in-your-diet/ar-AA21p6qD
- જલેબી (Jalebi): https://kids.kiddle.co/Image:Jalebi_-_Served_in_a_Plate.JPG
- કેરીનું અથાણું (Keri Nu Athanu (Mango Pickle)): https://www.shutterstock.com/image-photo/2320487519
- અમદાવાદી ખમણ ઢોકળા (Amdavadi Khaman Dhokla): https://notsoordinaryrecipes.com/recipes/gujarati-steamed-chickpea-cake-khaman-dhokla/
- ખંડવી (પાતળી & સોફ્ટ) (Khandvi (Thin & Soft)): https://notsoordinaryrecipes.com/recipes/gujarati-yogurt-and-gram-flour-rolls-khandvi/
- લીંબુનું અથાણું (Limbu Nu Athanu (Lemon Pickle)): https://aurokalakriti.com/p/gopinathpur-cuttack
- મેથીના ગોટા (Methi Na Gota): https://binjalsvegkitchen.com/methi-na-gota-dakor-na-gota/
- મેથીના થેપલા (Methi Thepla): https://www.pinvibe.com/media/628181848057065592
- મોહનથાળ (Mohanthal): https://recipetrending.com/traditional-gujarati-mohanthal-recipe
- પાલક પનીર (Palak Paneer): https://homeplatedelights.com/meals-with-spinach/
- ટેસ્ટી પનીર ભુરજી (Paneer Bhurji): https://tynzo.in/
- પનીર પકોડા (Paneer Pakoda): https://pipingpotcurry.com/easy-paneer-pakora/
- પનીર પરાઠા (Paneer Paratha): https://www.foodreciper.com/blog/how-to-make-paneer-at-home
- પનીર પુલાવ (Paneer Pulao): https://pipingpotcurry.com/indian-paneer-recipes/comment-page-1/
- પનીર ટીક્કા મસાલા (Paneer Tikka Masala): https://www.butterchickenco.com.au/our-products
- પાતરા (ગુજરાતી સ્પેશિયલ) (Patra (Gujarati Special)): https://www.swastya.ai/recipes/healthy-patra
- રીંગણ બટાકાનું શાક (Ringan Bataka Nu Shaak): https://www.jcookingodyssey.com/all-recipes/
- સેવ ટામેટાનું શાક (Sev Tameta Nu Shaak): https://www.foodreciper.com/recipes/fafda-with-jalebi
- શાહી કાજુ પનીર મસાલા (Shahi Kaju Paneer Masala): https://quikboys.com/dine-in/f5cc052f-38b6-4680-8e92-0bf32392b7ef?date=2026-07-24&guests=2&time=19:30
- શ્રીખંડ (Shrikhand): https://www.myindianproducts.com/travel/Gujarat/food
- ઉંધિયું (Undhiyu): https://www.bestofahmedabad.in/blog/best-food-in-ahmedabad-famous-gujarati-foods
- વઘારેલી ખીચડી (Vaghareli Khichdi): https://gujaratifoodrecipes.in/vaghareli-khichdi-recipe/
- ગુજરાતી વઘારેલો રોટલો (Vagharelo Rotlo): https://gujaratifoodrecipes.in/vagharelo-rotlo-recipe/

Photos belong to their respective owners and are included for this student
project's educational use; replace them with your own photos before any
commercial/public use.

## Tested

- Exactly 43 HTML pages; every internal link/image/script resolves (crawled)
- Navigation present on every page; home shows the 12 specified recipes in order
- Search (English + Gujarati), favourites (localStorage), servings scaler and
  contact-form validation tested in jsdom — no JavaScript errors
- ZIP extracted fresh and all checks re-run on the extracted copy

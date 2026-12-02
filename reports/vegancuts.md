# Vegancuts — Analysis
Date: 2026-12-02 | URL: https://vegancuts.com | Type: marketplace (US; subscription boxes plus a la carte shop)

Basis: 8 crawled pages (home, 3 collections, 3 products, blog index). No sitemap.xml saved. Anything not in the data is marked "Not observed".

## Summary
- Subscription-box business first, not a full marketplace: monthly Snack, Beauty and Combo boxes, gifts and specialty boxes.
- Strong brand-partner and animal-sanctuary story, plus "Member of PETA Business Friends".
- Weakest technical SEO of the Shopify sites: empty H1s on collections, most images without alt text, thin meta descriptions.
- Relevant to us as a model for curation, brand partnerships and affiliate programme, not for catalogue breadth.

## Structure
- Nav (https://vegancuts.com/): Build a Box · Subscriptions (Snack, Beauty, Combo) · SHOP (Holiday Collection, Peak Performance, Specialty Boxes, Protein 600, Cheese Boards, Chocolate Boxes) · Gifts (Gift Cards, Gift Subscriptions) · Blog · More (Sanctuary Donations, Corporate Team Boxes, Brand Partners).
- URL patterns: `/collections/<slug>`, `/products/<slug>`, `/blogs/<n>`. Seen at https://vegancuts.com/collections/holiday-boxes and https://vegancuts.com/products/vegancuts-protein-600-box. The blog lives at `/blogs/1`.
- Notes: the same product is reachable at a collection-scoped URL, but its canonical points to the clean `/products/` URL (https://vegancuts.com/products/vegancuts-protein-600-box). This is handled correctly.

## What works well
| Finding | Evidence (URL) | Fact/Opinion | Confidence |
|---|---|---|---|
| Curation story: experts "review and select products we can stand behind" | https://vegancuts.com/ (meta) | Fact (claim shown) | Medium |
| Brand-partner programme and Affiliate Program links in the footer/nav | https://vegancuts.com/ | Fact | High |
| Giving-back messaging: sanctuary donations with each box | https://vegancuts.com/ | Fact | High |
| Member of PETA Business Friends shown | https://vegancuts.com/ | Fact | Medium |
| Canonical tags consolidate collection-scoped product URLs | https://vegancuts.com/collections/specialty-vegan-boxes-a-la-carte/products/vegancuts-protein-600-box | Fact | High |
| Product schema on all 3 products; CollectionPage schema on collections | meta.json | Fact | High |
| Filters seen: Category, Price, Brand; Sort present | https://vegancuts.com/collections/snack-box | Fact | Medium |
| "Real Reviews" section on home | https://vegancuts.com/ | Fact | Medium |

## What is weak or wrong
| Finding | Evidence (URL) | Fact/Opinion | Confidence |
|---|---|---|---|
| Collections have no H1 | https://vegancuts.com/collections/holiday-boxes, https://vegancuts.com/collections/snack-box | Fact | High |
| Meta description missing on 2 of 3 collections and on the blog | same pages and https://vegancuts.com/blogs/1 | Fact | High |
| Most images lack alt text (home 26 of 29; collections 13-31 of the same count) | meta.json | Fact | High |
| Home H2 begins with decorative dashes ("--------The Peak Performance Box...") | https://vegancuts.com/ | Fact | High |
| Generic utility headings ("Currency", "Check Your Entries") are the only H2s on inner pages | collections, products | Fact | High |
| Small catalogue; collections sell boxes, so little product-level discovery | https://vegancuts.com/collections/specialty-vegan-boxes-a-la-carte | Opinion | Medium |
| Two of the sampled "products" are non-products (gift card, collection duplicate), so the sample is less representative | meta.json | Fact | High |

## Trust and vegan verification
- Fact: curation claim ("meticulously assess ingredients, test items") and PETA Business Friends membership badge.
- Not observed: per-product certification, a published vetting checklist, affiliate disclosure text.
- Confidence: Medium.

## SEO observations
- Titles: "<Name> – Vegancuts" or just the product name. Home meta description is long and brand-led.
- Schema: Product on products, CollectionPage on collections, none on home and blog.
- Blog: present at /blogs/1, but only the index was sampled. Content depth and product links: Not observed.

## Monetization observations
- Subscriptions, one-off boxes, gifts, corporate boxes, gift cards.
- Affiliate Program and Brand Partners pages (programme terms not crawled).
- Sponsored labels: Not observed.

## Gaps we can exploit
1. Product-level discovery across many brands; they sell mostly curated boxes.
2. Clear on-page proof of how products are chosen and verified.
3. Technical hygiene: H1s, alt text and meta descriptions on every list page.
4. Gift and "build your own" flows adapted for Indian brands.

## Not observed / needs manual check
- Affiliate and Brand Partner terms, pricing of boxes, mobile layout.
- Open https://vegancuts.com/pages/about-us and the Brand Partners page to confirm the partnership model.

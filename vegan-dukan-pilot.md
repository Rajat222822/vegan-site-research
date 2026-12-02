# Vegan Dukan — Pilot Analysis (PARTIAL)
Date: 2026-12-03 | URL: https://vegandukan.com | Type: marketplace (India)

**Scope warning:** This pilot is based on ONE fetched page only: `/collections/best-selling-products?page=31`. That page includes the full site header, navigation and footer, so structure and nav findings are reasonably solid. Homepage, product pages, sitemap, schema markup, page speed and mobile were NOT observed. Run `crawl.py` and the analyst agent for the full report.

## Summary
Vegan Dukan is a Shopify store that sells directly (own cart, shipping, subscriptions), unlike our redirect model. It is strong on food (dairy-free, mock meat, chocolates, supplements) and thin on fashion and accessories. Its navigation is detailed but has messy URL slugs and leaked tracking/preview parameters. Vegan verification is claimed but not explained on the page observed.

## Structure
- Platform: Shopify (observed from cdn/shop asset paths and Shopify meta tags).
- Top nav (11 items): Dairy-Free (Curd, Tofu, Ghee, Milk, Milk Concentrates, Cheese, Butter, Whitener/Creamer, Premixes, Tofu Guys & Subscription), Mock-Meat (Frozen / Non-Frozen), Chocolates & Snacks (chocolate brands listed in the menu), Grocery, Protein & Supplements (Protein, Supplements, Protein bars, Hemp), T-shirts (4 collections), Personal Care, Home Care, Pet Care, Tofu & Curd Subscription.
- URL pattern: `/collections/<slug>`. Blog/FAQ under `/blogs/all/...`, policies under `/policies/` and `/pages/`.
- Location and region: city selector (20 Indian cities) and country selector (all prices in INR).

## What works well
| Finding | Evidence | Fact/Opinion | Confidence |
|---|---|---|---|
| Clear food-first category tree with sub-categories for dairy-free items | Header nav on the fetched page | Fact | High |
| Filters for availability, price and brand (with counts), plus 8 sort options | Collection page | Fact | High |
| Retention and community hooks: WhatsApp community, newsletter (2-4 emails/month), subscription for tofu/curd | Header, footer | Fact | High |
| Affiliate programme advertised in footer ("Become affiliate (10% commission*)") | Footer link | Fact | High |
| FAQ block on collection page answering vegan-related questions (useful for SEO) | Bottom of collection page | Opinion | Medium |
| Delivery promise visible sitewide (free delivery in Bangalore above Rs 500, 2-5 day delivery) | Header banner | Fact | High |

## What is weak or wrong
| Finding | Evidence | Fact/Opinion | Confidence |
|---|---|---|---|
| Live nav links carry tracking/preview parameters (e.g. `_cd`, `_uid`, `preview_theme_id`, `preview_token`, `_pos`, `_psq`) | Milk Concentrates, Jus'Trufs, Toska links | Fact | High |
| Messy, inconsistent slugs: some keyword-rich (`vegan-curd-online`, `plant-based-cheese-online`), others generic (`grocery`, `snacks`, `supplement`); several "-copy" slugs for premix items; labels and slugs do not match (e.g. "Coffee premix" → `tea-premix-copy`, "Sweets premix" → `premixes-tea-coffee-sweets-copy`) | Premixes submenu | Fact | High |
| Some brand menu items point to search URLs instead of collections; "oh my Vegan" points to `/collections/all` | Chocolates submenu | Fact | High |
| Page 31 of "best selling" shows "20 products" and "No products found" at the same time, and has a self-referencing canonical for `?page=31` | Collection page and metadata | Fact (cause unknown) | Medium |
| Vegan verification answer is generic ("carefully curated to be 100% vegan"); no named certification or process visible on this page | FAQ #1 | Fact on this page only | Medium |
| One FAQ cites a named expert with no source link | FAQ #5 | Fact | Medium |
| Fashion and lifestyle is thin in the nav: only T-shirts (own brand and one partner); no bags, wallets, shoes or accessories categories seen | Header nav | Fact on nav; conclusion is opinion | Medium |
| Own-label presence is high in best sellers: 9 of 20 products on this page are "Vegan Dukan" brand, so it may favour its own products over third-party brands | Brand filter counts | Fact; interpretation is opinion | Medium |

## Trust and vegan verification
Claim of 100% vegan curation, no named certifications (PETA, Vegan Society, FSSAI vegan logo) and no explained verification process seen on this page. Full site check needed.

## SEO observations (limited)
- Title pattern: `<Collection> – Page N – Vegan Dukan`.
- Meta description is a generic site-wide line ("Plant-based curd, tofu, whitener, milk, grocery and Lifestyle Store exclusively for Vegan Products. Based in Bangalore, Delivering across India since 2019.") reused on this collection page.
- Schema markup, heading structure and speed not observed.

## Monetization observations
Direct selling (own checkout), subscriptions, own-brand products, and an inbound affiliate programme at 10% commission. No ads or "Sponsored" labels seen on this page.

## Gaps we can exploit
1. **Fashion and accessories depth.** Their nav is food-led. A directory focused on vegan fashion, accessories and lifestyle in India would face little visible competition from this site.
2. **Visible vegan verification.** Their answer is a generic claim. Showing the evidence per product (certification, brand declaration, our own check) is a clear trust advantage.
3. **Clean URL and nav discipline.** Consistent slugs, no parameter leaks, brand pages instead of search links.
4. **Redirect-to-brand model needs no inventory.** We can list far more brands than a stocked store, if curation quality is high.

## Not observed / needs manual check
- Homepage layout, product page design, reviews, ratings
- Sitemap size, robots.txt, schema markup, Core Web Vitals, mobile experience
- Blog content strategy (`/blogs/all/...` exists, depth unknown)
- Whether the empty-page-31 issue affects indexing
- Whether "Veganday Lifestyle" and other brands cover fashion beyond T-shirts

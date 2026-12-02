# Vegan Dukan — Analysis
Date: 2026-12-02 | URL: https://vegandukan.com | Type: marketplace (India)

Basis: 8 crawled pages (home, 3 categories, 3 products, 1 blog index) in `data/crawls/vegan-dukan/`. No sitemap.xml was saved (not found by the crawler). Anything not in that data is marked "Not observed".

## Summary
- Shopify store that sells directly (cart, checkout, own delivery). It is not a link-out directory, so its model differs from ours.
- Navigation is a two-level mega-menu built around food groups (Dairy-Free, Mock-Meat, Chocolates & Snacks, Protein, T-shirts, Personal/Home/Pet Care).
- Category pages are thin on filters (only sort + availability) and carry little structured data. Only 2 of 3 sampled products had Product schema.
- Vegan trust is a blanket brand claim ("all products 100% vegan") plus a PETA India award mention. No per-product verification observed.

## Structure
- Category tree (from top nav, home.txt): Dairy-Free (Curd, Tofu, Ghee, Milk, Milk Concentrates, Cheese, Butter, Whitener/Creamer) · Premixes (Tea, Coffee, Sweets, Beverages) · Tofu Guys & Subscription · Mock-Meat (Non-Frozen, Frozen) · Chocolates & Snacks (Chocolates, then brand names such as Anuttama, Toska, Sihi, then snacks, Grocery) · Protein & Supplements · Hemp Products · T-shirts · Personal Care · Home Care · Pet Care. Depth is 2 levels. Brands are mixed into the category tree.
- URL patterns: `/collections/<slug>`, `/products/<slug>`, `/blogs/<blog>`. Seen at https://vegandukan.com/collections/dairy-free-products-online and https://vegandukan.com/products/tofuguys-socurd-400ml. Collection slugs sometimes carry SEO phrases ("-online-in-india") and some are duplicates ("-copy").
- Notes: home page links to about 44 collections and 51 products. Several are catch-alls or duplicates (`/collections/all`, `premixes-tea-coffee-sweets-copy`, `sweets-premix-copy`, `tea-premix-copy`).

## What works well
| Finding | Evidence (URL) | Fact/Opinion | Confidence |
|---|---|---|---|
| Clear food-first mega-menu; shoppers can reach a specific sub-type (Curd, Tofu, Ghee) in one click | https://vegandukan.com/ (nav) | Fact | High |
| Category pages have keyword-targeted titles and meta descriptions listing product types | https://vegandukan.com/collections/dairy-free-products-online | Fact | High |
| Category pages include long intro copy and an FAQ block, including "How do you ensure the products are truly vegan?" | https://vegandukan.com/collections/dairy-free-products-online | Fact | High |
| Product pages show a review score (5.0, 22 reviews) | https://vegandukan.com/products/tofuguys-socurd-400ml | Fact | Medium (only seen on one page) |
| Sorting options are broad: Featured, Best selling, A-Z, Z-A, price both ways, date both ways | https://vegandukan.com/collections/dairy-free-products-online | Fact | High |
| Delivery promise stated site-wide ("Free delivery Bangalore Rs 500+", "2-5 days") | https://vegandukan.com/ | Fact | High |
| Affiliate programme exists ("Become affiliate (10% commission*)") | https://vegandukan.com/ (footer) | Fact | High |
| Weekly newsletter and subscription (Tofu Guys) as retention | https://vegandukan.com/ | Fact | High |

## What is weak or wrong
| Finding | Evidence (URL) | Fact/Opinion | Confidence |
|---|---|---|---|
| Only one real filter (Availability: in stock / out of stock) plus sort. No price range, brand, certification, diet or allergen filter | https://vegandukan.com/collections/dairy-free-products-online | Fact | High (as rendered on this crawl) |
| Home page has an empty H1 | https://vegandukan.com/ | Fact | High |
| Schema is thin: only Organization/WebSite on home, Organization on all categories, Product on 2 of 3 products. No BreadcrumbList or FAQPage seen even though FAQ text exists | meta.json; product-2 `.../ultx-ultimate-tea-coffee-whitener-soy-milk-powder-400gm` has no Product schema | Fact | Medium (only JSON-LD types were read) |
| About half of images lack alt text (home 71 of 139; category 34 of 63) | meta.json | Fact | High |
| Duplicate H1 and H2 on product pages (same title repeated) | https://vegandukan.com/products/tofuguys-socurd-400ml | Fact | High |
| Duplicate or catch-all collections (`-copy` slugs, `/collections/all`) can dilute SEO | home links | Fact (duplicates exist); Opinion (SEO harm) | Medium |
| Page weight: pages take about 3 s to reach domcontentloaded in our crawl; 160-390 links per page | meta.json | Fact (our environment only) | Low as a speed verdict |
| Blog index title is just "Recipe" with no meta description | https://vegandukan.com/blogs/recipe | Fact | High |
| Some products are Bangalore-only or pre-order/sold out, which hurts a national visitor | product-1, product-2 titles; 10 of 73 out of stock in Dairy-Free | Fact | High |
| Product name appears with inconsistent size (title "400gm", H1 "500gm") | https://vegandukan.com/products/tofuguys-socurd-400ml | Fact | High |

## Trust and vegan verification
- Fact: the site claims all products are curated to be 100% vegan with no animal-derived ingredients (FAQ, https://vegandukan.com/collections/dairy-free-products-online).
- Fact: home page says "Multiple Times Awarded by PETA India and PBFIA" (https://vegandukan.com/).
- Not observed: a per-product verification badge, a named standard (PETA, Vegan Society, FSSAI vegan logo), or a page explaining how brands are vetted.
- Reviews: on-page score seen on one product. About page and brand pages not in the crawl. Affiliate disclosure not observed.
- Confidence: Medium.

## SEO observations
- Titles follow "Buy <X> Online in India | <variant> | Vegan Dukan" on categories; products use "Buy <Product> Online | Vegan Dukan". Meta descriptions are present on categories and products, missing on the blog index.
- Heading structure: one H1 on categories (e.g. "Dairy Free", "Curd", "Tofu"), but cart, country and filter headings appear as H2s ahead of real content.
- Category content depth: long intro text and FAQ on category pages; this is a real strength.
- Blog/guide: home has "Our Recipes" and "From Our Blog" sections. Only the index page was sampled, so article depth and internal product links are not observed.
- Speed and mobile: not measured properly (desktop headless crawl only). Needs manual check with PageSpeed.

## Monetization observations
- Own store revenue (cart, "BUY IT NOW", subscriptions). Not a redirect model.
- Affiliate programme at 10% commission is advertised to others.
- Sponsored labels, brand listing fees and ad placements: Not observed.

## Gaps we can exploit
1. Rich faceted filters (brand, certification, diet, price, allergen) — they have only availability.
2. Visible per-product vegan verification (which standard, who checked, date) — they use a blanket claim.
3. Clean, non-duplicated category tree with full schema (Product, BreadcrumbList, FAQPage, ItemList) and proper H1/alt text.
4. Pan-India coverage: many of their top items are Bangalore-only.
5. Editorial hubs that link guides to products, since their blog is recipe-only.

## Not observed / needs manual check
- sitemap.xml (not saved), search suggestions and typo tolerance, mobile layout, real page speed.
- Whether product cards show badges and brand names (card markup not analysed).
- Article-level blog content and About page.
- Whether the 3 sampled categories are representative (crawler picked the first non-duplicate ones).
- Human should open https://vegandukan.com/ and one category on mobile to confirm the filter and verification findings.

# Vegan America Marketplace — Analysis
Date: 2026-12-02 | URL: https://vegan-america.com | Type: marketplace (US)

Basis: 8 crawled pages (home, 3 collections, 3 products, blog index). No sitemap.xml saved. Anything not in the data is marked "Not observed".

## Summary
- Large multi-brand marketplace ("The Largest Plant-Based Marketplace In The World" is its own claim) with a paid membership, "Plant-Preferred".
- Big catalogue: collections show 221 (meat), 44 (cheese) and 711 (snacks and sweets) products.
- Strong merchandising and loyalty mechanics, but no JSON-LD schema types were detected on any sampled page.
- Heavy pages: 300-490 links and 4 seconds to load in our crawl on category pages.

## Structure
- Category tree: home sections "Shop by category", "Top Brands", "Best Sellers", "New arrivals", "Clean Beauty". Collections seen: Meat Alternatives, Cheese Alternatives, Snacks & Sweets. Full nav not captured.
- URL patterns: `/collections/<slug>`, `/products/<slug>`, `/blogs/<blog>`. Seen at https://vegan-america.com/collections/vegan-meat-substitutes and https://vegan-america.com/products/essential-vegan-multivitamin. Collection slugs and visible names differ (vegan-meat-substitutes vs "Meat Alternatives").
- Notes: footer groups "Shop", "Sell & Partner", "Help". An age gate ("Are you 18 or older?") appears on every page.

## What works well
| Finding | Evidence (URL) | Fact/Opinion | Confidence |
|---|---|---|---|
| Filters: Category, Brands, Price, plus dietary tags (Gluten Free) | https://vegan-america.com/collections/vegan-meat-substitutes | Fact | Medium |
| Sorting includes Featured, Best selling, price both ways | https://vegan-america.com/collections/vegan-meat-substitutes | Fact | Medium |
| Product pages have About / Details / Customer Reviews / "Why Vegan America" blocks | https://vegan-america.com/products/essential-vegan-multivitamin | Fact | High |
| Social proof: "over 100K+ 5-star reviews" banner (their own claim) | https://vegan-america.com/ | Fact (claim shown); not verified | Low on the number |
| Membership drives retention ($7.99/month shown; free shipping vs $9.99 for non-members) | https://vegan-america.com/products/daydreaming-about-donuts | Fact | Medium |
| Giving-back message: 1% of every order to animal sanctuaries (2% for members) | https://vegan-america.com/ | Fact | High |
| Collections show clear counts ("Showing 1–15 of 152 results") | https://vegan-america.com/collections/vegan-meat-substitutes | Fact | High |

## What is weak or wrong
| Finding | Evidence (URL) | Fact/Opinion | Confidence |
|---|---|---|---|
| No JSON-LD types detected on home, collections, products or blog | meta.json | Fact | Medium (could be injected late) |
| Heavy pages: 300-490 links, 4 s load on category pages in our crawl | meta.json | Fact | Low as a speed verdict |
| 20-33 images without alt text per page | meta.json | Fact | High |
| Blog index has no meta description | https://vegan-america.com/blogs/food | Fact | High |
| Age-gate pop-up on every page may hurt crawling, UX and conversion | all pages | Opinion | Low |
| Shipping cost ($9.99) shown on every product, nudging towards membership | product pages | Fact | Medium |
| Two H1-like headings on collections ("Meat Alternatives" plus the result count) | https://vegan-america.com/collections/vegan-cheese | Fact | Medium |

## Trust and vegan verification
- Fact: home claim "100% vegan foods, apparel, cosmetics" from "trusted brands" (meta description, https://vegan-america.com/).
- Fact: customer reviews block on product pages; "Why Vegan America" block (contents not read in detail).
- Not observed: named certifications or vetting process, affiliate disclosure.
- Confidence: Medium.

## SEO observations
- Titles: "<Name> | Vegan America"; meta descriptions on all pages except the blog index; long keyword-rich descriptions on collections.
- Heading structure: product pages have one H1 and sensible H2s ("About this item", "Details", "Customer Reviews").
- Schema: none detected. Product pages are missing Product and Review markup.
- Content depth: collection intro text exists; blog index is a feed of posts.

## Monetization observations
- Direct sales plus a paid membership (Plant-Preferred), member prices, free-shipping tier.
- "Sell & Partner" link suggests a seller/brand programme (details not crawled).
- Sponsored or paid placements: Not observed.

## Gaps we can exploit
1. Full schema (Product, Review, BreadcrumbList, FAQ) where they have none.
2. Lighter, faster pages with no age gate.
3. Visible per-product vegan verification instead of a general "100% vegan" claim.
4. India-specific coverage and rupee pricing, which a US-centred store does not offer.

## Not observed / needs manual check
- Full nav, search, membership terms, "Sell & Partner" details.
- Whether schema is injected after load. Test the live page with a rich-results checker.
- Mobile layout and real speed.

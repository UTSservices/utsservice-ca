# UTS Service Inc search visibility review

## Expanded commercial services preview

The expanded-commercial-services branch starts at production commit 1ce8dcd. It brings the sitemap from 30 to 40 URLs. The original launch notes below describe the preceding release.

Customers can choose a service from the homepage, service hub, regional directories, desktop dropdown or mobile menu. The six additions are CCTV, storefronts, glass, hardware supply only, hardware installation and barrier arm gates. The directory retains the original service URLs and links to 24/7 emergency help. Each service passes its slug to the request page as an editable preselection. The clean contact URL stays canonical.

Four new guides cover describing storefront damage, preparing a hardware schedule, planning a camera view and recording a gate fault. The HTML, offer catalogue, form options and AI reference files share the same service records. Automated checks verify these lists agree. Site search visibility and inclusion in AI answers remain up to each platform.

For GA4, register uts_service as an event-scoped custom dimension to break down generate_lead. Values include hardware-supply, hardware-installation, hardware-both and multiple. Only predefined option identifiers are used. Browser tests used simulated submissions. No additional customer inquiry was sent.

Before publishing, confirm service wording and review the preview. After approval, check the live sitemap in Google Search Console and Bing Webmaster Tools and review service landing pages, inquiries and Bing AI Performance after enough traffic accumulates.

## Initial release

The original work started at 8514289 on seo-ai-review-2026-12-15. The original repository used a Python static generator with 23 sitemap URLs, www canonicals, trailing slashes, regional copy, FAQ and service markup, two AI reference files and open crawler rules. It had no configured analytics collector in the site templates. The new build contains 30 sitemap URLs. Production has not been changed.

## Original implementation

1. **Technical search.** Kept the existing host, URL structure and four established service routes. Updated homepage and coverage titles. Omitted unverified modification dates from the footer, schema, sitemap and full reference because the previous generator advanced them on every build. The 404 page uses root-based navigation even for deep paths, with no canonical or social URL pointing at an error page. Vercel configuration requests noindex for source files. A source header is not access control.
2. **Machine-readable content.** Reused the existing Googlebot, Bingbot, OpenAI, Perplexity and Claude permissions. Search retrieval and training permissions are distinct. Google-Extended is not the switch for AI Overviews. Googlebot and Bingbot access supports Google and Microsoft search discovery. ChatGPT, Gemini, Perplexity, Claude and Copilot each decide which sources to retrieve and cite. Updated both optional llms files. Each page now identifies the same business and website and uses a single page entity. Service and TechArticle entities link to their pages. Repeated FAQ markup is concentrated on the FAQ page while visible answers remain available elsewhere. A 24/7 emergency contact and emergency service schedule avoid implying all-day office hours.
3. **Service intent.** Added /services/maintenance/ with scheduling, signs, scope and visit preparation. Retained /services/door-repair/, /services/automatic-doors/, /services/locksmith/ and /services/access-control/. Each links to a matching technical guide. Maintenance appears in the service directory, regional links, FAQ and footer. Existing layouts, styling, imagery, primary navigation and request workflow were reused.
4. **Local intent.** Kept /service-areas/ as the GTA directory. Toronto adds condominium arrival instructions, Peel covers plaza responsibilities, York covers multi-site credentials, Durham addresses accessible routes, Halton covers delivery schedules and Southern Ontario covers travel coordination. These are planning examples. No new branch offices, testimonials, city clones or guaranteed response times were introduced.
5. **Knowledge centre.** /knowledge-centre/ links to five HTML guides on latching, automatic door faults, rekeying, accepted fobs and maintenance records. Each offers practical observations, service links and an urgent contact route. Review technical guidance periodically with field staff.
6. **Measurement.** The shared scripts queue uts_view, uts_call_click, uts_email_click, uts_request_click and uts_request_success in window.dataLayer. A successful request requires a positive form API response. The events carry only the canonical path (uts_page) and a coarse referring host category (uts_referrer). They exclude form contents, identifiers and query strings. The event queue itself uses no storage. The shared head loads GA4 G-FBTDJ3ZKVH directly only on the two HTTPS production origins. Preview visits remain local to the queue. Google consent defaults deny analytics and advertising storage, advertising user data and personalization. This does not prevent all network requests or cookieless signals. Confirm consent handling and review Google tag settings before release. Internal navigation changes the referrer category. Use session attribution in the receiving tool. Clicks do not prove completed calls or sales.

## Reproduce and measure

Run python3 -B _src/build.py and python3 _src/check.py from the repository root. The latter checks the URL inventory, crawler permissions, canonical links, internal references and fragments, unique titles and descriptions, heading count, JSON-LD types and error-page exclusion. Two builds matched byte for byte. All 30 pages and 1,756 internal references passed. Chromium loaded each page at 390 and 1440 pixels without horizontal overflow or page errors. Tests blocked external assets, exercised eight referring hosts, captured click events, simulated form failure then success and checked a nested 404. No real request was sent. These checks do not certify hosted headers, third-party delivery, visual parity with remote fonts, Core Web Vitals or rich-result eligibility.

For a 28-day baseline export the English Search Console performance Pages.csv. Keep account data outside the site. Record one row per manual search in a separate CSV with this header:

    date,platform,prompt,mentioned,citation_url

Use yes or no for a UTS mention and one UTS citation URL if present. Keep misses with an empty URL. Use the same Toronto location, language and question set each period. Ask about a Toronto condo entrance that will not latch, automatic door maintenance in Peel, a commercial rekey in Vaughan and fob entry problems in Durham. Record when no AI Overview appears separately from an overview without UTS. Compare equivalent samples on each platform.

    python3 _src/visibility.py /private/Pages.csv /private/observations.csv

The script groups page clicks, impressions and weighted CTR by directory and reports mentions and citations by platform. It was checked with synthetic input only. Compare consecutive 28-day periods and year-over-year results where available. Review queries, branded versus non-branded traffic, landing pages and qualified inquiries separately. Referrals can be stripped. Standard Google referrals cannot distinguish AI Overviews, and Bing visits alone cannot establish Copilot use.

## Outstanding before and after release

- Confirm the preferred www redirect, robots headers, sitemap availability and actual bot access at the hosting layer. The network proxy returned CONNECT 403 for both public hostnames. This does not establish that the site blocks crawlers.
- Verify the GA4 stream in Realtime after approval. The direct Google tag replaces the staged GTM loader. Automatic initial page views are disabled. The site sends one page_view per load and generate_lead on confirmed form success. Click events retain their uts_ names. Register uts_referrer and uts_page as event-scoped custom dimensions. Review enhanced measurement, especially form interactions. Only generate_lead should represent confirmed requests. Confirm account access for Google Search Console and Bing Webmaster Tools and record the baseline before release.
- Only after separate release approval, validate deployed pages and structured data, submit the sitemap, test form delivery with permission and monitor index coverage, performance and inquiries. No ranking or AI citation outcome has been measured.

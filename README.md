# nashvillehigh.com

A guide to Nashville from above: rooftop bars and pools, free skyline views,
and the city's residential high-rises. Plain static site, hosted free on
GitHub Pages, maintained weekly by agents (see PLAYBOOK.md).

## How it's put together

```
data/*.json          the facts (every record has sources and a last_verified date)
content/guides/*.md  guides; they pull live lists from data via shortcodes
content/pages/*.md   about, disclosure, privacy, advertise
templates/           page layouts (Jinja2)
static/              CSS, JS, favicon, social image
site.yaml            settings: analytics, ad network, affiliate links, sponsors
build.py             builds the site into docs/  (--preview builds into preview/)
scripts/check.py     validates data and links; --stale N lists what to re-check
PLAYBOOK.md          the standing brief for the weekly agent
```

GitHub Actions (.github/workflows/site.yml) builds every pull request and
publishes main to GitHub Pages, so the repository holds only source text:
fonts are downloaded from npm and the sharing image is drawn at build time.

Build and check locally:

```
pip install -r requirements.txt
bash scripts/fetch_fonts.sh && python3 scripts/make_og.py
python3 build.py && python3 scripts/check.py
```

## One-time setup (about 30 minutes)

1. **Keep the domain.** At GoDaddy, make sure auto-renew is on for
   nashvillehigh.com (it expires January 15, 2027).
2. **Put the code on GitHub.** The public repository is
   `mdayal-nashville/nashvillehigh`, and GitHub is connected to Claude
   (claude.ai, Settings, Connectors) so the weekly agent can open pull requests.
3. **Turn on GitHub Pages.** Repository Settings > Pages > Build and deployment >
   Source: **GitHub Actions**. Under Custom domain enter `nashvillehigh.com`.
4. **Point the domain at GitHub.** In GoDaddy DNS for nashvillehigh.com, delete
   the existing `@` A records and any forwarding, then add:
   - A `@` 185.199.108.153
   - A `@` 185.199.109.153
   - A `@` 185.199.110.153
   - A `@` 185.199.111.153
   - CNAME `www` `mdayal-nashville.github.io`
   When the check in GitHub Pages turns green, tick "Enforce HTTPS".
5. **Make the contact address real.** Set up forwarding for
   hello@nashvillehigh.com to your inbox (GoDaddy's forwarding if your plan
   includes it, or ImprovMX's free plan), or change `contact_email` in site.yaml.
6. **Measure.** Create a Google Analytics 4 property and put its ID in
   `ga4_id` in site.yaml. Add the domain to Google Search Console and submit
   `https://nashvillehigh.com/sitemap.xml`.
7. **Optional: list the domain.** At Afternic (GoDaddy's marketplace), list
   nashvillehigh.com with "make offer" and a Buy Now price, with Lease to Own
   on. It costs nothing and sells only if someone pays your price.

## Each week (your hour)

- Review and merge the agent's "Weekly update" pull request (10-20 min).
- Do the to-dos it lists, at most three, each under 10 minutes: an affiliate
  application, an email to send, a number to paste into ops/metrics.md.
- First week of the month: paste last month's GA4 sessions into ops/metrics.md.

## Turning on revenue

Everything is off until you fill it in, so the site never shows a dead link.

| What | Where in site.yaml | Apply when |
|---|---|---|
| Tours (GetYourGuide, Viator) | `affiliate.tours`, `affiliate.tours_alt` | Now |
| Hotels (Stay22 or Expedia Group) | `affiliate.hotels` | Now |
| Pool day passes (ResortPass) | `affiliate.pool_passes` | Now |
| Display ads (Journey by Mediavine) | `ad_head_snippet` | ~1,000 sessions/month |
| Sponsors | `sponsors.rooftops`, `sponsors.high_rises` | ~2,000 sessions/month |

Each affiliate field takes a link template with `{q}` where the search term
goes, for example `https://www.getyourguide.com/s/?q={q}&partner_id=YOURID`.

# Referral Links TODO

Use this checklist when adding a referral or affiliate link to the tools directory. Keep recommendations based on the site's privacy and security criteria; a referral relationship must never decide whether a provider is listed or recommended.

## Get the referral link

- [ ] Confirm that the provider has an official referral, affiliate, or partner program. Start from the provider's own website or support documentation; do not use an unverified third-party link generator.
- [ ] Read the program terms and record the important constraints: eligible countries, cookie or attribution window, payout threshold, prohibited promotion methods, expiry rules, and whether the link can be published on an ad-free editorial site.
- [ ] Apply through the official program using the Stop Snooping account and keep the approval email or dashboard record with the maintainer notes.
- [ ] Copy the canonical destination and referral parameter exactly as supplied by the provider. Do not shorten the URL or add unrelated tracking parameters.
- [ ] Test the link in a private browser window. Confirm that it reaches the intended provider page, uses HTTPS, preserves the referral attribution, and does not introduce an unexpected redirect, tracker, or signup requirement.

## Add it to the repository

- [ ] Review the provider independently against the tier, anonymity, open-source, deployment, platform, jurisdiction, pricing, and recommendation criteria. A referral link is not evidence for any of these fields.
- [ ] Update the matching entry in `scripts/init_tools_db.py`: set `url` to the approved referral URL and set `affiliate` to `1`. Leave `affiliate` at `0` when no active referral relationship exists.
- [ ] Keep the provider's normal destination in the URL when no referral program is available. Never invent a referral code or modify a URL just to mark a row as affiliated.
- [ ] Regenerate the directory and SQL snapshot with `python3 scripts/generate_tools.py`. This updates `content/tools/_index.md` and `data/tools.sql` from the SQLite source of truth.
- [ ] Confirm the generated row appears in the correct category and that the displayed URL is the approved HTTPS referral URL.
- [ ] Make sure the site's disclosure remains accurate. The current disclosure is in `content/about.md`; update it if the funding or referral policy changes.
- [ ] Run `./build.sh` and inspect the generated page for broken links, malformed Markdown, or an incorrect provider row.
- [ ] Record the program name, approval date, URL, and any expiry or review date in the pull request or maintainer notes. Re-check links at least annually and whenever a provider changes its program terms.

## Before publishing

- [ ] Confirm that the provider is still independently recommended or listed after the referral review.
- [ ] Check that the referral disclosure is visible before or near the first referral link a reader encounters, and that no article implies that using the link is required.
- [ ] Remove or replace expired, revoked, or misleading referral links, then regenerate the directory and SQL snapshot again.


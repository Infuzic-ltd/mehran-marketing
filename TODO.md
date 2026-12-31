# Status 2026-12-28: garments round 3 and towel round 3 done
- Garments round 3: all 1106 sent (`sent.txt`). Towel: 529 in `towels_sent.txt` (round 3 + 13 extras incl. 8 TMA-list firms).
- Leftovers queued after rebuild: `emails.txt` 4 (Anwar Garments, Garatex, Saeed Sons Apparelz, Saftex), `towel_emails.txt` 3 (Hamsons inghansons.com.pk, Sabir info@sabritex.com, Saif Tex). The "40" seen mid-run was a stale count taken while the last garments emails were still going out.
- Advised: no new cold rounds until late January (3 emails in ~2 months already); work replies; user to paste bounces; new lead lists welcome.
- Continental Apparels (@continentalapparel.com) also blocked 2026-12-28.

# 2026-12-28: Continental Home Textiles / Continental Textiles (CHTL) removed
- User asked to remove them: `@chtl.com.pk`, `@ctl.com.pk`, `ashraf.majeed.ctl@gmail.com` added to `do_not_email.txt` (no "this round only", so permanent until the user says otherwise). None were queued; 3 got towel round 3. Continental Apparels (tanzeem@continentalapparel.com, garments) is a different firm and was left in. Master's "Do Not Email" column updates on the next rebuild.

# Towel leads: TMA South Circle preliminary list 2026–28 (added 2026-12-23)
- User shared `~/Downloads/03-PRELIMINARY_LIST_OF_T.M_.A_(S_.C)_MEMBERS_2026-2028_.pdf` (157 firms). Transcribed by hand (column layout too tangled for position parsing, cross-checked against it) into `leads/towel_sources/tma_preliminary_2026.csv`: 192 distinct emails.
- 183 were already in the master as towel contacts (same members as the TMA voter lists in Company Contacts). 9 new; 8 are in the towel queue, weaversinternatioanl.com (PDF spelling) has no mail server.
- Not taken: Al Mumtaz ("almumtaz.khi.comsats.net.pk", no @) and "esa-37hotmail.com". Fixed "yahoo,com"/"hotmail,com" commas (noted in source column).
- `towel_emails.txt` = 13 (8 new + 5 whose domains answer again). Written from the master directly because a garments send was running (build_master leaves queue files alone then). Send: `python3 send_campaign.py towel` (one run).

# Garments campaign, round 3 (set up 2026-12-17)
- Towel round 3 finished 2026-12-17: all 516 sent (`towels_sent.txt`).
- User chose a full new garments round (warned that round 2 ended only 2026-12-09). Round 2 log (1118) archived as `garments_sent_round2.txt`; `sent.txt` restarted empty.
- Garments queue (`emails.txt`): 1106 = 1098 round-2 recipients + 1 round-1-only + 7 never mailed. None got towel round 3. 612 have an "ok" opener in `garments_openers.csv` (the same openers as round 2).
- The 96-address re-send batch (`resend_sectoral_emails.txt`) is covered by this round: don't send it separately.
- Decided 2026-12-17: new subject "Screen Printing for Your Export Orders | Puff, Foil & Special Effects | 20,000+ Pcs Daily"; visit line added in the user's own towel wording ("welcome your company…", no company name, no "North Karachi"). The company-name code (`COMPANY`, `companies.csv`) stays but no template uses it. Sajid, Tulip, Union, Polani, Nama Lika stay in `do_not_email.txt` for this round too.
- 5 towel addresses whose domains answer again sit in `towel_emails.txt` (barimills, nakshbandi x2, hussainind x2).
- Send: `python3 send_campaign.py garments` once a day (50/day, about 23 days).

# Towel campaign, round 3 (set up 2026-12-10)
- Garments queue finished 2026-12-09 (`sent.txt` 1118 for round 2). The 96-address re-send batch (`resend_sectoral_emails.txt`) was not sent.
- Towel round 2 log (460, Nov 16–23) archived as `towels_sent_2026-11.txt`; `towels_sent.txt` restarted empty for round 3. The master shows "Towel Email 2026-10", "Towel Email 2026-11" and "Towel Email Current Round".
- Towel queue (`towel_emails.txt`) as first built: 520 = 453 round-2 recipients + 2 round-1-only + 65 never mailed (incl. the 18 Sindh-list towel firms). 10 also got the garments email earlier this round; none in the last two days.
- Send: `python3 send_campaign.py towel` once a day (50/day, about 11 days). Towel emails have no openers yet.
- 2026-12-11: user removed Sajid, Tulip, Union, Polani, Nama Lika for this round (already in talks). Added to `do_not_email.txt` under a dated comment: **remove those lines when round 3 ends**. Al-Haseeb Textiles (haseebpolani@alhaseebtextiles.com) left in pending the user's answer. Same rebuild re-admitted 4 towel addresses whose domains answer again (nmtextiles.com x2, milleniumtextile.com, threestartex.com) and put 4 garments addresses in `emails.txt` (mainindustries.com.pk x2, mirtexstyle.com, mamafahd.com). Towel queue now 516. Review sheet: `towel_round3_review.xlsx`.
- 2026-12-11 towel email copy: added "super soft hand feel" to the 60-inch paragraph, and a visit line naming the company ("We would also be glad to welcome the <company> team to visit our printing facility in North Karachi and discuss your export requirements with us."). Names come from `companies.csv` (written by every `build_master.py` run), cleaned by `company_name()` in send_campaign.py; all 516 queued addresses have one, else "your team".

# Garments campaign, round 2 continued: Sindh sectoral exporters list (2026-12-08)
- The user added `515720385-sectoral-exporters.xlsx` (Sindh lockdown-era list, Apr 2020). Only its "textile" sheet is used ("eng" and "agro food" are other industries). Parsed into `leads/sources/sectoral_exporters.csv` (garments) and `leads/towel_sources/sectoral_exporters_towels.csv` (towel/terry/home-textile firms), Karachi addresses only.
- From 679 sheet rows: 199 are extra factory-address lines for the firm above, 77 firms list no email, so 451 distinct emails.
- The user wants every email in the sheet, so this list ignores the Karachi-only rule (5 addresses outside Karachi or with no address). hr@admdenim.com is kept via `KEEP_LOCAL` in build_master.py. 11 addresses with misspelt domains were corrected only where the corrected domain has a mail server and its website is that same company (original spelling kept in the source column). Not corrected (unconfirmed or a different business): Silver Textile, M.A Industries, MIMA Knits, Global Exports, Denim International (gas company), Sincer (leather).
- Result for the 450 addresses: 318 garments queue, 18 towel queue, 96 already mailed this round (55 garments, 41 towel), 18 dead domains.
- `emails.txt` = 320 (318 + 2 older compol.com addresses whose domain answers again). `towel_emails.txt` = 68. Website text fetched (`logs/websites_2026-12-08.log`).
- Decided 2026-12-08: textile tab only (the "eng" and "agro food" tabs are not used). The user then asked not to skip the 96 already mailed this round (55 garments, 41 towel): they are in `resend_sectoral_emails.txt` and get the garments email as a separate batch: `python3 send_campaign.py garments resend_sectoral_emails.txt garments_sent_sectoral_resend.txt` (43 of 96 have an opener). Its log name gives the master a "Garments Email sectoral_resend" column on the next rebuild.
- Openers 2026-12-08: Gemini's free tier managed only ~1 opener every 2–3 minutes, so Claude wrote the remaining openers to the same prompt rules and ran each through `check()` (status "ok", prompt version 2). Coverage: 100 of 269 left in `emails.txt`, 73 of 96 in the re-send list; the rest are "template" with a reason (not enough data, website not live, leather tannery, unrelated website). `send_campaign.py` now re-reads openers before every email, and `MAX_PER_RUN=<n>` sets the run size.
- Next: `export GEMINI_API_KEY=...; python3 -I leads/personalise_garments.py` (rerun after a quota stop), then `python3 send_campaign.py garments` once a day, about 7 days at 50/day. Expect more bounces than usual because the list is from 2020.

# Garments campaign, round 2 continued with master v13 (2026-12-03)
- Round 2 finished 2026-12-01: all 672 queued addresses sent (`sent.txt`). The user's master v13 ("Company Contacts" 532 rows) was rebuilt in place; the original file is kept as `backup_master_database_v13_as_received.xlsx`.
- Garments queue (`emails.txt`): 122 new addresses, none mailed before. 53 are second contacts at companies already mailed in round 2; the user wants them included and only skips addresses already mailed. 59 come from the PHMA/FBATI 2026–28 voter lists the user added themselves; the user said to include them (emails only).
- Website text fetched for the new company domains (`logs/websites_2026-12-03.log`). Next: `export GEMINI_API_KEY=...; python3 -I leads/personalise_garments.py`, then `python3 send_campaign.py garments` once a day (50/day, about 3 days). The key wasn't set in Claude's shell.
- Check before any towel run: v13 tags 10 round-2 garments recipients as towel contacts (e.g. A.A. Enterprise, Pak Terry Mills, Towellers), so they sit in the 47-address towel queue only days after the garments email.

# Garments campaign, round 2 (set up 2026-11-25)
- Round 1 log (685 lines, Oct 21 – Nov 25) archived as `garments_sent_round1.txt`; `sent.txt` now logs round 2 and starts empty. The master shows "Garments Email round1" and "Garments Email Current Round".
- Garments queue: 672 (664 round-1 recipients + 8 never mailed). At 50 a day that is about two weeks. Towel contacts stay in the towel segment and aren't included.

# Gemini personalisation: website enrichment (2026-11-26)
- Openers were almost all about location, because location was the only fact unique per company (product focus is "knitwear/hosiery" for nearly all). The prompt now leads with what the company makes and links it to the matching Mehran technique; location only as a short "we are nearby" for FB Area / North Karachi (checked against the master's address only).
- `leads/fetch_websites.py` saves home + about/products page text for every company domain in `emails.txt` (skips Gmail/Yahoo/ISP addresses; honours robots.txt) to `leads/website_text/<domain>.txt`. Website text is given to Gemini as untrusted data and counts as a fact, so more contacts qualify.
- Result 2026-11-26: 188 company websites read (35 blocked by robots.txt and skipped, 67 too little text or unreachable). About 54% of queued garments contacts now have an opener (was ~20%); 173 companies' openers use website details; only ~18 mention location. Extra checks added: the opener must be about their textile products (caught a mismatched website), wider "nearby" phrasings, and Mehran's own numbers (60-inch, 20,000+, Sector 16B, Block 22) are allowed. Every opener carries a `prompt` version; bump PROMPT_VERSION after prompt/check changes and run with --redo.
- A rejected opener gets one second try with the broken rule named. `python3 -I leads/personalise_garments.py --redo` regenerates existing openers after prompt changes.

# Gemini personalisation (garments only, from 2026-11-25)
- 2026-11-25 test run: gemini-2.5-flash is closed to new users (404); gemini-flash-latest hit 503 "high demand" and then its free quota after ~6 requests. The script now retries busy errors and falls back through gemini-flash-latest → gemini-flash-lite-latest → gemini-3.1-flash-lite → gemini-2.5-flash-lite (override with `GEMINI_MODEL`, comma-separated). The first openers invented familiarity ("we have long admired"), association membership and a false "close by" claim; the prompt now forbids these and `check()` rejects them, sending that contact to the template.
- `leads/personalise_garments.py` asks Gemini (free tier) for a 1–2 sentence opener per company, using only public facts from the master (product focus, location, associations), never email addresses. Output: `garments_openers.csv` (email, company, facts, opener, status). Run: `export GEMINI_API_KEY=...` then `python3 -I leads/personalise_garments.py`; rerun after a quota stop to continue.
- Fallback to the plain template for: fewer than 2 facts (`GEMINI_MIN_FACTS`, ~450 of 672 contacts), Gemini errors/quota, openers failing the checks (length, links, greetings, invented numbers), and any opener blanked or not "ok" in the CSV.
- `send_campaign.py garments` inserts the opener as its own paragraph after "Greetings from Mehran Prints!"; the rest of the email is unchanged. The check copy shows a personalised example.

# Master database (from 2026-11-25)
- `karachi_textile_garment_master_database_v6.xlsx` is the master (v5 kept untouched as a backup). Its first sheet, "Master Contacts", has one row per email: company, phone, address, industry, segment, Garments Email Sent, Towel Email 2026-10, Towel Email Current Round, Do Not Email, Next Campaign, sources.
- Rebuild everything with `python3 -I leads/build_master.py` (about 10 seconds; mail-server checks are cached in `leads/.domain_cache.json`). It reads your "Company Contacts" sheet, every lead CSV, the send logs and `do_not_email.txt`, rewrites "Master Contacts", and writes `emails.txt` (Garments queue) and `towel_emails.txt` (Towel queue). While a campaign is sending it updates the workbook but leaves the queue files alone.
- Add your own research to "Company Contacts" (not "Master Contacts", which is regenerated). Agents add to `leads/sources/*.csv` (garments) and `leads/towel_sources/*.csv` (towels).
- `leads/build_garments.py` and `leads/build_towels.py` were replaced by `build_master.py`; any instructions below that mention them now mean `build_master.py`. `garment_exporters.csv` and `towel_review.csv` are no longer updated (the master has the same information).
- Next Campaign rules: towel-segment contacts go to the Towel queue until they get the current round's towel email; other contacts go to the Garments queue until they get the garments email; anyone who got a towel email but not the garments one is "Held" to avoid two pitches close together.
- 2026-11-25: the user is updating the master's research ("Company Contacts") themselves, so agent lead collection is paused. Don't start new-source agents unless asked. Candidate sources if asked later: PCFA final voters list 2024-26, PRGMEA South Zone Excel, PDMEA denim members, APTPMA processing mills, PWMA weaving mills, TexBridge directory.

# Status 2026-11-23: back on garments
- Towel round 2 finished: 460 sent, nothing queued.
- Garments resumed: 75 queued after rebuild (firms that got the round-2 towel email are held back); a 50-email garments run started (log in `logs/`). TDAP Ch61/62 lookups restarted (single agent, no sub-agents), appending to `ch6162_sites.csv`; `emails.txt` is rebuilt automatically between runs.

# Towel campaign, round 2 (started 2026-11-16)
- Garments is paused: `sent.txt` (610 sent) and the 94 addresses queued in `emails.txt` are kept as they are. Before resuming garments, rebuild (`python3 -I leads/build_garments.py leads/sources .`) so firms that got the towel email in round 2 are dropped.
- Round 1 towel log archived as `towels_sent_2026-10.txt`. `towels_sent.txt` now logs round 2.
- `towel_emails.txt` = everyone in `towel_exporters.csv` + `leads/towel_sources/*.csv` + earlier logs, minus `do_not_email.txt` and dead domains. Rebuild: `python3 -I leads/build_towels.py` (also rewrites `towel_review.csv`, the same list with company names).
- `do_not_email.txt`: people already in touch (an address, or @domain.com for a whole company). Both campaigns and both builds skip them.
- New towel sources: Heimtextil towel/terry exhibitors, all Pakistan (`heimtextil_towels.csv`, 74 new emails); `more_towels.csv` (14 rows, agent stopped 2026-11-16 while starting on TDAP chapter 63; not yet in `towel_emails.txt` because a campaign run was in progress, so run `python3 -I leads/build_towels.py` after the run finishes).
- 2026-11-20 end of day (all stopped): towel round 2 at 405 sent, 55 queued; garments 610 sent, 82 queued. `more_towels.csv` 30 rows, `ch6162_sites.csv` 62 rows (TDAP Ch61/62 still has ~370 firms to look up; chapter 63 towel lookups not started). Agents kept stopping on permission prompts, so consider standing permissions for curl/pdftotext/python3 -I/WebFetch first.
- Earlier on 2026-11-20: 353 towel emails sent this round, 91 queued; a 50-email towel run started (log in `logs/`). Agents restarted: more towel exporters (TDAP chapter 63, newer TDAP lists, other TMA documents, fairs) appending to `more_towels.csv`, and TDAP Ch61/62 garments lookups appending to `ch6162_sites.csv`. Both lists are rebuilt automatically between campaign runs.
- Every run sends a first check copy to muhammadbilalarifshaikh@gmail.com (not logged) to confirm inbox placement.

# Garments campaign: remaining work
Status (2026-11-11, wrapped up): 573 garment emails sent; `emails.txt` has 131 unsent addresses (Heimtextil 65, home-textile associations 33, TDAP Ch61/62 33). All agents stopped. Remaining work: source 1 (most of the 435 TDAP firms), 5 (apparel fairs), 9b (other home-textile fairs), and website lookups for FBATI's 66 garment/textile firms (names only). While agents run, `emails.txt` is rebuilt every 2 minutes when new rows land (skipped while `send_campaign.py` runs). Each writes rows to `leads/sources/<name>.csv` as it finds them, so a stop keeps everything found; after any stop, rebuild (see Workflow).
Checked and empty (don't redo): PAKSEA member details need a login/subscription; TEXPO "All-textile-31-1.pdf" and TDAP "Sportswear.pdf" are brochures with no exporter list.
## Sources
| # | Source | Status | Output file | Notes |
|---|---|---|---|---|
| – | PHMA member directory (phmaonline.com/all-members.php) | Done | `phma.csv`, `associations.csv` | 285 emails in the list |
| – | TDAP/chamber exporter lists (RMG, denim, clothing PDFs) | Done | `tdap_chambers.csv` | 55 emails in the list |
| 1 | TDAP HS Chapter 61/62 exporter directories (tdap.gov.pk/pakistani-exporters) | Partial: 37 rows (stopped 2026-11-11) | `ch6162_sites.csv` | About 435 Karachi firms to look up; roughly the first 30–40 were done (A–S, garment-sounding names first). Guessed-domain matches need checking: 5 were wrong businesses (gum, foods, tools, pharma, equipment) and were removed; verify each site is a Karachi textile firm before keeping it. The PDFs are slow to download (curl -m 600) |
| 2 | PRGMEA Southern Zone members (Final_Voters_List_2026-2028_SZ.pdf, prgmea.org profiles) | Mostly done: 63 rows | `prgmea_sites.csv` | 197 Karachi members; first website pass done, stopped during cleanup of mismatched sites |
| 3 | PCFA provisional members 2024-26 (pcfa.pk) | Done | `pcfa.csv` | 146 Karachi emails, 122 new after dedupe; CNICs not kept, PDF deleted |
| 4 | PAKSEA members (paksea.com/all-members) | Skipped | – | Member details are behind a login/subscription |
| 5 | Trade-fair exhibitors: TEXPO, Messe Frankfurt (Texworld, Apparel Sourcing), MAGIC, Munich Apparel Source | To do: 0 rows | `fairs.csv` | Was fetching Messe Frankfurt exhibitor pages when stopped. Pakistan / Karachi, apparel only |
| 6 | KATI, FBATI, NKATI, LATI, BQATI industry associations | Done: 44 rows (all LATI) | `industrial_areas.csv` | No other association publishes usable emails: FBATI's directory (fbati.com/members: 28 garment/hosiery + 38 textile firms) has phones only, and its voter PDF carries CNICs; KATI voter PDFs carry CNICs; NKATI has no list; BQATI lists names only; SITE Superhighway's site is "Coming Soon". The FBATI/BQATI names could still go through website lookups like source 1 |
| 8 | Karachi home textiles: PBEA, APTMA South Zone member lists | Done: 41 rows | `home_associations.csv` | PBEA: 10 from the 2014–15 office-bearers PDF (old, expect bounces). APTMA: 31 from 24 mills' own websites; Sapphire's investor-complaints mailbox removed. Not reached: other home-textile associations (web-search limit) |
| 9 | Karachi home textiles: Heimtextil exhibitors | Done (2026-11-11): 117 rows, 68 new | `heimtextil.csv` | Pulled from Messe Frankfurt's public search API: `https://api.messefrankfurt.com/service/esb_api/exhibitor-service/api/2.1/public/exhibitor/search?q=karachi&findEventVariable=HEIMTEXTIL` with the page's public `apikey` header. Other Messe Frankfurt event IDs gave 0–6 Karachi hits (Texworld/Apparel Sourcing aren't on this system) |
| 9b | Other home-textile fairs, TDAP home-textile brochures | To do | `home_fairs.csv` | |
| 7 | Google Places API (official) for garment factories in Karachi industrial areas | Blocked | – | Needs a Google Cloud API key with billing (`GOOGLE_PLACES_API_KEY`). Maps itself must not be scraped |
## Workflow for adding a source
- Save it as `leads/sources/<name>.csv` with header `company,email,city,source_url`. Use only published emails, never guessed ones like info@domain, and Karachi only.
- Rebuild: `python3 -I leads/build_garments.py leads/sources .` This rewrites `emails.txt` and `garment_exporters.csv`. It removes duplicates, skips anyone in `towels_sent.txt` or `sent.txt`, and drops domains with no mail records.
- Don't rebuild while `send_campaign.py` is running, because both write `emails.txt`. Rebuilding between runs is safe.
## Deliberately excluded
- PHMA 2026-28 voter lists (phmaonline.com/Elections.php): copy-protected, watermarked, and they contain CNIC (national ID) numbers. Ask PHMA (membership@phmaonline.com) for permission if the extra ~965 addresses are wanted.
- 17 addresses already mailed in the towel campaign, so nobody gets two cold pitches.
- Domains with no MX/A records, listed in the build output.
## Deliverability (emails landing in spam), not yet decided
- Tried 2026-11-11: a short personalised garments email (company name in subject/greeting, no Drive link). The user preferred the original long version, so it was restored the same day. Still open: 20–25 emails a day instead of 50.
- Long term: send from your own domain (e.g. mehranprints.com on Google Workspace) instead of @gmail.com.
## Other follow-ups
- `send_mail.py` hardcodes the Gmail app password as a fallback. Move it to the `GMAIL_APP_PASSWORD` environment variable only, and revoke and regenerate it if this folder is ever shared or pushed.
- To re-run the towel campaign, put addresses in `towel_emails.txt` and run `python3 send_campaign.py towel`. Its sent log stays in `towels_sent.txt`.

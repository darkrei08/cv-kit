# Knowledge-document source review, v2

Synthesis of three independent research reports against the seven reusable knowledge documents of `cv-kit`.

- Date: 2026-11-28. The EU/Italy report infers the same date from Normattiva rendering `eli:version_date: 2026-11-28`; the previous review note carries the same date.
- Target files: `docs/knowledge/ats-constraints.md`, `career-change-and-age.md`, `cv-standards-europe-2026.md`, `cv-standards-italy-2026.md`, `design-principles-for-documents.md`, `sources.md`, `typography-and-print.md`.
- Adjacent, out of scope: `italian-person-document-evidence.md`. Findings that land there are mapped to `cv-standards-italy-2026.md` and flagged.
- No target knowledge file and no application source was edited by this review.

**Delivery note.** This session had no write or execute tool, so the note is returned as text to be persisted at `artifacts/research/knowledge-docs-source-review-v2.md`. Everything below is the intended file content.

## 1. Verification levels used

| Level | Meaning |
|---|---|
| VERIFIED-DIRECT | This pass opened the primary text and read the quoted sentence (or ran the arithmetic / read the repository file). |
| REPORTED-READ | A report states it opened the primary page and quotes it verbatim, with an update date. Not re-read here. |
| REPO-CHECK | Verified against repository code, tests or the document's own lines. |
| UNVERIFIED | Available evidence does not establish the claim at the required level. |

What this pass re-verified directly:

- `https://nationalcareers.service.gov.uk/careers-advice/cv-sections`: verbatim "use a clear font like Arial, Times New Roman or Calibri in size 11 or bigger" and "You should not include your age, your date of birth, whether you're married or your nationality." (VERIFIED-DIRECT, 2026-11-28).
- `docs/knowledge/sources.md:5` claims the file is generated; no generator exists. `scripts/` contains only `check_no_pii.py`, and `tests/test_cli.py:184-201` only checks the `cvkit init` scaffold (REPO-CHECK).
- `src/cvkit/theme.py`: `TypeScale` at line 86, `body_font` at line 31, `DESIGNED_TYPE` body `9.2` at line 116 (REPO-CHECK).
- `typography-and-print.md:47` arithmetic: usable width 178/155 = +14.8% lines, 12.65/11.0 = +15% per line, product +32%; area 39835/47882 = -16.8%. The sentence says "+10% more lines" and "-20% usable area" (REPO-CHECK, error confirmed).
- `typography-and-print.md:94` states "Platform caps are 5 MB (Indeed) and 2 MB (LinkedIn)"; `ats-constraints.md:84` marks the Indeed cap UNVERIFIED and `ats-constraints.md:89` records the LinkedIn figure as a recommendation (REPO-CHECK, contradiction confirmed).
- `design-principles-for-documents.md:58,111` (80 characters) versus `typography-and-print.md:42` ("This kit accepts about 100"); `design-principles-for-documents.md:62` (9.5 pt floor) versus `theme.py:116` (9.2 pt) (REPO-CHECK).
- Line numbers of every claim cited below were confirmed with grep against the current files.

Corroboration at a weaker level (search-layer summaries of the pages, not primary reads): Indeed Italia recommends Arial, Calibri and Verdana and warns that text boxes may not be read; NCS says "should not"; LinkedIn recommends "less than 2MB" in Word or PDF; Europass states 31 languages. This agrees with the reports but is not primary evidence.

Blocked: `https://it.indeed.com/guida-alla-carriera/cv-lettere-presentazione/software-ats-cv` returned HTTP 403 with a Cloudflare "Additional Verification Required" interstitial from this host. The Indeed drift finding below is therefore REPORTED-READ plus search-layer corroboration, not a direct re-read.

## 2. Headline result

Three findings are category-level, not cosmetic:

1. **Source drift that inverts the document.** Four statements in `ats-constraints.md` were true of an earlier version of the Indeed Italia ATS guide and are not on the page as edited 2026-11-06 (lines 26, 75, 76, 77), and the `.docx` preference at line 84 is now weaker in the source than in the document.
2. **Wrong authority cited.** `cv-standards-italy-2026.md:38` cites a Garante provision on special-category data that contains no reference to candidates, CVs or selection. The claim is plausible; the citation is not the one that supports it.
3. **A document asserting what two sibling documents deny.** `typography-and-print.md:94` states the Indeed 5 MB and LinkedIn 2 MB caps as fact; `ats-constraints.md:84` and `cv-standards-italy-2026.md:79` mark them UNVERIFIED.

Everything else is overstatement, arithmetic, missing facts, or a link that no longer works. Four verified facts are absent from the corpus: Workday does not auto-fill Languages or Skills; Lever publishes 10 MB plus an explicit parse-format list and "cannot parse information from image files"; Indeed's Italian help page is the only first-party statement on text boxes; PDF/A font embedding is documented in the PDF Association FAQ, not on the page the document cites.

## 3. Conflicts

### 3.1 Between the reports: is `sources.md` generated?

- ATS report (row 14): the sentence "This file is generated from the links that appear in the documents themselves" has no tooling behind it.
- EU/Italy report (closing section): "Keep `sources.md` generated as it is: it already mirrors the links in the documents."
- Repo: no generator (section 1). The ATS report is correct; the EU/Italy recommendation rests on a false premise. Consequence: new sources must be added **inside the documents**, and `sources.md` needs a manual edit or a real generator.

### 3.2 Between a report and the repository: the LinkedIn 2 MB row

- Design report E25 states that `cv-standards-italy-2026.md:79-80` "riportano la formula verificata" for LinkedIn.
- Actual line 80: "The 2 MB figure is third-party and conflicts with a reported 5 MB elsewhere; LinkedIn's pages checked publish no limit - UNVERIFIED."
- Design report mischaracterizes the line; the line is also stale against `ats-constraints.md:89`, which records the verified sentence "we recommend a file size less than 2MB". Both need fixing, in opposite directions.

### 3.3 Europass language count

`cv-standards-europe-2026.md:37` keeps a 29/30/31 contradiction, and the earlier review note (`artifacts/research/knowledge-docs-source-review.md`) treats it as live. Current pages: `create-europass-cv` says 31, and the FAQ accordion lists 31. The 29/30 figures are not reproducible. Both the document and the earlier note are superseded.

### 3.4 Genuine source conflicts that must stay

- Header and footer: Greenhouse lists them as a parse cause; Oracle's legacy parser "can detect text in the header and footer"; Microsoft states screen readers do not scan Headers or Footers. Body-only remains the only cross-explanation-safe choice.
- Germany (Arbeitsagentur): "Bewerbungsfoto: Dies ist kein Muss mehr" while the same page tells candidates a photo makes a good impression. The document already preserves this.
- Third-party Europass ATS tests disagree (`matchresume.ai` reports field failures, `vinlyeepro.com` reports clean text). Secondary evidence only.

### 3.5 Input integrity

- The ATS report's evidence table skips row 12 (runs 11 then 13). No content is missing; one row was never supplied.
- Two URLs are abbreviated in that report (Greenhouse supported formats as `...360052218132-...`; Workday as `.../hdc1552497830785.html`). Both were reconstructed from the repository's existing citations and are marked below.
- The EU/Italy report gives two different `lavoro.gov.it` paths for the ASR 2025 pages (one with `/pagine/`, one with `/focus/`). Both are preserved verbatim; only the first was reported as rendered.

## 4. Findings by target file

### 4.1 `docs/knowledge/ats-constraints.md`

| Line | Current claim | Status | Action |
|---|---|---|---|
| 26 | Indeed "still suggests sans-serif because 'some ATS systems may struggle to read serif characters'", while listing Times New Roman | Drift. The current page names Arial, Calibri and Verdana and carries no serif warning | Keep the Greenhouse half (font family absent from its cause list). Drop the quoted sentence or re-quote the page as it now reads |
| 75 | Indeed's guidance is to mirror the advert only "purché corrisponda alle abilità reali" | Drift. Current wording: keywords usable "quando descrivono davvero le proprie esperienze e competenze" | Replace the quote; the rule itself survives |
| 76 | "Indeed describes the scan as top to bottom and left to right and warns against reordering blocks" | Drift. No such statement on the current page | Keep the placement advice as a project rule, remove the attribution |
| 77 | "Indeed warns that not every system recognises abbreviations" | Drift | Keep the Greenhouse half only |
| 84 | "Screening software generally prefers `.docx`" | Inverted. Source: PDF and `.docx` are both "tra i formati più utilizzati", and "alcuni ATS possono invece elaborare più facilmente i file .docx" | Rewrite. Keep the extension and 5 MB cells UNVERIFIED, now with a stated reason: Indeed's job-seeker help page publishes no size limit and no extension list |
| 86 | Workday: "No published format list was confirmed" | Correct for the pages read (both dated 2023-06-23) | Add the unused verified line: "Workday doesn't auto-fill fields you configure as hidden or these fields: Languages, Skills" |
| 87 | SAP: Word, PDF or plain text; 5 MB default, raisable to 10 MB | VERIFIED (KBA renders as "SAP Knowledge Base Article - Public") | No change. Optionally note that the KBA is public, not login-gated |
| 88 | Oracle Taleo formats and 100 KB | VERIFIED, but only in the 21B "Using Legacy Recruiting" book (created 2021-05-06). 22b/25b/26b redirect to the docs index; the current `otfru` book index renders empty | Date-tag the row as 21B legacy |
| 89 | LinkedIn: Word or PDF, "less than 2MB", four most recent | VERIFIED verbatim. Site shows only a relative date ("Last updated: 8 months ago") | No change except a retrieval date |
| 91 | "Indeed warns that an unusual format can stop the software reading the information" | Overstated. Current text: "possono rendere più difficile l'acquisizione delle informazioni" | Soften to the source wording |
| 92 | "Stay under the tightest verified ceiling, LinkedIn's recommended 2 MB" | Correct only while the word "recommended" is kept and the ranking is recomputed (Lever 10 MB, SAP 5 MB, Greenhouse parse 2.5 MB, Taleo 100 KB) | Keep the distinction; the ranking sentence needs the new rows |
| 8, 9, 11, 13, 14, 18 | Greenhouse causes, 2.5 MB parse cap, 100 MB upload | VERIFIED (page `updated_at` 2026-03-02; formats page 2026-08-19) | None |
| 15, 16 | Icon fonts, QR codes | Still no vendor statement | Keep UNVERIFIED |
| 97 | Text-selection test | Fine | Add Lever's own test ("try highlighting the text") as independent corroboration |
| new | Lever: 10 MB, parses Word (incl. `.docx`), PDF, RTF, WordPerfect, HTML, MS Office HTML, ODF, "cannot parse information from image files (like JPG or PNG)" | VERIFIED content, no update date shown | New row near line 90 |
| n/a | iCIMS, SmartRecruiters, Workable, Ashby | No first-party parse documentation located; only SEO aggregators | Do not add rows from aggregators |

### 4.2 `docs/knowledge/career-change-and-age.md`

| Line | Current claim | Status | Action |
|---|---|---|---|
| 55 | "It is also illegal in access to employment in the European Union" | Correct but incomplete. Directive 2000/78/EC art. 6 and D.Lgs. 216/2003 art. 3(4-bis)/(4-ter) allow age-differentiated treatment justified by legitimate employment or labour-market aims | Add the exception; the document's own thesis ("the countermeasures work at the margins") is unaffected |
| 99 | "General and specific worker safety training: 6 hours every 5 years" | Wrong as stated. ASR 17-04-2025 (Rep. atti 59/CSR, GU n. 119 of 24-05-2025) abrogates the previous training agreements and states "la formazione generale costituisce credito formativo permanente" | Split into two rows: general training (permanent credit), specific training (periodic; exact hours UNVERIFIED until Allegato I, Parte II, 2.1 is read) |
| 97 | Workplace first aid, 3 years, D.M. 388/2003 | Page loads, no "aggiornamento ... tre anni" text extractable | Keep UNVERIFIED |
| 98, 100, 101, 102 | Fire-fighting, forklift, CQC, ISO 9606-1 | Not re-read this pass | Leave as is; still unverified |
| 54 | "documented by field experiments and official reports" | Eurobarometer 2972 (52% name age as the most disadvantaging criterion) was reported by the search layer only, MEDIUM | Either add the citation with a caveat or leave the sentence unsourced |
| n/a | L. 68/1999 art. 3 (quota di riserva) | Exists and is verifiable, but belongs to `italian-person-document-evidence.md`, whose disability row has no citation | Out of scope here; note for that file |

### 4.3 `docs/knowledge/cv-standards-europe-2026.md`

| Line | Current claim | Status | Action |
|---|---|---|---|
| 15 | UK: "MUST NOT include: do not include your age or your date of birth" and "MUST NOT" for nationality | Overstated. Source: "You should not include your age, your date of birth, whether you're married or your nationality." VERIFIED-DIRECT | Change to "should not" and label it DWP guidance, not law |
| 37 | Europass 29 / 30 / 31 | Stale. Both current pages say 31 | Delete the paragraph or replace it with a dated statement of 31 |
| 34, 35 | "Europass does not translate", sensitive-data guidance | Not re-read this pass | Keep |
| 39 | Third-party ATS tests conflict | Correct as a description of secondary sources | Keep, with the commercial-interest caveat already present |
| Germany row | Photo contradiction, voluntary family status, 1-2 pages, tabular reverse chronology, 3-5 bullets, signature not required | VERIFIED, including the contradiction | None |
| France row | CV not legally defined, no text on drafting, age may be included, optional photo, Cnav at 55 | VERIFIED (French page "Vérifié le 20-02-2026") | Cite the French page for dates; the English variant is an automatic translation |
| EURES sections | Accounts deactivated 31-03-2025; Europass from 01-04-2025; consent basis under Reg. (EU) 2018/1725; listed optional fields; no automated decision-making | VERIFIED verbatim | None |
| AT, PL, SE, NL, BE, IE, ES rows | Various | Not re-read this pass | Keep UNVERIFIED as marked |

### 4.4 `docs/knowledge/cv-standards-italy-2026.md`

| Line | Current claim | Status | Action |
|---|---|---|---|
| 38 | "the supervisory authority's provisions cover job candidates including CVs sent spontaneously", citing docweb 9124510 | Wrong provision. 9124510 is the 5 June 2019 provision on special categories (genetic, health, research); its text contains no "candidat", "curriculum" or "selezion" | Re-anchor to GDPR arts. 5(1)(c) and 9, and only cite a Garante act after reading one: docweb 9983415 (APL code of conduct, 11-01-2024, GU n. 55 of 06-03-2024, carries a model candidate notice) or docweb 40173 (1998, temporary-work market, explicitly about CVs). Neither was opened |
| 79 | Indeed formats; "the widely repeated 5 MB cap is not confirmed on Indeed's own help pages - UNVERIFIED" | The negative now has a primary basis: `https://www.indeed.com/help/job-seekers/articles/11314976176141-domande-frequenti-creare-caricare-e-gestire-un-file-cv` states no size limit and no extension list | Keep UNVERIFIED, improve the stated reason |
| 80 | LinkedIn: "pages checked publish no limit - UNVERIFIED" | Stale and wrong: `a510363` states "we recommend a file size less than 2MB" | Replace with the verified recommendation, keeping "recommendation, not upload limit" |
| 36, 37 | Age and nationality protected; access to employment including selection criteria | VERIFIED, text in force 1-2-2022, "vigente al 28-11-2026" | None, but the age exception belongs in `career-change-and-age.md` |
| Section 5 | Bonus ZES 2026 art. 3: 100% exemption excl. INAIL, 650 EUR/month/worker, 24 months, hires 1-1-2026 to 31-12-2026, <=10 employees, ZES site, worker >=35 and unemployed >=24 months, net employment increase, no dismissals in the preceding 6 months, Reg. (UE) 651/2014 | VERIFIED verbatim | Add the budget ceilings (26 M EUR 2026, 60 M EUR 2027, 34 M EUR 2028, art. 3(8)) and art. 3(4) (rehire under the same relief). Note the hiring window closes 31-12-2026 |
| Section 5 | Law 92/2012 art. 4(8)-(11): 50% for 12 months, >=50 years and >12 months unemployed, 18 months if converted, "nel rispetto del regolamento (CE) n. 800/2008" | VERIFIED text; the "expired basis" reading is an inference (Reg. 800/2008 art. 44 was not opened) | Convert the inference to a citation or label it |
| Section 3 | inPA: SPID, CIE, CNS or eIDAS; CV compiled in all sections; ANAGRAFICA fields auto-filled from the identity provider and not editable; L. 165/2001 art. 35-ter basis | VERIFIED | Keep. Whether the inPA CV is a *dichiarazione sostitutiva* stays UNVERIFIED |
| 81 | inPA "PDF downloadable" | Not stated on the FAQ as read | Mark UNVERIFIED or drop |
| 82 | ClicLavoro Basilicata: SPID access, CVs and vacancies published, Avvisi Pubblici | VERIFIED | None |
| Section 3 | CPI: DID release, orientation, counselling, short training, matching, EURES advisers in many CPIs | VERIFIED | None |
| Section 3 | InfoJobs Italia closed | Page redirects to a closed notice; the 31-12-2025 date rests on the indexed article, whose body no longer renders (MEDIUM) | Keep with the date caveat |
| Sections 4 | D.P.R. 445/2000 arts. 46-47 | VERIFIED | None |
| Section 2 | Photo, marital status, children | No statute located; rests on minimisation | Keep UNVERIFIED as marked |

### 4.5 `docs/knowledge/design-principles-for-documents.md`

| Line | Current claim | Status | Action |
|---|---|---|---|
| 58, 111 | "Around 80 characters per line is the target"; checklist "longer than about 80 characters" | Unsourced in this file, and 80 is WCAG 1.4.8's **maximum** (AAA), not a target. `typography-and-print.md:42` states the kit accepts about 100 | Cite 1.4.8 as a maximum, name the accepted measure, and point at `typography-and-print.md` |
| 62 | "9.5 pt for body text is a practical floor" | Contradicts `theme.py:116` (`DESIGNED_TYPE` body 9.2) and `typography-and-print.md:18` | State which floor applies to which variant, or fix the theme |
| 77 | "Contrast targets for text are the same on paper as on screen: 4.5:1 ... 3:1" | Overconfident. WCAG ratios describe rendered screen luminance; the non-web bridge is WCAG2ICT (Group Note, 11 Dec 2025), which covers A and AA only. Paper has no normative equivalent: ink, stock and lighting change real contrast | Reword to "reasonable proxy, not a normative requirement" and cite WCAG2ICT |
| all | No normative citation for 80 characters or the 4.5:1/3:1 thresholds | Gap | Add the two W3C links inside this document; `sources.md` mirrors in-document links |

### 4.6 `docs/knowledge/typography-and-print.md`

| Line | Current claim | Status | Action |
|---|---|---|---|
| 8 | "No authoritative source fixes before/after paragraph spacing" | Unfalsifiable negative | "None of the sources consulted here fixes ..." |
| 18, 24 | "Large print begins at 14 pt" | Overstated. WCAG: large scale is 18 pt, or 14 pt **bold**. Note 5 mentions 14 pt as "the minimum size for large print", which is where the error comes from | "18 pt, or 14 pt if bold, so a 10 pt CV is not large print" |
| 30 | Metric substitutes cited to the Arch wiki | Secondary (community wiki) | Add `https://github.com/liberationfonts/liberation-fonts` ("aims at metric compatibility with Arial, Times New Roman, and Courier New") |
| 42 | "WCAG's target is no more than 80 characters ... this kit accepts about 100" | Correct and honest | None |
| 47 | "+about 10% more lines and about 20% less usable area" | Arithmetic error: lines +14.8%, per-line +15%, total +32%; area -16.8% | Fix the numbers; "roughly three pages" still holds (about 1.32x for equal content) |
| 54 | "a hue change counts as a distinction only with 3:1 luminance contrast or more" | Overstated. 1.4.1 accepts any other visual means; 3:1 *counts as* an additional distinction | Reword per WCAG's own sentence |
| 69 | Accent 2.5:1, primary 1.2:1 in greyscale | Values correct (2.44, 1.25) but depend on conversion weights: most converters use Rec.601 luma, not the WCAG coefficients | Add the caveat; the qualitative conclusion holds |
| 73 | "300 ppi at final size is the prepress standard" | Partly supported. Adobe: "considered the industry standard for producing high-quality prints"; elsewhere 220 ppi is "usually sufficient" on inkjet, and 1.5 to 2x screen frequency for halftones | Drop "prepress"; attribute to Adobe and add the caveat |
| 81 | ICAO: "Submitted portraits should be 45.0 mm x 35.0 mm" | Quote exists in 3.9.1.2 of Doc 9303 Part 3, but it is a "should", and 3.9.1.1 gives a "minimum width of 35 mm" | Quote both, with the modal verbs |
| 81 | Italy's passport sheet allows 35-40 mm width, face 70-80% | PDF not parseable by the extraction engine; official questura/MAECI pages reached by search agree, 35 x 45 mm being the common format | Mark as not machine-verified or replace with the questura/MAECI page |
| 93 | "Word otherwise names the generator as author and leaves the title empty" | UNVERIFIED, probably conflates `dc:creator` (document author) with `Creator` (generator); `builder.py:87-104` sets both from the model | Reword to what is checkable, or measure one export with `pdfinfo`/`exiftool` |
| 93 | Document Inspector link | HTTP 404 ("Sorry, page not found") | Remove from this line and from `sources.md:81`, or replace |
| 94 | "-1b is Level B (visual reproduction, embedded fonts, device-independent colour)" | Not on the cited page. `pdfa.org/resource/iso-19005-pdfa/` says only "minimal set of requirements for the reliable reproduction of a document's visual appearance", and for -1a "-improve accessibility and reliable text extraction". The FAQ does support embedding: "without embedded fonts you don't have a valid PDF/A file"; "everything necessary ... including fonts, colour profiles, images" | Re-support the claim with `https://pdfa.org/pdfa-faq/` |
| 94 | "Platform caps are 5 MB (Indeed) and 2 MB (LinkedIn)" | Contradicts `ats-constraints.md:84,92` and `cv-standards-italy-2026.md:79-80` | Delete, or "LinkedIn recommends under 2 MB (verified); Indeed's cap is not published (UNVERIFIED)" |
| 94 | PDF/A levels -1b, -2u, -1a, -2a | Incomplete: the cited page also lists PDF/A-3 (embedded files) and PDF/A-4 (PDF 2.0, level -4e) | Extend the enumeration |
| 100 | "headers or footers (parsers and screen readers skip them; Microsoft says ...)" | Attribution merged. Microsoft speaks only of screen readers; parser behaviour comes from Greenhouse | Split the two attributions |
| new | Tagged PDF | `https://pdfa.org/resource/iso-14289-pdfua/` supports it: PDF/UA-1 = ISO 14289-1:2014, PDF/UA-2 = ISO 14289-2:2024, and states conformance "does not necessarily ensure accessibility" and does not cover colour or contrast | Add, replacing the passing mention |
| intro (4) | "WCAG addresses web content, so its figures serve here as thresholds" | Right instinct, missing source | Add `https://www.w3.org/TR/wcag2ict-22/` and note it covers A/AA only, so 1.4.8 (AAA) is a heuristic here |

### 4.7 `docs/knowledge/sources.md`

| Line | Issue | Action |
|---|---|---|
| 5 | "This file is generated from the links that appear in the documents themselves" - false | Delete the sentence, or write the generator. Until then the registry is maintained by hand |
| 19 | `https://support.indeed.com/hc/en-ca/articles/11314976176141-FAQs-Creating-Uploading-and-Managing-a-Resume-File` | Pre-migration form that 301s; the read page is `https://www.indeed.com/help/job-seekers/articles/11314976176141-domande-frequenti-creare-caricare-e-gestire-un-file-cv` |
| 20 | `https://support.indeed.com/hc/en-gb/articles/4408783727629-Uploading-a-CV-file-to-your-profile` | Pre-migration form; replace with the canonical help URL in the citing document |
| 36 | ESCO URI ends with a stray backtick: `...-ffb7b1de5654`` | Remove the backtick |
| 79 | `https://pdfa.org/resource/iso-19005-1-pdf-a-1/` returns HTTP 403 to automated fetching (already noted inline at `typography-and-print.md:89`) | Keep, but add the FAQ URL as the usable primary |
| 81 | Document Inspector URL | 404; remove |
| 82 | `https://support.microsoft.com/en-us/office/make-your-word-documents-accessible-to-people-with-disabilities-d9bf3683-...` | Pre-migration form; canonical is `/en-us/accessibility/word/...` |
| missing | WCAG2ICT, PDF/UA, PDF/A FAQ, Liberation fonts, Lever, Indeed help page | Since the registry mirrors in-document links, add them in the documents first, then reconcile |

## 5. Prioritized change list

**P0 - a reader who follows the link today finds the document contradicted**

1. `ats-constraints.md:26,75,76,77,84,91` rewritten against the Indeed Italia page as edited 2026-11-06.
2. `cv-standards-italy-2026.md:38` Garante citation replaced (GDPR first; Garante act only after reading one).
3. `cv-standards-italy-2026.md:80` LinkedIn row updated to the verified recommendation.
4. `typography-and-print.md:94` caps sentence deleted or restated.
5. `typography-and-print.md:93` and `sources.md:81` 404 link removed.
6. `typography-and-print.md:94` PDF/A -1b claim re-supported by the PDF Association FAQ.
7. `cv-standards-europe-2026.md:37` Europass 29/30/31 paragraph dropped.
8. `cv-standards-europe-2026.md:15` "MUST NOT" to "should not".
9. `career-change-and-age.md:55` age-based justification exception added.
10. `career-change-and-age.md:99` ASR 59/2025 split into general (permanent credit) and specific (periodic) training.

**P1 - wrong number or wrong attribution, low risk of misleading a reader**

11. `typography-and-print.md:24` large print is 18 pt or 14 pt bold.
12. `typography-and-print.md:47` arithmetic corrected to +32% height, -17% area.
13. `design-principles-for-documents.md:58,111` 80 characters as a maximum, not a target; align with `typography-and-print.md:42`.
14. `design-principles-for-documents.md:62` 9.5 pt floor against `theme.py:116` 9.2 pt.
15. `design-principles-for-documents.md:77` paper contrast as proxy; add WCAG2ICT.
16. `typography-and-print.md:54` 3:1 counts as an additional distinction, not the only one.
17. `typography-and-print.md:73` 300 ppi attributed to Adobe as "industry standard", with the 220 ppi inkjet caveat.
18. `typography-and-print.md:81` ICAO "should" and "minimum width of 35 mm"; the Italian PDF marked as not machine-verified.
19. `typography-and-print.md:8` unfalsifiable negative reworded.
20. `typography-and-print.md:69` conversion-weight caveat.
21. `ats-constraints.md` new Lever row, Workday Languages/Skills line, Oracle 21B date tag.
22. `sources.md` generated sentence, canonical URLs, stray backtick.
23. `cv-standards-italy-2026.md` section 5 budget ceilings and art. 3(4).

**P2 - labeling and completeness**

24. Add WCAG2ICT, PDF/UA, PDF/A FAQ and Liberation fonts to the documents that rely on them.
25. Label as PROJECT RULE or heuristic: two pages, 10-14 keywords, one column, 80 characters, 1.5 leading, 9.5 pt floor, 10 mm trim clearance.
26. Keep every UNVERIFIED entry in section 7; absence of a contradicting source is not proof.
27. Split screen-reader evidence (Microsoft) from parser evidence (Greenhouse) at `typography-and-print.md:100`.

## 6. Source inventory

55 distinct URLs appear across the three reports. 51 are primary (authority that owns the rule, product, law or standard); 4 are not (3 PDF Association pages, which publish the standard's summary rather than the ISO text, and 1 community wiki). One is broken. Two were abbreviated in the source report and reconstructed from the repository's existing citation.

| # | URL | Class | Level |
|---|---|---|---|
| 1 | https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse | primary | REPORTED-READ, `updated_at` 2026-03-02, `outdated:false` |
| 2 | https://support.greenhouse.io/hc/en-us/articles/360052218132-Supported-formats-for-resumes-cover-letters-and-other-candidate-uploads | primary | REPORTED-READ (`updated_at` 2026-08-19); URL reconstructed from `sources.md` |
| 3 | https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/candidates/set-up-prospects-and-candidates/hdc1552497830785.html | primary | REPORTED-READ, last updated 2023-06-23; URL reconstructed from `sources.md` |
| 4 | https://docs.oracle.com/en/cloud/saas/taleo-enterprise/21b/otrec/candidate-management.html | primary | REPORTED-READ, 21B, `dcterms.created` 2021-05-06; 22b/25b/26b redirect |
| 5 | https://userapps.support.sap.com/sap/support/knowledge/en/2081556 | primary | REPORTED-READ, public KBA, no date shown |
| 6 | https://www.linkedin.com/help/linkedin/answer/a510363 | primary | REPORTED-READ, relative date only |
| 7 | https://it.indeed.com/guida-alla-carriera/cv-lettere-presentazione/software-ats-cv | primary | REPORTED-READ, "Aggiornato in data 6 novembre 2026"; 403 to this pass |
| 8 | https://www.indeed.com/help/job-seekers/articles/11314976176141-domande-frequenti-creare-caricare-e-gestire-un-file-cv | primary | REPORTED-READ |
| 9 | https://www.unicode.org/faq/private_use.html | primary | REPORTED-READ |
| 10 | https://support.microsoft.com/en-us/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities | primary | REPORTED-READ, `ms.date` 04/06/2026 |
| 11 | https://help.lever.co/s/article/Adding-and-deleting-resumes | primary | REPORTED-READ, no date shown |
| 12 | https://help.lever.co/s/article/Understanding-Resume-Parsing | primary | REPORTED-READ, no date shown |
| 13 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-07-09;216~art3 | primary | REPORTED-READ, in force 1-2-2022, "vigente al 28-11-2026" |
| 14 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32000L0078 | primary | REPORTED-READ (arts. 3, 6) |
| 15 | https://europa.eu/eurobarometer/surveys/detail/2972 | primary | search-layer only, MEDIUM |
| 16 | https://www.gazzettaufficiale.it/atto/serie_generale/caricaArticolo?art.codiceRedazionale=26A03291&art.dataPubblicazioneGazzetta=2026-06-27&art.flagTipoArticolo=0&art.idArticolo=3&art.idGruppo=1&art.idSottoArticolo=1&art.idSottoArticolo1=10&art.progressivo=0&art.versione=1 | primary | REPORTED-READ, GU 27-06-2026 |
| 17 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2012-06-28;092~art4 | primary | REPORTED-READ, commi 8-11 |
| 18 | https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9124510 | primary | VERIFIED negative: no candidate/CV text |
| 19 | https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX%3A32016R0679 | primary | standard text, not re-fetched |
| 20 | https://www.lavoro.gov.it/temi-e-priorita/salute-e-sicurezza/focus/pagine/accordo-stato-regioni-del-17042025-materia-di-formazione | primary | REPORTED-READ, Rep. atti 59/CSR, GU 119 of 24-05-2025 |
| 21 | https://www.lavoro.gov.it/temi-e-priorita-salute-e-sicurezza/focus/accordo-stato-regioni-17042025-allegato | primary | REPORTED-READ (contents page only) |
| 22 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.ministeriale:2003-07-15;388~art3 | primary | page loads, text not extractable |
| 23 | https://www.inpa.gov.it/faq-domande-e-risposte/ | primary | REPORTED-READ |
| 24 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2001-03-30;165~art35ter | primary | REPORTED-READ |
| 25 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2000-12-28;445~art46 | primary | REPORTED-READ |
| 26 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2000-12-28;445~art47 | primary | REPORTED-READ |
| 27 | https://lavoro.regione.basilicata.it/servizio/cliclavoro-basilicata/ | primary | REPORTED-READ |
| 28 | https://www.lavoro.gov.it/sportello-unico-digitale/ricerca-di-occupazione/ricerca-di-occupazione-e-assistenza-centri-limpiego | primary | REPORTED-READ |
| 29 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1999-03-12;68~art3 | primary | REPORTED-READ, thresholds not read off the page |
| 30 | https://eures.europa.eu/looking-work-europe-heres-how-changes-eures-portal-affect-you-2025-03-18_it | primary | REPORTED-READ, article 18-03-2025 |
| 31 | https://eures.europa.eu/data-protection-statements/data-protection-statement-and-specific-terms-and-conditions-use-eures-portal-services_en | primary | REPORTED-READ |
| 32 | https://europass.europa.eu/en/create-europass-cv | primary | REPORTED-READ + search-layer, 31 languages |
| 33 | https://europass.europa.eu/en/faq?page=1&title= | primary | REPORTED-READ, accordion lists 31 |
| 34 | https://www.arbeitsagentur.de/bildung/bewerbung/lebenslauf | primary | REPORTED-READ, photo contradiction confirmed |
| 35 | https://www.service-public.gouv.fr/particuliers/vosdroits/F33336 | primary | REPORTED-READ, verified 20-02-2026 |
| 36 | https://nationalcareers.service.gov.uk/careers-advice/cv-sections | primary | VERIFIED-DIRECT this pass |
| 37 | https://assistenza.infojobs.it/hc/it/articles/23116648861084-CHIUSURA-INFOJOBS-ITALIA | primary | redirects to closure notice; body no longer renders, MEDIUM |
| 38 | https://support.microsoft.com/en-gb/office/inspect-document-b0088a7a-d482-4b87-b762-7c94c7c71e23 | primary | BROKEN, HTTP 404 |
| 39 | https://pdfa.org/resource/iso-19005-pdfa/ | trade association | REPORTED-READ |
| 40 | https://pdfa.org/pdfa-faq/ | trade association | REPORTED-READ |
| 41 | https://pdfa.org/resource/iso-14289-pdfua/ | trade association | REPORTED-READ |
| 42 | https://www.w3.org/TR/wcag2ict-22/ | primary | REPORTED-READ, Group Note 11 Dec 2025, A/AA only |
| 43 | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum | primary | REPORTED-READ |
| 44 | https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation | primary | REPORTED-READ, 1.4.8 verbatim |
| 45 | https://www.w3.org/WAI/WCAG22/Techniques/failures/F88 | primary | REPORTED-READ |
| 46 | https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast | primary | REPORTED-READ |
| 47 | https://www.w3.org/WAI/WCAG22/Understanding/use-of-color | primary | REPORTED-READ |
| 48 | https://www.w3.org/WAI/WCAG22/Understanding/resize-text | primary | REPORTED-READ |
| 49 | https://www.icao.int/sites/default/files/publications/DocSeries/9303_p3_cons_en.pdf | primary | extracted text, 3.9.1.1/3.9.1.2, MEDIUM |
| 50 | https://www.poliziadistato.it/statics/10/fotografia_passaporto_web.pdf | primary | UNVERIFIED, PDF not parseable |
| 51 | https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/resize-adjust-resolution/resolution-specs-for-printing-images.html | primary (vendor guidance) | REPORTED-READ |
| 52 | https://wiki.archlinux.org/title/Metric-compatible_fonts | secondary (community wiki) | REPORTED-READ |
| 53 | https://github.com/liberationfonts/liberation-fonts | primary (upstream project) | REPORTED-READ |
| 54 | https://www.iso.org/standard/36631.html | primary | REPORTED-READ via search (iso.org 403 to scrapers): ISO 216:2007 |
| 55 | https://www.iso.org/standard/77583.html | primary | REPORTED-READ via search: ISO 536:2019 |

Leads cited in the reports but not opened, therefore not sources yet: `https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/40173`, `https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9983415`, Reg. (CE) 800/2008 art. 44 on EUR-Lex, ASR 59/2025 Allegato I Parte II 2.1.

## 7. UNVERIFIED register

- Indeed upload size limit and accepted extensions (`ats-constraints.md:84`, `cv-standards-italy-2026.md:79`).
- Lever and LinkedIn absolute edit dates (sites publish relative labels only).
- Icon-font and QR-code parser behaviour (`ats-constraints.md:15,16`).
- Whether any ATS vendor requires PDF/A, tagged PDF or PDF/UA. A negative claim of this shape is not provable by absence (`ats-constraints.md:92`).
- Oracle 25B/26B behaviour: the 100 KB and header/footer statements are confirmed only in the 21B legacy book.
- Workplace first-aid refresh (D.M. 388/2003), fire-fighting (D.M. 2 settembre 2021), forklift, CQC, ISO 9606-1 (`career-change-and-age.md:97-102`).
- Specific worker-training refresher hours in ASR 59/2025 (`career-change-and-age.md:99`).
- Austria, Poland, Sweden, Netherlands, Belgium, Ireland, Spain PES rows (`cv-standards-europe-2026.md`).
- Europass "no automatic recognition" and "does not translate" quotes; ESCO occupation URI example; whether any EU source requires or forbids printing ESCO identifiers.
- Whether the inPA CV is formally a *dichiarazione sostitutiva*; the inPA "PDF downloadable" claim.
- Reg. (CE) 800/2008 art. 44 expiry, and therefore the "expired basis" reading of Law 92/2012.
- Italy's passport-photo sheet (`poliziadistato.it` PDF unreadable here).
- Word's PDF metadata behaviour as described at `typography-and-print.md:93`.
- 300 ppi as a "prepress standard" (Adobe says "industry standard"; nothing normative located).
- Whether the phrase "parsers skip headers and footers" has any vendor statement beyond Greenhouse's cause list.

## 8. Open questions and what would settle them

1. Does Oracle's current `otfru` Recruiting book still state the 100 KB limit and header/footer detection? Settle by locating the topic URL inside `otfru` or an Oracle support answer for 25B/26B, then either keep the 21B citation as dated history or replace it.
2. Does Indeed publish any upload ceiling? Settle only with an explicit Indeed help sentence. Otherwise the UNVERIFIED stays, which the current text already handles correctly.
3. Which Garante act covers candidate data? Read docweb 9983415 (APL code of conduct, GU 55/2024) or docweb 40173 before citing; until then, GDPR arts. 5(1)(c) and 9 carry the claim.
4. What are the specific-training refresher hours and the wording of the general-training credit? Read Allegato I, Parte II, 2.1 of ASR 59/2025.
5. Is `wcag2ict` the right bridge for the 80-character and 1.5-leading heuristics? It covers A and AA only, so 1.4.8 stays a heuristic and should be labelled as one.
6. Does a Word export really put the generator in `dc:creator`? Export one `.docx` and read Title/Author with `pdfinfo` or `exiftool`.

## 9. Limits of this pass

- The Indeed Italia page returned 403 (Cloudflare) from this host; the drift finding rests on the ATS report's read plus a search-layer summary.
- Only one external page (NCS) was re-read directly. The remaining external claims are REPORTED-READ and inherit the reports' own caveats.
- No PDF was read page by page; the ICAO quote is extraction-based and the Polizia di Stato sheet was not readable.
- No Word-to-PDF export was produced.
- The repository has no link checker, so the 404 and the stale redirects were found by the reports, not by CI.
- No target knowledge file and no application source was edited.
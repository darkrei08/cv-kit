# Italian person-document evidence model

Use this document when `cv-kit` receives Italian employment, payroll, contribution, certificate, or disability-related documents in addition to a CV. It defines what each source can prove, what it cannot prove, and what must remain outside the ordinary CV. It is an evidence model, not legal, tax, pension, medical, or employment advice.

## Quick path

1. Classify every file before extracting fields.
2. Preserve verbatim text, page/source identifiers, and extraction method.
3. Create proposals only when a source supports the value; require human acceptance.
4. Compare accepted facts with the target job and report missing or conflicting evidence.
5. Render only the minimum necessary data for the selected Italian channel.

## Selected market

The verification corpus targets the Italian industrial technical-maintenance market: manutenzione elettrica, automation, plant maintenance, installation, commissioning, and line supervision. The primary delivery is an ATS-safe CV for private-sector portals and direct applications; a separate portal/public-selection variant is required when the target is CPI, collocamento mirato, or inPA.

This choice follows the repository's synthetic demo profile and existing Italy-focused knowledge base. It is a test market, not a claim about a real person.

## Evidence matrix

| Source | It can support | It cannot support by itself | Required review |
|---|---|---|---|
| Existing CV / work-history document | Names, roles, dates, duties, skills, education, availability, stated achievements | Truth of a claim, current certificate validity, legal eligibility | Mark as self-reported; corroborate important dates and certificates |
| C2 storico / percorso lavoratore | Chronological reported employment relationships, employer, start/end dates, contract/qualification fields when present | Detailed duties, quality of work, skills, achievements, reason for leaving unless explicitly present | Compare periods with CV and INPS; flag gaps and overlaps |
| Payslip / cedolino | Employer, pay period, qualification/level, contract clues, hours, pay components, deductions, contributions, leave/TFR fields | Professional performance, complete job history, eligibility for an incentive, pension rights | Treat numeric fields as payroll evidence; never infer a skill from a pay item |
| INPS contribution statement | Contribution period, contribution type, days/weeks/months, pay/income, employer, notes | Exact duties, achievements, certificate validity, legal entitlement without current official review | Use for chronology and gap detection; preserve management and period |
| Certificate / licence / training record | Title, issuer, date, expiry, credential/reference, related competence | Competence beyond the certificate scope, current validity when expiry is absent | Verify issuer, date, scope, expiry, and whether the target role needs it |
| Target job advert / bando | Required role, skills, level, location, shifts, contract, certificates, channel constraints | Candidate possession of any requirement | Create a target checklist and keep advert version/date |
| Reference / portfolio / work sample | Observable achievement, project, result, tools used, context | Generalise one project into an unbounded claim | Keep quote or artifact link; record what was actually observed |
| Disability/collocamento mirato documents | Only the employment-facing status, eligibility, accommodation, or channel information strictly necessary for the chosen process | Diagnosis, medical history, percentage, unrelated health information | Store separately; disclose only when necessary and authorised |

## Synthetic corpus result

The reproducible corpus in `artifacts/document-platform-verification/synthetic/` provides:

- a technical CV with three synthetic work periods and skills;
- a synthetic payslip with qualification, level, hours, pay, deductions, contributions, leave, and TFR;
- a synthetic C2 with three chronological employment relationships;
- a synthetic contribution statement with management, periods, weeks, income, employer, and notes;
- an image-only payslip for Tesseract OCR.

Available evidence is enough to test extraction and chronology. It is not enough to create a production-ready CV because the following are intentionally missing or unresolved:

- verified identity and contact consent;
- a real target job advert and target location/shift requirements;
- quantified achievements and evidence of reduced downtime or team coordination;
- certificate issuer, credential number, expiry, and renewal status;
- language evidence beyond a self-declared level;
- full contract/CCNL evidence and authoritative qualification mapping;
- explanation for any chronology gap or overlap;
- whether a collocamento mirato statement is relevant and what exact disclosure is authorised;
- references, portfolio, and work samples;
- confirmation that any extracted payroll or contribution value is current and belongs to the same person.

## Agent rules

### Extraction

- Keep source text and interpretation in separate artifacts.
- Record `source_id`, filename hash, media type, extraction engine, OCR languages, page number where available, and review status.
- Preserve uncertainty and conflicts; never resolve them by guessing.
- Treat OCR as evidence requiring visual or source confirmation.

### Proposal and acceptance

- A proposal must quote the supporting text or identify the exact source region.
- `PROPOSED` is not a fact and must not be rendered as accepted CV content.
- Only an explicit human `ACCEPTED` status can update the derived CV snapshot.
- `REJECTED` evidence remains in the audit trail without entering the CV.
- The master CV remains unchanged; market-specific outputs are derived artifacts.

### Italian legal and privacy boundary

- Health and disability information is special-category personal data under GDPR Article 9. Apply minimisation and purpose limitation.
- A standard CV should not contain diagnoses, medical details, disability percentages, or a codice fiscale.
- For a relevant collocamento mirato process, store only the minimum employment-facing statement and channel requirements, separately from ordinary CV facts.
- Payroll, INPS, tax, pension, and incentive calculations require dated official sources and professional review. The agent may organise evidence and identify questions; it must not certify rights or act as a consulente del lavoro.
- Never publish a real person's documents, extracted text, hashes, or generated outputs in the repository.

## Knowledge source policy

Use official INPS, Ministry of Labour, regional CPI, Garante Privacy, Normattiva, and the relevant job portal as primary sources. GitHub projects are implementation references, not law. The GitHub ecosystem findings and license decisions are recorded in `artifacts/research/italian-cv-document-ecosystem.md`.

Re-check dated payroll, INPS, employment incentive, portal, and disability rules before using them for a real person. Mark stale or unsupported statements `UNVERIFIED`.

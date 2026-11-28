# cv-kit document, PDF, OCR, and Italian-market verification report

Date: 2026-11-28
Repository: `/root/git/personale/cv-kit`
Branch at test start: `feature/person-cv-init-scaffold`
Code changes: none. This run added only tracking, synthetic/public test artifacts, research, and knowledge documentation.

## Executive result

- **Local PDF/DOCX/HTML/OCR/update flow:** PASS.
- **Synthetic Italian document corpus:** PASS and reproducible.
- **Official public reference extraction:** PASS; no CF-like or phone-like values were found in the three downloaded PDFs.
- **Windows VM `192.168.87.27`:** NOT RUN. SSH timed out; the Proxmox noVNC console returned `Error 401: No ticket` after a read-only reload.
- **LXC/VM direct execution:** NOT RUN. The current host is not a Proxmox node and has no `qm`, `pct`, `pvesh`, `virsh`, or `winrm` command.
- **GitHub Italian ecosystem research:** completed; no mature, license-safe, end-to-end Italian project was found that combines CV, payslip, C2, INPS, certificates, disability-aware handling, legal citations, and human approval.

## Machines and environments

| Environment | Evidence | Result |
|---|---|---|
| Local host | Debian 13.8, hostname `herdr.lan`; Python 3.12 virtual environment | Tested |
| Local engines | LibreOffice, Java, Pandoc, Tesseract, Ghostscript, WeasyPrint, PyMuPDF, Pillow, python-docx | Available and tested |
| Local Word/docx2pdf | Linux host | Correctly unavailable; not claimed |
| Docker | `/usr/bin/docker` and Docker socket present | Available, but the prior full distro matrix was not rerun in this task |
| Proxmox management CLI | `qm`, `pct`, `pvesh` absent; `/etc/pve` absent | No local Proxmox control plane |
| Windows VM | `192.168.87.27`; SSH attempted with `BatchMode`, `ConnectTimeout=8`, outer timeout 15 s | Connection timed out, exit 255 |
| Windows noVNC | Existing BrowserOS tab for VM 135 `setup-ai-windows-official` | Start was authorized and attempted; reload then showed `Error 401: No ticket` |

No Windows package was installed because the VM session never became reachable. Consequently no `winget`, Office, LibreOffice, Word, Tesseract, or Windows-native `cv-kit` run is claimed.

## Documents used and provenance

### Official public references

These were downloaded as document-shape references, not as personal evidence:

1. INPS, *Manuale Estratto conto Gestione Separata*: `public/inps-gestione-separata-manuale.pdf`  
   URL: https://servizi2.inps.it/servizi/ECParasubordinati/manuali/ECParasubordinati_Manuale_Cittadino.pdf  
   SHA-256: `42c626c60adecd6284dbfd2163e85743bd6094d0f46330cf32d0c9c561817f62`
2. Regione Lazio, *Scheda servizi C2 certificato storico*: `public/lazio-c2-scheda.pdf`  
   URL: https://www.regione.lazio.it/sites/default/files/2025-07/Scheda-servizi-CpI-C2-certificato-storico.pdf  
   SHA-256: `2ef800021f067c045888a9b60a6449e1c689482de4f36f57614b0d60c8c487d07`
3. Ministero del Lavoro, *SIGMA Inclusione - indicazioni operative* with a payslip example: `public/ministero-lavoro-cedolino-indicazioni.pdf`  
   URL: https://www.lavoro.gov.it/temi-e-priorita/europa-e-fondi-europei/focus-on/pon-Inclusione/Documents/SIGMA-Inclusione-indicazioni-operative.pdf  
   SHA-256: `3c3f01a2bc97d1b24fcb0026391155d862fa7421ede30520233426409bb1faf4`

Public PDF extraction produced 37, 1, and 41 pages respectively. All three used deterministic text extraction. A regex scan found zero CF-like matches and zero phone-like matches. The Ministry PDF contains an official contact email; it is retained only as part of a public reference document.

### Synthetic inputs

All synthetic inputs are explicitly marked as invalid demo data. They use `PERSONA DEMO`, `AZIENDA DEMO`, placeholder contact values, and invented amounts:

- `synthetic/cv-source.md`
- `synthetic/payslip-demo.txt` and `payslip-demo.pdf`
- `synthetic/c2-storico-demo.txt` and `c2-storico-demo.pdf`
- `synthetic/contributi-demo.txt` and `contributi-demo.pdf`
- `synthetic/ocr-payslip-demo.txt`, `ocr-payslip-demo.png`, and image-only `ocr-payslip-demo.pdf`

Hashes are in `logs/corpus-sha256.txt`. The source register and safety statement are in `synthetic/README.md` and `public/SOURCES.md`.

## PDF, OCR, and update results

### PDF build and formatting

Command:

```bash
uv run cvkit build artifacts/document-platform-verification/demo-project \
  -o artifacts/document-platform-verification/output/cv-build \
  --normalize-pdf
```

Result: exit 0. LibreOffice generated the DOCX/PDF set and Ghostscript normalization completed. Generated PDFs included ATS, designed, appendix, fascicolo, letters, and motivation variants. The designed PDF was 2 pages; the ATS PDF was 1 page; all generated PDFs had selectable text layers.

QA with the observed ATS length:

```bash
uv run cvkit qa artifacts/document-platform-verification/output/cv-build \
  --directory artifacts/document-platform-verification/demo-project \
  --expect-pages 1
```

Result: exit 0, all 8 recognized outputs passed. The repository's example `--expect-pages 2` remains a documentation/fixture mismatch for this current synthetic demo: it reports one ATS page instead of two. This is recorded as a finding, not hidden.

The full build emitted one expected non-failure warning: Mermaid CLI was unavailable, so the optional timeline was skipped.

### HTML PDF

Command:

```bash
uv run cvkit html artifacts/document-platform-verification/demo-project \
  -o artifacts/document-platform-verification/output/html \
  --designed --normalize-pdf
```

Result: exit 0. Generated `output/html/cv-it.html` and `output/html/cv-it.pdf`.

### Extraction and OCR

`cvkit.ingest.read_document` results:

| Input | Extraction | Result |
|---|---|---|
| `payslip-demo.pdf` | deterministic text extraction | 890 characters; synthetic employer, period, pay, contribution, and net-pay checks found |
| `c2-storico-demo.pdf` | deterministic text extraction | 773 characters; synthetic person, employer, and 2001/2005/2013/2025 chronology found |
| `contributi-demo.pdf` | deterministic text extraction | 1,025 characters; synthetic employer, periods, years, weeks, and contribution values found |
| `ocr-payslip-demo.png` | `OCR via Tesseract (ita+eng); verify every extracted fact` | 335 characters; person, employer, period, role, hours, contributions, IRPEF, net, and TFR checks found |

OCR passed the fixture's recognition checks. It remains evidence for human review, not an accepted CV fact.

### Evidence-preserving update flow

Proposal command used all five synthetic sources (CV, payslip PDF, C2 PDF, contribution PDF, OCR PNG). Result:

- 5 documents extracted;
- `research/extracted/` contains one artifact per source;
- 10 proposals written to `research/suggestions.json`;
- all proposals initially `PROPOSED`;
- `suggestions.md` and `final-content.json` generated;
- updated normalized PDF generated at `output/update-proposed/giulia-bianchi_CV_UPDATED.pdf`.

A second run marked only synthetic `SUG-001` (email) as `ACCEPTED` and used `--apply`:

- exactly `SUG-001` was applied;
- `output/update-applied/giulia-bianchi_CV_UPDATED.pdf` was generated;
- update QA passed with the observed one-page expectation;
- the source `cv_data.py` was not edited.

## Test results

| Check | Result |
|---|---|
| `uv run python -m cvkit doctor` | PASS; all Linux engines available except Word/docx2pdf, as expected |
| `uv run python -m pytest -q` | PASS; 89 tests |
| `uv run ruff check src tests` | PASS |
| `uv run python -m compileall -q src tests` | PASS |
| targeted RTF, OCR, Ghostscript, and update tests | PASS; 4 tests |
| normalized full DOCX/PDF build | PASS; exit 0 |
| full build QA with README's `--expect-pages 2` | FAIL; current ATS output is 1 page |
| full build QA with observed `--expect-pages 1` | PASS |
| designed HTML PDF with Ghostscript normalization | PASS |
| proposal update with five sources | PASS |
| accepted-suggestion update | PASS |
| public reference extraction and PII-pattern scan | PASS; no CF/phone-like matches |
| Windows native run | NOT RUN; connection and noVNC ticket unavailable |
| LXC native run | NOT RUN; no reachable inventory/control command |

The initial targeted command used a misspelled test selector (`analyses` instead of the actual `analyzes`); rerunning the correct four selectors passed. This was an orchestration typo, not a product failure.

## Market data comparison

Selected market: Italian industrial electrical maintenance and plant operations, with private-sector ATS/direct applications as the primary output and separate CPI/collocamento-mirato/inPA variants when relevant.

| Needed for a strong targeted CV | Evidence in corpus | Status |
|---|---|---|
| Role, employer, dates, contract, location | CV + C2 + payslip + INPS fixture | Corroborated synthetically |
| Technical skills and tools | CV only | Self-reported; needs work samples/reference |
| Quantified outcomes, downtime reduction, scope | None | Missing |
| Qualification/level and hours | Payslip fixture | Synthetic corroboration only |
| Contributions and chronology gaps | INPS fixture | Synthetic; no real entitlement proof |
| Certificates, issuer, ID, expiry | Titles only | Missing |
| Language level evidence | Self-declared B1 | Missing certificate or practical evidence |
| Target role, shifts, location, required skills | No job advert | Missing |
| Consent and preferred disclosure | None | Required before real-document processing |
| Disability/collocamento mirato status | Intentionally absent | Must never be inferred; collect only if relevant and expressly authorised |
| References/portfolio/work samples | None | Missing |

The complete evidence model is `docs/knowledge/italian-person-document-evidence.md`.

## Italian GitHub/software findings

The detailed research is `artifacts/research/italian-cv-document-ecosystem.md`. The most useful references are:

- `MarcoLP1822/elabodati`: Italian PDF/previdenza parser and MCP boundary; no license, so ideas only.
- `openaccountants/openaccountants`: dated Italy payroll/INPS skills with citations and disclaimers; AGPL/code plus separate content license.
- `legalize-dev/legalize-it`: versioned Normattiva-derived legislation with source/effective-date tracking; public-domain data claim and explicit non-official disclaimer.
- `AChierici84/BustaPagaHelper`: field-level payslip explanation with local glossary fallback; no license, interaction pattern only.

Recommended future cv-kit practices: source/version register, document-specific schemas, quote-verifiable proposals, immutable master CV, explicit human acceptance, local glossary before LLM explanation, retention/deletion controls, and strict minimisation for health/disability data.

## Errors, limits, and corrections recommended

1. **Windows access:** renew or reopen an authenticated Proxmox/noVNC ticket for VM 135, or expose a bounded Windows OpenSSH endpoint. Then install the repository and dependencies through PowerShell/winget and rerun the exact commands. Do not claim Windows support from the current failed connection.
2. **QA expectation drift:** reconcile the README's `--expect-pages 2` example with the current synthetic ATS output of 1 page. Keep the expected page count explicit per fixture rather than weakening QA.
3. **Windows package proof:** once reachable, verify Python, `uv`, LibreOffice, Word/docx2pdf, Tesseract Italian data, Ghostscript, and WeasyPrint native dependencies separately; record package manager, versions, exit codes, and output hashes.
4. **Provenance depth:** add page/region provenance to extracted fragments before using this as a real-document assistant. Current update artifacts preserve source IDs and hashes but the extracted text is still the main review anchor.
5. **Legal knowledge:** use dated primary Italian sources and mark stale rules `UNVERIFIED`. A GitHub skill is not a substitute for a consulente del lavoro, commercialista, patronato, or lawyer.
6. **P Data Source Stack:** the named skill was not present in the installed skill directories during this session and was not used.

## Artifact index

- `odd/tasks/document-platform-verification.md`: requirements, task routes, and execution log.
- `artifacts/document-platform-verification/public/`: official reference PDFs and source register.
- `artifacts/document-platform-verification/synthetic/`: redacted/synthetic inputs and corpus README.
- `artifacts/document-platform-verification/demo-project/`: copied synthetic demo project plus extracted evidence and suggestions.
- `artifacts/document-platform-verification/output/`: generated DOCX, HTML, PDF, and applied/proposed update outputs.
- `artifacts/document-platform-verification/logs/`: command logs, extraction results, QA output, and SHA-256 manifest.
- `artifacts/research/italian-cv-document-ecosystem.md`: authenticated GitHub and official-source research.
- `docs/knowledge/italian-person-document-evidence.md`: reusable Italian evidence matrix and agent boundary.

All artifacts in this report are synthetic or public references. No real person's documents were added.

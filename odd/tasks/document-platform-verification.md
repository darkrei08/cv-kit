# Document, PDF, OCR, and CV-market verification
Branch: `feature/person-cv-init-scaffold`. This task is read-only against source code; it may create synthetic/public test fixtures, logs, generated outputs, and a report.
Source of truth: this document, repository guidance, observed commands, and saved artifact hashes.

## Specs

- S1: "Verifica localmente il flusso PDF, OCR e raccolta dati per creare un curriculum perfetto, destinato a un determinato mercato."
- S2: "Lavora nella directory `cv-kit`."
- S3: "Adesso c'è anche la possibilità di eseguire dei test localmente su diverse macchine LXC e WM e Windows configurate sull'host Proxmox."
- S4: "Leggi prima README, configurazione, script di test e documentazione del progetto."
- S5: "Individua come raggiungere e usare le macchine LXC, WM e Windows."
- S6: "Verifica la creazione e la formattazione dei PDF."
- S7: "Verifica l'analisi OCR e la qualità dei dati estratti."
- S8: "Usa documenti demo che puoi trovare online."
- S9: "Includi buste paga, C2 storici dell'Inps e lista dei contributi."
- S10: "Usa soltanto documenti pubblici, anonimizzati, redatti o sintetici."
- S11: "Non scaricare né conservare dati personali reali non necessari."
- S12: "Crea test riproducibili e conserva log, output e documenti generati."
- S13: "Determina quali dati servono per creare un curriculum destinato a un determinato mercato."
- S14: "Scegli il mercato sulla base del progetto e documenta questa scelta."
- S15: "Confronta i dati disponibili con quelli necessari e segnala ogni dato mancante."
- S16: "Non modificare il codice, salvo correzioni minime necessarie per eseguire i test."
- S17: "Produci un report con: macchine e ambienti testati; documenti usati e relativa provenienza; risultati PDF e OCR; test superati e falliti; errori, limiti e dati mancanti; file generati e percorsi degli artefatti; correzioni consigliate; verifiche non eseguibili e relativo motivo."

## Tasks

- T1 (S2-S5): Read repository guidance and map approved local/remote test targets. Route: read-only exploration. Commit: pending.
- T2 (S8-S12): Build or obtain only public, redacted, synthetic, or blank-form inputs and define reproducible corpus hashes. Route: safe fixture preparation. Commit: pending.
- T3 (S6-S7, S12): Run local and reachable-target PDF/OCR tests, preserving logs and generated artifacts without changing source code. Route: verification. Commit: pending.
- T4 (S1, S13-S15): Select and document a market grounded in the project, map available evidence to required CV fields, and list missing data. Route: analysis. Commit: pending.
- T5 (S16-S17): Produce the report, verify paths/hashes/results, and record unavailable environments honestly. Route: report and final checks. Commit: pending.

## Log

- L2: Repository and target mapping completed. The project supports PDF/DOCX/HTML generation, PyMuPDF QA, Tesseract OCR, Pandoc/LibreOffice source extraction, Ghostscript normalization, and `cvkit update`; exact commands are recorded in README.md, docs/cross-platform.md, and tests/test_ingest.py. The authorized SSH alias `win-test-tunnel` uses hostname `win-test`, but `getent hosts` for the alias and two configured DNS suffixes timed out after 3 seconds each, and a read-only SSH probe timed out after 12 seconds. This session has no local `qm`, `pct`, `pvesh`, `virsh`, or `winrm`; Docker, SSH, and Tailscale are present. Therefore no LXC, VM, or Windows target is claimed as tested yet.

- L1: "## Obiettivo

Verifica localmente il flusso PDF, OCR e raccolta dati per creare un curriculum perfetto, destinato a un determinato mercato.

## Contesto

Lavora nella directory `cv-kit`.  
Adesso c'è anche la possibilità di eseguire dei test localmente su diverse macchine LXC e WM e Windows configurate sull'host Proxmox. Tu puoi ora eseguire il test per visionare se ad esempio correttamente vengono formattati e creati i PDF o analizzati l'OCR facendo i test con non so documenti demo che puoi trovare online, buste paga, C2 storici dell'Inps, lista dei contributi, che tipologia appunto di dati ti serve per poter creare un curriculum perfetto, destinato a un determinato mercato. Fai tu.

## Esecuzione

- Leggi prima README, configurazione, script di test e documentazione del progetto.
- Individua come raggiungere e usare le macchine LXC, WM e Windows.
- Verifica la creazione e la formattazione dei PDF.
- Verifica l'analisi OCR e la qualità dei dati estratti.
- Usa documenti demo che puoi trovare online.
- Includi buste paga, C2 storici dell'Inps e lista dei contributi.
- Usa soltanto documenti pubblici, anonimizzati, redatti o sintetici.
- Crea test riproducibili e conserva log, output e documenti generati.
- Determina quali dati servono per creare un curriculum destinato a un determinato mercato.
- Scegli il mercato sulla base del progetto e documenta questa scelta.
- Confronta i dati disponibili con quelli necessari e segnala ogni dato mancante.
- Non modificare il codice, salvo correzioni minime necessarie per eseguire i test.

## Output

Produci un report con:

- macchine e ambienti testati;
- documenti usati e relativa provenienza;
- risultati PDF e OCR;
- test superati e falliti;
- errori, limiti e dati mancanti;
- file generati e percorsi degli artefatti;
- correzioni consigliate;
- verifiche non eseguibili e relativo motivo."


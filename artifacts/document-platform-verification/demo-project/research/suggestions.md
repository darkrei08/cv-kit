# CV update suggestions

Edit `status` in `suggestions.json` to ACCEPTED or REJECTED after human review.

## SUG-001
- Field: `contact.email`
- Proposed value: persona.demo@example.invalid
- Source ID: `cv-source`
- Status: `ACCEPTED`
- Rationale: Exact e-mail found in the supplied document. Accept only after checking ownership; additional addresses require manual selection.

## SUG-002
- Field: `experience.review`
- Proposed value: (none; review required)
- Source ID: `cv-source`
- Status: `PROPOSED`
- Rationale: The source contains year-like values (2013, 2025, 2005, 2001, 1998, 2019). Map each date to an employer and role only after checking the source context.

## SUG-003
- Field: `experience.review`
- Proposed value: (none; review required)
- Source ID: `payslip-demo`
- Status: `PROPOSED`
- Rationale: The source contains year-like values (2025). Map each date to an employer and role only after checking the source context.

## SUG-004
- Field: `experience.review`
- Proposed value: (none; review required)
- Source ID: `c2-storico-demo`
- Status: `PROPOSED`
- Rationale: The source contains year-like values (2025, 2001, 2005, 2013). Map each date to an employer and role only after checking the source context.

## SUG-005
- Field: `experience.review`
- Proposed value: (none; review required)
- Source ID: `contributi-demo`
- Status: `PROPOSED`
- Rationale: The source contains year-like values (2001, 2002, 2005, 2006, 2012, 2013, 2024, 2025). Map each date to an employer and role only after checking the source context.

## SUG-006
- Field: `experience.review`
- Proposed value: (none; review required)
- Source ID: `ocr-payslip-demo`
- Status: `PROPOSED`
- Rationale: The source contains year-like values (2025). Map each date to an employer and role only after checking the source context.

## SUG-007
- Field: `guidance.portal`
- Proposed value: (none; review required)
- Source ID: `guidance:ats-constraints`
- Status: `PROPOSED`
- Rationale: Il .docx è letto meglio del PDF dai sistemi di selezione; il PDF resta accettato. Nessuna tabella, nessuna icona, nessuna foto.

## SUG-008
- Field: `guidance.print`
- Proposed value: (none; review required)
- Source ID: `guidance:typography-and-print`
- Status: `PROPOSED`
- Rationale: Prova in scala di grigi prima di stampare: nessun testo deve sbiadire.

## SUG-009
- Field: `guidance.checklist`
- Proposed value: (none; review required)
- Source ID: `guidance:cv-standards-italy-2026`
- Status: `PROPOSED`
- Rationale: Il PDF ha un vero livello di testo: prova a copiare una riga, se non si copia il curriculum è un'immagine.

## SUG-010
- Field: `guidance.europe`
- Proposed value: (none; review required)
- Source ID: `guidance:cv-standards-europe-2026`
- Status: `PROPOSED`
- Rationale: Check the destination country and EURES/Europass structured-profile rules; do not treat one European convention as universal.

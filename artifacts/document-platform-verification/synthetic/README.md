# Synthetic Italian employment-document corpus

All files in this directory are synthetic fixtures created for cv-kit verification.
They do not represent a real person, employer, tax code, address, payroll, C2 history, or contribution position.

## Intended coverage

- `cv-source.md`: baseline evidence for a technical CV.
- `payslip-demo.txt`: text-layer payslip fixture with contract, level, hours, pay, deductions, and leave fields.
- `c2-storico-demo.txt`: synthetic C2/percorso lavoratore fixture with chronological employment periods.
- `contributi-demo.txt`: synthetic INPS-style contribution history with periods, management, weeks, income, and employer.
- `ocr-payslip-demo.txt`: source text rendered into a scanned PNG/PDF to test Tesseract.

The labels and fields were chosen from public first-party references listed in `../public/SOURCES.md`.
Values are deliberately invented and must never be used as legal, payroll, pension, or employment evidence.

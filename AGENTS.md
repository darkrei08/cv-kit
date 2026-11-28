# Agent and maintainer instructions

## Project purpose

`cv-kit` is a structured-data CV generator. Keep the person's facts in a project's
`cv_data.py`; generated DOCX, HTML, PDF, and text files are disposable outputs.
Never add personal data to the repository. Use the synthetic data under
`examples/demo/` for examples and tests.

## Creating a new CV

1. Install the project with `python -m pip install -e ".[all,dev]"`.
2. Run `cvkit init <directory>`.
3. Read the generated `<directory>/AGENTS.md` and edit only `<directory>/cv_data.py`
   with verified facts.
4. Put source images and documents under the project's `assets/` directory.
5. Run `cvkit build <directory> -o out` and
   `cvkit qa out --directory <directory> --expect-pages 2`.
6. Review every blocking QA error before sharing a CV.

For an update from an existing CV or supporting documents, use `cvkit update`.
Review `research/suggestions.json` and mark only supported proposals `ACCEPTED`
before running `cvkit update <directory> --apply`.

## Repository checks

```bash
python -m pytest -q
ruff check src tests
python -m compileall -q src tests
python scripts/check_no_pii.py src
python scripts/check_no_pii.py docs
```

Use the demo to verify a complete build without requiring a PDF backend:

```bash
python examples/demo/build.py --no-pdf
```

## Agent skills and research

- `skills/cv-engineering/SKILL.md` describes the data model, generation flow, and
  content rules.
- `skills/document-design/SKILL.md` describes visual review of the printed CV.
- `docs/knowledge/` contains source-backed ATS, Italian/European CV, typography,
  and print guidance.
- `docs/agents/` contains repository workflow and issue-tracker conventions.

When a claim needs online evidence, use the `reusable-data-search` skill if it is
installed. If it is unavailable, record the claim in the project's
`research/verification.md` as `UNVERIFIED`; do not invent a source or add the claim
to `cv_data.py`.

## Files that must stay out of Git

Do not commit generated output, local environments, caches, CodeGraph databases,
agent registries, worktrees, or real CV/source documents. The repository's
`.gitignore` contains the shared exclusions.

## Issue tracker

Issues and specs live in GitHub Issues. See `docs/agents/issue-tracker.md`.
Use `docs/agents/triage-labels.md` for the repository's label vocabulary and
`docs/agents/domain.md` for domain-document conventions.

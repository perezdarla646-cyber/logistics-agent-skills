# Logistics Agent Skills

Practical guardrails and small tools for using AI agents in day-to-day
logistics operations: shipment data analysis, delivery-note (proof of
delivery) processing, HTML daily reports, and acceptance testing of a
logistics management system.

This project grew out of real operations work. Everything here is
desensitized: no customer names, phone numbers, addresses, amounts, or
internal system details. Example data is synthetic and labeled as such.

## What's inside

- `SKILL.md` — an agent skill (works with Claude Code / Codex style
  skill loaders) that encodes hard-won operating rules:
  - restate the task before executing long jobs
  - evidence-based completion reports (test name + result + exit code)
  - anti-fabrication rules: never invent waybill numbers, amounts, or
    acceptance results; mark unverified items as unverified
  - customer-data desensitization before anything reaches a cloud model
  - fixed report structure: conclusion → KPI cards → detail table →
    methodology note
  - delivery-note OCR pipeline with a human verification checklist
  - acceptance format for logistics-system features
- `tools/validate_delivery_notes.py` — a dependency-free checker for
  delivery-note CSV exports. It flags missing required fields,
  duplicate waybill numbers, and amount mismatches
  (`unit_price × quantity != total`) instead of silently "fixing" them.
- `examples/sample_delivery_notes.csv` — synthetic sample data.
- `tests/test_validate_delivery_notes.py` — unit tests for the checker.

## Quick start

```bash
python tools/validate_delivery_notes.py examples/sample_delivery_notes.csv
python -m unittest discover -s tests
```

Python 3.10+, standard library only.

## Using the skill

Copy `SKILL.md` into your agent's skills directory, or paste it into
your project instructions. Rules marked "to confirm" are deliberately
left blank: fill in your own definitions (timeliness rules, report
layout, reconciliation tolerance, numbering rules) instead of letting
the model guess them.

## Contributing

Issues and pull requests are welcome, especially:

- additional desensitization patterns for delivery-note OCR
- report templates (print-friendly A4 layouts)
- validation rules from other regions' waybill formats

Please never include real customer data in issues, examples, or tests.

## License

MIT

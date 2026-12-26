# Contributing

Thanks for your interest. This is a small, practical project maintained
by a solo operator; reviews may take a few days.

## Ground rules

- **Never include real customer data** — no real names, phone numbers,
  addresses, waybill numbers, or amounts in issues, examples, or
  tests. Synthetic data only, labeled as sample data.
- Validation rules should flag problems, never silently fix them.
- Keep tools dependency-free (Python standard library) unless there is
  a strong reason otherwise.
- New guardrail rules for `SKILL.md` should come from a real failure
  mode, and say what enforces them.

## Development

```bash
python -m unittest discover -s tests
python tools/validate_delivery_notes.py examples/sample_delivery_notes.csv
```

Both should pass before opening a pull request.

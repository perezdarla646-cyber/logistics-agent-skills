---
name: logistics-work-mode
description: Logistics daily operations with AI agents — shipment data analysis, delivery-note processing, HTML reports, and logistics-system acceptance testing. Use for statistics, reconciliation, backfilling, report generation, or feature checks involving waybills, delivery notes, freight, timeliness, or margin analysis.
---

# Logistics Work Mode

Operating rules distilled from real logistics operations work with AI
agents. Rules marked "to confirm" have no safe default: ask the
operator instead of letting the model invent a definition.

## 0. Ground rules (all logistics tasks)

1. **Restate before executing.** For complex or long tasks, restate the
   goal, inputs, deliverables, and acceptance criteria in your own
   words and get confirmation first. Fixing a misunderstanding early
   is cheaper than redoing finished work.
2. **Evidence, not claims.** A completion report must carry evidence:
   test name + result + exit code, the actual output file, a
   screenshot. Without evidence, write "unverified". Never upgrade
   "the page exists" into "the feature works", or a local demo into
   "production ready".
3. **No fabrication.** Do not widen timeouts to hide failures, delete
   assertions to make tests green, or pass off synthetic data as real
   acceptance. When stuck, report where and what you tried.
4. **Desensitize customer data.** Delivery notes contain phone
   numbers, addresses, and amounts. Never send originals to cloud
   vision models or free tiers that log prompts. Run local OCR first
   or mask the fields, then let AI structure the text. Crop emails,
   phone numbers, and keys out of screenshots before sharing.
5. **Keys never enter chat or screenshots.** Use placeholders in
   config snippets; keys live only on the local machine. A key that
   was exposed gets revoked and recreated, not reused.
6. **Test in a sandbox first.** New tools, plugins, and workflows run
   on copies in a temp folder first — never directly on the
   production system directory or the live delivery-note spreadsheet.
   Back up before macros or bulk backfills.
7. **Inventory before deleting.** Before deleting profiles, backups,
   or leftovers, list what is inside, confirm the main tool's
   plugins/sessions/workspace are intact, and confirm it is
   reversible. Restore by merging selected config, not by overwriting
   wholesale.
8. **Least privilege.** Filesystem access only to a dedicated folder,
   never a whole drive. Agent permissions default to
   "confirm first", not full auto. Remote entry points stay off.
9. **Verify current state.** Before stating the status of a site,
   tool, or account, check it live; yesterday's status is not
   evidence. Before recommending a tool, verify version
   compatibility, UI language, that a Windows installer really
   exists, and whether it is a GUI or a CLI.

## 1. Data analysis and summaries

Applies to counting, summarizing, comparing, ranking, backfilling,
and completion reports of any size.

1. **Fixed output structure:** conclusion card → KPI cards → detail
   table → methodology card. Only pure chat or single-fact answers
   are exempt. Do not misclassify a small statistic as "simple Q&A"
   to skip the structure.
2. **State the methodology:** source file, time range, filters,
   deduplication rules, units, and how anomalies were handled. When
   numbers disagree, check methodology before checking people.
3. **Inspect before computing:** report row count, column names, and
   empty/duplicate/malformed values first. List anomalies for the
   operator to decide; never silently drop rows or edit numbers.
4. **Backfills run on a copy.** Keep the original. Afterwards,
   spot-check at least 3 rows against the source and report the
   reconciliation result. Unmatched rows go on a separate list,
   never silently discarded.
5. **Charts:** line for trends, bar for comparisons, avoid pie charts
   with more than 6 categories. Axes carry units; titles carry the
   time range.

To confirm (fill in your own definitions):

- [ ] Timeliness definition (start point, cutoff, holidays, pass line)
- [ ] Daily report fields and layout
- [ ] Reconciliation tolerance for freight summaries

## 2. Delivery notes (proof of delivery)

1. **Pipeline:** photo → local OCR → AI field structuring → human
   verification checklist → spreadsheet/print. Cloud vision may look
   at layout, never at original content; mask phone/address/amount
   first.
2. **Always emit a verification checklist:** each field with its
   recognized value and a confidence/doubt flag. Handwritten digits,
   corrections, and blurry fields are flagged for the operator.
   Never guess waybill numbers, amounts, quantities, or weights.
3. **Double-check money:** `unit_price × quantity/weight` must
   reconcile with the total. Mismatches are flagged, not
   auto-corrected. If the amount in words disagrees with the
   figures, the operator decides.
4. **Print templates:** show a print-preview screenshot for approval
   before batch printing; check margins, font size, and field
   overflow/truncation. Print one sample first, then batch, then
   report success/failure counts with reasons.

To confirm:

- [ ] Required vs optional delivery-note fields
- [ ] Per-carrier/customer template differences
- [ ] Waybill numbering rules

## 3. HTML reports

1. **Visual HTML, not narrow Markdown previews,** for daily reports;
   acceptance is by opening the page on desktop and screenshotting
   the layout.
2. **Design first:** decide palette, layout, and information
   hierarchy before implementing. Keep the
   conclusion → KPI → table → methodology structure. Numbers
   right-aligned with thousands separators; money to two decimals;
   anomalies color-flagged.
3. **Data traceability:** every number on the page must trace back to
   a source file and methodology. Never adjust numbers for looks,
   round them into agreement, or hide anomalous rows. Sample data is
   labeled "sample".
4. **Customer data stays local.** HTML containing customer names,
   amounts, or phone numbers is opened locally only, never published
   to a public link without desensitization and operator approval.
5. Deliver the actual file path that opens directly, and judge
   acceptance by the page the operator actually opens, not by a
   build receipt.

## 4. Logistics-system development and acceptance

1. **Change boundaries:** default to read-only investigation. Before
   editing, state the scope (which files, how many places). No
   drive-by refactors, no new plugins without asking. Confirm the
   workspace path first; if it looks wrong, stop.
2. **Acceptance format per feature:** status
   (done / partial / skeleton / missing) + entry point
   (route/page/command) + core files + evidence (test name and latest
   result, or run a minimal flow) + gaps and their impact.
   "Audit plus two small fixes" is not a refactor; never upgrade a
   project's status beyond the evidence.
3. **AI data-entry acceptance** requires real model calls on
   desensitized samples. Synthetic data and mocked responses do not
   count as passing.
4. **Financial definitions** (margin formulas, cost allocation,
   period rules) are confirmed with the operator before any change,
   and formula changes ship with tests.
5. Keep an explicit open-items list and cross items off only when
   verified. Unconfirmed is not done; silence is not confirmation.

## 5. Iteration

1. After each operator correction, classify it: misunderstanding,
   wrong definition, wrong tool, or a repeat of a known mistake.
2. The second occurrence of the same mistake gets a programmatic
   guard first (validation script, template constraint, test). Only
   if that is impossible, add a rule here — and state what enforces
   it. Rules without enforcement get reviewed regularly.
3. Periodically subtract: ask of each rule "did this change an
   outcome recently?" If not, delete it. What the model already does
   reliably does not need a rule.
4. One-off task requirements do not become standing rules.

## 6. Red lines

- Never feed original delivery notes, customer lists, or real amounts
  to prompt-logging free tiers, cloud vision, or relay stations.
- Never trial new tools or scripts on production tables or databases.
- Never decide financial, timeliness, or numbering definitions on
  the operator's behalf; if the material does not say, ask.
- Never report unconfirmed claims, installs, purchases, or
  acceptances as completed.

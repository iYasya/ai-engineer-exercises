Put the eval set here: 30+ pages (digital, scanned, multi-column, tables with merged cells) as PDF
files plus a `manifest.json` with the ground truth per page. See `evaluation.EvalPage`.

Where the pages come from (the L2 tasks of the skill): Task 1 (digital arXiv pages and Internet Archive
scans with hand labels), Task 3 (financial-report tables with the cell ground truth), Task 4 (rendered
digital pages, the text layer is the reference) and Task 6 (table and form pages for the vision route).
Set `origin` on each page in the manifest.
Put the pass bars in `thresholds.toml` next to the manifest (keys `max_cer`, `min_table_accuracy`,
`max_reading_order_errors`); the CI step passes it with `--thresholds`.

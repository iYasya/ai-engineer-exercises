# Labelled data

TODO: `corpus.jsonl` (chunks, several tenants and categories), `queries.jsonl` (100+ rows in the
`LabelledQuery` shape, including conversational, compound and error-code/SKU queries), `baseline.json`
(committed baseline metrics). Version them in git; change the label set only with a changelog note here.

The corpus is the chunk table from `chunking-ingestion` (FastAPI docs + arXiv PDFs) with a synthetic
`tenant_id` and category per document. `queries.jsonl` extends task 1's 50+ queries with task 2's
error-code and name queries. `conversational.jsonl` holds task 5's 15 conversational cases (query +
history + qrels) for the `mode (raw / standalone / multi-query) | recall@5` rewrite table.

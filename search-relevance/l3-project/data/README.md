# Data

- `synonyms/synonyms.txt` — the updateable synonym file mounted into OpenSearch.
- `judgments.jsonl` — one-line sample. Build the real file (50+ queries) from Amazon ESCI
  `shopping_queries_dataset_examples` (English part, `product_locale == "us"`):
  1. take the ~2,000 products of the catalogue from task 2 and index them;
  2. pick 50+ `query_id`s whose judged products are all in that catalogue;
  3. grade each `product_id` from `esci_label`: `E` -> 3, `S` -> 2, `C` -> 1, `I` -> 0;
  4. write `{"query": ..., "grades": {"<product_id>": <grade>, ...}}` per line.

The download is manual and never runs in the default tests.

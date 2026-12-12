Put the data here (nothing in this folder is downloaded by the tests):

- the Bitext customer-support seeds (the rows whose ids go into `GenerationConfig.seed_examples`);
- the 500 held-out real Bitext questions (`heldout_path`), never used as seeds or training data;
- the 50+ calibration labels for the judge (an example plus a hand label good/bad), kept apart from
  the review sample;
- the review log of the 100 random examples (accepted or not, with a note).

"""Criteria 3 and 4: near-duplicate clustering with a tuned threshold; identical preprocessing."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_load_abo_listings_reads_main_image_and_title() -> None:
    """Marked `live`: needs a local ABO download (CC BY 4.0); main image, English title and
    `product_type` of each listing, deterministic order."""
    pytest.skip(TODO)


def test_load_alternate_image_returns_another_image_of_the_same_listing() -> None:
    """Not the main image; `LookupError` when the listing has only one image."""
    pytest.skip(TODO)


def test_load_image_applies_exif_orientation() -> None:
    pytest.skip(TODO)


def test_load_image_converts_non_rgb_modes() -> None:
    pytest.skip(TODO)


def test_load_image_rejects_non_image_bytes_with_value_error() -> None:
    pytest.skip(TODO)


def test_index_and_query_preprocessing_give_identical_pixels() -> None:
    """Spy on `HashingEmbedder.image_calls` at index time and at query time for the same bytes."""
    pytest.skip(TODO)


def test_rotated_exif_photo_matches_its_upright_original() -> None:
    pytest.skip(TODO)


def test_index_catalog_stores_one_image_vector_per_product() -> None:
    pytest.skip(TODO)


def test_index_catalog_is_idempotent() -> None:
    pytest.skip(TODO)


def test_index_catalog_reports_bad_image_and_continues() -> None:
    pytest.skip(TODO)


def test_index_catalog_with_captioner_stores_caption_vectors() -> None:
    pytest.skip(TODO)


def test_index_catalog_without_captioner_makes_no_caption_calls() -> None:
    pytest.skip(TODO)


def test_index_catalog_captions_all_products_in_one_batch_run() -> None:
    """`FakeCaptioner.batches == 1` and `calls == len(products)`."""
    pytest.skip(TODO)


def test_cluster_near_duplicates_is_transitive_and_order_independent() -> None:
    pytest.skip(TODO)


def test_cluster_representative_is_smallest_id_and_singletons_map_to_self() -> None:
    pytest.skip(TODO)


def test_tune_threshold_maximises_f1_on_labelled_pairs() -> None:
    pytest.skip(TODO)


def test_tune_threshold_requires_positive_and_negative_pairs() -> None:
    pytest.skip(TODO)


def test_make_duplicate_pairs_gives_balanced_labels() -> None:
    """100 positive (re-encoded, resized, cropped copies) and 100 negative (different products of
    the same type) pairs; seeded, so reruns are identical."""
    pytest.skip(TODO)


def test_index_catalog_clusters_duplicates_when_threshold_given() -> None:
    pytest.skip(TODO)

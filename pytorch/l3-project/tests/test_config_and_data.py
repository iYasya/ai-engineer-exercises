"""Config loading, device choice, seeding, dataset and splits."""

import pytest

TODO = "write this test"


def test_load_config_reads_toml_and_resolves_relative_paths_against_the_file() -> None:
    pytest.skip(TODO)


def test_load_config_rejects_unknown_key_and_out_of_range_fractions() -> None:
    pytest.skip(TODO)


def test_resolve_device_auto_returns_an_available_device() -> None:
    pytest.skip(TODO)


def test_resolve_device_explicit_cuda_without_gpu_raises_instead_of_falling_back() -> None:
    pytest.skip(TODO)


def test_seed_everything_makes_random_numpy_and_torch_repeat() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_prepare_adult_writes_numeric_csv_with_binary_target() -> None:
    """Downloads adult (network): all columns numeric, `class` only 0/1, no NaN."""
    pytest.skip(TODO)


def test_dataset_returns_float32_features_and_int64_label_per_index() -> None:
    pytest.skip(TODO)


def test_splits_are_stratified_and_disjoint_and_repeat_for_the_same_seed() -> None:
    pytest.skip(TODO)


def test_standardisation_statistics_come_from_the_train_split_only() -> None:
    pytest.skip(TODO)


def test_load_splits_rejects_missing_target_nan_and_non_numeric_features() -> None:
    pytest.skip(TODO)


def test_loader_with_same_generator_seed_yields_same_batch_order() -> None:
    """Different seeds should give a different order; `shuffle=False` keeps file order."""
    pytest.skip(TODO)

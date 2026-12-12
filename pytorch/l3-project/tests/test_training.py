"""The model, the loop, per-epoch checkpoints and resumption. All on CPU."""

import pytest

TODO = "write this test"


def test_mlp_outputs_logits_of_shape_batch_by_classes() -> None:
    pytest.skip(TODO)


def test_gradients_of_a_tiny_logistic_model_match_the_analytic_formula() -> None:
    """Warm-up from the skill tasks: `requires_grad` tensors vs `X.T @ (p - y) / n`."""
    pytest.skip(TODO)


def test_overfit_one_batch_reaches_near_zero_loss() -> None:
    pytest.skip(TODO)


def test_training_reduces_validation_loss_below_the_first_epoch() -> None:
    pytest.skip(TODO)


def test_model_is_in_eval_mode_and_grad_free_during_validation() -> None:
    pytest.skip(TODO)


def test_run_is_identical_for_the_same_seed_and_differs_for_another() -> None:
    pytest.skip(TODO)


def test_a_checkpoint_is_written_after_every_epoch_plus_best() -> None:
    pytest.skip(TODO)


def test_resumed_run_matches_uninterrupted_loss_curve_within_tolerance() -> None:
    """Train 4 epochs; separately train 2 (interrupt after epoch 2), resume to 4; compare the
    per-epoch validation loss in `history` with `pytest.approx(..., abs=1e-6)` on CPU."""
    pytest.skip(TODO)


def test_resume_without_any_checkpoint_raises_file_not_found() -> None:
    pytest.skip(TODO)


def test_resume_restores_optimizer_state_not_just_model_weights() -> None:
    pytest.skip(TODO)


def test_training_result_reports_the_device_that_config_selected() -> None:
    pytest.skip(TODO)


@pytest.mark.gpu
def test_same_config_trains_on_cuda_without_code_changes_and_matches_cpu_loosely() -> None:
    pytest.skip(TODO)

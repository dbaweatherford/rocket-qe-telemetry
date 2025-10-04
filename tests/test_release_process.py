import pytest
from src.rocket_qe.release import all_checks_pass


@pytest.mark.smoke
def test_release_gate_happy():
    assert all_checks_pass(unit_ok=True, integration_ok=True, coverage=92.1)


@pytest.mark.parametrize(
    "unit_ok, integ_ok, cov, expected",
    [
        (True, False, 95, False),
        (False, True, 95, False),
        (True, True, 79.9, False),
        (True, True, 80.0, True),
    ],
)
def test_release_gate_matrix(unit_ok, integ_ok, cov, expected):
    assert all_checks_pass(unit_ok, integ_ok, cov) is expected


def test_release_gate_input_validation():
    with pytest.raises(ValueError):
        all_checks_pass(True, True, -1)
    with pytest.raises(ValueError):
        all_checks_pass(True, True, 120)

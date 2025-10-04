from __future__ import annotations


def all_checks_pass(unit_ok: bool, integration_ok: bool, coverage: float) -> bool:
    """Release gate: unit & integration must pass and coverage >= 80%."""
    if coverage < 0 or coverage > 100:
        raise ValueError("coverage must be 0..100")
    return bool(unit_ok and integration_ok and coverage >= 80.0)

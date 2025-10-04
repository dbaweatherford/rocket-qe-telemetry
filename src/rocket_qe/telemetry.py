from __future__ import annotations


def compute_checksum(payload: bytes) -> int:
    """Simple checksum: sum of bytes mod 256. Reject oversized packets."""
    if len(payload) > 1024:
        raise ValueError("packet too large")
    return sum(payload) % 256


def normalize_readings(readings: list[float]) -> list[float]:
    """Clamp NaNs/None, clip to [-1000, 1000], and round to 3 decimals."""
    out = []
    for r in readings:
        if r is None:
            out.append(0.0)
            continue
        try:
            val = float(r)
        except (TypeError, ValueError):
            out.append(0.0)
            continue
        if val != val:  # NaN
            out.append(0.0)
            continue
        if val < -1000:
            val = -1000
        if val > 1000:
            val = 1000
        out.append(round(val, 3))
    return out


def should_alert(temp_c: float, pressure_kpa: float) -> bool:
    """Trigger alert if thresholds breached in a realistic combo."""
    return (temp_c > 85 and pressure_kpa > 250) or temp_c > 120 or pressure_kpa > 400

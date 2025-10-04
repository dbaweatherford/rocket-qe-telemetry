import json
import pytest
from src.rocket_qe.telemetry import compute_checksum, normalize_readings, should_alert


@pytest.fixture
def small_packet():
    return b"\x01\x02\x03"


@pytest.fixture
def big_packet():
    return bytes([1]) * 1025  # >1024 triggers ValueError


@pytest.mark.smoke
def test_compute_checksum_happy_path(small_packet):
    assert compute_checksum(small_packet) == (1 + 2 + 3) % 256


def test_compute_checksum_rejects_large(big_packet):
    with pytest.raises(ValueError):
        compute_checksum(big_packet)


@pytest.mark.parametrize(
    "inp,expected",
    [
        ([0, 1.23456, -1.23456], [0.0, 1.235, -1.235]),
        ([None, float("nan"), "oops"], [0.0, 0.0, 0.0]),
        ([-5000, 5000], [-1000.0, 1000.0]),
    ],
)
def test_normalize_readings(inp, expected):
    assert normalize_readings(inp) == expected


@pytest.mark.parametrize(
    "temp,press,alert",
    [
        (86, 251, True),
        (121, 200, True),
        (30, 401, True),
        (85, 250, False),
        (10, 100, False),
    ],
)
def test_should_alert(temp, press, alert):
    assert should_alert(temp, press) is alert


def test_normalize_writes_file(tmp_path):
    data = normalize_readings([1.23456, None, "bad", 2000])
    p = tmp_path / "normalized.json"
    p.write_text(json.dumps(data))
    out = json.loads(p.read_text())
    assert out == [1.235, 0.0, 0.0, 1000.0]


@pytest.mark.skip(reason="Telemetry v2 will change checksum; placeholder")
def test_future_checksum_spec_placeholder():
    assert True


@pytest.mark.xfail(reason="Known bug in legacy path demonstration", strict=True)
def test_nan_in_mixed_list_xfail():
    # Force an expected failure to demonstrate xfail behavior
    res = normalize_readings([float("nan"), 5])
    assert res[0] == 1.0  # intentionally wrong; should be 0.0

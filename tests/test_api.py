import json
from src.rocket_qe.api import fetch_thresholds


class FakeResp:
    def __init__(self, payload: dict):
        self._data = json.dumps(payload).encode()

    def read(self):
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def test_fetch_thresholds_monkeypatch(monkeypatch):
    def fake_urlopen(url, timeout=2):
        return FakeResp({"temp_max": 90, "pressure_max": 260})

    monkeypatch.setattr("src.rocket_qe.api.urlopen", fake_urlopen)
    data = fetch_thresholds("http://fake.local/limits")
    assert data == {"temp_max": 90, "pressure_max": 260}

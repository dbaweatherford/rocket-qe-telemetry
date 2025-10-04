import json
from urllib.request import urlopen


def fetch_thresholds(url: str) -> dict:
    with urlopen(url, timeout=2) as resp:
        return json.loads(resp.read().decode("utf-8"))

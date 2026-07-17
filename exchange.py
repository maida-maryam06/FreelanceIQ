import time
import requests

_CACHE = {"rate": None, "fetched_at": 0}
_CACHE_TTL_SECONDS = 3600  # refresh once per hour
_FALLBACK_USD_TO_PKR = 280.0  # used only if the API is unreachable


def get_usd_to_pkr_rate(api_url):
    """Fetch USD -> PKR exchange rate, cached for an hour to avoid hammering the API."""
    now = time.time()
    if _CACHE["rate"] and (now - _CACHE["fetched_at"] < _CACHE_TTL_SECONDS):
        return _CACHE["rate"], True

    try:
        resp = requests.get(api_url, timeout=6)
        resp.raise_for_status()
        data = resp.json()
        rate = data["rates"]["PKR"]
        _CACHE["rate"] = rate
        _CACHE["fetched_at"] = now
        return rate, True
    except Exception:
        return (_CACHE["rate"] or _FALLBACK_USD_TO_PKR), False

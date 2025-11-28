import requests

RXNAV_BASE = "https://rxnav.nlm.nih.gov/REST"  # public drug API [web:16]

def search_medicine_rxnorm(name: str):
    """Minimal example of integrating public medicine API."""
    try:
        r = requests.get(f"{RXNAV_BASE}/drugs.json", params={"name": name}, timeout=5)
        r.raise_for_status()
        data = r.json()
        return data
    except Exception:
        return {}

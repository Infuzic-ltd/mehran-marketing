import os, requests

res = requests.get(
    "https://api.api.sh/zameen/v1/search",
    params={"location": "lahore"},
    headers={"x-api-key": os.environ["ash_live_HBNkqmv6EpZL5ZrJtyGYSkkNYjYMvvQ3"]},
    timeout=120,
)
res.raise_for_status()
data = res.json()
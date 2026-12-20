import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set APIFY_TOKEN in your environment first.")

    client = ApifyClient(token)
    runs = [
        ("grants", "epsilon_knot/grants-gov-deduped-changelog", {"keyword": "research", "maxDetails": 3, "maxResults": 3}),
        ("fr", "epsilon_knot/federal-register-rule-diffs", {"keyword": "artificial intelligence", "docTypes": "RULE|PRORULE", "maxResults": 3}),
        ("sec", "epsilon_knot/sec-edgar-event-changelog", {"tickersOrCiks": "NVDA, MSFT", "maxResults": 3}),
    ]
    for label, actor_id, run_input in runs:
        run = client.actor(actor_id).call(run_input=run_input)
        items = client.dataset(run["defaultDatasetId"]).list_items(limit=3).items
        print(f"[{label}] returned {len(items)} items")


if __name__ == "__main__":
    main()

# Epsilon Knot Systems — Federal & Regulatory Intelligence Suite

Deterministic, zero-auth MCP and API tools for tracking federal procurements, federal grants, rulemaking changes, and SEC EDGAR filing events without raw-feed noise or API-key sprawl.

## Live Apify Actors (Pay-Per-Event)

| Feed | Actor Slug | Primary Billing Event | Pricing |
| :--- | :--- | :--- | :--- |
| **SAM.gov** | `epsilon_knot/sam-gov-deduped-changelog` | `solicitation-returned` | $10.00 / 1,000 ($7.50 Gold) |
| **Grants.gov** | `epsilon_knot/grants-gov-deduped-changelog` | `grant-opportunity-returned` | $10.00 / 1,000 ($7.50 Gold) |
| **Federal Register** | `epsilon_knot/federal-register-rule-diffs` | `rule-record-returned` | $10.00 / 1,000 ($7.50 Gold) |
| **SEC EDGAR** | `epsilon_knot/sec-edgar-event-changelog` | `sec-filing-returned` | $10.00 / 1,000 ($7.50 Gold) |

## Connect via Apify MCP

Copy `.mcp.json` into your MCP client config to expose all four deterministic feeds alongside `fetch-actor-details`.

## Quickstart (Python)

Export `APIFY_TOKEN` and run `python quickstart.py` to pull sample deduplicated records across the suite.

## Try Online via Glama
Inspect tools and test the hosted endpoint directly on [Glama MCP Directory](PASTE_YOUR_GLAMA_URL_HERE).

## Try Online via Glama
Inspect tools and test the hosted endpoint directly on [Glama MCP Directory](https://glama.ai/mcp/connectors/com.apify.mcp/epsilon-knot-federal-and-regulatory-intelligence#claim-connector).

# fde-capstone

Portfolio project for a Forward Deployed Engineer (FDE) roadmap.
One monorepo, one invented customer story: NorthLake Logistics wants fewer late deliveries.
All data is public or synthetic. No real customer data, no secrets.

## Services

| Service | What it does | Status |
|---|---|---|
| `services/ingest` (`nl-ingest`) | Daily ingest: public weather data (Open-Meteo) + synthetic shipment data | Setup only |

## How to run

Needs [uv](https://docs.astral.sh/uv/). uv installs Python 3.12 for the project.

```bash
cd services/ingest
uv sync                         # create .venv and install the locked packages
uv run nl-ingest                # prints the run id, e.g. nl-ingest-2026-12-22
uv run python -m nl_ingest.run  # same, as a module
uv run ruff check .             # lint
uv run ruff format .            # format
```

## Roadmap

v0.1 `nl-ingest` → v0.2 `nl-api` → v0.3 `kapta-hub` → v0.4 `nl-assistant` → v0.5 `finova-triage` → v0.6 `atlas-kit` → v0.7 `bm-hardening` → v1.0 demo

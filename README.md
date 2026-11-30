# Tracker Core

Shared library for Free LLM API Tracker and AI/Tech News Tracker. Provides schema, adapters, pipeline stages, scheduling, caching, storage, reporting, and notifications.

## Install

```bash
# From source (editable)
pip install -e .

# Or from PyPI (when published)
pip install tracker-core
```

Python >= 3.11 required.

## Run

```bash
# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Run API tracker once
python -m tracker_core.scripts.api_tracker

# Run news tracker once
python -m tracker_core.scripts.news_tracker

# Start scheduler (runs both on cron)
python -m tracker_core.scripts.scheduler
```

## Architecture

```mermaid
graph TD
    subgraph Config["Configuration"]
        SC[(schedule.yaml)]
        EC[.env]
    end

    subgraph Adapter["Adapters"]
        GA[Google AI Studio]
        OA[OpenRouter]
        GH[GitHub]
        RD[Reddit]
        HN[Hacker News]
        AX[ArXiv]
        HF[Hugging Face]
    end

    subgraph Pipeline["Pipeline Stages"]
        F[Fetch] --> P[Parse]
        P --> D[Dedupe]
        D --> FL[Filter]
        FL --> S[Store]
        S --> R[Report]
        R --> N[Notify]
    end

    subgraph Storage["Storage"]
        FS[(JSON Files)]
    end

    subgraph Core["Core Components"]
        CF[Cache]
        SCH[Scheduler]
    end

    Config --> Adapter
    Adapter --> Pipeline
    Pipeline --> Storage
    Pipeline --> CF
    SCH -.->|cron| Pipeline
```

## Features

- **Provider tracking** — monitors 13 seed LLM API providers (7 western, 6 Chinese) with free-tier details
- **News aggregation** — fetches from GitHub, Reddit, Hacker News, ArXiv, Hugging Face, and more
- **Schema versioning** — Pydantic v2 models with `model_config` for forward compatibility
- **Pipeline architecture** — composable async stages: fetch, parse, dedupe, filter, store, report, notify
- **Change detection** — SHA-256 content hashing to detect provider page changes
- **Scheduler** — APScheduler with cron/interval modes, failure tracking, alert thresholds
- **File cache** — local JSON cache with hash-based invalidation
- **Multiple outputs** — Markdown reports, HTML templates (default + lain theme)
- **Notifications** — file, Telegram, Discord, email channels
- **Discovery engine** — periodic sweeps for new providers via OpenRouter, Hugging Face, GitHub, Artificial Analysis

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=tracker_core

# Run specific test file
pytest tests/test_schema.py -v
```

## Lint

```bash
ruff check .
```

## Configuration

| File | Purpose |
|------|---------|
| `schedule.yaml` | Cron/interval schedules for API and news trackers |
| `.env` | API keys, notification credentials |
| `providers.json` | Persisted provider data |

## License

MIT License — see `LICENSE` file.

Copyright (c) 2026 Elijah (Eli | إلياس)
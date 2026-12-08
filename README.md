# miracle-agent

A Claude-powered research agent for quant research and recommendation-system work.
It runs a local tool loop on the Anthropic SDK tool runner (`claude-opus-5-5`, adaptive thinking).

## Setup

```bash
pip install -e ".[dev]"
ant auth login   # or set ANTHROPIC_API_KEY
```

## Usage

```bash
miracle-agent "Prices were 100, 103, 101, 108, 104, 112. What are the Sharpe and max drawdown?"
```

Config through environment variables: `MIRACLE_MODEL` (default `claude-opus-5-5`), `MIRACLE_EFFORT` (default `high`).

## Layout

- `src/miracle_agent/tools.py`: tools (`return_stats`, `ranking_metrics`). Add new tools here and append them to `TOOLS`.
- `src/miracle_agent/agent.py`: agent loop and system prompt.
- `src/miracle_agent/cli.py`: CLI entry point.
- `tests/`: unit tests for the tool math (no API calls).

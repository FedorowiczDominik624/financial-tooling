# financial-tooling

A personal Python toolkit for translating finance-book concepts into working tools that inform real money decisions.

## About

This repo grows one function at a time. Each tool is mined from a book chapter (Psychology of Money, I Will Teach You To Be Rich, Little Book of Common Sense Investing), translated into a single-purpose Python function, and applied to a real money decision the author is actively considering. The discipline: every tool must answer a specific dollar question AND map to a real action.

Books are research. Tools are deliverables. Decisions are the point.

## Tools

| Tool | What it answers | Source |
|---|---|---|
| `compound.py` | Final value of a one-time investment compounded annually over N years | Psychology of Money, Ch 4 — Confounding Compounding |

## Setup

```bash
python -m venv venv
venv\Scripts\activate    # Windows
# source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
python compound.py
```

## Conventions

- Type hints + docstrings mandatory on every function
- No real dollar amounts in committed code (placeholders only)
- MVP-first: one working tool before any UI or dashboard
- Every tool answers a specific question + maps to a concrete decision

## License

MIT — see [LICENSE](LICENSE)

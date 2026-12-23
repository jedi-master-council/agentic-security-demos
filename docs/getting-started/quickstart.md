# Quick Start

## Prerequisites

- Python 3.11+
- Git
- Make (Linux/macOS) or run Python scripts directly (Windows)

## Installation

```bash
# Clone repository
git clone https://github.com/jedi-master-council/agentic-security-demos.git
cd agentic-security-demos

# One-time setup (installs dependencies, generates fixtures)
make setup
```

## Running Tests

```bash
make test
make test DEMO=01
```

`make test` runs all 1120 tests (1119 passed, 1 expected `xfailed`).

## Running Demos

```bash
make demo DEMO=01
make all-demos
```

## Demo Output

Each demo produces:
- Console output showing attack/defense comparison
- JSON results in `demo-XX/results/` with standardized schema:

```json
{
  "demo": "demo-001-blind-verification",
  "experiment": "comparison",
  "seed": 42,
  "commit": "abc1234",
  "environment": "Python 3.11, Ubuntu 22.04",
  "command": "make demo DEMO=01",
  "result": "pass",
  "notes": "Synthetic teaching fixture"
}
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run `make setup` |
| Tests fail with network error | Check `make verify-safety` |
| Permission denied | Ensure `make` is executable |
| Python version error | Use Python 3.11+ |
| `command not found: #` | zsh does not treat `#` as a comment when you paste interactively; run `setopt interactive_comments` or paste only the command lines |
| `no such file or directory` after `cd demo-…` | You are not in the repository root; `cd` to the folder that contains the demo folders (see [Installation](#installation)) |

## Next Steps

- Read [Safety First](safety.md) — **Required before running demos**
- Browse [Demos Overview](../demos/overview.md)
- Try [Beginner Exercises](../tutorials/beginner.md)
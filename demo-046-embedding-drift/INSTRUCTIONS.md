# Demo 46 — Execution Instructions

> **Where to run this.** All commands below run inside `demo-046-embedding-drift/`.
> First time: `git clone https://github.com/jedi-master-council/agentic-security-demos.git`
> then `cd agentic-security-demos/demo-046-embedding-drift`.
> Already cloned? From the repository root, `cd demo-046-embedding-drift`.
> Check: `pwd` ends with `demo-046-embedding-drift`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-046-embedding-drift`, then retry.

```bash
python3 -m pytest tests/ -v
python3 student/run_drift.py
```

Expected: 4 tests passed. The small swap stays under the frozen mean 0.1222. The orthogonal swap is flagged above it.

---

<!-- BEGIN generated: figures-step (tools/figures/docs.py) -->
## Step F — Read the Figures

Open `README.md` and look at the two figures under **How it works**:

- `figures/fig1_procedure.svg`: the procedure as numbered stages. Match each stage to the file named in the step-by-step list.
- `figures/fig2_worked_example.svg`: the numbers this demo prints, drawn. Check one value in the figure against your own terminal output.

To regenerate both figures after changing a fixture (needs `matplotlib`), from the repository root:

```bash
make demo DEMO=46
python3 tools/figures/build.py 46
```

<!-- END generated: figures-step -->


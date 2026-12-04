# Teaching-demo figures

Every demo folder carries two figures, referenced from its README under **How it works**:

| File | What it shows | Built from |
|---|---|---|
| `figures/fig1_procedure.svg` | The procedure as a worksheet: numbered cards on a dot grid, each with a tinted header, the role in a serif face, the exact rule on a monospace chip and a plain-language note; a solid tinted band marks a trust domain or scope; a dotted terracotta arrow marks where an adversary acts | the demo's entry in `specs_a.py` … `specs_d.py` |
| `figures/fig2_worked_example.svg` | The demo's own output on its synthetic fixture, drawn as framed panels: values printed beside the marks, thresholds as dotted terracotta rules, verdicts written as text, and every case also named, so colour is never the only carrier of meaning | the demo's `results/*.json`, via its adapter in `worked_a.py` … `worked_c.py` |

The teaching figures use a warm workbook palette, deliberately unlike the cooler print palette of the research papers: teal for the defender, gate, verifier or verdict; terracotta for the adversary, failure or hazard; olive for data, environment or corpus; amber for an agent, model or estimator; slate for infrastructure or "not modelled". Cards sit on a cream ground with a faint dot grid, and both figures carry a "teaching demo" tag naming the demo and the synthetic fixture. Figures are vector SVG with text drawn as outlines, so they render the same on GitHub and offline, and carry no date, user or machine name.

## Rebuild

```bash
pip install -r tools/figures/requirements.txt   # matplotlib only
make all-demos                                  # writes each demo's results/
python3 tools/figures/build.py                  # all demos, or: python3 tools/figures/build.py 06 14
python3 tools/figures/docs.py                   # refresh the generated README and INSTRUCTIONS blocks
```

`build.py` also writes `captions.json`, the takeaway sentence of every Figure 2, which `docs.py` places under the figure. Set `FIG_PREVIEW_DIR=/some/dir` to write PNG previews for a visual check.

## What the figures deliberately leave out

The demos are simplified from research that is in progress or under peer review. The procedure figures name stages, not corpora, models, thresholds or results, and every number in a worked-example figure comes from the synthetic teaching fixture.

# STAT 156 Final Project — Replication and Re-analysis of Thornton (2008)

Replication and causal re-analysis of

> Thornton, R. L. (2008). "The Demand for, and Impact of, Learning HIV Status."
> *American Economic Review* 98(5): 1829–1863. doi:10.1257/aer.98.5.1829

In a 2004 field experiment in rural Malawi, people tested for HIV at home were given randomly
drawn cash vouchers ($0–$3) for picking up their results at randomly placed results centers.
We replicate the paper's main results (incentive effects on learning HIV status; IV effects
of learning status on condom purchases) and re-analyze the data with methods from STAT 156
(Neyman/Fisher inference, stratification, Lin's regression adjustment, IV/LATE, weak-IV-robust
inference, sensitivity analysis).

Data: AEA replication package, openICPSR project 113268 (doi:10.3886/E113268V1), CC BY 4.0.

## Setup (macOS / Linux)

Requires Python 3.12 (3.11–3.13 should also work) and git.

```bash
git clone https://github.com/shourya-g/156_final_project.git
cd 156_final_project

# Option A: with uv (fast; installs Python 3.12 for you)
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.txt

# Option B: plain Python (needs python3.12 installed, e.g. `brew install python@3.12`)
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt

# Check everything works (should print the paper's sample sizes)
.venv/bin/python code/00_check_setup.py
```

In VS Code, open the folder; the interpreter `.venv/bin/python` is pre-selected
(`.vscode/settings.json`).

## How to run

Scripts in `code/` are numbered and run top-to-bottom from a clean session:

```bash
.venv/bin/python code/00_check_setup.py   # sanity check of data + environment
./run_all.sh                              # everything, in order (01_clean first)
```

Outputs go to `output/tables/` and `output/figures/`.

## Layout

| Path | Contents |
|---|---|
| `data/raw/113268-V1/` | Original AEA package (read-only) |
| `data/clean/` | Analysis datasets created by our code |
| `code/` | Analysis scripts (numbered) |
| `output/` | Tables and figures |
| `docs/` | Project context, notes, plan, team workflow; `docs/references/` = PDFs |
| `report/`, `slides/` | Exported report (written on Overleaf) and slides |

Start with [docs/PROJECT_CONTEXT.md](docs/PROJECT_CONTEXT.md) and [docs/TEAM.md](docs/TEAM.md).

## Reference PDFs (not in the repo)

Download these into `docs/references/` (they are git-ignored, so they stay local):
- Textbook: Ding, *A First Course in Causal Inference*: https://arxiv.org/pdf/2305.18793
  -> save as `docs/references/ding_causal_inference.pdf`
- Paper (author manuscript): https://pmc.ncbi.nlm.nih.gov/articles/PMC3114424/
  -> save as `docs/references/thornton_2008_aer.pdf` (cite the AER version:
  doi:10.1257/aer.98.5.1829)

## License / attribution

Original data and code (c) 2008 American Economic Association, data under CC BY 4.0 and code
under BSD-3 (see `data/raw/113268-V1/LICENSE.txt`). Source: openICPSR project 113268,
doi:10.3886/E113268V1.

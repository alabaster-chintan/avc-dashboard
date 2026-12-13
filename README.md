# AVC Dashboard

Agent-based model of India's agricultural value chain and the dashboard that plays back its results. Live at dashboard.alabasterresearch.com. Built by Alabaster Research.

The model asks which policy, or mix, reduces rural poverty most per rupee, how the effect changes with the amount, and what happens under climate shocks of different size.

## Contents

| Path | What it is |
| --- | --- |
| `index.html` | The live dashboard (version 6). It plays back results computed in advance. |
| `model/model_v6.py` | The model. NumPy only. Every parameter carries its register ID in an inline comment. |
| `model/assumption_register_v6.csv` | The 79-entry assumption register: 28 verified, 9 calibrated, 42 modelling choices. |
| `model/register_v6.py` | Script that generates the register. |
| `model/run_all.py` | 30-seed scenario runs (policy, climate). |
| `model/run_mix.py` | Equal-budget policy mix runs. |
| `model/dashboard_build/` | Scripts that turned run outputs into dashboard pages. They need the JSON outputs of `run_all.py`, which are not stored here. |
| `docs/methods-note-v6.md` | Structure, calibration, validation, limitations, references. |
| `docs/audit-v5-phase1.md` | Audit of version 5 that led to the rebuild. |
| `articles/` | LinkedIn posts about the model. |

## Run the model

```
pip install numpy
python3 -c "import model.model_v6 as M; o = M.run(1, pk_on=True, fert_on=True, pmfby_on=True); print(o['hc42'][0])"
```

## Version history

- v5: original Mesa model. Audit found it unsuitable for policy ranking.
- v6 (16 Nov 2026): rebuild with an assumption register, 30 seeds, poverty measured at the World Bank $3.00 and $4.20 lines.
- 18 and 19 Nov 2026: dashboard published from this repository.

## Known gaps

- The v5 code is not in this repository.
- Scripts and result files for the animation page are not recovered.
- Half the parameters are modelling choices without a defensible source. See the register.

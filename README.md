# ImageTrading-CV-Project

Code for the report *Image Trading: Vision Models for High-Frequency Large-Cap US Equities*.
Chart images of five-minute bars for the S&P 500, Nasdaq-100 and Dow 30 constituents (2016-2025) are
used to predict the next move. Direction is not predictable; volatility is, and a CNN that sees only a
"canvas" picture (chart plus every number drawn as a strip) ties gradient boosting on 43 features.

This repository holds code, documentation and small result tables only. **No data is included.** The
TAQ, CRSP and index-membership data are licensed through WRDS and must be downloaded again with the
scripts in `DataDownload/` (a WRDS account with TAQ and CRSP access is required). Prepared data, run
artifacts and model weights stay local and are ignored by git.

## Where each part of the report lives

| Report | Code | Results |
|---|---|---|
| Data, universe, five-minute bars, acceptance check, point-in-time adjustment (Sec. III-A) | `DataDownload/`, `DataCheck/`, `PriceAdjustment/`, `Pipeline/`, [DATA_PIPELINE.md](DATA_PIPELINE.md) | acceptance numbers in `DataCheck/README.md` |
| Stage 1: daily JKX replication and five-minute direction | `MindFlow/` steps 1a, 1b, 2a, 2b | `MindFlow/results/step1a_*` to `step2b_*` |
| Stage 2: volatility target, all model families | steps 3a, 3b | `step3a_*`, `step3b_*` |
| Stage 3: information ladder, Fusion CNN, held-out test, canvas models | steps 4a, 4b, 6a, 6b, 6c, 6d | `step4a_*` to `step6d_*` |
| Stage 4: what Canvas-F learns (occlusion, probes) | step 8a | `step8a_inside_pure_cnn` |
| Summary table and parameter counts | step 5 | `step5_summary` |
| Report figures | `Report/figures/` | |

Model names in the report map to the code as follows: Canvas-F = `pure_all`, Canvas-K = `pure_key`,
Fusion CNN = `ewsd_tab_rv` (Step 6b final model), Feature MLP = `tab_only_rv`, GBT-38 / GBT-43 =
`hgb_tab38` / `hgb_tab43`, volatility band = EWSD band. [MindFlow/README.md](MindFlow/README.md)
lists every step, its question and its models.

## Reproducing the results

1. **Environment.** Python 3.11 or later.
   ```bash
   python -m pip install -r Pipeline/requirements-pipeline.txt -r DataDownload/requirements-archive.txt
   python -m unittest discover -s tests -v
   ```
   WRDS scripts read the username from `WRDS_USERNAME`; credentials are handled by the WRDS client
   and never stored here.
2. **Download** (about 30 hours for 2016-2025): TAQ five-minute bars, the daily index universe and
   CRSP reference data, for the stocks and for SPY. Commands in [DataDownload/README.md](DataDownload/README.md).
3. **Acceptance check** against CRSP daily data; an archive that fails is not used.
   Commands in [DataCheck/README.md](DataCheck/README.md).
4. **Price adjustment** (splits, cash dividends, share volume) into a new folder; raw bars are never
   changed. Commands in [PriceAdjustment/README.md](PriceAdjustment/README.md).
5. **Windows, splits and the bundle** (`us_pipeline prepare` and `audit`, then
   `AllData & AllModel/tools/build_alldata_bundle.py`), which writes `alldata_bundle_v4.zip`.
   Commands in [Pipeline/README.md](Pipeline/README.md).
6. **Experiments.** Copy `alldata_bundle_v4.zip`, `MindFlow/code/` and the MindFlow notebooks to the
   Google Drive folder `Colab Notebooks/CV/Project/Demo/MindFlow/` and run the notebooks in step order on a
   GPU runtime (A100 or L4). Each notebook has a `QUICK` switch for a short first pass and resumes from
   its `RUN_ID`; the held-out test section is run once at the end. Details in
   [MindFlow/README.md](MindFlow/README.md).
7. **Figures.** `Report/figures/` (see its README).

Local data layout (licensed data, never committed):

```
~/Market Data/US Equity/v4/
  01_raw/  01_raw_spy/                 step 2
  02_adjust_inputs/  02_adjusted/      step 4 (plus the same two with _spy)
  03_prepared/                         step 5
  04_bundle/alldata_bundle_v4.zip      step 5
```

## Main results (validation 2023, 5-minute volatility target)

| Model | Parameters | AUC | Log loss |
|---|---|---|---|
| CNN, original chart | 776,450 | 0.6599 | 0.6418 |
| Fusion CNN (chart + volatility band + 43 numbers) | 783,556 | 0.6881 | 0.6297 |
| Canvas-K | 776,450 | 0.6866 | 0.6292 |
| Canvas-F | 776,450 | 0.6894 | 0.6278 |
| GBT-43 | tree | 0.6894 | 0.6287 |

Direction targets stay near AUC 0.50 for every model, daily and intraday. On the held-out years
2024-2025 the Fusion CNN ties GBT-43 at five minutes (AUC 0.6974 vs 0.6983).

## Earlier exploration

These folders hold the work that led to the MindFlow steps (earlier data versions, kept for the
record): `CNN-Relevant/`, `Multi-Target Chart CNN Baseline/`, `Pretrained Model Comparison/`,
`AllData & AllModel/`, `Daily Chart Replication/`, `colab/`, `diagnostics/`.

## Team

Charles Yan and Jeffrey Zhou. Individual contributions are listed in the report. Rules for the
two authors' Claude Code sessions are in `CLAUDE.md`; shared project notes are on the `memory` branch.

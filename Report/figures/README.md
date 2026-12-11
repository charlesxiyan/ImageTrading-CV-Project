# Report figures

Scripts that draw the figures of the final report that are not produced by a MindFlow notebook.

| Script | Figure | Input |
|---|---|---|
| `make_samples.py` | Input samples (AAPL, 2023-06-01): the bars, the original 234 x 234 chart, the Fusion CNN picture (chart + volatility band) and the full canvas (`pure_all` in the code) | the MindFlow prepared data bundle |
| `make_cnn_flow.py` | Flow of the chart CNN (block shapes, 776,450 parameters) | none |
| `make_progression.py` | Validation AUC and log loss as information is added to the picture, and for the compact six-channel canvas | values from the MindFlow result tables |

```
python Report/figures/make_samples.py <prepared data dir> samples.pdf
python Report/figures/make_cnn_flow.py cnn_flow.pdf
python Report/figures/make_progression.py auc_logloss_progression.pdf
```

`make_samples.py` imports the MindFlow code (`MindFlow/code`), so it needs the same environment as the
notebooks. It re-fits the `pure_all` strip scales and the number scaler on the training windows, because
the Step 6d run did not save them (see the script's docstring).

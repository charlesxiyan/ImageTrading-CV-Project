# Status

Last updated 2026-11-20 by charles.

## Project
CV course research project: do pretrained vision models help on intraday price charts?
Planned comparison: ResNet-18 from scratch against ImageNet-pretrained, sparse OHLC against
candlestick rendering, a DINOv2 probe, a 1D baseline, and a synthetic diagnostic.
Inputs are 78 five-minute bars. The proposal's label is the sign of the next 30-minute return.
The same data is reused for a Big Data course project. Presentation Dec 10, report Dec 18.

## Data pipeline (jeffery)
- **Universe:** built for 2010-2024. Union of S&P 500, Nasdaq 100 and DJIA 30 by date:
  3,774 trading days, 877 PERMNOs, 518-531 securities a day. Checked against WRDS source tables.
- **5-minute bars from TAQ:** built and validated for 2023 only: 250 dates, 10.2M bars.
  Open, high and low match CRSP within 1 bp on about 99.9% of security-days.
- **Set aside on 2026-11-14:** charles's pipeline is the data source. No full build from this one.
- **Code:** `taq_bars.py`, `examples.py`, `validate_bars.py`, `validate_universe.py`,
  `build_taq_symbol_map.py` and changes to `build_dynamic_universe.py` exist only in jeffery's
  working tree on `test/mock-wrds`. **Not committed or pushed.**
- **Known gap:** `examples.py` window code does not yet follow the price adjustment policy in
  `CLAUDE.md`. It ignores cash dividends and divides by absolute `cfacpr`.

## Modeling (charles)
- Colab runs on 2023 H1 data, train to 2023-03-31, validate on April. See `EXPERIMENTS.md`.
- Direction targets show no signal so far, AUC 0.50. A volatility target reaches AUC 0.69.
- **GPU results are in.** CNN `run_20261114_020923` and pretrained `run_20261114_012926`: see
  `EXPERIMENTS.md`. Code, executed notebooks and small results are in CV PR #2 (contains PR #1)
  and a PR, both merged 2026-11-15. Next: Colab rerun with dir_h1 / dir_h12 (`*_dir_targets.ipynb`).
- Charles's data preparation (`us_pipeline`, universe, TAQ bars, adjustment scripts) is in
  `charlesxiyan/ImageTrading-CV-Project`, not in this repository. The the repository is charles's
  own (for another course); jeffery does not review it.
- To be confirmed by charles: how his bars were built and adjusted, and his current plan.

- **Multi-target grid (2026-11-14):** {dir, vol, xsdir} × {5, 15, 30, 60 min}, stride 12, plain CNN
  + series1d + HGB. Code merged to `main` in both repos (2026-11-15, with the #2 PRs) and on Drive `Demo/Multi-Target Chart CNN Baseline/`.
  Not run yet; charles runs it on Colab.
- **Bundle v2 (2026-11-14):** window lists no longer drop zero next-bar returns; labels use
  unadjusted prices and drop horizons containing an ex-date (chartcnn 2026-11-14.3). See DECISIONS.

## Full 2016-2025 data build (charles, done 2026-11-16)
- Archive 2016-01-04..2025-12-31: 2,514 sessions, 775 PERMNOs, CRSP CIZ. Adjusted + validated (all files).
  SPY (PERMNO 84398) on the same calendar/grid, adjusted + validated. us_pipeline prepare+audit:
  79.5M windows (train 2016-22 59.6M / val 2023 7.0M / test 2024-25 12.9M); 21 early closes excluded.
- Bundle `alldata_bundle_v1.zip` (1.19 GB, float32, windows end_index % 6 == 5, SPY arrays) lives
  next to the archive locally; charles must upload it to Drive `Demo/AllData & AllModel/` himself
  (the Drive connector caps uploads at 10 MB). Notebook `AllData_AllModel.ipynb` already there.
- Notebook: 12 cells (dir/vol/xsdir x 5/15/30/60 min, stride 12) x {image CNN, image CNN + SPY panel
  (468x234), 1D CNN, 1D CNN + SPY, HGB, HGB + 18 SPY features}; QUICK switch; test section opt-in.
  Smoke-tested end to end locally on CPU. Not run on GPU yet.
- Code: the branch `claude/project-thread-5acfxn` commit fedd666, local only (not pushed).

- **AllData (2026-11-16):** 2016-2025 bars from charles's pipeline, train <=2022, val 2023,
  test 2024-2025 not run. Run `run_20261116_044159` in CV PR #4 (open, jeffery to review).
  A ViT variant is ready on Drive, not run.

- **Big Data course (jeffery):** Spark pipeline in its own private repository: WRDS JDBC
  ingestion, profiling, cleaning and 5-minute bars for 2023-03-06 to 03-17. Built and validated
  (bars identical to the pandas pipeline). Report and code package prepared 2026-11-20 for the
  ingestion milestone. Next Big Data milestones: presentation Dec 8, final Dec 11 (Spark analytics).

## Open questions
- Does the WRDS license allow TAQ-derived bars on shared servers and Colab? Not yet confirmed.

## Next steps
1. CV PRs #1 to #3 are merged (2026-11-15). Pretrained vision models (ImageNet ResNet-18,
   DINOv2) and OHLC versus candlestick rendering, the proposal's core comparison, are not run yet.
2. charles: merge his memory here; push training code; confirm the points above.
3. Both: agree on one dataset, one label and one evaluation protocol before more training.

## Data rebuild (2026-11-20, charles)
- The 2016-2025 v1 archive and bundle (`alldata_bundle_v1`) have biased volume: the TAQ filter dropped
  blank (NULL) regular-sale conditions, hitting Nasdaq names in early 2016 and other listings from 2018.
  Prices are fine. All AllData results so far use v1.
- Fix: trade-filter policy v3 (NULL read as blank, odd lots kept), in a PR #6 with the code
  reorganized into DataDownload/, DataCheck/, PriceAdjustment/, Pipeline/.
- 2026-11-20: policy v4 (a teammate, a PR): odd lots count in volume but not in prices. a PR fixes 2016
  dual-class symbols (GOOGL, CMCSA, DISCA, DISCK, LBTYA, LVNTA, BATRA, BATRK had no trades for parts
  of 2016). Both mirrored in CV #8. v4 pilot (5 sessions) passed every acceptance check.
- 2026-11-23: v4 bundle built (`v4/04_bundle/alldata_bundle_v4.zip`, 1.34 GB; 100.3M windows, +26% vs v1; all validations and audit pass). Next: charles uploads it to Drive `Demo/AllData & AllModel/`, then
  re-run of the main experiments.
- 2026-11-23: MindFlow (a PR, Drive Demo/MindFlow with v4 bundle + code + 9 notebooks Step1a..Step5) replaces the ad-hoc v4 rerun plan. Next: charles runs them in order on Colab; smoke-tested only.
- 2026-11-24: MindFlow complete on v4 (Step5 rerun 12:44 PM ET with corrected foundation-model AUCs). Chain: daily null, intraday direction null for all models, vol signal (HGB+SPY 0.689/0.679 best; foundation models 0.58-0.64), CNN+EWSD+features ties HGB. a PR awaiting merge.
- 2026-11-24: Step6a done: daily VIX adds nothing to HGB; multi-day RV (rv5d/rv20d) +0.0025 AUC significant. VIXY panel: zip built, Step3a VIXY retrain pending (Charles).
- 2026-11-25: running: Step3a VIXY retrain (L4) and Step6a rerun with HGB+VIXY intraday features (CPU). Compare both when done.
- 2026-11-25 00:30 ET: Step3a VIXY retrain restarted on L4 (first try died after 1 epoch). Step6a VIXY-feature rerun not yet started. Plan to freeze: 3a VIXY result -> 6a VIXY -> final features (add rv5d/rv20d, VIXY if useful) into CNN tab branch, one 4a rung rerun -> test 2024-25 once -> then Step7a_Efficient_Computing (written, smoke-tested; Charles runs it only after the freeze, setting SOURCE to the final model).
- 2026-11-25 15:45 ET: Step3a VIXY retrain done (5m only): VIXY panel tied for CNN (0.661) and ViT (0.663) vs SPY-only; HGB+SPY 0.689. VIXY line closed (proposed). Next: freeze final model (4a top rung + rv5d/rv20d), then test 2024-25, then Step7a.
- 2026-11-25 16:15 ET: Step6b_Final_Model written + smoke-tested, on Drive, DONE 19:14 ET 11-25 (run final_20261125_222625, FINAL=ewsd_tab_rv; val 5m CNN 0.6881 vs HGB43 0.6894 tied). Then: check FINAL, set RUN_TEST=True once (test 2024-25), then Step7a with SOURCE step "6b". a PR merged 11-25 (steps 1a-6a code + results). 6b/6c/7a code on the branch mindflow/final-and-efficiency, PR after 6b results. Step6c (vol factor IC/L-S/sizing, CPU, minutes) runs after 6b. 6b TEST 2024-25 DONE: 5m/60m HGB43 0.6983/0.6850, final CNN 0.6974/0.6827 (5m tied, 60m -0.002), image vs numbers-only +0.001 both. Step6c DONE 11-26 (vol forecast IC ~0.13, L/S dead, vol targeting halves risk variability; HGB43 IC slightly > CNN). Next: Step7a. a PR merged 11-26 (6b+6c code+results). Step7b val DONE (distill_20261126_232557): distillation +0.001 signif. for all students; distilled small CNN/half-height/MLP tie teacher at 1/9-1/110 params, 4.5x/8.3x/192x faster; test not run. 7a to be run by a teammate. Step7a now also has a data-pipeline section (drawing vs 2-bit packed chart cache; RLE sizes), smoke OK, GPU rates unmeasured.
- 2026-11-27: Roadmap artifact (Image Trading 探索路线) updated to v4 numbers with new stages 7 (regime + final model, val/test), 8 (vol forecast use), 9 (distillation; 7a pending teammate). Open: optional 7b test run, then merge 7b.
- 2026-11-27: Step6d pure-image DONE (val 5m): pure_key 0.6866 ties final 0.6881; pure_all 0.6894 = HGB43. Test 2024-25 and 60m not run. Roadmap updated (stage 8). Note: teammate added pruning.py / step 7c on Drive only.
- 2026-11-27 11:30 PM ET: Step7b_plus_Pure_Image_Distillation and Step6e_Pure_Image_60min on Drive (smoke OK). Charles to run 7b+ first (advisor meeting 11-27), then 6e.
- 2026-11-27 00:17 ET: 7b+ running on Charles's L4. Weight analysis of 6d done (weights only; data-based occlusion/Grad-CAM not yet written).
- 2026-11-27: Step8a done (inside_20261127_063450). 7b+ stalled twice after small_kd training (scoring step); resume RUN_ID puredistill_20261127_063830 with pure_distill 2026-11-27.2.

- 2026-11-27: 7b+ pure-image distillation DONE (puredistill_20261127_063830): small pure-image CNN 78,914 params distilled 0.6892 ties teacher 0.6894 and HGB43; tiny 29,858 params -0.0013. Results in upstream MindFlow/results/step7b_plus_pure_distillation/. Test 2024-25 not run. Branch mindflow/final-and-efficiency has no PR yet.
- 2026-11-27 15:45 ET: a PR (mindflow/pure-image-and-distillation): 6d/7b/7b+/8a with val-2023 results; awaiting Charles's 合并. 6e, 7a, VIXY-intraday 6a code stay on mindflow/final-and-efficiency (no results yet).
- 2026-11-27 15:55 ET: a PR MERGED (6d/7b/7b+/8a now on main).
- 2026-11-27 16:40 ET: roadmap v13 published (log loss + learning curves in stages 7/8/10/11, 6b/6d gallery images, to-do refreshed). 8a occlusion log-loss code on the branch mindflow/inside-log-loss (smoke running, no PR yet); Charles reruns 8a after. CV PR #9 (mindflow/step-notebooks-v4) mirrors a PR (MindFlow + delisted-volume fixes), faintcicado reviewer, awaiting 合并. Rule: keep the repository up to date.
- 2026-11-27 16:48 ET: CV PR #9 MERGED (cd1a308): CV now mirrors the main 2f676d2.
- 2026-11-27 16:50 ET: a PR (mindflow/inside-log-loss): 8a occlusion log-loss rise + Brier + per-row scores; smoke OK; new inside_cnn.py + Step8a notebook on Drive (old executed 8a notebook trashed, recoverable). Charles to rerun 8a on Colab. Roadmap v14 adds stage 12 (no-overfitting evidence + to-do: label-shuffle, per-year test, eval-mode train loss); Mac copy synced.
- 2026-11-27 17:58 ET: Step6f_Compact_Images written (Charles's idea: less black in pictures). Variants quarter (4x1 max pool, 1x116x234), channels (6x234x234), filled, compact (6x117x234) vs 6d pure_all on identical rows; reports lit share, draw ms, params, learning curves, GPU speed, AUC + log loss. Smoke OK. On Drive (notebook + code/compact_image.py + mindflow.py with 6f folder, 7c line kept). the branch mindflow/compact-images (stacked on mindflow/inside-log-loss), pushed, NO PR until results (Charles rule). Charles to run on Colab (est. 3-5 h L4, not measured).
- 2026-11-28 03:10Z: 8a rerun DONE (inside_20261127_215355): log loss rise pure_all/pure_key: whole chart +0.041/+0.050, price bars +0.022/+0.031, open line +0.020/+0.023, number strip +0.016; SPY band, open/close ticks none; volume bars AUC 0 but log loss +0.001-0.002 (calibration). 6f run compact_20261127_230744: quarter done (18 min, es log loss 0.6284 vs 6d pure_all 0.6269), then stalled at compact (Colab disconnect); resume with RUN_ID. Lit share pure_all 9.4%, quarter 12.0, channels 14.8, compact 15.1, filled 37.6.
- 2026-11-28 06:00Z: 6f DONE (compact_20261127_230744, val 2023 5m): pure_all 0.6894/ll 0.6278; channels 6x234x234 0.6894 tied; filled 0.6889 tied; compact 6x117x234 0.6889 tied (2.73x GPU, 886 vs 1493 MB); quarter 1x116x234 0.6883 (-0.0010 signif., 3.25x). Black space not a problem; info sets ceiling. Channel variants train 2x slower (CPU channel build). Test not run. a PR (mindflow/compact-images, stacked on #18, with results folder) awaiting 合并; then mirror #18+#19 to CV. Roadmap v18 (6f box with sample pictures in stage 8, 8a log-loss table in stage 11, 重跑8a todo removed); Mac 心路历程 copy refreshed to v15 at 06:35Z.
- 2026-11-28 16:19Z: 6f log-loss rerun done (same RUN_ID). Paired vs pure_all AUC / log loss: channels +0.0001/+0.0004 tied/tied; filled -0.0004/+0.0004 tied/tied; compact -0.0005 tied / +0.0010 [+0.0000,+0.0019] WORSE; quarter worse/worse (+0.0008 ll). compact vs HGB43 tied both. Conclusion: height not free to cut; half height trades 0.001 log loss for 2.7x speed. Results pushed to a PR (b49ff97); roadmap v19, short version, slides updated; Mac synced.
- 2026-11-28 18:00Z: a PR MERGED (Charles 合并). CV mirror PR #10 (mindflow/mirror-6f-8a-loss) opened, faintcicado requested, awaiting 合并. Step6g regularization ablation written (the branch mindflow/regularization 532ccf7, no PR until results): variants ema, adamw_1, adamw_10, drop_25, drop_75, smooth_05, seed_1..4 -> ens5, on pure_all; AUC+log loss paired checks; eval-mode train-loss generalization gap. Smoke OK. Drive: Step6g notebook, code/regularize.py, mindflow.py (Drive version + 6g, 7c kept). Charles to run on A100 (~2.5-3 h est.).
- 2026-11-29: Step6g default trimmed to five variants (ema, adamw_10, drop_75, seed_1, seed_2; ~1.5 h A100, 5-7 h L4). the branch mindflow/regularization bf539f0; Drive notebook + code/regularize.py replaced. Ready for Charles to Run all. L1 / coupled-L2 variants offered, not added unless Charles asks.
- 2026-11-29 evening: 6g results in (regularization does not help; seed ensemble helps slightly; seed noise ~0.001 log loss makes 6f compact/quarter "worse" calls doubtful). EMA rerun as ema_bn pending (same RUN_ID). Then roadmap 6g + 6f wording fix, the PR.
- 2026-12-07 (jeffery): CV PR #10 (mirror of 6f/8a) is merged on main (c9e6ff1). After Charles's 12-07 history rewrite, memory/ is synced to origin. jeffery's local CV branch test/mock-wrds still holds uncommitted universe/TAQ changes on pre-rewrite history; rebase onto the new main before any push. 3-slide presentation deck (problem, volatility target with two labelled samples, model chart) is in jeffery's local project/slides. Slide 3 still shows validation log loss: the switch to test-set accuracy waits for the 6b test_predictions.parquet files from Drive. 6d was never run on test.
- 2026-12-07 (jeffery): 13-slide, ~15-minute presentation deck with English speaker script built from the roadmap and memory (includes the Big Data data-sources slide). In jeffery's local project/slides; not in the repository. Pure-image and distilled results on it are validation 2023 only. Rebuilt the same day with the ppt-master skill as volatility_15min_talk_v2.pptx (same text and notes, no vertical side rules). Restructured the same day into a 19-slide IEEE-style talk (Introduction, Related Work, Data, Approach, Experimental Setup, Results, Analysis, Discussion, Conclusion, References) as volatility_15min_talk_v3_ieee.pptx with a new script; the reference list still needs checking. On 2026-12-08 the distillation slide was cut (18 slides, ~14 min) and the user's own PowerPoint cover was kept.
- 2026-12-08: CV main has every experiment the final report uses (6g run regularize_20261201_032453 merged via PR #11) and the report figure scripts in Report/figures/ (PR #12).

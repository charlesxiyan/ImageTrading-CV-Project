# Work log: jeffery

Entries before 2026-11-12 are condensed from a private log.

## 2026-11-01 — Universe and TAQ symbol map
- Fixed `build_dynamic_universe.py`: the original fails on real WRDS data because an index can
  list a merged company a few days after CRSP's last record. Such members, up to 10 days past
  their last record, are now excluded and listed in the manifest. 136 member-days in 2010-2024.
- Added `build_taq_symbol_map.py`. The WRDS daily CRSP-TAQ link omits every share code other
  than 11, so a CUSIP-based link fills the rest. 8 security-days stay unresolved.
- Before 2016-10-24, link tables write `CMCSA` while trade tables store `CMCS` + `A`. Joining on
  the link spelling returns zero rows with no error. 7,764 security-days were affected.

## 2026-11-01 — Cleaning, bars and labels
- Added `taq_bars.py` and `examples.py`. Condition-code rules came from profiling real trades.
- Outlier filter took three attempts. The first deleted real prints after a trading halt; the
  second flagged steady crashes. Final rule: drop a print only if it is far above, or far below,
  both the 25 trades before and the 25 after.
- Agent errors recorded: a volume check dropped NULL condition codes and falsely showed a gap.

## 2026-11-02 — 2023 pilot
- Built all 250 dates of 2023 with four connections in about 3.9 hours. `validate_bars.py`
  passed with 0 failures.
- Found: 2023-01-24 NYSE opening failure leaves glitch prices marked as valid; 2023-06-05
  opening prints are stamped before 09:30:00 for 122 securities, so bar 1 misses the auction.
- Labels: up share 50.3% overall, but 31% to 65% by day.

## 2026-11-02 — Build environment and universe audit
- The full build will run on a university compute server, not a laptop. WRDS allowed 7
  simultaneous connections and refused the 8th, so the build uses 5. Not started.
- `hpc_envcheck.sh` is on branch `hpc/env-check`.
- Recomputed the universe from WRDS source tables independently of the build SQL: no extra
  rows, and the only missing rows are the excluded ones. Compustat's S&P 500 constituent table
  on WRDS holds current members only, so CRSP is the only usable S&P history.

## 2026-11-02 — Price adjustment policy
- Wrote the policy into `CLAUDE.md`: adjust history to the anchor session, never the future.
- `cfacpr` does not include ordinary cash dividends; those come from `crsp.dsedist`.
- On 2023 ex-dates with a dividend above 0.5%, the mean overnight move is -0.75% raw and
  +0.17% after adjustment. `examples.py` does not implement this yet.

## 2026-11-12 — Reference work and the demo runs
- Read charles's run summaries and the reference repository. Conclusions are in `DECISIONS.md`
  and `EXPERIMENTS.md`. Not read: his notebooks, zips, or data preparation code.
- Read Jiang, Kelly and Xiu (2023) in the published version. It has no accuracy table; the
  working-paper accuracy figure was not verified.

## 2026-11-12 — Shared memory
- Set up this branch, `scripts/memory_sync.sh`, the hooks in `.claude/settings.json` and the
  shared-memory section of `CLAUDE.md`. Seeded every file here from jeffery's side only.
- Not verified: the hooks have been pipe-tested but not yet observed firing in a new session.
- Verified from a second clone: a fresh clone creates `memory/` on `start`, an entry written
  there reaches the first clone, edits to different files merge, and a same-line conflict is
  reported and left for a person or Claude to resolve. A credential-like string blocks the push.
- Added `ONBOARDING.md`, the prompt for connecting charles's Claude. Charles has not run it yet.

## 2026-11-14 — Progress check
- Asked for current progress. Read shared memory, fetched the remote and listed pull requests.
  No code or data changed.
- State: three open pull requests from charles (#1 to #3, stacked), none reviewed by jeffery.
  The bar pipeline is still uncommitted on `test/mock-wrds`; `main` is 2 commits behind
  `origin/main`. The full 2010-2024 build has not started.
- Not verified: the contents of the pull requests were not read.

## 2026-11-14 — Data source decided; model results read
- Jeffery decided: charles's data pipeline is the source. Jeffery's bar pipeline is set aside.
  Recorded in `DECISIONS.md` and `STATUS.md`.
- Read the result summaries on the PR #3 branch (`takeaways.md`, `analysis.csv`, deciles,
  `frame_corr`, pretrained `comparison.csv`). Did not read the model or data code.

## 2026-11-15 — Progress check
- Asked for the latest progress. Synced memory, fetched the remote, read the multi-target grid
  `grid_table.csv` on `origin/main`. No code or data changed.
- Found: CV PRs #1 to #3 are all merged into `main`, so the review step is moot. The grid confirms
  volatility signal at every horizon and no usable direction signal; at the proposal's 30-minute
  horizon (dir_h6) only HGB clears 0.5 (AUC 0.543), with log loss barely above the prior.
- Not verified: per-cell predictions on Drive; whether the `*_dir_targets` rerun has happened.

## 2026-11-17 — Progress check
- Asked for the latest progress. Synced memory and fetched the remote; read charles's log and
  `EXPERIMENTS.md`. No code or data changed.
- Found: charles scaled up to 2016-2025 (train to 2022, validate 2023, test 2024-2025, 79.5M
  windows) with SPY features; run `run_20261116_044159` gives the same picture as the 2023 H1
  runs. CV PR #4 is open with jeffery as a requested reviewer. A ViT is ready but not run.
- Not verified: the PR #4 diff and the per-cell predictions were not read.

## 2026-11-18 — Big Data course ingestion plan
- Asked: list the WRDS data the project uses, and plan the Spark profiling, cleaning and
  ingestion submission for the Big Data course (due 2026-11-20). Planning only; no code or data.
- Found: charles's pipeline aggregates TAQ trades into bars inside WRDS PostgreSQL, so raw
  trades never land; his price filter keeps only conditions ` @EF` and excludes NULL conditions,
  odd lots and auction prints. His 2016-2025 reference data comes from CRSP CIZ tables
  (`dsf_v2`, `stkdistributions`, `stksecurityinfohist`). The laptop has 18 GB free disk.
- Plan: Spark JDBC ingestion of raw TAQ trades for the universe (one month, March 2023) plus
  CRSP and Compustat reference tables into Parquet; profiling, cleaning and bars in Spark;
  validate against the existing 2023 pandas bars.
- Not verified: Spark JDBC against WRDS (Duo, connection limit, pgpass support in the driver).

## 2026-11-19 — Big Data course Spark pipeline (in progress)
- Asked: build the Spark ingestion, profiling and cleaning submission in its own GitHub repo.
  Created a separate private repository (Big Data course only; no data in git).
- Done: Spark JDBC reads WRDS directly, using `~/.pgpass`, with no Duo prompt from the laptop.
  Ingested 11 CRSP, Compustat and TAQ link tables (2016-2024) and raw TAQ trades for the
  universe, 2023-03-06 to 03-17, all hours and conditions (about 24-41M trades a day, about
  550 MB a day). Rebuilt the universe and symbol map in Spark SQL: identical to the pandas
  pipeline row for row (1,185,097 and 130,467 rows). Spark bars for 2023-03-06 equal the
  pandas bars exactly.
- Found: under charles's stricter condition rule, 45% of bars have a different close, session
  volume halves, and the bar 1 open differs on 371 of 523 securities (auction prints dropped).
- Not verified yet: the full ten-day clean, bars and validation; the report is not written.

## 2026-11-19 — Big Data course submission built
- Done: full pipeline ran on 10 days (2023-03-06 to 03-17). 317,208,218 raw trades ingested
  through Spark JDBC (7.2 GB); 309,504,156 after cleaning, 88 outliers; 407,628 bars. Spark
  universe, symbol map and bars are identical to the pandas pipeline: 0 differing values.
- Found: 36% of regular-session trades set prices (odd lots are 64% of trades; 14% have no
  condition string). All 3,449 repeated (symbol, exchange, sequence) keys are correction
  records. Under charles's stricter condition rule, the first bar's open differs on 3,940 of
  5,226 security-days and session volume falls from 28.2B to 13.1B shares.
- Report PDF (9 pages) and code are ready; report and generated tables stay out of git because
  the snippets hold licensed rows. Not verified: any run outside local mode.

## 2026-11-20 — Explained the Spark pipeline
- Asked: explain how Spark is used in the Big Data course pipeline.
- Done: explanation only, from the code: JDBC ingestion with symbol predicates over 4
  connections, date-effective joins for the universe, filter steps plus a grouped
  `applyInPandas` outlier check, bars via `min_by`/`max_by` and a 78-bar grid, CRSP
  reconciliation. No code or data changed. STATUS.md is still correct.

## 2026-11-20 — Big Data report prose rewritten
- Asked: whether the report used the humanizer skill (it had not), and to rewrite it with it.
- Done: rewrote the prose of the Big Data course report; tables, figures, numbers and LaTeX
  structure unchanged. Recompiled: 10 pages, no errors. Left uncommitted in that repository.

## 2026-11-20 — Big Data report cut to 4 pages
- Asked: trim the report to the user's outline (sources, ingestion with a three-layer diagram,
  universe, profiling, three cleaning rules, bars checked against CRSP, snippets); drop
  validation, code, limitations and all mapping and condition-code detail.
- Done: rewrote report.tex to that outline, 4 pages in all; added two generated tables
  (scale without timing, cleaned-trade snippet). Not committed.
- Follow-up: removed the trade-distribution figure; the snippets section now has a candlestick
  figure of AAPL on 2023-03-10, readable and as a 234 x 234 CNN-style image (new
  report/make_chart.py, same geometry as chartcnn/images.py but candlesticks, which the current
  CNN does not use; it uses OHLC ticks). Still 4 pages, not committed.
- Follow-up: removed the universe membership figure too; candlestick figure is now Figure 2. Still 4 pages.
- Follow-up: pushed the 4-page report to a new Overleaf project for manual editing (kept the
  main file name proposal.tex, added only the generated inputs it needs). Local clone is report-overleaf.
- Follow-up: added layer 2 and 3 sizes to the report on Overleaf (on top of the user's own edit) and fixed the
  bar count: bars cover 5,226 stock-days, 5,225 of them have a priced bar and enter the CRSP comparison.
- Follow-up: added table notes under the two Layer 1 scale tables on Overleaf.
- Follow-up: removed Table 2 (reference table row counts) on Overleaf; Table 1 centered.
- Follow-up: removed Table 1 (daily trade counts) on Overleaf too.
- Follow-up: user wants to review the Spark code before packaging; listed files and open questions
  (layer names vs bronze/silver/gold, extra cleaning rules, which scripts to ship). Nothing packaged yet.
- Follow-up: packaged the Spark code (8 modules, tests, run scripts, rewritten README; no
  compare_rules, validate, smoke_jdbc or report/). Trimmed comments. Fresh unzip + new venv +
  full run for 2023-03-10 from WRDS succeeded; bars identical to the earlier run. Repo changes not committed.
- Follow-up: renamed the code package from tick2chart to project_data_ingestion (dir, imports,
  run commands, env var PROJECT_DATA_DIR). Zip is ~/myworkspace/nyu/bdad/project_data_ingestion.zip;
  fresh one-day run from WRDS passed, bars identical. Not committed.

## 2026-11-30 — agentrelay adopted for progress tracking
- Asked: use agentrelay to track project progress.
- Done: ran the agentrelay backfill (run adoption-v1). Wrote 12 handoffs to `memory/events/`
  under tasks data-universe, taq-bars-jeffery, price-adjustment, hpc-env, modeling-early,
  data-pipeline-charles, modeling-mindflow (2), cv-mirror, bigdata-course, deliverables, plus
  the inventory-complete receipt. Sources: git history of all local branches, CV PRs #1-#10,
  STATUS.md, DECISIONS.md, EXPERIMENTS.md and both work logs.
- Not verified: the repository and Drive/Colab contents were not read directly (only via logs);
  remote claude/* and data/* branches were taken from PR records, not diffed.

## 2026-12-03 — Progress update
- Asked: current project status.
- Did: read STATUS, DECISIONS, both logs, agentrelay context, CV and the PR lists. Summarized.
  Updated the Big Data line in STATUS (ingestion milestone done; presentation Dec 8, final Dec 11).
- Found: CV PR #10 still open since 11-28; a PR (Qwen / LLaVA step 9a) merged but not yet
  mirrored to CV; no project activity recorded after 12-01. No record of Big Data analytics work.
- Not verified: Drive/Colab state; whether ema_bn / adam_l2 / l1 6g reruns happened.

## 2026-12-03 — Three-slide deck
- Asked: three slides on the NYU template, no cover: (1) chart-reading goal and the failure of
  direction prediction, (2) switch to the volatility label (random walk with drift; uses in risk,
  option pricing, market making), (3) one validation-loss chart covering all models.
- Did: built the deck with python-pptx from the template's Title Only layout. Slide 3 is a dot plot
  of 2023 validation log loss for 31 models (direction, 3a, 3b, 4a, 6b, 6d, 6f, 6g ensemble,
  7b+, 9a VLMs), with the no-skill line at ln 2.
- Found: 2a/3a/3b/4a tables report only log-loss gain over the prior. I converted with the prior
  0.69305 (from the 6b table) for volatility and ln 2 for direction, so those values are within
  about 0.0001. 9a numbers come from charles's log and use a 9,640-row subset; zero-shot values
  are approximate. These caveats are footnoted on the slide.
- Not verified: rendering in PowerPoint or Google Slides with the template's Montserrat fonts
  (checked with macOS Quick Look only). No per-epoch validation curves were plotted, because the
  history files are not in the repo.

## 2026-12-03 — Deck revisions (in progress)
- Asked: remove the three use-case boxes on slide 2 and add a sample of the new target; replace
  the slide 3 chart with test-set accuracy. User clarified that only the final 6b and 6d models
  are run on test; earlier models were for validation.
- Did: slide 2 now shows two AAPL samples from the local March 2023 TAQ bars (labels 1 and 0;
  the median comes from those ten days, footnoted). Accuracy script ready.
- Found: test results in the repo are AUC only (6b). The Drive connector shows 6b
  test_predictions.parquet for both horizons (about 90 MB each), but no 6d test outputs. STATUS
  (11-27) says 6d test was not run.
- Waiting: user downloads the 6b files; whether 6d was run on test somewhere.

## 2026-12-07 — Memory sync
- Asked: pull and update the project memory.
- Did: pulled memory (now at Charles's 12-07 commit, after his history rewrite) and read the
  new DECISIONS and log entries. Added a STATUS line covering: PR #10 merged, memory synced,
  the local test/mock-wrds branch is still on old history, and where the deck stands.
- Found: authorship rewrite on all EC/CV branches. Local clones must fetch and reset. My
  test/mock-wrds working tree has uncommitted changes, so I did not reset it.
- Not verified: whether the 6b test_predictions files have been downloaded (none in Downloads
  on 12-04).

## 2026-12-07 — 15-minute presentation deck and script
- Asked: build a ~15-minute deck and speaker script from the roadmap (心路历程, full and short
  versions), on the 3-slide deck's NYU template, using everything in memory, and meeting the
  Big Data course's "Data sources" checklist (owner, public/private, size, storage, access,
  approval, static/periodic/real time, velocity).
- Done: 13 slides, no cover, in jeffery's local project/slides: question and paper; data sources
  table (TAQ vs CRSP/Compustat); Spark pipeline, storage and velocity; direction null; volatility
  pivot; first vol results vs HGB; missing volatility level (AAPL vs CRWD); final model on test
  with val-vs-test slope chart; pure image; occlusion and probes; distillation and compact
  images; risk use (IC, vol targeting, L-S fails); takeaways with multimodal LLM results.
  English script in the notes and a markdown file: 2,110 words, about 14.5 min at 145 wpm.
  Charts redrawn in English from roadmap numbers; CNN input pictures taken from the roadmap.
  Passed the pptx validator; checked visually with Quick Look renders.
- Not verified: the WRDS approval time for a new account (slide says our access was already
  active and TAQ was checked in week 1); the ~2 TB figure for 2016-2025 trades is an
  extrapolation of the 10-day Spark pilot rate (7.1 GB for 317M trades). Pure-image and
  distilled models still have no test-set numbers, so those slides show validation 2023.

## 2026-12-07 — presentation deck rebuilt with the ppt-master skill
- Asked: install the ppt-master skill and rebuild the 15-minute deck, without the vertical side
  divider line that repeated on most slides.
- Done: skill installed in the user's Claude skills folder. Rebuilt through its "beautify"
  route: same 13 slides, same wording and order, same speaker notes, verbatim. Conclusions now
  sit in a light-violet panel instead of beside a vertical rule; tables use horizontal rules
  only; NYU logo bottom left, no top arcs. The three result charts and the CNN input pictures
  are the same images as before. Saved as volatility_15min_talk_v2.pptx in jeffery's local
  project/slides; the first version is kept.
- Checked: skill quality gate 13/13 with no errors; its text check finds every source string on
  its slide; notes on all 13 slides (2,149 words with timing lines); no tall thin shapes left.
  Looked at Quick Look renders of the SVG pages, not of the PPTX in PowerPoint.
- Not verified: rendering in PowerPoint itself (fonts Arial Black / Arial). Same open data
  questions as the first version (WRDS approval time, the 2 TB estimate, validation-only rows).

## 2026-12-07 — deck restructured as an IEEE-style talk (19 slides)
- Asked: apply the editor annotations (no ad-hoc slide titles, organise all slides in the
  traditional paper format, add a separate cover; delete the extra footnotes on the data-sources
  and pipeline slides) and stop following the "thinking journey" order of the source notes.
- Done: 19 slides with section kickers: cover (no author line, per the user), I Introduction
  (motivation; research questions RQ1-RQ4 and contributions), II Related Work, III Data
  (sources, pipeline), IV Approach (problem formulation, image representation, models and
  baselines), V Experimental Setup, VI Results (direction, volatility validation 2023, held-out
  test 2024-25, picture-only), VII Analysis (occlusion and probes, size and speed), VIII
  Discussion (applications), IX Conclusion (limitations, future work), References [1]-[14].
  Both footnotes deleted; the experimental-setup slide carries the sessions, windows and
  adjustment facts. New 19-page speaker script (~2,160 words, ~15 min). Saved as
  volatility_15min_talk_v3_ieee.pptx and volatility_15min_script_v3_ieee.md in jeffery's local
  project/slides; v1 and v2 kept.
- Checked: skill quality gate 19/19, export postflight passed, notes on all 19 slides, no tall
  thin shapes. Looked at Quick Look renders of the SVG pages only.
- Not verified: the reference list was written from memory (authors, venues, years; Kronos
  especially) and needs checking; rendering in PowerPoint itself. Same open data caveats (WRDS
  approval time, 2 TB estimate, picture-only and distilled rows are validation 2023 only).

## 2026-12-07 — bilingual speaker notes on the IEEE-style deck
- Asked: put each slide's script in the speaker notes in both English and Chinese.
- Done: every slide's notes now hold the English script under 【English】 and a Chinese
  translation under 【中文】, after the timing line. Re-exported over
  volatility_15min_talk_v3_ieee.pptx; the script file volatility_15min_script_v3_ieee.md is
  bilingual too. Slides themselves unchanged (English only).
- Checked: export postflight passed; both labels present in the notes of all 19 slides.
- Not verified: the Chinese is a direct translation, not reviewed by a native reader for
  wording; timings still refer to the English delivery.

## 2026-12-08 — distillation slide cut; user's own cover kept (IEEE-style deck, 18 slides)
- Asked (1): the talk is too long; delete the distillation part, slide 16 "Analysis: Model Size
  and Speed". Also asked how the image models compare with numbers-only models and where the
  advantage is.
- Done (1): slide 16 removed; later slides renumbered (Discussion 16, Conclusion 17, References
  18). Distillation also removed where mentioned: RQ4 now "What does the CNN look at?",
  contribution 4 is the occlusion/probe analysis, related work keeps multimodal models only, the
  models slide panel now says all models see the same 78 bars, conclusion and limitations /
  future work mention the picture-only model only. Hinton dropped from the references; LLaVA,
  Qwen2.5-VL, LoRA are now [11]-[13]. Bilingual notes updated; planned time about 14 min.
- Answered from memory (no new runs): vs numbers-only models, final CNN ties HGB43 at 5 min on
  test, HGB +0.0023 at 60 min; beats the MLP on the same 43 numbers by +0.0014/+0.0011
  (significant); pure image ties HGB43 on val 2023 (0.6894) with lower log loss 0.6278 vs
  0.6287. Not found in memory: whether that log-loss gap vs HGB is significant.
- Asked (2): redo the changes but keep the cover the user made. The user had saved the deck in
  PowerPoint over the 18-slide file: their new cover (twice, identical) plus the old 19 pages.
- Done (2): rebuilt from the user's saved file: kept their cover once, dropped the duplicate
  and the distillation slide, swapped in the five changed slides from the 18-slide export, and
  set all notes from the current script. Cover notes had text from another project (GPU
  kernels); replaced with this talk's opening in English and Chinese. User's saved file backed up
  under the ppt-master project backup folder. Pptx validator passed; slides 2-18 match the
  18-slide export shape by shape; cover checked in a Quick Look render.
- Note: the user's cover exists only in the PPTX. Re-exporting from the ppt-master SVGs would
  bring back the generated cover; merge again instead.
- Later 2026-12-08: bilingual script written as markdown (volatility_15min_script_v3_ieee.md in
  jeffery's local project/slides), generated from the final PPTX notes: contents table with
  section and timing per slide, then per slide an English and a Chinese section. Text identical
  to the speaker notes.

## 2026-12-08 — user's own edits to the deck reviewed (no changes made); five questions answered
- Asked: summarise the edits the user made to volatility_15min_talk_v3_ieee.pptx without changing
  it, and answer: what the volatility band is, how the data pipeline works, which page-9 models
  are ours vs baselines, what "sessions" and "securities" mean, and whether the MLP result means
  pictures add nothing.
- Found (diff against the last delivered file): right panels removed on slides 3, 4, 6; the
  caption and the per-stock-median bullet removed on slide 7; three rows emptied on slide 5
  (Public?, Access & permission, Static/periodic/live) whose rule lines and two empty text boxes
  remain, leaving blank bands. Speaker notes unchanged, so notes on slides 3-7 still describe the
  removed content. Did not edit the file.
- Answers checked against code: the band is the stock's own EWSD (exponentially weighted std of
  5-min log returns, fixed log scale fitted on training windows), not SPY; SPY gets its own band
  only in the pure-image picture. Full 2016-2025 bars come from charles's Python pipeline with
  aggregation SQL run on WRDS PostgreSQL (raw trades never leave WRDS), then local adjustment and
  bundling; Spark (JDBC, bronze/silver/gold Parquet, DataFrame API) ran only on the 10-day pilot.
  Foundation models were zero-shot. 2,514 sessions = trading days, 775 securities = distinct
  PERMNOs ever in the universe.
- Later 2026-12-08: layout tidied after the user's edits, saved as a new file
  volatility_15min_talk_v3_ieee_tidy.pptx (user's file left as is). Slide 3: research questions
  on one line each at 18 pt, spread down the page. Slide 4: one-line descriptions, rows spread.
  Slide 5: emptied rows and two empty text boxes removed, table re-spaced with four rules.
  Slide 6: storage notes widened to full width. Slide 7: panel aligned with the chart and cut to
  its height. Validator passed; checked with a local approximate render, not in PowerPoint.
  Speaker notes not changed (slides 3-7 notes still mention removed content).
- Later 2026-12-08: slide 15 (Analysis: What the CNN Uses) reworked in the tidy file at the
  user's request: purple text panel removed; occlusion chart narrowed; the most-volatile-stock
  pure_all input from slide 14 added on the right, with a leader line from each chart label to
  its rows (from MindFlow/code/inside_cnn.py regions(): chart 0-234 = price bars 0-187 + volume
  bars 188-234, stock EWSD 234-312, SPY EWSD 315-351, volume band 354-390, multi-day RV 393-423,
  number strip 426-466; session-open line = grey marker column in the chart). Note added that
  "Volume band and bars" blanks both volume parts. Validator passed; only slide 15 changed;
  checked with the approximate local render. Previous tidy file backed up. Slide 15 notes not
  changed (they still mention the linear probes that were on the removed panel).
- Later 2026-12-08: the user's PowerPoint save (16:01) put the old slide 15 back in the tidy file;
  slides 3-7 were unchanged. Re-applied the same slide 15 rework on top of that save; result is
  shape-for-shape identical to the earlier version; validator passed; only slide 15 changed. The
  user's 16:01 save is backed up under the ppt-master project backup folder.
- Later 2026-12-08: Q&A only, no files changed. Explained "window" (78 five-minute bars ending at
  decision bar t = one chart image = one sample) and how many charts exist: 100.3M candidate
  windows, 16.7M kept in the v4 bundle (stride 6); final model step 6b uses stride 12, 300k random
  train windows, 802,160 validation rows (2023, 241 days), 1,522,588 test rows (2024-25, 485 days),
  read from final_table.csv / test_table.csv on origin/main. Images are rendered on the fly, not stored.
- Later 2026-12-08: Q&A, no files changed. User asked why ViT (slide 12) was not used. From records:
  3a vol 5 min ViT 0.6617 vs CNN 0.6600 (paired bootstrap "better", +0.0017); 60 min ViT 0.645 vs
  CNN 0.648 (charles log 11-24; significance not recorded); direction 2a ViT worse in 2 cells, tied 2.
  ViT first collapsed (AUC 0.500) and needed an init/warmup fix on 11-23; step 4a was already running
  with the CNN when the fixed ViT results arrived. No recorded decision explicitly choosing CNN over ViT;
  reasons given to the user are reconstructed from logs and result files.
- 2026-12-10: Q&A, no files changed. User asked how shared memory is organised and compared it with
  SpineCodex (subtask-tree context compilation, arXiv 2610.37224). Findings: our memory is linear logs +
  STATUS snapshot + flat index; session-start hook prints ~32 KB (STATUS 110 lines, over the 60-line
  rule); nothing designed for prompt cache. Spine is in-run only (no cross-session/cross-person memory).
  Proposed, not done: task-tree STATUS (only open tasks expanded) and a trimmed, cache-friendly hook
  output; needs charles's agreement because it changes shared files. Paper read only partly (first ~40%).
- 2026-12-11: Asked for the Big Data (BDAD) final report, built from the final 18-slide deck and
  the earlier ingestion report, focused on the slides. Wrote a 9-page LaTeX report (8 pages of body
  plus references) in jeffery's local BDAD folder, not in this repository and not pushed to Overleaf.
  Sections: intro/RQs, related work, data (Spark bronze/silver/gold pilot, CRSP reconciliation,
  WRDS-side aggregation for 2016-2025), targets and image representation, models/setup, results
  (direction, validation, test 2024-25, pure image), occlusion, applications, conclusion.
  Numbers come from the deck; the application numbers (IC 0.129, vol of daily vol 1.18 -> 0.48,
  60-min drawdown 19.1% -> 10.2%, Sharpe 0.95 -> 0.56) were checked against step 6c takeaways on
  origin/main. The report says plainly that Spark ran only on the 10-day pilot (the deck's slide 3
  notes say "Spark pipeline to 16.7 M windows", which overstates it). Not verified: the deck's other
  numbers were not re-checked against result files in this turn; the report has not been seen
  in Overleaf.
- 2026-12-11 (later): BDAD code submission package, built in jeffery's local BDAD folder (not in this
  repository). Contents: the Spark ingestion code exactly as submitted plus validate.py and the table
  generator; the pandas reference scripts (build_dynamic_universe, build_taq_symbol_map, taq_bars,
  validate_*, examples); DataDownload, DataCheck, PriceAdjustment, Pipeline, the bundle builder, MindFlow
  and Report/figures exported from origin/main; the report source and new figure scripts. Removed agent
  files and replaced the three "CLAUDE.md" docstring references with docs/price_adjustment_policy.md.
  Notebooks were regenerated with build_notebooks.py: the committed ones were stale (overview table
  lacked 6g). Found and fixed in the BDAD report: the occlusion figure's "volume band and bars" row was
  only mean:chart_volume (now two rows, from step 8a run inside_20261127_215355, copied from Drive into
  the package), and the label figure's 9.8 bp median is over the ten pilot days, not training.
  Checks: Spark unit tests 5/5; all 91 .py files compile; make_labels.py output equals the report figure
  pixel for pixel; val_auc regenerated from step 3a/3b tables. Not verified: make_chart_inputs.py was run
  only on the synthetic bundle; the VIXY download command in the README is inferred, not confirmed.
  Smoke test afterwards: MINDFLOW_LOCAL_TEST=1 MindFlow/tools/smoke.py ran every notebook on the
  synthetic bundle without error (needs transformers, nbformat, nbclient, ipykernel beyond
  requirements-colab.txt). Package zipped (2.9 MB, 256 files); the extracted zip has no agent files
  and no personal paths. Full Colab runs on real data were not re-executed.
- 2026-12-11 (evening): Asked where the latest CV final report is. It is charles's Overleaf project
  "CV - Final Report" (IEEE conference class), shared on 2026-12-07; it is not in this repository or
  on Drive. Cloned it locally (outside this repository) to read; nothing edited or pushed. Last commit
  2026-12-11 00:50 ET by charles (knowledge distillation removed). Not compiled locally: TinyTeX lacks
  IEEEtran.cls and tlmgr needs a self-update first. Noticed: author line spells "Jeffrey"; the
  appendix agent log covers charles's agent only, up to 2026-12-06.
- 2026-12-11 (night): Asked to check the CV final report (charles's Overleaf, commit 30e3015) against
  the course requirements. Read only; nothing edited. Checked numbers against MindFlow results on main:
  Tables 2-6, test table, 6c IC, 6f, 6g and occlusion values match. Found: no code-repository link in
  the report and the root README does not point to MindFlow (its "latest results" are the old 2023 H1
  ones); the occlusion log-loss numbers come from step 8a run inside_20261127_215355, which is not in the
  repo (main has 063450, AUC only); the return-distribution numbers (kurtosis 31.5, autocorrelations) have
  no source in the repo; the held-out test text says the model ranking is unchanged, but GBT-38 and the
  feature MLP swap places; "session-open line is the single most important element" is not true in
  log loss for Canvas-F or in either metric for Canvas-K (price bars are larger); the ladder table lists
  the Fusion CNN under "+ MA" but it has no MA; the agent-log appendix covers charles's agent only, to
  2026-12-06; the two contribution paragraphs are nearly identical. Page length estimated with a stand-in
  IEEE class (real IEEEtran not installed): body ends about a third into page 9, so about 8.3 pages.
- 2026-12-11 (late night): Asked what is wrong with the trimmed submission repository. It is a new GitHub
  repo created 2026-12-12 04:03 UTC at the same URL (main force-updated, 47 commits; PR numbering restarted
  at #1). Read only; nothing pushed. Good: README now maps report sections to code and results, says no data
  is included, and gives reproduction steps; links resolve; MindFlow notebooks equal build_notebooks output;
  no 6f/6g leftovers; no data files or personal info in the main tree; Report/figures scripts run.
  Problems: `wrds` is imported by DataDownload/DataCheck scripts but is in no requirements file (2 of 68
  tests error without it); step 8a run inside_20261127_215355 (source of the report's occlusion log-loss
  numbers) is still missing, main has only 063450; the kurtosis/autocorrelation numbers in the report still
  have no source; the report still has no repository link; commit metadata on main (2 commits) and memory
  (52 commits) shows jeffery's old school email; the public memory branch logs mention the Big Data course
  reuse; old merge messages cite PR #17-#19 that do not exist in the new repo; executed notebooks under the
  earlier-exploration folders contain plots of real (normalized) price paths. Local clone's main still holds
  the old history.

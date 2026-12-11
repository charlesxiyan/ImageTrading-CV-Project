Step 6d run pure_20261127_023749 (reference `pure_all`), Step 6b run final_20261125_222625.

- seed ensemble (6d + the seeds run): AUC 0.6898, log loss 0.6276
- Adam + L1 penalty 1e-5: AUC 0.6894, log loss 0.6277, generalization gap +0.0213, best epoch 2
- pure_all, 6d rule (Adam, dropout 0.5): AUC 0.6894, log loss 0.6278, generalization gap +0.0213
- AdamW, decoupled weight decay 10: AUC 0.6891, log loss 0.6279, generalization gap +0.0202, best epoch 2
- Adam + L2 penalty 5e-4: AUC 0.6896, log loss 0.6280, generalization gap +0.0231, best epoch 3
- 6d rule, seed +1: AUC 0.6892, log loss 0.6284, generalization gap +0.0224, best epoch 2
- weight EMA (0.9995, warm-up), BN recomputed: AUC 0.6893, log loss 0.6285, generalization gap +0.0228, best epoch 2
- 6d rule, seed +2: AUC 0.6892, log loss 0.6285, generalization gap +0.0224, best epoch 2
- HGB 43 (6b): AUC 0.6894, log loss 0.6287
- dropout 0.75: AUC 0.6895, log loss 0.6289, generalization gap +0.0224, best epoch 4
- final model, image + numbers (6b): AUC 0.6881, log loss 0.6297

- vol_h1 weight EMA (0.9995, warm-up), BN recomputed vs pure_all (6d): AUC -0.0000 [-0.0004, +0.0003] -> tied; log loss +0.0007 [+0.0000, +0.0013] -> worse
- vol_h1 Adam + L2 penalty 5e-4 vs pure_all (6d): AUC +0.0002 [-0.0003, +0.0009] -> tied; log loss +0.0002 [-0.0004, +0.0007] -> tied
- vol_h1 Adam + L1 penalty 1e-5 vs pure_all (6d): AUC +0.0000 [-0.0002, +0.0003] -> tied; log loss -0.0000 [-0.0001, +0.0001] -> tied
- vol_h1 AdamW, decoupled weight decay 10 vs pure_all (6d): AUC -0.0002 [-0.0005, +0.0001] -> tied; log loss +0.0001 [-0.0001, +0.0002] -> tied
- vol_h1 dropout 0.75 vs pure_all (6d): AUC +0.0001 [-0.0005, +0.0007] -> tied; log loss +0.0011 [+0.0003, +0.0020] -> worse
- vol_h1 6d rule, seed +1 vs pure_all (6d): AUC -0.0002 [-0.0007, +0.0005] -> tied; log loss +0.0006 [-0.0000, +0.0012] -> tied
- vol_h1 6d rule, seed +2 vs pure_all (6d): AUC -0.0002 [-0.0010, +0.0007] -> tied; log loss +0.0007 [-0.0001, +0.0014] -> tied
- vol_h1 seed ensemble vs pure_all (6d): AUC +0.0004 [+0.0001, +0.0009] -> better; log loss -0.0002 [-0.0006, +0.0003] -> tied
- vol_h1 seed ensemble vs HGB 43: AUC +0.0004 [-0.0011, +0.0019] -> tied; log loss -0.0011 [-0.0021, -0.0001] -> better

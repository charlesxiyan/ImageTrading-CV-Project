Step 6d run pure_20261127_023749 (reference `pure_all`), Step 6b run final_20261125_222625.

- seed ensemble (6d + the seeds run): AUC 0.6898, log loss 0.6276
- pure_all, 6d rule (Adam, dropout 0.5): AUC 0.6894, log loss 0.6278, generalization gap +0.0213
- AdamW, weight decay 10: AUC 0.6890, log loss 0.6279, generalization gap +0.0202, best epoch 2
- 6d rule, seed +1: AUC 0.6895, log loss 0.6284, generalization gap +0.0224, best epoch 2
- dropout 0.75: AUC 0.6890, log loss 0.6285, generalization gap +0.0195, best epoch 2
- 6d rule, seed +2: AUC 0.6889, log loss 0.6287, generalization gap +0.0225, best epoch 2
- HGB 43 (6b): AUC 0.6894, log loss 0.6287
- final model, image + numbers (6b): AUC 0.6881, log loss 0.6297
- weight EMA (0.9995): AUC 0.6785, log loss 0.7316, generalization gap -0.0134, best epoch 1

- vol_h1 weight EMA (0.9995) vs pure_all (6d): AUC -0.0108 [-0.0121, -0.0095] -> worse; log loss +0.1042 [+0.0957, +0.1123] -> worse
- vol_h1 AdamW, weight decay 10 vs pure_all (6d): AUC -0.0003 [-0.0005, -0.0001] -> worse; log loss +0.0001 [-0.0000, +0.0002] -> tied
- vol_h1 dropout 0.75 vs pure_all (6d): AUC -0.0004 [-0.0006, -0.0001] -> worse; log loss +0.0007 [+0.0004, +0.0010] -> worse
- vol_h1 6d rule, seed +1 vs pure_all (6d): AUC +0.0001 [-0.0004, +0.0008] -> tied; log loss +0.0006 [-0.0001, +0.0012] -> tied
- vol_h1 6d rule, seed +2 vs pure_all (6d): AUC -0.0005 [-0.0013, +0.0003] -> tied; log loss +0.0009 [+0.0001, +0.0017] -> worse
- vol_h1 seed ensemble vs pure_all (6d): AUC +0.0005 [+0.0001, +0.0009] -> better; log loss -0.0002 [-0.0007, +0.0003] -> tied
- vol_h1 seed ensemble vs HGB 43: AUC +0.0004 [-0.0011, +0.0020] -> tied; log loss -0.0011 [-0.0020, -0.0001] -> better

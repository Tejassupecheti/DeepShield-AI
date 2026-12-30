# Controlled experiments

1. Freeze grouped manifests, image resolution, training budget, seeds and validation selection rule. Check label balance, preprocessing artifacts and source-only shortcuts.
2. Compare a simple linear baseline on fixed image statistics, frozen DINOv2 with linear probe and ConvNeXt V2 Tiny with matched head. Measure wall time and peak memory.
3. Compare paired backbones with concatenation versus gated attention. Add FFT/DCT and SRM separately and together. Remove each branch in turn and control parameter count where feasible.
4. Test multi-domain sampling, transfer depth, self-blending, contrastive loss, Group DRO, sharpness-aware minimization and degradation augmentation one change at a time. Apply synthetic transforms only inside training folds.
5. Select on validation worst-domain balanced accuracy subject to predeclared safety constraints. Repeat across at least three fixed seeds where feasible and disclose shortfalls. Freeze before independent evaluation.

Record commit, dependency lock, hardware, seed, manifest digest, split IDs, configuration, transforms, checkpoints, calibration parameters, failures and per-domain metrics in a run ledger. No runs yet.

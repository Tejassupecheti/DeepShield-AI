# DeepShield-GEN hypothesis

Planned image pipeline. No weights, inference code or validation results exist.

```mermaid
flowchart LR
  X[Validated image] --> D[Frozen DINOv2 ViT-S/14]
  X --> C[Selective ConvNeXt V2 Tiny]
  X --> F[FFT and DCT encoder]
  X --> S[SRM residual encoder]
  D --> G[Gated cross-attention]
  C --> G
  F --> G
  S --> G
  G --> L[Single binary head with one logit]
  L --> P[Calibrated sigmoid]
  G --> O[Distribution check]
  O --> R[Assessment or abstention]
  P --> R
```

Use normalized RGB for semantic and spatial branches. Compute frequency and Spatial Rich Model noise features before backbone normalization. Project feature tokens to a shared width and compare learned gates against simple concatenation. Fit temperature T on separate calibration data for sigmoid(logit/T), with real 0 and fake 1.

Return model version, score if valid, uncertainty, quality flags and explanation limits. Reject poor quality or unfamiliar inputs using validation-fixed gates. Test attribution stability under compression. Suppress localization until independently validated against masks. See the [experiment plan](../research/experiment-plan.md).

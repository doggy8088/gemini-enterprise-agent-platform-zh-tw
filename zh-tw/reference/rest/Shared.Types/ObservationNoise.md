---
title: "ObservationNoise"
original_title: "ObservationNoise"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/ObservationNoise"
lastmod: "2026-06-09T17:56:54+00:00"
---

# ObservationNoise

描述重複觀測的雜訊程度。

「Noisy」表示使用相同 Trial 參數的重複觀測可能會產生不同的指標評估結果。

| 列舉 ||
|---|---|
| `OBSERVATION_NOISE_UNSPECIFIED` | Agent Platform 選擇的預設雜訊程度。 |
| `LOW` | Agent Platform 假設目標函式（幾乎）完全可重現，絕不會重複使用相同的 Trial 參數。 |
| `HIGH` | Agent Platform 會估計指標評估中的雜訊量，可能會重複使用相同的 Trial 參數不只一次。 |

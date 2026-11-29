---
title: "MeasurementSelectionType"
original_title: "MeasurementSelectionType"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/MeasurementSelectionType"
lastmod: "2026-06-09T17:56:26+00:00"
---

# MeasurementSelectionType

這表示當服務自動從先前回報的中繼量測結果中選取最終量測結果時，應使用哪一個量測結果。請根據以下兩項考量來選擇：A) 您是否預期量測結果會單調改善？如果是，請選擇 LAST_MEASUREMENT。另一方面，如果您的系統可能「過度訓練」，且您預期效能會先改善一段時間、然後開始下降，請選擇 BEST_MEASUREMENT。B) 您的量測結果是否明顯帶有雜訊，且／或無法重現？如果是，BEST_MEASUREMENT 往往會過於樂觀，選擇 LAST_MEASUREMENT 可能較好。如果 (A) 與 (B) 兩者皆適用或皆不適用，選擇哪一種選取類型並不重要。

| 列舉 ||
|---|---|
| `MEASUREMENT_SELECTION_TYPE_UNSPECIFIED` | 將視為 LAST_MEASUREMENT。 |
| `LAST_MEASUREMENT` | 使用最後回報的量測結果。 |
| `BEST_MEASUREMENT` | 使用回報的最佳量測結果。 |
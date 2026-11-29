---
title: "Strategy"
original_title: "Strategy"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Strategy"
lastmod: "2026-06-09T17:56:22+00:00"
---

# Strategy

選填。 這決定要使用哪種排程策略。目前使用者有兩種選項，例如 STANDARD 會使用一般隨需資源來排程作業，另一種是 SPOT，會利用 Spot 資源搭配一般資源來排程作業。

| 列舉 ||
|---|---|
| `STRATEGY_UNSPECIFIED` | 策略預設為 STANDARD。 |
| `ON_DEMAND` | 已淘汰。一般隨需佈建策略。> [!WARNING] > 此項目已淘汰！ |
| `LOW_COST` | 已淘汰。可能使用 Spot 資源以降低成本。> [!WARNING] > 此項目已淘汰！ |
| `STANDARD` | 標準佈建策略使用一般隨需資源。 |
| `SPOT` | Spot 佈建策略使用 Spot 資源。 |
| `FLEX_START` | Flex Start 策略使用 DWS 將資源排入佇列。 |
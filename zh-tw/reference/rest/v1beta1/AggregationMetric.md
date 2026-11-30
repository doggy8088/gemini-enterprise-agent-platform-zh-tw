---
title: "AggregationMetric"
original_title: "AggregationMetric"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/AggregationMetric"
lastmod: "2026-06-09T17:57:15+00:00"
---

# AggregationMetric

`EvaluationService.EvaluateDataset` 支援的評估結果逐一指標統計資料。

| Enums ||
|---|---|
| `AGGREGATION_METRIC_UNSPECIFIED` | 未指定彙整指標。 |
| `AVERAGE` | 平均彙整指標。不支援成對指標。 |
| `MODE` | 眾數彙整指標。 |
| `STANDARD_DEVIATION` | 標準差彙整指標。不支援成對指標。 |
| `VARIANCE` | 變異數彙整指標。不支援成對指標。 |
| `MINIMUM` | 最小值彙整指標。不支援成對指標。 |
| `MAXIMUM` | 最大值彙整指標。不支援成對指標。 |
| `MEDIAN` | 中位數彙整指標。不支援成對指標。 |
| `PERCENTILE_P90` | 第 90 百分位數彙整指標。不支援成對指標。 |
| `PERCENTILE_P95` | 第 95 百分位數彙整指標。不支援成對指標。 |
| `PERCENTILE_P99` | 第 99 百分位數彙整指標。不支援成對指標。 |
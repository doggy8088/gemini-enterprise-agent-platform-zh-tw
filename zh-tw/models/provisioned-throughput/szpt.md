---
title: "Single Zone Provisioned Throughput"
original_title: "Single Zone Provisioned Throughput"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/szpt"
lastmod: "2026-11-20T00:25:16+00:00"
---

> [!IMPORTANT]
> **Important:** Single Zone Provisioned Throughput is **not** a Covered Service under the Monthly Latency Target Attainment Percentage SLO in the [Gemini Online Inference API on Gemini Enterprise Agent Platform Service Level Agreement](https://cloud.google.com/vertex-ai/generative-ai/sla).

Single Zone Provisioned Throughput 可讓您在僅有一個[可用區](https://docs.cloud.google.com/docs/geography-and-regions.md.txt)的特定區域中預留輸送量。此選項能為 Gemini 模型在需要 ML 處理的使用案例中提供可預測的效能。

如要查看支援的模型與區域清單，請參閱[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。如要查看支援 ML 處理的區域與模型清單，請參閱 [ML 處理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt#canada)。

## Single Zone Provisioned Throughput 的功能

本節概述 Single Zone Provisioned Throughput 的主要功能：

- **定價與單位與標準 Provisioned Throughput 一致**：Single Zone Provisioned Throughput 使用與標準 [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt) 相同的輸送量計量單位（[GSU](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/measure-provisioned-throughput.md.txt#gsu-burndown-rate)）、[定價](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#provisioned-throughput)與條款。

- **Single Zone Provisioned Throughput 支援區域內 ML 處理**：所有請求都在購買的區域內處理，包括超過您購買輸送量金額的流量。這類流量會使用區域內的緩衝容量，並以[隨用隨付費率](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#provisioned-throughput)計費。

- **由您控制超額部分**：您可以使用與標準 Provisioned Throughput 相同的標頭，[控制溢出流量](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#use-rest-api)。

- **您可以監控您的訂單**：您可以使用既有的 [Provisioned Throughput 監控](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/use-provisioned-throughput.md.txt#monitor_provisioned_throughput)功能，監控您的 Single Zone Provisioned Throughput 訂單。

## 限制

Single Zone Provisioned Throughput 有以下限制：

- Single Zone Provisioned Throughput **不是** [Gemini Online Inference API on Gemini Enterprise Agent Platform Service Level Agreement](https://cloud.google.com/vertex-ai/generative-ai/sla) 中 Monthly Latency Target Attainment Percentage SLO 所涵蓋的 Covered Service。

- Single Zone Provisioned Throughput 不與[微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning.md.txt)整合，也不支援微調。

- 在沒有 ML 處理的區域中，Single Zone Provisioned Throughput 的延遲可能高於標準 Provisioned Throughput 或隨用隨付。

## 購買 Single Zone Provisioned Throughput

如需購買 Single Zone Provisioned Throughput 的協助，請[聯絡您的 Google Cloud 客戶代表](https://cloud.google.com/contact)。

## 後續步驟

- [購買標準 Provisioned Throughput。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/purchase-provisioned-throughput.md.txt)

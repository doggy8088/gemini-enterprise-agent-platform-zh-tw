---
title: "Provisioned Throughput"
original_title: "Provisioned Throughput"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput"
lastmod: "2026-11-20T00:25:30+00:00"
---

本頁說明什麼是 Provisioned Throughput，以及何時應使用 Provisioned Throughput。

## Provisioned Throughput 簡介

Provisioned Throughput 是一種固定費用、固定期限的訂閱方案，
提供多種期限長度，可為 Gemini Enterprise Agent Platform 上[受支援的生成式 AI 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)預留吞吐量。
若要預留吞吐量，您必須指定模型，以及模型執行所在的[可用位置](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/agent-locations#supported-regions)。

## 何時使用 Provisioned Throughput

如果您的使用情境符合下列任一考量，建議使用
Provisioned Throughput：

- 您正在建構即時生成式 AI 正式環境應用程式，例如聊天機器人與 agent。
- 您的重要工作負載持續需要高吞吐量。吞吐量的測量方式取決於模型。
- 您希望為應用程式的使用者提供一致且可預測的體驗。
- 您希望以固定月費或週費、並可控管超額用量的方式，讓生成式 AI 成本具確定性。

Provisioned Throughput 是使用生成式 AI 模型的多種方式之一。如要瞭解所有使用選項，請參閱[使用選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options.md.txt)。

## 後續步驟

- 使用 Provisioned Throughput 的[受支援模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput/supported-models.md.txt)。

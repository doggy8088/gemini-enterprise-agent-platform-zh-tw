---
title: "輸送量配額"
original_title: "Throughput Quota"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/throughput-quota"
lastmod: "2026-11-20T00:25:38+00:00"
---

Gemini Enterprise Agent Platform 提供多種管理生成式
AI 模型輸送量的方式，協助你在成本與效能之間取得平衡。本文件說明
可用的選項：彈性的隨用隨付模式，以及用於
可預測輸送量的預留容量。

## 受管理模型的配額

Agent Platform 提供兩種方式來管理 Gemini Enterprise Agent Platform 上受管理
生成式 AI 模型的輸送量，讓你在成本、
彈性與效能之間取得平衡。你可以採用隨用隨付模式，
或以固定價格預留專屬的輸送量。

### 隨用隨付

在預設的隨用隨付模式中，Agent Platform 採用
[Standard 隨用隨付（Standard PayGo）](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)。
PayGo 讓你只需為實際消耗的資源付費，無須
預先做出財務承諾。此外還有其他 PayGo 選項，成本與效能各有不同。如需更多資訊，請參閱
[Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo.md.txt) 或
[Flex PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo.md.txt)。

### 預留容量

對於需要穩定效能與
可預測成本的關鍵生產應用程式，你可以使用
[Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。
Provisioned Throughput 是一種固定費用訂閱方案，可在你選擇的位置為模型預留
特定數量的輸送量。

## 生成式 AI 服務的配額

Gemini Enterprise Agent Platform 提供一系列生成式 AI 服務，例如模型調校、
模型評估、批次預測、嵌入，以及檢索增強
生成。如需進一步瞭解這些服務的配額，請參閱
[Generative AI on Agent Platform 配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt)。

## 後續步驟

- 進一步瞭解 [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo.md.txt)。
- 進一步瞭解 [PT](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt)。
- 進一步瞭解[生成式 AI 配額與系統限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models//quotas)。
- 進一步瞭解 [Google Cloud 配額](https://docs.cloud.google.com/docs/quotas/overview.md.txt)。

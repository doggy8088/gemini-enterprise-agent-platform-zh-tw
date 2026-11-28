---
title: "Codestral 2"
original_title: "Codestral 2"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/mistral/codestral-2"
lastmod: "2026-11-20T00:25:24+00:00"
---

Codestral 2 是 Mistral 專為程式碼生成打造的模型，專精於高精度的中間填補（fill-in-the-middle，FIM）補全。它能透過共用的指令與補全 API 端點，協助開發人員撰寫程式碼並與程式碼互動。由於它精通程式碼，也能以多種語言對話，因此可用於為軟體開發人員設計進階的 AI 應用程式。

Codestral 2 的最新版本相較於前一版本 Codestral (25.01)，帶來了可量化的升級：

- 接受的補全次數增加 30%。
- 建議後保留的程式碼增加 10%。
- 失控生成的情況減少 50%，提升了較長編輯作業的可信度。

在短上下文與長上下文 FIM 補全的學術基準測試上，效能也有所提升。

- 程式碼生成：程式碼補全、建議、翻譯。
- 程式碼理解與文件：程式碼摘要與說明。
- 程式碼品質：程式碼審查、重構、錯誤修正與測試案例生成。
- 程式碼中間填補：使用者可以用提示詞定義程式碼的起始點，並以選用的後綴與選用的停止點定義程式碼的結束點。Codestral 模型接著會生成中間合適的程式碼，因此非常適合需要生成特定程式碼片段的工作。

Codestral 2 非常適合下列工作：

- 程式碼生成
- 中間填補補全
- 軟體開發應用程式


[在 Model Garden 中查看模型卡](https://console.cloud.google.com/agent-platform/publishers/mistralai/model-garden/codestral-2)

| Model ID | `codestral-2` ||
| 發布階段 | GA ||
| 支援的輸入與輸出 | - 輸入：Text, Code - 輸出：Text ||
| 使用類型 | - 支援 - [Fixed quota](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas.md.txt) - 不支援 - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput.md.txt) ||
| 版本 | - `codestral-2` - **發布階段：** GA - **發布日期：** October 16, 2025 ||
| 支援的區域 |
| 支援的區域 |
| 支援的區域 |
|---|---|---|
| 模型可用區域 | - 美國 - `us-central1` - 歐洲 - `europe-west4` |
| ML 處理 | - 美國 - `Multi-region` - 歐洲 - `Multi-region` |

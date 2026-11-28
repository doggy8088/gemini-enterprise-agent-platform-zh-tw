---
title: "Gemini 3 Pro"
original_title: "Gemini 3 Pro"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro"
lastmod: "2026-06-15T22:10:09+00:00"
---

> [!WARNING]
> **Preview**
>
>
> This product or feature is a Generative AI Preview offering, subject to the
> "Pre-GA Offerings Terms" of the
> [Google Cloud Service Specific Terms](https://cloud.google.com/terms/service-terms). For this Generative AI Preview
> offering, Customers may elect to use it for production or commercial
> purposes, or disclose Generated Output to third-parties, and may process
> personal data as outlined in the
> [Cloud Data Processing Addendum](https://cloud.google.com/terms/data-processing-addendum), subject to the obligations and
> restrictions described in the agreement under which you access Google
> Cloud.


> [!CAUTION]
> **注意：** 自 2026 年 3 月 26 日起，`gemini-3-pro-preview` 已停止提供。模型服務與 Provisioned Throughput 皆不再可用。新建與現有專案應改用 `gemini-3.1-pro-preview`。

<br />

Gemini 3 Pro 是我們最先進的推理 Gemini 模型，
能夠解決複雜問題。Gemini 3 Pro 能理解來自不同資訊來源的龐大
資料集與棘手問題，包括
文字、音訊、圖片、影片、PDF，甚至能以其 100 萬
token 上下文視窗處理整個程式碼存放區。

> [!NOTE]
> **注意：** PDF 的 token 數量在 `usage_metadata` 中會列在 `IMAGE` 模態下，而非 `DOCUMENT` 模態下。

## 品質變化

從 Gemini 2.5 Pro 遷移至 Gemini 3 Pro 時，您可以
預期在高階推理、複雜
指令遵循、工具使用、代理式使用案例方面有顯著提升，以及更好的長上下文
能力（包括圖片與文件理解）。Gemini 3 Pro
模型並非以優先支援音訊理解或
圖片分割使用案例為設計目標。若要在
這些使用案例上獲得高效能輸出，請嘗試使用專為這些需求打造的模型。
對於資訊密集或複雜的圖表、表格或圖形，模型有時
可能會錯誤擷取資訊或誤解所提供的
資源。盡可能以直接明瞭的方式呈現關鍵資訊，
有助於確保使用 Gemini 3 Pro 時獲得理想的輸出。

## 行為變化

Gemini 3 Pro 的設計著重高效率與行動力。模型
經過訓練，會提供簡潔、直接的答案，並嘗試盡快解決使用者
意圖。由於模型以優先提供幫助為設計目標，當資訊缺失時，它偶爾可能會自行猜測，或優先給出令人滿意的答案而非嚴格遵循指令。這種行為可以透過提示詞加以緩解或
調整。詳情與最佳做法，請參閱
[開始使用 Gemini 3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3)。

## 新功能

Gemini 3 Pro 導入了數項新功能，以提升效能、
控制能力與多模態保真度：

- **思考等級**：使用 `thinking_level` 參數控制模型執行的內部推理量（*low* 或 *high*），以平衡回應品質、推理複雜度、延遲與成本。`thinking_level` 參數取代了 Gemini 3 模型的 `thinking_budget`。
- **媒體解析度**：使用 `media_resolution` 參數（*low*、*medium* 或 *high*）控制多模態輸入的視覺處理，影響 token 用量與延遲。預設解析度設定請參閱[開始使用 Gemini 3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3#media_resolution)。
- **思考簽章**：對[思考簽章](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thought-signatures)的更嚴格驗證，提升了多輪函式呼叫的可靠性。
- **多模態函式回應**：函式回應現在除了文字之外，還可以包含[圖片與 PDF 等多模態物件](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling#mm-fr)。
- **串流函式呼叫**：[串流傳送部分函式呼叫引數](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling#streaming-fc)，以改善工具使用期間的使用者體驗。

如需使用這些功能的詳情，請參閱
[開始使用 Gemini 3](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/get-started-with-gemini-3)。


[在 Agent Platform 中試用](https://console.cloud.google.com/agent-platform/studio/multimodal?model=gemini-3-pro-preview) [在 Model Garden 中查看](https://console.cloud.google.com/agent-platform/publishers/google/gemini-3-pro-preview) [(Preview) 部署範例應用程式](https://console.cloud.google.com/agent-platform/studio/multimodal?suggestedPrompt=How+does+AI+work&deploy=true&model=gemini-3-pro-preview)
注意：如要使用「部署範例應用程式」功能，您需要一個已啟用計費與 Agent Platform API 的 Google Cloud 專案。

| 模型 ID | `gemini-3-pro-preview` ||
| 支援的輸入與輸出 | - 輸入：文字、程式碼、圖片、音訊、影片、PDF - 輸出：文字 ||
| Token 限制 | - 輸入 token 上限：1,048,576 - 輸出 token 上限：65,536 ||
| 功能 | - 支援 - [使用 Google Search 接地](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-search) - [程式碼執行](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/code-execution) - [系統指令](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/prompts/system-instruction-introduction) - [結構化輸出](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output) - [函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling) - [Count Tokens](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/get-token-count) - [思考](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking) - [隱含上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview) - [明確上下文快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview) - [Chat completions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview) - 不支援 - [監督式微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning) - [持續微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-use-continuous-tuning) - [偏好微調](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-preference-tuning) - [微調檢查點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning-checkpoints) - [Gemini Live API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api) ||
| 使用選項 | - 支援 - [Provisioned Throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput) - [Standard PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo) - [Flex PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo) - [Priority PayGo](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo) - [批次推論](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference) - 不支援 ||
| 使用選項 |
|---|---|
| 詳情請參閱[使用選項](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/consumption-options)。 ||
| **圖片** | - 每個提示詞的圖片數量上限：3000 - 內嵌資料或透過主控台直接上傳時，每個檔案的大小上限：7 MB - 來自 Google Cloud Storage 的每個檔案大小上限：30 MB - 預設解析度 token：1120 - 支援的 MIME 類型：`image/png`、`image/jpeg`、`image/webp`、`image/heic`、`image/heif` |
| **文件** | - 每個提示詞的檔案數量上限：3000 - 每個檔案的頁數上限：3000 - API 或 Cloud Storage 匯入時，每個檔案的大小上限：50 MB（application/pdf）或 7 MB（text/plain） - 透過主控台直接上傳時，每個檔案的大小上限：7 MB - 預設解析度 token：560 - 掃描 PDF 的 OCR：預設不使用 - 支援的 MIME 類型：`application/pdf`、`text/plain` |
| **影片** | - 影片長度上限（含音訊）：約 45 分鐘 - 影片長度上限（不含音訊）：約 1 小時 - 每個提示詞的影片數量上限：10 - 每影格的預設解析度 token：70 - 支援的 MIME 類型：`video/x-flv`、`video/quicktime`、`video/mpeg`、`video/mpegs`、`video/mpg`、`video/mp4`、`video/webm`、`video/wmv`、`video/3gpp` |
| **音訊** | - 每個提示詞的音訊長度上限：約 8.4 小時，或最多 100 萬個 token - 每個提示詞的音訊檔案數量上限：1 - 語音理解用途：音訊摘要、轉錄與翻譯 - 支援的 MIME 類型：`audio/x-aac`、`audio/flac`、`audio/mp3`、`audio/m4a`、`audio/mpeg`、`audio/mpga`、`audio/mp4`、`audio/ogg`、`audio/pcm`、`audio/wav`、`audio/webm` |
| **參數預設值** | - Temperature：0.0-2.0（預設 1.0） - topP：0.0-1.0（預設 0.95） - topK：64（固定） - candidateCount：1--8（預設 1） |
| 模型可用性 | - Global - global |
| 詳情請參閱[部署與端點](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations)。 ||

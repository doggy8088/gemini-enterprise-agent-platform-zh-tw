---
title: "安全性公告"
original_title: "Security bulletins"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-bulletins"
lastmod: "2026-11-20T00:25:16+00:00"
---

以下說明所有與 Gemini Enterprise Agent Platform 相關的安全性公告。

若要取得最新安全性公告，請採用下列任一方式：

- 將本頁的 URL 加入您的 [feed reader](https://wikipedia.org/wiki/Comparison_of_feed_aggregators)。
- 將 feed URL 直接加入您的 feed reader：`https://cloud.google.com/feeds/generative-ai-on-vertex-ai-security-bulletins.xml`

## GCP-2025-059

**Published**: 2025-10-21

**Updated:** 2025-10-22

| Description | Severity | Notes |
|---|---|---|
| **2025-10-22 Update:** Added link to CVE. *** ** * ** *** 2025 年 9 月 23 日，我們發現 Gemini Enterprise API 有一項技術問題，導致在使用串流請求時，特定第三方模型的少量回應被錯誤傳送給錯誤的接收者。此問題現已解決。Google 模型（例如 Gemini）未受影響。部分內部 proxy 未能正確處理帶有 `Expect: 100-continue` 標頭的 HTTP 請求，導致串流回應連線發生不同步的情況：原本要回應某個請求的回應，卻被當作後續請求的回應傳送出去。**我該怎麼做？** 我們已實作修正，正確處理 `Expect: 100-continue` 標頭的存在，並防止此問題再次發生。我們也新增了測試、監控與警示機制，以便快速偵測此問題是否再度出現，避免問題重演。目前客戶無須採取任何行動來防止此非預期行為發生。修正已依不同模型分別排程推出：Anthropic 模型於 9 月 26 日上午 12:45（PDT）完成修復，所有介面則於 9 月 28 日晚間 07:10（PDT）全數修復完成。Gemini Enterprise API 受影響的模型與修復時間如下： - Anthropic [Partner Model-as-a-Service 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt)（Claude）- 此問題已於 2025 年 9 月 26 日上午 12:45（PDT）修復。 - 所有 [Open Model-as-a-Service 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models.md.txt)，包括：DeepSeek（R1-0528 與 V3.1）、OpenAI（gpt-oss-120b 與 gpt-oss-20b）、Qwen（Next Instruct 80B、Next Thinking 80B、Qwen 3 Coder 與 Qwen 3 235B）、Llama（Maverick、Scout、3.3、3.2、3.1 405b、3.1 70b 與 3.1 8b）- 此問題已於 2025 年 9 月 28 日上午 2:43（PDT）修復。 - Mistral 與 AI21 [Partner Model-as-a-Service 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models.md.txt) - 此問題已於 2025 年 9 月 28 日上午 11:00（PDT）修復。 - 透過[公開端點](https://docs.cloud.google.com/vertex-ai/docs/predictions/create-public-endpoint)呼叫 `StreamRawPredict`、`ChatCompletions`、`GenerateContent` 或 `StreamGenerateContent` 方法的[自行部署模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/self-deployed-models.md.txt) - 此問題已於 2025 年 9 月 28 日晚間 7:10（PDT）修復。 - [專用端點](https://docs.cloud.google.com/vertex-ai/docs/predictions/using-dedicated-endpoints)（Gemini Enterprise Agent Platform Model Garden 的預設值）與私人端點皆未受影響。 | Medium | [CVE-2025-11915](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2025-11915) |

## GCP-2024-063

**Published**: 2024-12-06

| Description | Severity | Notes |
|---|---|---|
| 我們在處理 Gemini 多模態請求的 Agent Platform API 中發現一項弱點，可讓人繞過 [VPC Service Controls](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls.md.txt)。攻擊者可能濫用 API 的 [`fileURI`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tuningJobs.md.txt#FileData) 參數來外洩資料。**我該怎麼做？** 無須採取任何行動。我們已實作修正：當 fileUri 參數中指定了媒體檔案 URL 且已啟用 VPC Service Controls 時，將傳回錯誤訊息。其他使用情境不受影響。**正在處理哪些弱點？** 處理 Gemini 多模態請求的 Agent Platform API 讓您能在 `fileUri` 參數中指定媒體檔案的 URL 來加入媒體檔案。此功能可用於繞過 VPC Service Controls 邊界。位於服務邊界內的攻擊者可將敏感資料編碼在 `fileURI` 參數中，藉此繞過服務邊界。 | Medium | [CVE-2024-12236](https://nvd.nist.gov/vuln/detail/CVE-2024-12236) |

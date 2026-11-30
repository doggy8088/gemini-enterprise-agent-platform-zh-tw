---
title: "RagFileParsingConfig"
original_title: "RagFileParsingConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

指定 RagFiles 的剖析設定。
欄位 `useAdvancedPdfParsing
(deprecated)` `boolean`

> [!WARNING]
> This item is deprecated!

是否使用進階 PDF 剖析。
`parser` `Union type` 要用於 RagFiles 的剖析器。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `advancedParser` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig#AdvancedParser`)`` 要用於 RagFiles 的 Advanced Parser。
`layoutParser` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig#LayoutParser`)`` 要用於 RagFiles 的 Layout Parser。
`llmParser` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#LlmParser`)`` 要用於 RagFiles 的 LLM Parser。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { "useAdvancedPdfParsing": boolean, // parser "advancedParser": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig#AdvancedParser`) }, "layoutParser": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/RagFileParsingConfig#LayoutParser`) }, "llmParser": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.ragCorpora#LlmParser`) } // Union type } ``` |

## AdvancedParser

指定 RagFiles 的進階剖析。
欄位 `useAdvancedPdfParsing` `boolean` 是否使用進階 PDF 剖析。

| JSON 表示法 |
|---|
| ``` { "useAdvancedPdfParsing": boolean } ``` |

## LayoutParser

Document AI Layout Parser 設定。
欄位 `processorName` `string` Document AI 處理器或處理器版本的完整資源名稱。處理器的類型必須為 `LAYOUT_PARSER_PROCESSOR`。如果已指定，`additionalConfig.parse_as_scanned_pdf` 欄位必須為 false。格式： \* `projects/{projectId}/locations/{location}/processors/{processorId}` \* `projects/{projectId}/locations/{location}/processors/{processorId}/processorVersions/{processor_version_id}`
`maxParsingRequestsPerMin` `integer` 工作每分鐘可向 Document AI 處理器發出的請求數上限。請參閱 <https://cloud.google.com/document-ai/quotas> 以及專案的 Quota 頁面，在此設定適當的值。如果未指定，將使用預設值 120 QPM。
`globalMaxParsingRequestsPerMin` `integer` 工作在此專案中每分鐘可向 Document AI 處理器發出的請求數上限。請參閱 <https://cloud.google.com/document-ai/quotas> 以及專案的 Quota 頁面，在此設定適當的值。如果未指定此值，索引管線將使用 maxParsingRequestsPerMin 做為全域上限。

| JSON 表示法 |
|---|
| ``` { "processorName": string, "maxParsingRequestsPerMin": integer, "globalMaxParsingRequestsPerMin": integer } ``` |

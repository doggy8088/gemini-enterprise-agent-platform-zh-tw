---
title: "RagFileTransformationConfig"
original_title: "RagFileTransformationConfig"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig"
lastmod: "2026-09-01T18:06:28+00:00"
---

指定 RagFiles 的轉換設定。
欄位 `ragFileChunkingConfig` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig#RagFileChunkingConfig`)`` 指定 RagFiles 的區塊切分設定。

| JSON 表示法 |
|---|
| ``` { "ragFileChunkingConfig": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig#RagFileChunkingConfig`) } } ``` |

## RagFileChunkingConfig

指定 RagFiles 區塊的大小與重疊部分。
欄位 `chunking_config` `Union type` 指定 RagFiles 的區塊切分設定。以下為互斥欄位清單。在回應中最多只會設定其中一個欄位： `fixedLengthChunking` ``object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig#FixedLengthChunking`)`` 指定固定長度區塊切分設定。
互斥欄位清單結束。

| JSON 表示法 |
|---|
| ``` { // chunking_config "fixedLengthChunking": { object (`https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/RagFileTransformationConfig#FixedLengthChunking`) } // Union type } ``` |

## FixedLengthChunking

指定固定長度區塊切分設定。
欄位 `chunkSize` `integer` 區塊的大小。
`chunkOverlap` `integer` 區塊之間的重疊部分。

| JSON 表示法 |
|---|
| ``` { "chunkSize": integer, "chunkOverlap": integer } ``` |

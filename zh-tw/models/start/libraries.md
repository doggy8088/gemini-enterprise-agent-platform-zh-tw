---
title: "程式庫"
original_title: "Libraries"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries"
lastmod: "2026-11-20T00:24:58+00:00"
---

本頁提供下載與安裝 Gemini API 最新程式庫的資訊。如果您是 Gemini API 的新使用者，請從 [API 快速入門](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start.md.txt) 開始。

## 關於 google-genai 程式庫的重要說明

我們最近推出了一組新的程式庫，為跨不同 Google 服務存取 Google 的生成式 AI 模型提供更一致、更精簡的體驗。

Gemini Enterprise Agent Platform 程式庫僅在 Gemini Enterprise Agent Platform 上受到支援。

## 主要程式庫更新

| Language | Gemini Enterprise Agent Platform library | New library (Recommended) |
|---|---|---|
| [**Python**](https://ai.google.dev/gemini-api/docs/libraries#python) | [`google-cloud-aiplatform`](https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform.md.txt) GenerativeModel Module Deprecated in May 2026 | [`google-genai`](https://github.com/googleapis/python-genai) |
| [**Go**](https://ai.google.dev/gemini-api/docs/libraries#go) | [`cloud.google.com/vertexai`](https://pkg.go.dev/cloud.google.com/go/vertexai) Deprecated in May 2026 | [`google.golang.org/genai`](http://google.golang.org/genai) |
| [**JavaScript and TypeScript**](https://ai.google.dev/gemini-api/docs/libraries#javascript) | [`@google-cloud/vertexai`](https://www.npmjs.com/package/@google-cloud/vertexai) Deprecated in May 2026 | [`@google/genai`](https://www.npmjs.com/package/@google/genai) Available in [Preview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries.md.txt#install-javascript) |
| [**Java**](https://ai.google.dev/gemini-api/docs/libraries#java) | [`google-cloud-vertexai`](https://mvnrepository.com/artifact/com.google.cloud/google-cloud-vertexai) Deprecated in May 2026 | [`java-genai`](https://github.com/googleapis/java-genai) Available in [Preview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries.md.txt#install-java) |
| [**.NET**](https://ai.google.dev/gemini-api/docs/libraries#csharp) | [`Google.Cloud.AIPlatform.V1`](https://www.nuget.org/packages/Google.Cloud.AIPlatform.V1) Deprecated in May 2026 | [`Google.GenAI`](https://github.com/googleapis/dotnet-genai) Available in [Preview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries.md.txt#install-dotnet) |

鼓勵使用者從新程式庫開始使用，並從先前的程式庫遷移過來。

## 安裝程式庫

以下範例可協助您以各種程式語言開始使用。
Python Go JavaScript/TypeScript Java .NET
執行以下指令，安裝我們的 [Python 程式庫](https://pypi.org/project/google-genai)：

```bash
    pip install google-genai
  
```

執行以下指令，安裝我們的 [Go 程式庫](https://pkg.go.dev/google.golang.org/genai)：

```bash
    go get google.golang.org/genai
  
```

執行以下指令，安裝我們的 [JavaScript/TypeScript 程式庫](https://www.npmjs.com/package/@google/genai)：

```bash
    npm install @google/genai
  
```


[新的 JavaScript 和 TypeScript 程式庫](https://ai.google.dev/gemini-api/docs/libraries) 目前處於 [*preview*](https://cloud.google.com/products#product-launch-stages) 階段，這表示它可能尚未功能完整，而且我們可能需要引入破壞性變更。


不過，只要您能接受這些注意事項，我們仍建議您開始使用 [新 SDK](https://www.npmjs.com/package/@google/genai)，而不是先前已淘汰的版本。

透過在 Maven 中加入相依性，安裝我們的 [Java 程式庫](https://github.com/googleapis/java-genai)：

```xml
<dependencies>
  <dependency>
    <groupId>com.google.genai</groupId>
    <artifactId>google-genai</artifactId>
    <version>0.8.0</version>
  </dependency>
</dependencies>
  
```


新的 Java 程式庫目前處於 [*preview*](https://cloud.google.com/products#product-launch-stages) 階段，這表示它可能尚未功能完整，而且我們可能需要引入破壞性變更。


不過，只要您能接受這些注意事項，我們仍建議您開始使用 [新 SDK](https://github.com/googleapis/java-genai)，而不是先前已淘汰的版本。

執行以下指令，安裝我們的 [.NET 程式庫](https://www.nuget.org/packages/Google.GenAI)：

```bash
    dotnet add package Google.GenAI
  
```


新的 .NET 程式庫目前處於 [*preview*](https://cloud.google.com/products#product-launch-stages) 階段，這表示它可能尚未功能完整，而且我們可能需要引入破壞性變更。


不過，只要您能接受這些注意事項，我們仍建議您開始使用 [新 SDK](https://github.com/googleapis/dotnet-genai)，而不是先前已淘汰的版本。

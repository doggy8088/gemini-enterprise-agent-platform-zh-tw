---
title: "套件 google.api"
original_title: "Package google.api"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.api"
lastmod: "2026-06-09T17:57:34+00:00"
---

# 套件 google.api

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.api#google.api.HttpBody` （訊息）

## HttpBody

表示任意 HTTP 主體的訊息。僅應於無法以 JSON 表示的承載資料格式使用，例如原始二進位或 HTML 頁面。

此訊息可用於串流與非串流 API 方法的請求及回應中。

它可作為頂層請求欄位；若想從 URL 或 HTTP 範本擷取參數至請求欄位，並同時存取原始 HTTP 主體，這樣會很方便。

範例：

    message GetResourceRequest {
      // A unique request id.
      string request_id = 1;

      // The raw HTTP body is bound to this field.
      google.api.HttpBody http_body = 2;

    }

    service ResourceService {
      rpc GetResource(GetResourceRequest)
        returns (google.api.HttpBody);
      rpc UpdateResource(google.api.HttpBody)
        returns (google.protobuf.Empty);

    }

使用串流方法的範例：

    service CaldavService {
      rpc GetCalendar(stream google.api.HttpBody)
        returns (stream google.api.HttpBody);
      rpc UpdateCalendar(stream google.api.HttpBody)
        returns (stream google.api.HttpBody);

    }

使用此類型只會改變請求和回應主體的處理方式，其他所有功能都會繼續運作且維持不變。

| Fields ||
|---|---|
| `content_type` | `string` 指定主體內容類型的 HTTP Content-Type 標頭值。 |
| `data` | `bytes` 以原始二進位表示的 HTTP 請求/回應主體。 |
| `extensions[]` | `https://protobuf.dev/reference/protobuf/google.protobuf#any` 應用程式特定的回應中繼資料。串流 API 必須在第一個回應中設定。 |
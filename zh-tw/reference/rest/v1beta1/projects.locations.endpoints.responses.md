---
title: "REST 資源：projects.locations.endpoints.responses"
original_title: "REST Resource: projects.locations.endpoints.responses"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints.responses"
lastmod: "2026-06-09T17:57:15+00:00"
---

# REST 資源：projects.locations.endpoints.responses

## 資源：HttpBody

表示任意 HTTP 主體的訊息。僅應用於無法以 JSON 表示的承載格式，例如原始二進位資料或 HTML 頁面。

此訊息可在串流與非串流 API 方法中同時用於請求與回應。

它可用作頂層請求欄位，若想從網址或 HTTP 樣板將參數擷取至請求欄位，同時又想存取原始 HTTP 主體，這會很方便。

範例：

    message GetResourceRequest {
      // A unique request id.
      string requestId = 1;

      // The raw HTTP body is bound to this field.
      google.api.HttpBody httpBody = 2;

    }

    service ResourceService {
      rpc GetResource(GetResourceRequest)
        returns (google.api.HttpBody);
      rpc UpdateResource(google.api.HttpBody)
        returns (google.protobuf.Empty);

    }

串流方法的範例：

    service CaldavService {
      rpc GetCalendar(stream google.api.HttpBody)
        returns (stream google.api.HttpBody);
      rpc UpdateCalendar(stream google.api.HttpBody)
        returns (stream google.api.HttpBody);

    }

使用此類型只會改變請求與回應主體的處理方式，所有其他功能將繼續照常運作。
欄位 `contentType` `string` 指定主體內容類型的 HTTP Content-type 標頭值。
`data` `string (https://developers.google.com/discovery/v1/type-format format)` 以原始二進位形式表示的 HTTP 請求／回應主體。

Base64 編碼的字串。
`extensions[]` `object` 應用程式專屬的回應中繼資料。串流 API 必須在第一個回應中設定。

包含任意類型欄位的物件。額外的欄位 `"@type"` 包含識別該類型的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。

| JSON 表示法 |
|---|
| ``` { "contentType": string, "data": string, "extensions": [ { "@type": string, field1: ..., ... } ] } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints.responses/delete` | 刪除端點的回應。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints.responses/get` | 取得端點的回應。 |

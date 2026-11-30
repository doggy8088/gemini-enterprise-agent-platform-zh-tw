---
title: "資源：HttpBody"
original_title: "Resource: HttpBody"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactionsHttp"
lastmod: "2026-09-26T03:40:45+00:00"
---

## 資源：HttpBody

代表任意 HTTP 主體的訊息。僅應使用於無法以 JSON 表示的承載格式，例如原始二進位資料或 HTML 頁面。

此訊息可在串流與非串流 API 方法的請求與回應中使用。

可將其用作頂層請求欄位，若想從網址或 HTTP 樣板將參數擷取至請求欄位，同時又想存取原始 HTTP 主體，這麼做會很方便。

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

使用串流方法的範例：

    service CaldavService {
      rpc GetCalendar(stream google.api.HttpBody)
        returns (stream google.api.HttpBody);
      rpc UpdateCalendar(stream google.api.HttpBody)
        returns (stream google.api.HttpBody);

    }

使用此型別只會改變請求與回應主體的處理方式，所有其他功能仍會照常運作。
欄位 `contentType` `string` 指定主體內容類型的 HTTP Content-type 標頭值。
`data` `string (https://developers.google.com/discovery/v1/type-format format)` 原始二進位形式的 HTTP 請求／回應主體。

Base64 編碼的字串。
`extensions[]` `object` 應用程式專屬的回應中繼資料。串流 API 必須在第一個回應中設定。

包含任意型別欄位的物件。額外欄位 `"@type"` 包含識別該型別的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。

| JSON 表示法 |
|---|
| ``` { "contentType": string, "data": string, "extensions": [ { "@type": string, field1: ..., ... } ] } ``` |

| ## 方法 ||
|---|---|
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactionsHttp/cancel` | 依 ID 取消互動。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactionsHttp/create` | 建立新的互動。 |
| ### `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.interactionsHttp/get` | 依 `Interaction.id` 擷取單一互動的完整詳細資料。 |

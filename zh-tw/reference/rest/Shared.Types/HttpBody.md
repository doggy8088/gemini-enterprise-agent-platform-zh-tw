---
title: "HttpBody"
original_title: "HttpBody"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/HttpBody"
lastmod: "2026-06-09T17:56:22+00:00"
---

# HttpBody

代表任意 HTTP 內文的訊息。僅適用於無法以 JSON 表示的承載格式，例如原始二進位資料或 HTML 頁面。

此訊息可用於串流與非串流 API 方法的請求與回應。

可做為頂層請求欄位使用，若想從 URL 或 HTTP 範本將參數擷取至請求欄位，同時又想存取原始 HTTP 內文，這會很方便。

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

使用此型別只會改變請求與回應內文的處理方式，其他所有功能都會繼續照常運作。
欄位 `contentType` `string` HTTP Content-type 標頭值，指定內文的內容類型。
`data` `string (https://developers.google.com/discovery/v1/type-format format)` 做為原始二進位資料的 HTTP 請求／回應內文。

Base64 編碼的字串。
`extensions[]` `object` 應用程式專屬的回應中繼資料。串流 API 必須在第一個回應中設定此欄位。

包含任意型別欄位的物件。另一個欄位 `"@type"` 包含用來識別型別的 URI。範例：`{ "id": 1234, "@type": "types.example.com/standard/id" }`。

| JSON 表示法 |
|---|
| ``` { "contentType": string, "data": string, "extensions": [ { "@type": string, field1: ..., ... } ] } ``` |

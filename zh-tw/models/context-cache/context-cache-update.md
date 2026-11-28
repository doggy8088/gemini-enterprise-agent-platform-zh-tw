---
title: "更新脈絡快取"
original_title: "Update a context cache"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-update"
lastmod: "2026-11-20T00:25:24+00:00"
---

您可以更新脈絡快取的到期時間。脈絡快取的預設到期時間為建立後 60 分鐘。已到期的脈絡快取會在垃圾收集程序中遭到刪除，無法再使用或更新。如要更新尚未到期的脈絡快取的到期時間，請更新它的下列任一屬性：

- `ttl`：快取在建立後，或在 `ttl` 更新後，至到期為止存續的秒數與奈秒數。設定 `ttl` 時，快取的 `expireTime` 也會隨之更新。

- `expire_time`：一個 `Timestamp`，指定脈絡快取到期的絕對日期與時間。

## 使用 `ttl` 參數更新脈絡快取

以下是一個 curl 指令範例，將到期時間延長 3,600 秒。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from datetime import datetime as dt
    from datetime import timezone as tz
    from datetime import timedelta

    from google import genai
    from google.genai.types import HttpOptions, UpdateCachedContentConfig

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Get content cache by name
    # cache_name = "projects/.../locations/.../cachedContents/1111111111111111111"
    content_cache = client.caches.get(name=cache_name)
    print("Expire time", content_cache.expire_time)
    # Example response
    #   Expire time 2025-02-20 15:50:18.434482+00:00

    # Update expire time using TTL
    content_cache = client.caches.update(
        name=cache_name, config=UpdateCachedContentConfig(ttl="36000s")
    )
    time_diff = content_cache.expire_time - dt.now(tz.utc)
    print("Expire time(after update):", content_cache.expire_time)
    print("Expire time(in seconds):", time_diff.seconds)
    # Example response
    #   Expire time(after update): 2025-02-14 01:51:42.571696+00:00
    #   Expire time(in seconds): 35999

    # Update expire time using specific time stamp
    next_week_utc = dt.now(tz.utc) + timedelta(days=7)
    content_cache = client.caches.update(
        name=cache_name, config=UpdateCachedContentConfig(expireTime=next_week_utc)
    )
    print("Expire time(after update):", content_cache.expire_time)
    # Example response
    #   Expire time(after update): 2025-02-20 15:51:42.614968+00:00

### Go

了解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"fmt"
    	"io"
    	"time"

    	genai "google.golang.org/genai"
    )

    // updateContentCache shows how to update content cache expiration time.
    func updateContentCache(w io.Writer, cacheName string) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	// Update expire time using TTL
    	resp, err := client.Caches.Update(ctx, cacheName, &genai.UpdateCachedContentConfig{
    		TTL: time.Duration(time.Duration.Seconds(36000)),
    	})
    	if err != nil {
    		return fmt.Errorf("failed to update content cache exp. time with TTL: %w", err)
    	}

    	fmt.Fprintf(w, "Cache expires in: %s\n", time.Until(resp.ExpireTime))
    	// Example response:
    	// Cache expires in: 10h0m0.005875s

    	// Update expire time using specific time stamp
    	inSevenDays := time.Now().Add(7 * 24 * time.Hour)
    	resp, err = client.Caches.Update(ctx, cacheName, &genai.UpdateCachedContentConfig{
    		ExpireTime: inSevenDays,
    	})
    	if err != nil {
    		return fmt.Errorf("failed to update content cache expire time: %w", err)
    	}

    	fmt.Fprintf(w, "Cache expires in: %s\n", time.Until(resp.ExpireTime))
    	// Example response:
    	// Cache expires in: 167h59m59.80327s

    	return nil
    }

### Java

了解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


詳情請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import com.google.genai.Client;
    import com.google.genai.types.CachedContent;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.UpdateCachedContentConfig;
    import java.time.Duration;
    import java.time.Instant;
    import java.time.temporal.ChronoUnit;

    public class ContentCacheUpdate {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        // E.g cacheName = "projects/111111111111/locations/global/cachedContents/1111111111111111111"
        String cacheName = "your-cache-name";
        contentCacheUpdate(cacheName);
      }

      // Updates the cache using the specified cache resource name
      public static void contentCacheUpdate(String cacheName) {

        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // Get info of the cached content
          CachedContent cachedContent = client.caches.get(cacheName, null);

          cachedContent.expireTime()
              .ifPresent(expireTime -> System.out.println("Expire time: " + expireTime));
          // Example response
          // Expire time: 2025-07-29T23:39:49.227291Z

          // Update expire time using TTL
          CachedContent updatedCachedContent =
              client.caches.update(
                  cacheName,
                  UpdateCachedContentConfig.builder().ttl(Duration.ofSeconds(36000)).build());

          updatedCachedContent.expireTime()
              .ifPresent(expireTime -> System.out.println("Expire time after update: " + expireTime));
          // Example response
          // Expire time after update: 2025-07-30T08:40:33.537205Z

          // Update expire time using specific time stamp
          Instant nextWeek = Instant.now().plus(7, ChronoUnit.DAYS);
          updatedCachedContent =
              client.caches.update(
                  cacheName, UpdateCachedContentConfig.builder().expireTime(nextWeek).build());

          updatedCachedContent
              .expireTime()
              .ifPresent(expireTime -> System.out.println("Expire time after update: " + expireTime));
          // Example response
          // Expire time after update: 2025-08-05T22:40:33.713988900Z

          System.out.println("Updated cache: " + cacheName);
        }
      }
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


詳情請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const {GoogleGenAI} = require('@google/genai');
    const {DateTime} = require('luxon');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function updateContentCache(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION,
      cacheName = 'example-cache'
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
        httpOptions: {
          apiVersion: 'v1',
        },
      });

      let contentCache = await client.caches.get({
        name: cacheName,
      });

      console.log('Expire time', contentCache.expireTime);

      contentCache = await client.caches.update({
        name: cacheName,
        config: {
          ttl: '36000s',
        },
      });

      const expireTime = DateTime.fromISO(contentCache.expireTime, {zone: 'utc'});
      const now = DateTime.utc();
      const timeDiff = expireTime.diff(now, ['seconds']);

      console.log('Expire time (after update):', expireTime.toISO());
      console.log('Expire time (in seconds):', Math.floor(timeDiff.seconds));

      const nextWeekUtc = DateTime.utc().plus({days: 7});
      console.log('Next week (UTC):', nextWeekUtc.toISO());

      contentCache = await client.caches.update({
        name: cacheName,
        config: {
          expireTime: nextWeekUtc,
        },
      });

      console.log('Expire time (after update):', contentCache.expireTime);
      return contentCache;
    }
    // Example response
    //    Expire time(after update): 2025-02-20 15:51:42.614968+00:00

### REST


您可以使用 REST，透過 Agent Platform API 向發布者模型端點傳送 PATCH 請求，藉此更新脈絡快取。下列範例說明如何使用 `ttl` 參數更新到期日期。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的[專案 ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。 .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)請求的區域。
- <var class="edit" scope="CACHE_ID" translate="no">CACHE_ID</var>：脈絡快取的 ID。建立脈絡快取時，系統會傳回該脈絡快取的 ID。您也可以使用列出 Google Cloud 專案脈絡快取的方式，找出脈絡快取的 ID。詳情請參閱[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)與[列出脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-getinfo.md.txt#get-context-cache-list)。
- <var class="edit" scope="SECONDS" translate="no">SECONDS</var>：一個 `float`，指定快取到期前存續時間的秒數部分。
- <var class="edit" scope="NANOSECONDS" translate="no">NANOSECONDS</var>：一個 `float`，指定快取到期前存續時間的奈秒數部分。


HTTP 方法與 URL：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID
```


請求 JSON 主體：

```
{
  "seconds":"SECONDS",
  "nanos":"NANOSECONDS"
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

#### 回應

```
{
  "name": "projects/PROJECT_NUMBER/locations/us-central1/cachedContents/CACHE_ID",
  "model": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-2.5-flash",
  "createTime": "2024-05-30T21:14:39.880235Z",
  "updateTime": "2024-05-31T00:21:15.350969Z",
  "expireTime": "2024-05-31T01:21:15.348014Z"
}
```

### curl 指令範例

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="us-central1"
CACHE_ID="CACHE_ID"

curl \
-X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json"\
"https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents/${CACHE_ID}" -d \
'{
   "ttl": {"seconds":"3600","nanos":"0"}
}'
```

<br />

## 使用 `expire_time` 參數更新脈絡快取

以下是一個 curl 指令範例，使用 `expire_time` 參數將到期時間更新為 2024 年 6 月 30 日上午 9 點。

### REST


您可以使用 REST，透過 Agent Platform API 向發布者模型端點傳送 PATCH 請求，藉此更新脈絡快取。下列範例說明如何使用 `expire_time` 參數更新到期日期。


使用任何請求資料之前，請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>： .
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>：處理[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)請求的區域。
- <var class="edit" scope="CACHE_ID" translate="no">CACHE_ID</var>：脈絡快取的 ID。您可以在[建立脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create.md.txt)時的回應中找到該 ID。
- <var class="edit" scope="EXPIRE_TIME" translate="no">EXPIRE_TIME</var>：一個 `Timestamp`，指定脈絡快取到期的時間。


HTTP 方法與 URL：

```
PATCH https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID
```


請求 JSON 主體：

```
{
   "expire_time":"EXPIRE_TIME"
}
```

如要傳送請求，請選擇下列其中一種方式：

#### curl

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI，或使用會自動為您登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID"
```

#### PowerShell

> [!NOTE]
> **注意：** 下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 檢查目前使用中的帳戶。


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method PATCH `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents/CACHE_ID" | Select-Object -Expand Content
```

您應該會收到類似下列內容的 JSON 回應：

#### 回應

```
{
  "name": "projects/PROJECT_NUMBER/locations/us-central1/cachedContents/CACHE_ID",
  "model": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-2.5-flash",
  "createTime": "2024-05-30T21:14:39.880235Z",
  "updateTime": "2024-05-31T00:20:24.296585Z",
  "expireTime": "2024-06-30T09:00:00Z"
}
```

### curl 指令範例

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="us-central1"
CACHE_ID="CACHE_ID"

curl \
-X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json"\
"https://${LOCATION}-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents/${CACHE_ID}" -d \
'{
   "expire_time":"2024-06-30T09:00:00.000000Z"
}'
```

## 後續步驟

- 瞭解如何[使用脈絡快取](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-use.md.txt)。
- 瞭解如何[取得與 Google Cloud 專案相關聯的所有脈絡快取的資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-getinfo.md.txt)。
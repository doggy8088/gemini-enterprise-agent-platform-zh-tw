---
title: "GenAI 嵌入批次預測"
original_title: "Batch Prediction GenAI Embeddings"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings"
lastmod: "2026-11-20T00:25:16+00:00"
---

取得批次回應是一種有效率地傳送大量不要求低延遲之嵌入請求的方式。與線上回應不同，
線上回應一次只能處理一個輸入請求，您可以在單一批次請求中傳送許多嵌入請求。與在
[Gemini Enterprise Agent Platform 中對表格資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions)
進行批次推論的方式類似，您決定輸出位置、加入輸入後，您的回應就會以非同步方式填入您的輸出位置。

## Gemini Embedding 批次預測

Gemini Embedding 批次預測建立在 [Gemini Batch Inference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt) 之上，並使用更新後的輸入與輸出架構：

- **輸入與輸出儲存：**輸入與輸出必須格式化為儲存在 Cloud Storage 中的 [JSON Lines (JSONL)](https://jsonlines.org/) 檔案。（Gemini 嵌入模型不支援 BigQuery 表格。）
- **工作上限：**每個批次工作最多支援 **1,000,000 列**，輸入檔案大小上限為 **1 GB**。
- **配額與佇列：**沒有預先定義的並行配額。批次工作會依資源可用性動態排程，最多可在佇列中停留 72 小時，目標周轉時間為 24 小時以內。

### 支援的模型與位置

下表列出批次推論支援的 Gemini 嵌入模型與位置：

| 模型 | 模型 ID | 支援的位置 |
|---|---|---|
| Gemini Embedding 001 | `gemini-embedding-001` | `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west4`, `europe-west1`, `europe-west4` |
| Gemini Embedding 2 | `gemini-embedding-2` | Global (`global`), US multi-region (`us`), EU multi-region (`eu`) |

如要進一步瞭解區域與全域端點，請參閱 [Locations](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations.md.txt)。

### 準備您的輸入

將您的批次輸入資料以 JSONL 檔案上傳至 Cloud Storage，其中每一行都是一個包含 `"request"` 欄位的 JSON 物件。

> [!NOTE]
> **注意：**`"key"` 欄位不是必填，但強烈建議加入此欄位，並為每一列指派不重複的 ID，以便將非同步輸出向量對應回您的輸入列。

#### Gemini Embedding 001

`gemini-embedding-001` 模型支援在每一列的 `embed_content_config` 中設定 `task_type` 與 `title`。

```json
{"key": "id_1", "request": {"content": {"parts": [{"text": "Hello World"}]}, "embed_content_config": {"output_dimensionality": 768, "title": "some_title", "task_type": "RETRIEVAL_DOCUMENT"}}}
{"key": "id_2", "request": {"content": {"parts": [{"text": "Hello World again"}]}, "embed_content_config": {"output_dimensionality": 768, "title": "some_title_2", "task_type": "RETRIEVAL_DOCUMENT"}}}
```

#### Gemini Embedding 2

`gemini-embedding-2` 模型支援文字、圖片、影片與音訊輸入。與 `gemini-embedding-001` 不同，`gemini-embedding-2` 預期工作類型與標題直接內嵌在提示詞文字中。如果在 `embed_content_config` 中傳入 `task_type` 或 `title`，它們會被無聲忽略（與線上 API 行為一致）。

多模態輸入限制以及 token 與檔案上限，請參閱 [Multimodal Embeddings API limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt#api-limits)。

```json
{"key": "id_1", "request": {"content": {"parts": [{"text": "title: sample | text: Hello World"}]}, "embed_content_config": {"output_dimensionality": 768}}}
{"key": "id_2", "request": {"content": {"parts": [{"fileData": {"fileUri": "gs://cloud-samples-data/generative-ai/image/benchmark.jpeg", "mimeType": "image/jpeg"}}]}, "embed_content_config": {"output_dimensionality": 768}}}
```

### 請求批次回應

視您提交的輸入項目數量而定，批次工作可能需要一些時間才能完成。您可以使用 REST API 或 Google Gen AI SDK 提交批次嵌入工作。

### REST

您可以透過向 `batchPredictionJobs` 端點傳送 POST 請求，使用 REST API 建立批次嵌入工作。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="ENDPOINT_PREFIX" translate="no">ENDPOINT_PREFIX</var>: 區域或多區域前置字元，後接 `-`（例如 `us-central1-`、`us-` 或 `eu-`）。如果使用 `global` 端點，請留空（`aiplatform.googleapis.com`）。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的 Google Cloud 專案 ID。
- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 模型支援的位置（例如 `gemini-embedding-001` 用 `us-central1`，或 `gemini-embedding-2` 用 `global`、`us` 或 `eu`）。
- <var class="edit" scope="BP_JOB_NAME" translate="no">BP_JOB_NAME</var>: 您的批次工作的顯示名稱。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: 發布者模型 ID（`gemini-embedding-001` 或 `gemini-embedding-2`）。
- <var class="edit" scope="INPUT_URI" translate="no">INPUT_URI</var>: 您輸入 JSONL 檔案的 Cloud Storage URI（例如 `gs://my-bucket/path/to/input.jsonl`）。
- <var class="edit" scope="OUTPUT_URI_PREFIX" translate="no">OUTPUT_URI_PREFIX</var>: 將寫入輸出 JSONL 檔案的 Cloud Storage 值區與目錄前置字元（例如 `gs://my-bucket/path/to/output/`）。


HTTP 方法與 URL：

```
POST https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```


請求 JSON 主體：

```
{
  "displayName": "BP_JOB_NAME",
  "model": "publishers/google/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_URI_PREFIX"
    }
  }
}
```

如要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
cat > request.json << 'EOF'
{
  "displayName": "BP_JOB_NAME",
  "model": "publishers/google/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_URI_PREFIX"
    }
  }
}
EOF
```


接著執行下列指令來傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
@'
{
  "displayName": "BP_JOB_NAME",
  "model": "publishers/google/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_URI_PREFIX"
    }
  }
}
'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令來傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID",
  "displayName": "BP_JOB_NAME",
  "model": "publishers/google/models/MODEL_ID",
  "inputConfig": {
    "instancesFormat": "jsonl",
    "gcsSource": {
      "uris": [
        "INPUT_URI"
      ]
    }
  },
  "outputConfig": {
    "predictionsFormat": "jsonl",
    "gcsDestination": {
      "outputUriPrefix": "OUTPUT_URI_PREFIX"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2026-09-15T19:33:59.153782Z",
  "updateTime": "2026-09-15T19:33:59.153782Z",
  "modelVersionId": "1"
}
```

#### curl 指令範例

回應包含批次工作的不重複識別碼 (<var class="edit" scope="BATCH_JOB_ID" translate="no">BATCH_JOB_ID</var>). 您可以使用 `curl` 提交批次工作並輪詢其狀態：

**建立批次工作：**

```
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

**輪詢工作狀態：**

```
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    "https://ENDPOINT_PREFIXaiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/BATCH_JOB_ID"
```

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要進一步瞭解，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import time

    from google import genai
    from google.genai.types import CreateBatchJobConfig, JobState, HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    # TODO(developer): Update and un-comment below line
    # output_uri = "gs://your-bucket/your-prefix"

    # See the documentation: https://googleapis.github.io/python-genai/genai.html#genai.batches.Batches.create
    job = client.batches.create(
        model="gemini-embedding-001",
        # Source link: https://storage.cloud.google.com/cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl
        src="gs://cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl",
        config=CreateBatchJobConfig(dest=output_uri),
    )
    print(f"Job name: {job.name}")
    print(f"Job state: {job.state}")
    # Example response:
    # Job name: projects/.../locations/.../batchPredictionJobs/9876453210000000000
    # Job state: JOB_STATE_PENDING

    # See the documentation: https://googleapis.github.io/python-genai/genai.html#genai.types.BatchJob
    completed_states = {
        JobState.JOB_STATE_SUCCEEDED,
        JobState.JOB_STATE_FAILED,
        JobState.JOB_STATE_CANCELLED,
        JobState.JOB_STATE_PAUSED,
    }

    while job.state not in completed_states:
        time.sleep(30)
        job = client.batches.get(name=job.name)
        print(f"Job state: {job.state}")
        if job.state == JobState.JOB_STATE_FAILED:
            print(f"Error: {job.error}")
            break

    # Example response:
    # Job state: JOB_STATE_PENDING
    # Job state: JOB_STATE_RUNNING
    # Job state: JOB_STATE_RUNNING
    # ...
    # Job state: JOB_STATE_SUCCEEDED

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要進一步瞭解，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


設定環境變數，透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import (
    	"context"
    	"fmt"
    	"io"
    	"time"

    	"google.golang.org/genai"
    )

    // generateBatchEmbeddings shows how to run a batch embeddings prediction job.
    func generateBatchEmbeddings(w io.Writer, outputURI string) error {
    	// outputURI = "gs://your-bucket/your-prefix"
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}
    	modelName := "gemini-embedding-001"
    	// See the documentation: https://pkg.go.dev/google.golang.org/genai#Batches.Create
    	job, err := client.Batches.Create(ctx,
    		modelName,
    		&genai.BatchJobSource{
    			Format: "jsonl",
    			// Source link: https://storage.cloud.google.com/cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl
    			GCSURI: []string{"gs://cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl"},
    		},
    		&genai.CreateBatchJobConfig{
    			Dest: &genai.BatchJobDestination{
    				Format: "jsonl",
    				GCSURI: outputURI,
    			},
    		},
    	)
    	if err != nil {
    		return fmt.Errorf("failed to create batch job: %w", err)
    	}

    	fmt.Fprintf(w, "Job name: %s\n", job.Name)
    	fmt.Fprintf(w, "Job state: %s\n", job.State)
    	// Example response:
    	//  Job name: projects/{PROJECT_ID}/locations/us-central1/batchPredictionJobs/9876453210000000000
    	//  Job state: JOB_STATE_PENDING

    	// See the documentation: https://pkg.go.dev/google.golang.org/genai#BatchJob
    	completedStates := map[genai.JobState]bool{
    		genai.JobStateSucceeded: true,
    		genai.JobStateFailed:    true,
    		genai.JobStateCancelled: true,
    		genai.JobStatePaused:    true,
    	}

    	// Poll until job finishes
    	for !completedStates[job.State] {
    		time.Sleep(30 * time.Second)
    		job, err = client.Batches.Get(ctx, job.Name, nil)
    		if err != nil {
    			return fmt.Errorf("failed to get batch job: %w", err)
    		}
    		fmt.Fprintf(w, "Job state: %s\n", job.State)

    		if job.State == genai.JobStateFailed {
    			fmt.Fprintf(w, "Error: %+v\n", job.Error)
    			break
    		}
    	}

    	//  Example response:
    	//    Job state: JOB_STATE_PENDING
    	//    Job state: JOB_STATE_RUNNING
    	//    Job state: JOB_STATE_RUNNING
    	//    ...
    	//    Job state: JOB_STATE_SUCCEEDED

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如要進一步瞭解，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const {GoogleGenAI} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION =
      process.env.GOOGLE_CLOUD_LOCATION || 'us-central1';
    const OUTPUT_URI = 'gs://your-bucket/your-prefix';

    async function runBatchPredictionJob(
      outputUri = OUTPUT_URI,
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
        httpOptions: {
          apiVersion: 'v1',
        },
      });

      // See the documentation: https://googleapis.github.io/js-genai/release_docs/classes/batches.Batches.html
      let job = await client.batches.create({
        model: 'gemini-embedding-001',
        // Source link: https://storage.cloud.google.com/cloud-samples-data/batch/prompt_for_batch_gemini_predict.jsonl
        src: 'gs://cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl',
        config: {
          dest: outputUri,
        },
      });

      console.log(`Job name: ${job.name}`);
      console.log(`Job state: ${job.state}`);

      // Example response:
      //  Job name: projects/%PROJECT_ID%/locations/us-central1/batchPredictionJobs/9876453210000000000
      //  Job state: JOB_STATE_PENDING

      const completedStates = new Set([
        'JOB_STATE_SUCCEEDED',
        'JOB_STATE_FAILED',
        'JOB_STATE_CANCELLED',
        'JOB_STATE_PAUSED',
      ]);

      while (!completedStates.has(job.state)) {
        await new Promise(resolve => setTimeout(resolve, 30000));
        job = await client.batches.get({name: job.name});
        console.log(`Job state: ${job.state}`);
      }

      // Example response:
      //  Job state: JOB_STATE_PENDING
      //  Job state: JOB_STATE_RUNNING
      //  Job state: JOB_STATE_RUNNING
      //  ...
      //  Job state: JOB_STATE_SUCCEEDED

      return job.state;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如要進一步瞭解，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


設定環境變數，透過 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />


    import static com.google.genai.types.JobState.Known.JOB_STATE_CANCELLED;
    import static com.google.genai.types.JobState.Known.JOB_STATE_FAILED;
    import static com.google.genai.types.JobState.Known.JOB_STATE_PAUSED;
    import static com.google.genai.types.JobState.Known.JOB_STATE_SUCCEEDED;

    import com.google.genai.Client;
    import com.google.genai.types.BatchJob;
    import com.google.genai.types.BatchJobDestination;
    import com.google.genai.types.BatchJobSource;
    import com.google.genai.types.CreateBatchJobConfig;
    import com.google.genai.types.GetBatchJobConfig;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.JobState;
    import java.util.EnumSet;
    import java.util.Set;
    import java.util.concurrent.TimeUnit;

    public class BatchPredictionEmbeddingsWithGcs {

      public static void main(String[] args) throws InterruptedException {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-embedding-001";
        String outputGcsUri = "gs://your-bucket/your-prefix";
        createBatchJob(modelId, outputGcsUri);
      }

      // Creates a batch prediction job with embedding model and Google Cloud Storage.
      public static JobState createBatchJob(String modelId, String outputGcsUri)
          throws InterruptedException {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("us-central1")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          // See the documentation:
          // https://googleapis.github.io/java-genai/javadoc/com/google/genai/Batches.html
          BatchJobSource batchJobSource =
              BatchJobSource.builder()
                  // Source link:
                  // https://storage.cloud.google.com/cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl
                  .gcsUri("gs://cloud-samples-data/generative-ai/embeddings/embeddings_input.jsonl")
                  .format("jsonl")
                  .build();

          CreateBatchJobConfig batchJobConfig =
              CreateBatchJobConfig.builder()
                  .displayName("your-display-name")
                  .dest(BatchJobDestination.builder().gcsUri(outputGcsUri).format("jsonl").build())
                  .build();

          BatchJob batchJob = client.batches.create(modelId, batchJobSource, batchJobConfig);

          String jobName =
              batchJob.name().orElseThrow(() -> new IllegalStateException("Missing job name"));
          JobState jobState =
              batchJob.state().orElseThrow(() -> new IllegalStateException("Missing job state"));
          System.out.println("Job name: " + jobName);
          System.out.println("Job state: " + jobState);
          // Job name: projects/.../locations/.../batchPredictionJobs/6205497615459549184
          // Job state: JOB_STATE_PENDING

          // See the documentation:
          // https://googleapis.github.io/java-genai/javadoc/com/google/genai/types/BatchJob.html
          Set<JobState.Known> completedStates =
              EnumSet.of(JOB_STATE_SUCCEEDED, JOB_STATE_FAILED, JOB_STATE_CANCELLED, JOB_STATE_PAUSED);

          while (!completedStates.contains(jobState.knownEnum())) {
            TimeUnit.SECONDS.sleep(30);
            batchJob = client.batches.get(jobName, GetBatchJobConfig.builder().build());
            jobState =
                batchJob
                    .state()
                    .orElseThrow(() -> new IllegalStateException("Missing job state during polling"));
            System.out.println("Job state: " + jobState);
          }
          // Example response:
          // Job state: JOB_STATE_QUEUED
          // Job state: JOB_STATE_RUNNING
          // ...
          // Job state: JOB_STATE_SUCCEEDED
          return jobState;
        }
      }
    }

<br />

### 擷取批次輸出

批次推論工作完成後，輸出 JSONL 檔案會儲存在您在請求中指定的 Cloud Storage 輸出目錄中。

```json
{"key": "id_1", "request": {...}, "response": {"tokenCount": "2", "embedding": {"values": [-0.015, 0.024, ...]}}}
{"key": "id_2", "request": {...}, "response": {"tokenCount": "3", "embedding": {"values": [-0.075, 0.031, ...]}}}
```

### 其他資源

- `gemini-embedding-001` 的可用設定選項，請參閱 [Text Embeddings Guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。
- `gemini-embedding-2` 的可用設定選項，請參閱 [Multimodal Embeddings Guide](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt)。
- 如要進一步瞭解 Gemini 批次推論功能與配額，請參閱 [Batch inference with Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference.md.txt)。

*** ** * ** ***

## 舊版 Embedding 批次預測

本節說明舊版文字嵌入模型（`text-embedding-004`、`text-embedding-005` 與 `text-multilingual-embedding-002`）的批次推論工作流程，這些模型的架構與 Gemini 嵌入模型不同。

> [!NOTE]
> **注意：**如果您使用的是 Gemini 嵌入模型（`gemini-embedding-2` 或 `gemini-embedding-001`），所需的架構與僅限 Cloud Storage 的工作流程，請參閱 [Gemini Embedding 批次預測](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings.md.txt#gemini-embedding-batch-prediction)。

### 支援批次推論的文字嵌入模型

舊版文字嵌入模型的所有穩定版本都支援批次推論，
且完整支援正式環境。如要查看
嵌入模型的完整清單，請參閱 [嵌入模型與版本](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions.md.txt#embedding_models_and_versions).

### 為舊版模型準備您的輸入

舊版批次請求的輸入是提示詞清單，可以儲存在
BigQuery 表格中，或以 Cloud Storage 中的
[JSON Lines (JSONL)](https://jsonlines.org/) 檔案形式儲存。每個請求最多可包含 30,000 個提示詞。

#### JSONL 範例

本節展示如何為舊版模型格式化 JSONL 輸入與輸出的範例。

##### JSONL 輸入範例

```json
{"content":"Give a short description of a machine learning model:"}
{"content":"Best recipe for banana bread:"}
```

##### JSONL 輸出範例

```json
{"instance":{"content":"Give..."},"predictions": [{"embeddings":{"statistics":{"token_count":8,"truncated":false},"values":[0.2,....]}}],"status":""}
{"instance":{"content":"Best..."},"predictions": [{"embeddings":{"statistics":{"token_count":3,"truncated":false},"values":[0.1,....]}}],"status":""}
```

#### BigQuery 範例

本節展示如何為舊版模型格式化 BigQuery 輸入與輸出的範例。

##### BigQuery 輸入範例

此範例展示單欄的 BigQuery 表格。

| content |
|---|
| "Give a short description of a machine learning model:" |
| "Best recipe for banana bread:" |

##### BigQuery 輸出範例

| content | predictions | status |
|---|---|---|
| "Give a short description of a machine learning model:" | ```json [ { "embeddings": { "statistics": { "token_count": 8, "truncated": false }, "values": [0.1, ...] } } ] ``` |   |
| "Best recipe for banana bread:" | ```json [ { "embeddings": { "statistics": { "token_count": 3, "truncated": false }, "values": [0.2, ...] } } ] ``` |   |

### 為舊版模型請求批次回應

視您提交的輸入項目數量而定，
批次產生工作可能需要一些時間才能完成。

### REST

您可以透過向發布者模型端點傳送 POST
請求，使用 REST API 為舊版模型批次取得文字嵌入。


在使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="LOCATION" translate="no">LOCATION</var>: 傳送請求的位置（例如 `us-central1`）。
- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>: 您的 Google Cloud 專案 ID。
- <var class="edit" scope="BP_JOB_NAME" translate="no">BP_JOB_NAME</var>: 工作名稱。
- <var class="edit" scope="MODEL_ID" translate="no">MODEL_ID</var>: 舊版嵌入模型的模型 ID（例如 `text-embedding-005`）。
- <var class="edit" scope="INPUT_URI" translate="no">INPUT_URI</var>: 輸入來源 URI。可以是 BigQuery 表格 URI，或 Cloud Storage 中的 JSONL 檔案 URI。
- <var class="edit" scope="OUTPUT_URI" translate="no">OUTPUT_URI</var>: 輸出目標 URI。


HTTP 方法與 URL：

```
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs
```


請求 JSON 主體：

```
{
    "name": "BP_JOB_NAME",
    "displayName": "BP_JOB_NAME",
    "model": "publishers/google/models/text-embedding-005",
    "inputConfig": {
      "instancesFormat":"bigquery",
      "bigquerySource":{
        "inputUri" : "INPUT_URI"
      }
    },
    "outputConfig": {
      "predictionsFormat":"bigquery",
      "bigqueryDestination":{
        "outputUri": "OUTPUT_URI"
    }
  }
}

```

如要傳送您的請求，請選擇下列其中一個選項：

#### curl

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI，或是使用會自動登入 `gcloud` CLI 的 [Cloud Shell](https://docs.cloud.google.com/shell/docs.md.txt)。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
cat > request.json << 'EOF'
{
    "name": "BP_JOB_NAME",
    "displayName": "BP_JOB_NAME",
    "model": "publishers/google/models/text-embedding-005",
    "inputConfig": {
      "instancesFormat":"bigquery",
      "bigquerySource":{
        "inputUri" : "INPUT_URI"
      }
    },
    "outputConfig": {
      "predictionsFormat":"bigquery",
      "bigqueryDestination":{
        "outputUri": "OUTPUT_URI"
    }
  }
}

EOF
```


接著執行下列指令來傳送您的 REST 請求：

```
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

#### PowerShell

> [!NOTE]
> **注意：**下列指令假設您已執行 [`gcloud init`](https://docs.cloud.google.com/sdk/gcloud/reference/init) 或 [`gcloud auth login`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/login.md.txt) ，以您的使用者帳戶登入 `gcloud` CLI。您可以執行 [`gcloud auth list`](https://docs.cloud.google.com/sdk/gcloud/reference/auth/list.md.txt) 來檢查目前的有效帳戶。


將請求主體儲存在名為 `request.json` 的檔案中。
在終端機中執行下列指令，在目前目錄中建立或覆寫
此檔案：

```
@'
{
    "name": "BP_JOB_NAME",
    "displayName": "BP_JOB_NAME",
    "model": "publishers/google/models/text-embedding-005",
    "inputConfig": {
      "instancesFormat":"bigquery",
      "bigquerySource":{
        "inputUri" : "INPUT_URI"
      }
    },
    "outputConfig": {
      "predictionsFormat":"bigquery",
      "bigqueryDestination":{
        "outputUri": "OUTPUT_URI"
    }
  }
}

'@  | Out-File -FilePath request.json -Encoding utf8
```


接著執行下列指令來傳送您的 REST 請求：

```
$cred = gcloud auth print-access-token
$headers = @{ "Authorization" = "Bearer $cred" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs" | Select-Object -Expand Content
```

您應該會收到類似下列的 JSON 回應：

```
{
  "name": "projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs/123456789",
  "displayName": "BP_JOB_NAME",
  "model": "projects/PROJECT_ID/locations/LOCATION/models/text-embedding-005",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource": {
      "inputUri": "INPUT_URI"
    }
  },
  "modelParameters": {},
  "outputConfig": {
    "predictionsFormat": "bigquery",
    "bigqueryDestination": {
      "outputUri": "OUTPUT_URI"
    }
  },
  "state": "JOB_STATE_PENDING",
  "createTime": "2023-07-12T20:46:52.148717Z",
  "updateTime": "2023-07-12T20:46:52.148717Z",
  "labels": {
    "owner": "sample_owner",
    "product": "llm"
  },
  "modelVersionId": "1",
  "modelMonitoringStatus": {}
}
```

#### curl 指令範例

```
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d @request.json \
    "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/batchPredictionJobs"
```

### 擷取舊版模型的批次輸出

舊版批次推論工作完成後，輸出會儲存在
您在請求中指定的 Cloud Storage 值區或 BigQuery 表格中。

## 後續步驟

- 瞭解如何[取得文字嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings.md.txt)。
- 瞭解如何[取得多模態嵌入](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings.md.txt)。
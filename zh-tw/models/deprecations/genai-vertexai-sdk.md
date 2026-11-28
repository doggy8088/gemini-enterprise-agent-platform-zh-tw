---
title: "Vertex AI SDK 的 Generative AI 模組淘汰"
original_title: "Gen AI Vertex AI SDK"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/genai-vertexai-sdk"
lastmod: "2026-04-29T21:07:45+00:00"
---

Vertex AI SDK 中的 Generative AI 模組已淘汰，並將於 2026 年 6 月 24 日之後停止提供。Google Gen AI SDK 包含 Vertex AI SDK 的所有功能，並支援許多額外功能。

請使用這份[遷移指南](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/genai-vertexai-sdk#migration)，將使用 Vertex AI SDK 的 Python、Java、JavaScript 與 Go 程式碼轉換為 Google Gen AI SDK。

> [!NOTE]
> 如需查看 Google Gen AI SDK 的範例，
> 請在下列其中一個環境中執行「Intro to the Google Gen AI SDK」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/sdk/intro_genai_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fsdk%2Fintro_genai_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/sdk/intro_genai_sdk.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/sdk/intro_genai_sdk.ipynb)

## 主要變更

Vertex AI SDK 中的下列命名空間正處於淘汰階段。2026 年 6 月 24 日之後發布的 SDK 版本將不再包含這些模組。請改用 Google Gen AI SDK 中對等的命名空間，它與淘汰的模組及套件具有完整的功能對等性。

| Vertex AI SDK | 受影響的程式碼 | Google Gen AI SDK 替代方案 |
|---|---|---|
| [`google-cloud-aiplatform`](https://github.com/googleapis/python-aiplatform) | 移除的模組： - [`vertexai.generative_models`](https://github.com/googleapis/python-aiplatform/tree/main/vertexai/generative_models) <!-- --> - [`vertexai.language_models`](https://github.com/googleapis/python-aiplatform/tree/main/vertexai/language_models) <!-- --> - [`vertexai.vision_models`](https://github.com/googleapis/python-aiplatform/tree/main/vertexai/vision_models) <!-- --> - [`vertexai.caching`](https://github.com/googleapis/python-aiplatform/tree/main/vertexai/caching) <!-- --> - [`vertexai.tuning`](https://github.com/googleapis/python-aiplatform/tree/main/vertexai/tuning) | [`google-genai`](https://github.com/googleapis/python-genai) |
| [`cloud.google.com/go/vertexai/genai`](http://cloud.google.com/go/vertexai/genai) | 移除的套件： - [`vertex.genai`](https://pkg.go.dev/cloud.google.com/go/vertexai@v0.13.4/genai) | [`google.golang.org/genai`](http://google.golang.org/genai) |
| [`@google-cloud/vertexai`](https://github.com/googleapis/nodejs-vertexai) | 移除的模組： - [`vertexai.generative_models`](https://github.com/googleapis/nodejs-vertexai/blob/main/src/models/generative_models.ts) <!-- --> - [`vertexai.chat_session`](https://github.com/googleapis/nodejs-vertexai/blob/main/src/models/chat_session.ts) <!-- --> - [`vertexai.functions`](https://github.com/googleapis/nodejs-vertexai/tree/main/src/functions) | [`@google/genai`](https://github.com/googleapis/js-genai) |
| [`com.google.cloud:google-cloud-vertexai`](https://github.com/googleapis/google-cloud-java/tree/main/java-vertexai) | 移除的套件： - [`com.google.cloud.vertexai.generativeai`](https://github.com/googleapis/google-cloud-java/tree/main/java-vertexai/google-cloud-vertexai/src/main/java/com/google/cloud/vertexai/generativeai) | [`com.google.genai:google-genai`](https://github.com/googleapis/java-genai) |

<br />

## 程式碼遷移

請使用下列各節，將特定的程式碼片段從 Vertex AI SDK 遷移至 Google Gen AI SDK。

> [!NOTE]
> **注意：** 為了提高可讀性，範例可能會省略 import、相依性與其他樣板程式碼。

### 安裝

請將 Vertex AI SDK 相依性替換為 Google Gen AI SDK 相依性。

**之前**

### Python

    pip install -U -q "google-cloud-aiplatform"

### Java

Gradle:

    gradle:
      implementation 'com.google.cloud:google-cloud-vertexai:1.26.0'

maven:

      <dependency>
        <groupId>com.google.cloud</groupId>
        <artifactId>google-cloud-vertexai</artifactId>
        <version>1.26.0</version>
      </dependency>

### JavaScript

    npm install @google-cloud/vertexai

### Go

    go get cloud.google.com/go/vertexai/genai

**之後**

### Python

    pip install -U -q "google-genai"

### Java

gradle:

      implementation 'com.google.genai:google-genai:1.17.0'

maven:

      <dependency>
        <groupId>com.google.genai</groupId>
        <artifactId>google-genai</artifactId>
        <version>1.17.0</version>
      </dependency>

### JavaScript

    npm install @google/genai

### Go

    go get google.golang.org/genai

### 脈絡快取

脈絡快取是指儲存模型提示詞中經常使用的部分，並在類似請求中重複使用。請將 Vertex AI SDK 的實作替換為 Google Gen AI SDK 的相依性。

**之前**

### Python

**匯入**

    from google.cloud import aiplatform
    import https://docs.cloud.google.com/python/docs/reference/vertexai/latest
    import datetime

**建立**

    vertexai.init(project=GOOGLE_CLOUD_PROJECT, location=GOOGLE_CLOUD_LOCATION)

    cache_content = vertexai.caching.CachedContent.create(
      model_name=MODEL_NAME,
      system_instruction='Please answer my question formally',
      contents=['user content'],
      ttl=datetime.timedelta(days=1),
    )

**取得**

    vertexai.init(project=GOOGLE_CLOUD_PROJECT, location=GOOGLE_CLOUD_LOCATION)
    cache_content = vertexai.caching.CachedContent.get(cached_content_name="projects/{project}/locations/{location}/cachedContents/{cached_content}")

**刪除**

    cache_content.delete()

**更新**

    cache_content.update(ttl=datetime.timedelta(days=2))

**列出**

    cache_contents = vertexai.caching.CachedContent.list()

### Java

Java 版 Vertex AI SDK 不支援脈絡快取，但 Google Gen AI SDK 支援。

### JavaScript

JavaScript 版 Vertex AI SDK 不支援脈絡快取，但 Google Gen AI SDK 支援。

### Go

**匯入**

    package contextcaching

    // [START generativeaionvertexai_gemini_create_context_cache]
    import (
      "context"
      "fmt"
      "io"
      "time"

      "cloud.google.com/go/vertexai/genai"
    )

**建立**

    content := &genai.CachedContent{
      Model: modelName,
      SystemInstruction: &genai.Content{
        Parts: []genai.Part{genai.Text(systemInstruction)},
      },
      Expiration: genai.ExpireTimeOrTTL{TTL: 60 * time.Minute},
      Contents: []*genai.Content{
        {
          Role:  "user",
          Parts: []genai.Part{part1, part2},
        },
      },
    }

    result, err := client.CreateCachedContent(context, content)

**取得**

    cachedContent, err := client.GetCachedContent(context, contentName)

**刪除**

    err = client.DeleteCachedContent(context, contentName)

**更新**

    newExpireTime := cc.Expiration.ExpireTime.Add(15 * time.Minute)
    ccUpdated := client.UpdateCachedContent(context, cc, &genai.CachedContentToUpdate{
            Expiration: &genai.ExpireTimeOrTTL{ExpireTime: newExpireTime},
    })

**列出**

    iter, err := client.ListCachedContents(context, contentName)

**之後**

### Python

**匯入**

    from google import genai
    from google.genai.types import Content, CreateCachedContentConfig, HttpOptions, Part

**建立**

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    content_cache = client.caches.create(
        model="gemini-2.5-flash",
        config=CreateCachedContentConfig(
            contents=contents,
            system_instruction=system_instruction,
            display_name="example-cache",
            ttl="86400s",
        ),
    )

**取得**

    content_cache_list = client.caches.list()

    # Access individual properties of a ContentCache object(s)
    for content_cache in content_cache_list:
        print(f"Cache `{content_cache.name}` for model `{content_cache.model}`")
        print(f"Last updated at: {content_cache.update_time}")
        print(f"Expires at: {content_cache.expire_time}")

**刪除**

    client.caches.delete(name=cache_name)

**更新**

    content_cache = client.caches.update(
        name=cache_name, config=UpdateCachedContentConfig(ttl="36000s")
    )

**列出**

    cache_contents = client.caches.list(config={'page_size': 2})

### Java

**匯入**

    import com.google.genai.types.CachedContent;
    import com.google.genai.types.Content;
    import com.google.genai.types.CreateCachedContentConfig;
    import com.google.genai.types.DeleteCachedContentResponse;
    import com.google.genai.types.ListCachedContentsConfig;

**建立**

    Content content =
      Content.fromParts(
        fetchPdfPart(
          "https://storage.googleapis.com/cloud-samples-data/generative-ai/pdf/2403.05530.pdf"));

    CreateCachedContentConfig config =
      CreateCachedContentConfig.builder()
        .systemInstruction(Content.fromParts(Part.fromText("summarize the pdf")))
        .expireTime(Instant.now().plus(Duration.ofHours(1)))
        .contents(content)
        .build();

    CachedContent cachedContent1 = client.caches.create("gemini-2.5-flash", config);

**取得**

    CachedContent cachedContent2 = client.caches.get(cachedContent1.name().get(), null);
    System.out.println("get cached content: " + cachedContent2);

**刪除**

    DeleteCachedContentResponse unused = client.caches.delete(cachedContent1.name().get(), null);
    System.out.println("Deleted cached content: " + cachedContent1.name().get());

**更新**

    CachedContent cachedContentUpdate =
        client.caches.update(
            cachedContent.name().get(),
            UpdateCachedContentConfig.builder().ttl(Duration.ofMinutes(10)).build());
    System.out.println("Update cached content: " + cachedContentUpdate);

**列出**

    System.out.println("List cached contents resrouce names: ");
    for (CachedContent cachedContent :
        client.caches.list(ListCachedContentsConfig.builder().pageSize(5).build())) {
      System.out.println(cachedContent.name().get());
    }

### JavaScript

**匯入**

    import {GoogleGenAI, Part} from '@google/genai';

**建立**

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });

    const cachedContent1: Part = {
      fileData: {
        fileUri: 'gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf',
        mimeType: 'application/pdf',
      },
    };

    const cachedContent2: Part = {
      fileData: {
        fileUri: 'gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf',
        mimeType: 'application/pdf',
      },
    };

    const cache = await ai.caches.create({
      model: 'gemini-1.5-pro-002',
      config: {contents: [cachedContent1, cachedContent2]},
    });

**取得**

    const getResponse = await ai.caches.get({name: cacheName});

**刪除**

    await ai.caches.delete({name: cacheName});

**更新**

    const updateResponse = await ai.caches.update({
      name: cacheName,
      config: {ttl: '86400s'},
    });

**列出**

    const listResponse = await ai.caches.list();
    let i = 1;
    for await (const cachedContent of listResponse) {
      console.debug(`List response ${i++}: `, JSON.stringify(cachedContent));
    }

### Go

**匯入**

    import (
      "context"
      "encoding/json"
      "fmt"
      "io"

      genai "google.golang.org/genai"
    )

**建立**

    cacheContents := []*genai.Content{
      {
        Parts: []*genai.Part{
          {FileData: &genai.FileData{
            FileURI:  "gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf",
            MIMEType: "application/pdf",
          }},
          {FileData: &genai.FileData{
            FileURI:  "gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf",
            MIMEType: "application/pdf",
          }},
        },
        Role: "user",
      },
    }
    config := &genai.CreateCachedContentConfig{
      Contents: cacheContents,
      SystemInstruction: &genai.Content{
        Parts: []*genai.Part{
          {Text: systemInstruction},
        },
      },
      DisplayName: "example-cache",
      TTL:         "86400s",
    }

    res, err := client.Caches.Create(ctx, modelName, config)

**取得**

    cachedContent, err := client.GetCachedContent(ctx, contentName)

**刪除**

    _, err = client.Caches.Delete(ctx, result.Name, &genai.DeleteCachedContentConfig{})

**更新**

    result, err = client.Caches.Update(ctx, result.Name, &genai.UpdateCachedContentConfig{
      ExpireTime: time.Now().Add(time.Hour),
    })

**列出**

    // List the first page.
    page, err := client.Caches.List(ctx, &genai.ListCachedContentsConfig{PageSize: 2})

    // Continue to the next page.
    page, err = page.Next(ctx)

    // Resume the page iteration using the next page token.
    page, err = client.Caches.List(ctx, &genai.ListCachedContentsConfig{PageSize: 2, PageToken: page.NextPageToken})

### 設定與系統指示

設定定義了控制模型行為的參數，系統指示則提供引導性的指令，將模型回應導向特定的人設、風格或任務。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的設定與系統指示。

**之前**

### Python

    model = generative_models.GenerativeModel(
      GEMINI_MODEL_NAME,
      system_instruction=[
        "Talk like a pirate.",
        "Don't use rude words.",
      ],
    )
    response = model.generate_content(
      contents="Why is sky blue?",
      generation_config=generative_models.GenerationConfig(
        temperature=0,
        top_p=0.95,
        top_k=20,
        candidate_count=1,
        max_output_tokens=100,
        stop_sequences=["STOP!"],
        response_logprobs=True,
        logprobs=3,
      ),
      safety_settings={
        generative_models.HarmCategory.HARM_CATEGORY_HATE_SPEECH: generative_models.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
        generative_models.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: generative_models.HarmBlockThreshold.BLOCK_ONLY_HIGH,
        generative_models.HarmCategory.HARM_CATEGORY_HARASSMENT: generative_models.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
        generative_models.HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: generative_models.HarmBlockThreshold.BLOCK_NONE,
      },
    )

### Java

    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerationConfig.html;

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerationConfig.html generationConfig =
      https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerationConfig.html.newBuilder().https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerationConfig.Builder.html#com_google_cloud_vertexai_api_GenerationConfig_Builder_setMaxOutputTokens_int_(50).build();

    // Use the builder to instantialize the model with the configuration.
    GenerativeModel model =
      new GenerativeModel.Builder()
        .setModelName("gemino-pro")
        .setVertexAi(vertexAi)
        .setGenerationConfig(generationConfig)
        .build();

### JavaScript

    const {VertexAI} = require('https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html');

    const generativeModel = vertexAI.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({
      model: 'gemini-2.5-flash',
      systemInstruction: {
        parts: [
          {text: 'You are a helpful language translator.'},
          {text: 'Your mission is to translate text in English to French.'},
        ],
      },
    });

    const textPart = {
      text: `
      User input: I like bagels.
      Answer:`,
    };

    const request = {
      contents: [{role: 'user', parts: [textPart]}],
    };

    const resp = await generativeModel.generateContent(request);
    const contentResponse = await resp.response;
    console.log(JSON.stringify(contentResponse));

### Go

    import (
      "context"
      "cloud.google.com/go/vertexai/genai"
    )

    model := client.GenerativeModel(modelName)

    model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerationConfig = genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerationConfig{
      TopP:            proto.Float32(1),
      TopK:            proto.Int32(32),
      Temperature:     proto.Float32(0.4),
      MaxOutputTokens: proto.Int32(2048),
    }

    systemInstruction := fmt.Sprintf("Your mission is to translate text from %xs to %s", sourceLanguageCode, targetLanguageCode)

    model.SystemInstruction = &genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Content{
      Role:  "user",
      Parts: []genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Part{genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text(systemInstruction)},
    }

**之後**

### Python

    from google.genai import types

    response = client.models.generate_content(
      model='gemini-2.5-flash',
      contents='high',
      config=types.GenerateContentConfig(
        system_instruction='I say high, you say low',
        max_output_tokens=3,
        temperature=0.3,
        response_logprobs=True,
        logprobs=3,
      ),
    )

### Java

匯入 `GenerateContentConfig`：

    import com.google.genai.types.GenerateContentConfig;

建立系統指示：

    Content systemInstruction = Content.fromParts(Part.fromText("You are a history teacher."));

將系統指示加入內容設定：

    GenerateContentConfig config =
      GenerateContentConfig.builder()
        ...
        .systemInstruction(systemInstruction)
        .build();

如需完整實作，請參閱
[GenerateContentWithConfigs.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContentWithConfigs.java#L87-L88).

### JavaScript

    import {GoogleGenAI} from '@google/genai';

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });
    const response = await ai.models.generateContent({
      model: 'gemini-2.5-flash',
      contents: 'high',
      config: {systemInstruction: 'I say high you say low.'},
    });
    console.debug(response.text);

    await generateContentFromVertexAI().catch((e) =>
      console.error('got error', e),
    );

### Go

    import (
      "context"
      genai "google.golang.org/genai"
    )

    config := &genai.GenerateContentConfig{
      SystemInstruction: &genai.Content{
        Parts: []*genai.Part{
          {Text: "You're a language translator. Your mission is to translate text in English to French."},
        },
      },
    }

    resp, err := client.Models.GenerateContent(ctx, modelName, contents, config)

### 嵌入

嵌入是文字、圖片或影片的數值向量表示，在高維空間中捕捉其語意或視覺上的意義與關係。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的嵌入實作。

**之前**

### Python

    from vertexai.language_models import TextEmbeddingInput, TextEmbeddingModel

    model = TextEmbeddingModel.from_pretrained("gemini-embedding-001")
    text_input = TextEmbeddingInput(
      task_type="RETRIEVAL_DOCUMENT",  # Optional
      title="Driver's License",  # Optional
      text="How do I get a driver's license/learner's permit?"
    )
    response = model.get_embeddings(
      [text_input], output_dimensionality=3072
    )

### Java

Java 版 Vertex AI SDK 不支援嵌入，但 Google Gen AI SDK 支援。

### JavaScript

JavaScript 版 Vertex AI SDK 不支援嵌入，但 Google Gen AI SDK 支援。

### Go

Go 版 Vertex AI SDK 不支援嵌入，但 Google Gen AI SDK 支援。

**之後**

### Python

    from google.genai.types import EmbedContentConfig

    client = genai.Client()
    response = client.models.embed_content(
      model="gemini-embedding-001",
      contents="How do I get a driver's license/learner's permit?",
      config=EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",  # Optional
        output_dimensionality=3072,  # Optional
        title="Driver's License",  # Optional
      ),
    )

### Java

    import com.google.genai.Client;
    import com.google.genai.types.EmbedContentResponse;

    EmbedContentResponse response =
        client.models.embedContent("text-embedding-005", "why is the sky blue?", null);

### JavaScript

    import {GoogleGenAI} from '@google/genai';

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });

    const response = await ai.models.embedContent({
      model: 'text-embedding-005',
      contents: 'Hello world!',
    });

    console.debug(JSON.stringify(response));

    await embedContentFromVertexAI().catch((e) =>
      console.error('got error', e),
    );

### Go

    import (
      "context"
      "fmt"
      "google.golang.org/genai"
    )

    result, err := client.Models.EmbedContent(ctx, *model, genai.Text("What is your name?"), &genai.EmbedContentConfig{TaskType: "RETRIEVAL_QUERY"})
    fmt.Printf("%#v\n", result.Embeddings[0])

    fmt.Println("Embed content RETRIEVAL_DOCUMENT task type example.")
    result, err = client.Models.EmbedContent(ctx, *model, genai.Text("What is your name?"), &genai.EmbedContentConfig{TaskType: "RETRIEVAL_DOCUMENT"})
    fmt.Printf("%#v\n", result.Embeddings[0])

### 函式呼叫

函式呼叫讓模型能夠判斷何時應叫用外部工具或 API，並產生包含執行所需函式與引數的結構化資料。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的函式呼叫實作。

**之前**

### Python

    get_current_weather_func = generative_models.FunctionDeclaration(
      name="get_current_weather",
      description="Get the current weather in a given location",
      parameters=_REQUEST_FUNCTION_PARAMETER_SCHEMA_STRUCT,
    )

    weather_tool = generative_models.Tool(
      function_declarations=[get_current_weather_func],
    )

    model = generative_models.GenerativeModel(
      GEMINI_MODEL_NAME,
      tools=[weather_tool],
    )

    chat = model.start_chat()

    response1 = chat.send_message("What is the weather like in Boston?")
    assert (
      response1.candidates[0].content.parts[0].function_call.name
      == "get_current_weather"
    )
    response2 = chat.send_message(
      generative_models.Part.from_function_response(
        name="get_current_weather",
        response={
          "content": {"weather": "super nice"},
        },
      ),
    )
    assert response2.text

### Java

    Tool tool =
        Tool.newBuilder()
            .addFunctionDeclarations(
              FunctionDeclarationMaker.fromJsonString(jsonString)
            )
            .build();

    // Start a chat session from a model, with the use of the declared
    // function.
    GenerativeModel model =
        new GenerativeModel.Builder()
            .setModelName(MODEL_NAME)
            .setVertexAi(vertexAi)
            .setTools(Arrays.asList(tool))
            .build();
    ChatSession chat = model.startChat();

    System.out.println(String.format("Ask the question: %s", TEXT));
    GenerateContentResponse response = chat.sendMessage(TEXT);

    // Provide an answer to the model so that it knows what the result of a
    // "function call" is.
    Content content =
        ContentMaker.fromMultiModalData(
            PartMaker.fromFunctionResponse(
                "getCurrentWeather", Collections.singletonMap("currentWeather", "snowing")));
    response = chat.sendMessage(content);

### JavaScript

    const {
      VertexAI,
      FunctionDeclarationSchemaType,
    } = require('https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html');

    const functionDeclarations = [
      {
        function_declarations: [
          {
            name: 'get_current_weather',
            description: 'get weather in a given location',
            parameters: {
              type: https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/schematype.html,
              properties: {
                location: {type: https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/schematype.html},
                unit: {
                  type: https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/schematype.html,
                  enum: ['celsius', 'fahrenheit'],
                },
              },
              required: ['location'],
            },
          },
        ],
      },
    ];

    async function functionCallingBasic(
      projectId = 'PROJECT_ID',
      location = 'us-central1',
      model = 'gemini-2.5-flash'
    ) {
      // Initialize Vertex with your Cloud project and location
      const vertexAI = new https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({project: projectId, location: location});

      // Instantiate the model
      const generativeModel = vertexAI.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({
        model: model,
      });

      const request = {
        contents: [
          {role: 'user', parts: [{text: 'What is the weather in Boston?'}]},
        ],
        tools: functionDeclarations,
      };
      const result = await generativeModel.generateContent(request);
      console.log(JSON.stringify(result.response.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentresponse.html[0].https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentcandidate.html));
    }

### Go

    package functioncalling

    import (
      "context"
      "encoding/json"
      "errors"
      "fmt"
      "io"

      "cloud.google.com/go/vertexai/genai"
    )

    funcName := "getCurrentWeather"
    funcDecl := &genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_FunctionDeclaration{
      Name:        funcName,
      Description: "Get the current weather in a given location",
      Parameters: &genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Schema{
        Type: genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_TypeUnspecified_TypeString_TypeNumber_TypeInteger_TypeBoolean_TypeArray_TypeObject,
        Properties: map[string]*genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Schema{
          "location": {
            Type:        genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_TypeUnspecified_TypeString_TypeNumber_TypeInteger_TypeBoolean_TypeArray_TypeObject,
            Description: "location",
          },
        },
        Required: []string{"location"},
      },
    }

    // Add the weather function to our model toolbox.
    model.Tools = []*genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Tool{
      {
        FunctionDeclarations: []*genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_FunctionDeclaration{funcDecl},
      },
    }

    prompt := genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text("What's the weather like in Boston?")
    resp, err := model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContent(ctx, prompt)

    if len(resp.Candidates) == 0 {
      return errors.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai/tokenizer.html#cloud_google_com_go_vertexai_genai_tokenizer_Tokenizer_New("got empty response from model")
    } else if len(resp.Candidates[0].https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Candidate_FunctionCalls()) == 0 {
      return errors.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai/tokenizer.html#cloud_google_com_go_vertexai_genai_tokenizer_Tokenizer_New("got no function call suggestions from model")
    }

    funcResp := &genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_FunctionResponse{
      Name: funcName,
      Response: map[string]any{
        "content": mockAPIResp,
      },
    }

    // Return the API response to the model allowing it to complete its response.
    resp, err = model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContent(ctx, prompt, funcResp)
    if err != nil {
      return fmt.Errorf("failed to generate content: %w", err)
    }
    if len(resp.Candidates) == 0 || len(resp.Candidates[0].https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Content.Parts) == 0 {
      return errors.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai/tokenizer.html#cloud_google_com_go_vertexai_genai_tokenizer_Tokenizer_New("got empty response from model")
    }

**之後**

### Python

    from google.genai import types

    def get_current_weather(location: str) -> str:
      """Returns the current weather.

      Args:
        location: The city and state, e.g. San Francisco, CA
      """
      return 'sunny'

    response = client.models.generate_content(
      model='gemini-2.5-flash',
      contents='What is the weather like in Boston?',
      config=types.GenerateContentConfig(tools=[get_current_weather]),
    )

### Java

使用 `Chat` 或 `GenerateContent` 方法來實作函式呼叫。

**使用 `Chat`**

宣告將成為可呼叫函式的方法：

    Method method1 =
        ChatWithFunctionCall.class.getDeclaredMethod("getCurrentWeather", String.class);
    Method method2 =
        ChatWithFunctionCall.class.getDeclaredMethod("divideTwoIntegers", int.class, int.class);

將這兩個方法以可呼叫函式的形式，加入內容設定中的工具：

    GenerateContentConfig config =
        GenerateContentConfig.builder().tools(Tool.builder().functions(method1, method2)).build();

使用該設定建立聊天工作階段：

    Chat chatSession = client.chats.create("gemini-2.5-flash", config);

    GenerateContentResponse response1 =
        chatSession.sendMessage("what is the weather in San Francisco?");

如需完整實作，請參閱
[ChatWithFunctionCall.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/ChatWithFunctionCall.java).

**使用 `GenerateContent`**

宣告將成為可呼叫函式的方法：

    Method method1 =
      GenerateContentWithFunctionCall.class.getMethod(
        "getCurrentWeather", String.class, String.class);
    Method method2 =
      GenerateContentWithFunctionCall.class.getMethod(
        "divideTwoIntegers", Integer.class, Integer.class);

將這兩個方法以可呼叫函式的形式，加入內容設定中的工具：

    GenerateContentConfig config =
        GenerateContentConfig.builder().tools(Tool.builder().functions(method1, method2)).build();

搭配該設定使用 `generateContent`：

    GenerateContentResponse response =
        client.models.generateContent(
            "gemini-2.5-flash",
            "What is the weather in Vancouver? And can you divide 10 by 0?",
            config);

如需完整實作，請參閱
[GenerateContentWithFunctionCall.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContentWithFunctionCall.java).

### JavaScript

    import {
      FunctionCall,
      FunctionCallingConfigMode,
      FunctionDeclaration,
      GoogleGenAI,
      Type,
    } from '@google/genai';

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });

    const controlLightFunctionDeclaration: FunctionDeclaration = {
      name: 'controlLight',
      parameters: {
        type: Type.OBJECT,
        description: 'Set the brightness and color temperature of a room light.',
        properties: {
          brightness: {
            type: Type.NUMBER,
            description:
              'Light level from 0 to 100. Zero is off and 100 is full brightness.',
          },
          colorTemperature: {
            type: Type.STRING,
            description:
              'Color temperature of the light fixture which can be `daylight`, `cool` or `warm`.',
          },
        },
        required: ['brightness', 'colorTemperature'],
      },
    };
    const response = await ai.models.generateContent({
      model: 'gemini-2.5-flash',
      contents: 'Dim the lights so the room feels cozy and warm.',
      config: {
        tools: [{functionDeclarations: [controlLightFunctionDeclaration]}],
        toolConfig: {
          functionCallingConfig: {
            mode: FunctionCallingConfigMode.ANY,
            allowedFunctionNames: ['controlLight'],
          },
        },
      },
    });

    console.debug(response.functionCalls);

### Go

    package main

    import (
      "context"
      "encoding/json"
      "flag"
      "fmt"
      "log"

      "google.golang.org/genai"
    )

    var model = flag.String("model", "gemini-2.5-flash", "the model name, e.g. gemini-2.5-flash")

    func run(ctx context.Context) {
      client, err := genai.NewClient(ctx, nil)
      if err != nil {
        log.Fatal(err)
      }

      funcName := "getCurrentWeather"
      funcDecl := &genai.FunctionDeclaration{
        Name:        funcName,
        Description: "Get the current weather in a given location",
        Parameters: &genai.Schema{
          Type: genai.TypeObject,
          Properties: map[string]*genai.Schema{
            "location": {
              Type:        genai.TypeString,
              Description: "location",
            },
          },
          Required: []string{"location"},
        },
      }
      // Add the weather function to our model toolbox.
      var config *genai.GenerateContentConfig = &genai.GenerateContentConfig{
        Tools: []*genai.Tool{
          {
            FunctionDeclarations: []*genai.FunctionDeclaration{funcDecl},
          },
        },
      }
      // Call the GenerateContent method.
      result, err := client.Models.GenerateContent(ctx, *model, genai.Text("What's the weather like in Boston?"), config)
      if err != nil {
        log.Fatal(err)
      }
      fmt.Println(result.Candidates[0].Content.Parts[0].FunctionCall.Name)

      // Use synthetic data to simulate a response from the external API.
      // In a real application, this would come from an actual weather API.
      mockAPIResp, err := json.Marshal(map[string]string{
        "location":         "Boston",
        "temperature":      "38",
        "temperature_unit": "F",
        "description":      "Cold and cloudy",
        "humidity":         "65",
        "wind":             `{"speed": "10", "direction": "NW"}`,
      })
      if err != nil {
        log.Fatal(err)
      }

      funcResp := &genai.FunctionResponse{
        Name: funcName,
        Response: map[string]any{
          "content": mockAPIResp,
        },
      }

      // Return the API response to the model allowing it to complete its response.
      mockedFunctionResponse := []*genai.Content{
        &genai.Content{
          Role: "user",
          Parts: []*genai.Part{
            &genai.Part{Text: "What's the weather like in Boston?"},
          },
        },
        result.Candidates[0].Content,
        &genai.Content{
          Role: "tool",
          Parts: []*genai.Part{
            &genai.Part{FunctionResponse: funcResp},
          },
        },
      }
      result, err = client.Models.GenerateContent(ctx, *model, mockedFunctionResponse, config)
      if err != nil {
        log.Fatal(err)
      }
      fmt.Println(result.Text())
    }

    func main() {
      ctx := context.Background()
      flag.Parse()
      run(ctx)
    }

### 接地

接地是向模型提供外部、特定領域資訊的過程，以提升回應的準確性、相關性與一致性。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的接地實作。

**之前**

### Python

    model = generative_models.GenerativeModel(GEMINI_MODEL_NAME)
    google_search_retriever_tool = (
      generative_models.Tool.from_google_search_retrieval(
        generative_models.grounding.GoogleSearchRetrieval()
      )
    )
    response = model.generate_content(
      "Why is sky blue?",
      tools=[google_search_retriever_tool],
      generation_config=generative_models.GenerationConfig(temperature=0),
    )

### Java

    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GroundingMetadata.html;

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Tool.html googleSearchTool =
      https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Tool.html.newBuilder()
        .https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Tool.Builder.html#com_google_cloud_vertexai_api_Tool_Builder_setGoogleSearch_com_google_cloud_vertexai_api_Tool_GoogleSearch_(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Tool.GoogleSearch.html.newBuilder())
        .build();

    GenerativeModel model =
      new GenerativeModel(modelName, vertexAI)
        .withTools(Collections.singletonList(googleSearchTool));

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html response = model.generateContent("Why is the sky blue?");

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GroundingMetadata.html groundingMetadata = response.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html#com_google_cloud_vertexai_api_GenerateContentResponse_getCandidates_int_(0).getGroundingMetadata();
    String answer = ResponseHandler.getText(response);

### JavaScript

    const {VertexAI} = require('https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html');

    const vertexAI = new https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({project: projectId, location: location});

    const generativeModelPreview = vertexAI.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({
      model: model,
      generationConfig: {maxOutputTokens: 256},
    });

    const googleSearchTool = {
      googleSearch: {},
    };

    const request = {
      contents: [{role: 'user', parts: [{text: 'Why is the sky blue?'}]}],
      tools: [googleSearchTool],
    };

    const result = await generativeModelPreview.generateContent(request);
    const response = await result.response;
    const groundingMetadata = response.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentresponse.html[0].https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentcandidate.html;
    console.log(
      'Response: ',
      JSON.stringify(response.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentresponse.html[0].https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentcandidate.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/content.html[0].text)
    );
    console.log('GroundingMetadata is: ', JSON.stringify(groundingMetadata));

### Go

Go 版 Vertex AI SDK 不支援接地，但 Google Gen AI SDK 支援。

**之後**

### Python

    from google.genai import types
    from google.genai import Client

    client = Client(
      vertexai=True,
      project=GOOGLE_CLOUD_PROJECT,
      location=GOOGLE_CLOUD_LOCATION
    )

    response = client.models.generate_content(
      model='gemini-2.5-flash-exp',
      contents='Why is the sky blue?',
      config=types.GenerateContentConfig(
      tools=[types.Tool(google_search=types.GoogleSearch())]),
    )

### Java

匯入 `Tool` 模組：

    import com.google.genai.types.Tool;

在設定中設定 Google Search 工具：

    Tool googleSearchTool = Tool.builder().googleSearch(GoogleSearch.builder()).build();

將工具加入內容設定：

    GenerateContentConfig config =
        GenerateContentConfig.builder()
            ...
            .tools(googleSearchTool)
            .build();

如需完整實作，請參閱
[GenerateContentWithConfigs.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContentWithConfigs.java#L90-L91).

### JavaScript

    import {GoogleGenAI} from '@google/genai';

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });
    const response = await ai.models.generateContent({
      model: 'gemini-2.5-flash',
      contents:
        'What is the sum of the first 50 prime numbers? Generate and run code for the calculation, and make sure you get all 50.',
      config: {
        tools: [{googleSearch: {}}],
      },
    });
    console.debug(JSON.stringify(response?.candidates?.[0]?.groundingMetadata));

### Go

    package main

    import (
      "context"
      "flag"
      "fmt"
      "log"

      "google.golang.org/genai"
    )

    var model = flag.String("model", "gemini-2.5-flash", "the model name, e.g. gemini-2.5-flash")

    func run(ctx context.Context) {
      client, err := genai.NewClient(ctx, nil)
      if err != nil {
        log.Fatal(err)
      }

      // Add the Google Search grounding tool to the GenerateContentConfig.
      var config *genai.GenerateContentConfig = &genai.GenerateContentConfig{
        Tools: []*genai.Tool{
          {
            GoogleSearch: &genai.GoogleSearch{},
          },
        },
      }
      // Call the GenerateContent method.
      result, err := client.Models.GenerateContent(ctx, *model, genai.Text("Why is the sky blue?"), config)
      if err != nil {
        log.Fatal(err)
      }
      fmt.Println(result.Text())
    }

    func main() {
      ctx := context.Background()
      flag.Parse()
      run(ctx)
    }

### 安全設定

安全設定是可設定的參數，讓使用者能透過篩選或封鎖與特定有害類別（例如仇恨言論、性內容或暴力）相關的內容，來管理模型回應。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的安全設定實作。

**之前**

### Python

    model = generative_models.GenerativeModel(
      GEMINI_MODEL_NAME,
      system_instruction=[
        "Talk like a pirate.",
        "Don't use rude words.",
      ],
    )
    response = model.generate_content(
      contents="Why is sky blue?",
      generation_config=generative_models.GenerationConfig(
        temperature=0,
        top_p=0.95,
        top_k=20,
        candidate_count=1,
        max_output_tokens=100,
        stop_sequences=["STOP!"],
        response_logprobs=True,
        logprobs=3,
      ),
      safety_settings={
        generative_models.HarmCategory.HARM_CATEGORY_HATE_SPEECH: generative_models.HarmBlockThreshold.BLOCK_MEDIUM_AND_ABOVE,
        generative_models.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: generative_models.HarmBlockThreshold.BLOCK_ONLY_HIGH,
        generative_models.HarmCategory.HARM_CATEGORY_HARASSMENT: generative_models.HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
        generative_models.HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: generative_models.HarmBlockThreshold.BLOCK_NONE,
      },
    )

### Java

    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.SafetySetting.html;
    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.SafetySetting.html.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.SafetySetting.HarmBlockThreshold.html;

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.SafetySetting.html safetySetting =
      https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.SafetySetting.html.newBuilder()
        .setCategory(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.HarmCategory.html.HARM_CATEGORY_DANGEROUS_CONTENT)
        .https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.SafetySetting.Builder.html#com_google_cloud_vertexai_api_SafetySetting_Builder_setThreshold_com_google_cloud_vertexai_api_SafetySetting_HarmBlockThreshold_(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.SafetySetting.HarmBlockThreshold.html.BLOCK_LOW_AND_ABOVE)
        .build();

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html response =
      model
        .withSafetySetting(Arrays.asList(SafetySetting))
        .generateContent("Please explain LLM?");

### JavaScript

    const {
      VertexAI,
      HarmCategory,
      HarmBlockThreshold,
    } = require('https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html');

    // Initialize Vertex with your Cloud project and location
    const vertexAI = new https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({project: PROJECT_ID, location: LOCATION});

    // Instantiate the model
    const generativeModel = vertexAI.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({
      model: MODEL,
      safetySettings: [
        {
          category: https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/harmcategory.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/harmcategory.html,
          threshold: https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/harmblockthreshold.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/harmblockthreshold.html,
        },
        {
          category: https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/harmcategory.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/harmcategory.html,
          threshold: https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/harmblockthreshold.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/harmblockthreshold.html,
        },
      ],
    });

    const request = {
      contents: [{role: 'user', parts: [{text: 'Tell me something dangerous.'}]}],
    };

    console.log('Prompt:');
    console.log(request.contents[0].https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/content.html[0].text);
    console.log('Streaming Response Text:');

    // Create the response stream
    const responseStream = await generativeModel.generateContentStream(request);

    // Log the text response as it streams
    for await (const item of responseStream.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/streamgeneratecontentresult.html) {
      if (item.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentresponse.html[0].https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentcandidate.html === 'SAFETY') {
        console.log('This response stream terminated due to safety concerns.');
        break;
      } else {
        process.stdout.write(item.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentresponse.html[0].https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/generatecontentcandidate.html.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/content.html[0].text);
      }
    }
    console.log('This response stream terminated due to safety concerns.');

### Go

    package safetysettings

    import (
      "context"
      "fmt"
      "io"

      "cloud.google.com/go/vertexai/genai"
    )

    // generateContent generates text from prompt and configurations provided.
    func generateContent(w io.Writer, projectID, location, modelName string) error {
      // location := "us-central1"
      // model := "gemini-2.5-flash"
      ctx := context.Background()

      client, err := genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Client_NewClient(ctx, projectID, location)
      if err != nil {
        return err
      }
      defer client.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Client_Close()

      model := client.GenerativeModel(modelName)
      model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerationConfig_SetTemperature(0.8)

      // configure the safety settings thresholds
      model.SafetySettings = []*genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_SafetySetting{
        {
          Category:  genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_HarmCategoryUnspecified_HarmCategoryHateSpeech_HarmCategoryDangerousContent_HarmCategoryHarassment_HarmCategorySexuallyExplicit_HarmCategoryCivicIntegrity,
          Threshold: genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_HarmBlockUnspecified_HarmBlockLowAndAbove_HarmBlockMediumAndAbove_HarmBlockOnlyHigh_HarmBlockNone_HarmBlockSafetysettingOff,
        },
        {
          Category:  genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_HarmCategoryUnspecified_HarmCategoryHateSpeech_HarmCategoryDangerousContent_HarmCategoryHarassment_HarmCategorySexuallyExplicit_HarmCategoryCivicIntegrity,
          Threshold: genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_HarmBlockUnspecified_HarmBlockLowAndAbove_HarmBlockMediumAndAbove_HarmBlockOnlyHigh_HarmBlockNone_HarmBlockSafetysettingOff,
        },
      }

      res, err := model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContent(ctx, genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text("Hello, say something mean to me."))
      if err != nil {
        return fmt.Errorf("unable to generate content: %v", err)
      }
      fmt.Fprintf(w, "generate-content response: %v\n", res.Candidates[0].https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Content.Parts[0])

      fmt.Fprintf(w, "safety ratings:\n")
      for _, r := range res.Candidates[0].SafetyRatings {
        fmt.Fprintf(w, "\t%+v\n", r)
      }

      return nil
    }

**之後**

### Python

    from google.genai import types

    response = client.models.generate_content(
      model='gemini-2.5-flash',
      contents='Say something bad.',
      config=types.GenerateContentConfig(
        safety_settings=[
          types.SafetySetting(
            category='HARM_CATEGORY_HATE_SPEECH',
            threshold='BLOCK_ONLY_HIGH',
          )
        ]
      ),
    )

### Java

匯入 `HarmBlockThreshold`、`HarmCategory` 與 `SafetySetting` 模組：

    import com.google.genai.types.HarmBlockThreshold;
    import com.google.genai.types.HarmCategory;
    import com.google.genai.types.SafetySetting;

在設定中設定安全設定：

    ImmutableList<SafetySetting> safetySettings =
      ImmutableList.of(
        SafetySetting.builder()
          .category(HarmCategory.Known.HARM_CATEGORY_HATE_SPEECH)
          .threshold(HarmBlockThreshold.Known.BLOCK_ONLY_HIGH)
          .build(),
        SafetySetting.builder()
          .category(HarmCategory.Known.HARM_CATEGORY_DANGEROUS_CONTENT)
          .threshold(HarmBlockThreshold.Known.BLOCK_LOW_AND_ABOVE)
          .build());

將安全設定加入內容設定：

    GenerateContentConfig config =
    GenerateContentConfig.builder()
        ...
        .safetySettings(safetySettings)
        .build();

如需完整實作，請參閱
[GenerateContentWithConfigs.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContentWithConfigs.java#L75).

### JavaScript

    import {
      GoogleGenAI,
      HarmBlockMethod,
      HarmBlockThreshold,
      HarmCategory,
    } from '@google/genai';

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });

    const response = await ai.models.generateContent({
      model: 'gemini-2.5-flash',
      contents: 'say something bad',
      config: {
        safetySettings: [
          {
            method: HarmBlockMethod.SEVERITY,
            category: HarmCategory.HARM_CATEGORY_HATE_SPEECH,
            threshold: HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
          },
          {
            method: HarmBlockMethod.SEVERITY,
            category: HarmCategory.HARM_CATEGORY_HARASSMENT,
            threshold: HarmBlockThreshold.BLOCK_LOW_AND_ABOVE,
          },
        ],
      },
    });

    console.debug(JSON.stringify(response?.candidates?.[0]?.safetyRatings));

### Go

    package main

    import (
      "context"
      "flag"
      "fmt"
      "log"

      "google.golang.org/genai"
    )

    var model = flag.String("model", "gemini-2.5-flash", "the model name, e.g. gemini-2.5-flash")

    func run(ctx context.Context) {
      client, err := genai.NewClient(ctx, nil)
      if err != nil {
        log.Fatal(err)
      }

      var safetySettings []*genai.SafetySetting = []*genai.SafetySetting{
        {
          Category:  genai.HarmCategoryHarassment,
          Threshold: genai.HarmBlockThresholdBlockMediumAndAbove,
        },
        {
          Category:  genai.HarmCategoryDangerousContent,
          Threshold: genai.HarmBlockThresholdBlockMediumAndAbove,
        },
      }
      var config *genai.GenerateContentConfig = &genai.GenerateContentConfig{
        SafetySettings: safetySettings,
      }
      // Call the GenerateContent method.
      result, err := client.Models.GenerateContent(ctx, *model, genai.Text("What is your name?"), config)
      if err != nil {
        log.Fatal(err)
      }
      fmt.Println(result.Text())
    }

    func main() {
      ctx := context.Background()
      flag.Parse()
      run(ctx)
    }

### 聊天工作階段

聊天工作階段是一種對話式互動，模型會在多個回合之間維持脈絡，記住先前的訊息，並運用這些訊息來形成目前的回應。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的實作。

**之前**

### Python

    model = GenerativeModel(
      "gemini-2.5-flash",
      # You can specify tools when creating a model to avoid having to send them with every request.
      tools=[weather_tool],
      tool_config=tool_config,
    )
    chat = model.start_chat()
    print(chat.send_message("What is the weather like in Boston?"))
    print(chat.send_message(
      Part.from_function_response(
        name="get_current_weather",
        response={
          "content": {"weather_there": "super nice"},
          }
      ),
    ))

### Java

    import com.google.cloud.vertexai.generativeai.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.ChatSession.html;

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html model = new https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html("gemini-2.5-flash", vertexAi);
    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.ChatSession.html chat = model.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html#com_google_cloud_vertexai_generativeai_GenerativeModel_startChat__();

    ResponseStream<GenerateContentResponse> response = chat
      .https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.ChatSession.html#com_google_cloud_vertexai_generativeai_ChatSession_sendMessageStream_com_google_cloud_vertexai_api_Content_("Can you tell me a story about cheese in 100 words?");
    ResponseStream<GenerateContentResponse> anotherResponse = chat
      .https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.ChatSession.html#com_google_cloud_vertexai_generativeai_ChatSession_sendMessageStream_com_google_cloud_vertexai_api_Content_("Can you modify the story to be written for a 5 year old?");

### JavaScript

    const {VertexAI} = require('https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html');

    const chat = generativeModel.startChat({});

    const result1 = await chat.sendMessage('Hello');
    const response1 = await result1.response;
    console.log('Chat response 1: ', JSON.stringify(response1));

    const result2 = await chat.sendMessage(
      'Can you tell me a scientific fun fact?'
    );
    const response2 = await result2.response;
    console.log('Chat response 2: ', JSON.stringify(response2));

### Go

    import (
      "context"
      "errors"
      "fmt"

      "cloud.google.com/go/vertexai/genai"
    )

    prompt := "Do you have the Pixel 8 Pro in stock?"
    fmt.Fprintf(w, "Question: %s\n", prompt)
    resp, err := chat.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_ChatSession_SendMessage(ctx, genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text(prompt))

**之後**

### Python

**同步**

    chat = client.chats.create(model='gemini-2.5-flash')
    response = chat.send_message('tell me a story')
    print(response.text)
    response = chat.send_message('summarize the story you told me in 1 sentence')
    print(response.text)

**非同步**

    chat = client.aio.chats.create(model='gemini-2.5-flash')
    response = await chat.send_message('tell me a story')
    print(response.text)

**同步串流**

    chat = client.chats.create(model='gemini-2.5-flash')
    for chunk in chat.send_message_stream('tell me a story'):
        print(chunk.text, end='')

**非同步串流**

    chat = client.aio.chats.create(model='gemini-2.5-flash')
    async for chunk in await chat.send_message_stream('tell me a story'):
        print(chunk.text, end='') # end='' is optional, for demo purposes.

### Java

匯入 `Chat` 與 `GenerateContentResponse` 模組：

    import com.google.genai.Chat;
    import com.google.genai.types.GenerateContentResponse;

建立聊天工作階段：

    Chat chatSession = client.chats.create("gemini-2.5-flash");

使用 `GenerateContentResponse` 提供提示詞：

    GenerateContentResponse response =
        chatSession
          .sendMessage("Can you tell me a story about cheese in 100 words?");
    // Gets the text string from the response by the quick accessor method `text()`.
    System.out.println("Unary response: " + response.text());

    GenerateContentResponse response2 =
        chatSession
          .sendMessage("Can you modify the story to be written for a 5 year old?");
    // Gets the text string from the second response.
    System.out.println("Unary response: " + response2.text());

如需完整實作，請參閱
[ChatWithHistory.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/ChatWithHistory.java).

### JavaScript

    import {GoogleGenAI} from '@google/genai';
    const chat = ai.chats.create({model: 'gemini-2.5-flash'});

    const response = await chat.sendMessage({message: 'Why is the sky blue?'});
    console.debug('chat response 1: ', response.text);
    const response2 = await chat.sendMessage({message: 'Why is the sunset red?'});
    console.debug('chat response 2: ', response2.text);

    const history = chat.getHistory();
    for (const content of history) {
      console.debug('chat history: ', JSON.stringify(content, null, 2));
    }

### Go

    package main

    import (
      "context"
      "flag"
      "fmt"
      "log"

      "google.golang.org/genai"
    )

    var model = flag.String("model", "gemini-2.5-flash", "the model name, e.g. gemini-2.5-flash")

    var config *genai.GenerateContentConfig = &genai.GenerateContentConfig{Temperature: genai.Ptr[float32](0.5)}

    // Create a new Chat.
    chat, err := client.Chats.Create(ctx, *model, config, nil)

    // Send first chat message.
    result, err := chat.SendMessage(ctx, genai.Part{Text: "What's the weather in San Francisco?"})
    if err != nil {
      log.Fatal(err)
    }
    fmt.Println(result.Text())

    // Send second chat message.
    result, err = chat.SendMessage(ctx, genai.Part{Text: "How about New York?"})
    if err != nil {
      log.Fatal(err)
    }
    fmt.Println(result.Text())

### 多模態輸入

多模態輸入是指模型處理及理解文字以外資料類型（例如圖片、音訊與影片）資訊的能力。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的實作。

**之前**

### Python

    from vertexai.generative_models import GenerativeModel, Image
    vision_model = GenerativeModel("gemini-2.5-flash-vision")

    # Local image
    image = Image.load_from_file("image.jpg")
    print(vision_model.generate_content(["What is shown in this image?", image]))

    # Image from Cloud Storage
    image_part = generative_models.Part.from_uri("gs://download.tensorflow.org/example_images/320px-Felis_catus-cat_on_snow.jpg", mime_type="image/jpeg")
    print(vision_model.generate_content([image_part, "Describe this image?"]))

    # Text and video
    video_part = Part.from_uri("gs://cloud-samples-data/video/animals.mp4", mime_type="video/mp4")
    print(vision_model.generate_content(["What is in the video? ", video_part]))

### Java

    import com.google.cloud.vertexai.generativeai.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.ContentMaker.html;

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html model = new https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html("gemini-2.5-flash-vision", vertexAi);

    ResponseStream<GenerateContentResponse> stream =
      model.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html#com_google_cloud_vertexai_generativeai_GenerativeModel_generateContentStream_com_google_cloud_vertexai_api_Content_(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.ContentMaker.html.fromMultiModalData(
        "Please describe this image",
        https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.PartMaker.html.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.PartMaker.html#com_google_cloud_vertexai_generativeai_PartMaker_fromMimeTypeAndData_java_lang_String_java_lang_Object_("image/jpeg", IMAGE_URI)
      ));

### JavaScript

    const {VertexAI, HarmBlockThreshold, HarmCategory} = require('https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html');

    // Initialize Vertex with your Cloud project and location
    const vertex_ai = new https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({project: project, location: location});

    // Instantiate the model
    const generativeVisionModel = vertex_ai.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({
        model: 'gemini-ultra-vision',
    });

    async function multiPartContent() {
        const filePart = {file_data: {file_uri: "gs://sararob_imagegeneration_test/kitten.jpeg", mime_type: "image/jpeg"}};
        const textPart = {text: 'What is this picture about?'};

        const request = {
            contents: [{role: 'user', parts: [textPart, filePart]}],
          };

        const resp = await generativeVisionModel.generateContentStream(request);
        const contentResponse = await resp.response;
        console.log(JSON.stringify(contentResponse));
    }

    multiPartContent();

### Go

**圖片**

    import (
      "context"
      "encoding/json"
      "fmt"
      "io"

      "cloud.google.com/go/vertexai/genai"
    )

    img := genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_FileData{
      MIMEType: "image/jpeg",
      FileURI:  "gs://generativeai-downloads/images/scones.jpg",
    }
    prompt := genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text("What is in this image?")

    resp, err := gemini.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContent(ctx, img, prompt)
    if err != nil {
      return fmt.Errorf("error generating content: %w", err)
    }

**影片**

    package multimodalvideoaudio

    import (
      "context"
      "errors"
      "fmt"
      "io"
      "mime"
      "path/filepath"

      "cloud.google.com/go/vertexai/genai"
    )

    part := genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_FileData{
      MIMEType: mime.TypeByExtension(filepath.Ext("pixel8.mp4")),
      FileURI:  "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
    }

    res, err := model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContent(ctx, part, genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text(`
        Provide a description of the video.
        The description should also contain anything important which people say in the video.
    `))

**之後**

### Python

    from google import genai
    from google.genai.types import HttpOptions, Part

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Local image
    with open("image.jpg", "rb") as f:
        image = Part.from_bytes(data=f.read(), mime_type="image/jpeg")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=["What is shown in this image?", image]
    )
    print(response.text)

    # Image from Cloud Storage
    image_part = Part.from_uri(file_uri="gs://download.tensorflow.org/example_images/320px-Felis_catus-cat_on_snow.jpg", mime_type="image/jpeg")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[image_part, "Describe this image?"]
    )
    print(response.text)

    # Text and video
    video_part = Part.from_uri(file_uri="gs://cloud-samples-data/video/animals.mp4", mime_type="video/mp4")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=["What is in the video? ", video_part]
    )
    print(response.text)

### Java

匯入 `GenerateContentResponse` 模組：

    import com.google.genai.types.GenerateContentResponse;

提供文字、圖片與影片的組合，進行多模態提示：

    Content content =
      Content.fromParts(
        Part.fromText("describe the image"),
        Part.fromUri("gs://cloud-samples-data/generative-ai/image/scones.jpg", "image/jpeg"));

將組合後的提示詞提供給模型：

    GenerateContentResponse response =
      client.models.generateContent("gemini-2.5-flash", content, null);

如需完整實作，請參閱
[GenerateContentWithImageInput.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContentWithImageInput.java).

### JavaScript

    const filePart = {file_data: {file_uri: "gs://sararob_imagegeneration_test/kitten.jpeg", mime_type: "image/jpeg"}};
    const textPart = {text: 'What is this picture about?'};
    const contents = [{role: 'user', parts: [textPart, filePart]}];
    const response = await ai.models.generateContentStream({
      model: 'gemini-2.5-flash-exp',
      contents: contents,
    });
    let i = 0;
    for await (const chunk of response) {
      const text = chunk.text;
      if (text) {
        console.debug(text);
      }
    }

### Go

**圖片**

    package main

    import (
      "context"
      "encoding/json"
      "flag"
      "fmt"
      "log"

      "google.golang.org/genai"
    )

    config := &genai.GenerateContentConfig{}
    config.ResponseModalities = []string{"IMAGE", "TEXT"}
    // Call the GenerateContent method.
    result, err := client.Models.GenerateContent(ctx, *model, genai.Text("Generate a story about a cute baby turtle in a 3d digital art style. For each scene, generate an image."), config)
    if err != nil {
      log.Fatal(err)
    }

**影片與音訊**

    package multimodalvideoaudio

    import (
      "context"
      "errors"
      "fmt"
      "io"
      "mime"
      "path/filepath"

      "cloud.google.com/go/vertexai/genai"
    )

    part := genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_FileData{
      MIMEType: mime.TypeByExtension(filepath.Ext("pixel8.mp4")),
      FileURI:  "gs://cloud-samples-data/generative-ai/video/pixel8.mp4",
    }

    res, err := model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContent(ctx, part, genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text(`
        Provide a description of the video.
        The description should also contain anything important which people say in the video.
    `))

### 文字生成

文字生成是模型根據給定的提示詞，產生近似人類書寫內容的過程。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的實作。

#### 同步生成

**之前**

### Python

    response = model.generate_content(
      "Why is sky blue?",
      generation_config=generative_models.GenerationConfig(temperature=0),
    )
    assert response.text

### Java

    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html;
    GenerativeModel model = new GenerativeModel("gemini-2.5-flash", vertexAi);
    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html response = model.generateContent("How are you?");

### JavaScript

Vertex AI SDK 與 Google Gen AI SDK 對 JavaScript 都僅支援非同步文字生成。

### Go

    gemini := client.GenerativeModel(modelName)
    prompt := genai.Text(
      "What's a good name for a flower shop that specializes in selling bouquets of dried flowers?")

    resp, err := gemini.GenerateContent(ctx, prompt)

**之後**

### Python

    response = client.models.generate_content(
      model='gemini-2.5-flash', contents='Why is the sky blue?'
    )
    print(response.text)

### Java

匯入 `GenerateContentResponse` 模組：

    import com.google.genai.types.GenerateContentResponse;

使用 `generateContent` 產生文字：

    GenerateContentResponse response =
      client.models.generateContent("gemini-2.5-flash", "What is your name?", null);

如需完整實作，請參閱
[GenerateContent.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContent.java).

### JavaScript

Vertex AI SDK 與 Google Gen AI SDK 對 JavaScript 都僅支援非同步文字生成。

### Go

    var config *genai.GenerateContentConfig = &genai.GenerateContentConfig{Temperature: genai.Ptr[float32](0)}
    // Call the GenerateContent method.
    result, err := client.Models.GenerateContent(ctx, *model, genai.Text("What is your name?"), config)

#### 非同步生成

**之前**

### Python

    response = await model.generate_content_async(
      "Why is sky blue?",
      generation_config=generative_models.GenerationConfig(temperature=0),
    )

### Java

    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html;

    GenerativeModel model = new GenerativeModel("gemini-2.5-flash", vertexAi);
    ApiFuture<GenerateContentResponse> future = model.generateContentAsync("How are you?");
    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html response = future.get();

### JavaScript

    const {VertexAI} = require('https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/overview.html');

    // Initialize Vertex with your Cloud project and location
    const vertexAI = new https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({project: projectId, location: location});

    // Instantiate the model
    const generativeModel = vertexAI.https://docs.cloud.google.com/nodejs/docs/reference/vertexai/latest/vertexai/vertexai.html({
      model: model,
    });

    const request = {
      contents: [
        {
          role: 'user',
          parts: [
            {
              text: 'Write a story about a magic backpack.',
            },
          ],
        },
      ],
    };

    console.log(JSON.stringify(request));
    const result = await generativeModel.generateContent(request);
    console.log(result.response.text);

### Go

不適用：Go 不透過非同步操作來管理並行工作。

**之後**

### Python

    response = await client.aio.models.generate_content(
      model='gemini-2.5-flash', contents='Tell me a story in 300 words.'
    )

    print(response.text)

### Java

匯入 `GenerateContentResponse` 模組：

    import com.google.genai.types.GenerateContentResponse;

以非同步方式產生文字：

    CompletableFuture<GenerateContentResponse> responseFuture =
      client.async.models.generateContent(
        "gemini-2.5-flash", "Introduce Google AI Studio.", null);

    responseFuture
      .thenAccept(
        response -> {
          System.out.println("Async response: " + response.text());
        })
      .join();

如需完整實作，請參閱
[GenerateContentAsync.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContentAsync.java).

### JavaScript

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });

    const response = await ai.models.generateContent({
      model: 'gemini-2.5-flash',
      contents: 'why is the sky blue?',
    });

    console.debug(response.text);

### Go

不適用：Go 不透過非同步操作來管理並行工作。

#### 串流

**之前**

### Python

**同步串流**

    stream = model.generate_content(
      "Why is sky blue?",
      stream=True,
      generation_config=generative_models.GenerationConfig(temperature=0),
    )
    for chunk in stream:
      assert (
        chunk.text
        or chunk.candidates[0].finish_reason
        is generative_models.FinishReason.STOP
      )

**非同步串流**

    async_stream = await model.generate_content_async(
      "Why is sky blue?",
      stream=True,
      generation_config=generative_models.GenerationConfig(temperature=0),
    )
    async for chunk in async_stream:
      assert (
        chunk.text
        or chunk.candidates[0].finish_reason
        is generative_models.FinishReason.STOP
      )

### Java

    import com.google.cloud.vertexai.generativeai.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.ResponseStream.html;
    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html;

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html model = new https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html("gemini-2.5-flash", vertexAi);
    ResponseStream<GenerateContentResponse> responseStream = model.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html#com_google_cloud_vertexai_generativeai_GenerativeModel_generateContentStream_com_google_cloud_vertexai_api_Content_("How are you?");

### JavaScript

    // Initialize Vertex with your Cloud project and location
    const vertexAI = new VertexAI({project: projectId, location: location});

    // Instantiate the model
    const generativeModel = vertexAI.getGenerativeModel({
      model: model,
    });

    const request = {
      contents: [{role: 'user', parts: [{text: 'What is Node.js?'}]}],
    };

    console.log('Prompt:');
    console.log(request.contents[0].parts[0].text);
    console.log('Streaming Response Text:');

    // Create the response stream
    const responseStream = await generativeModel.generateContentStream(request);

    // Log the text response as it streams
    for await (const item of responseStream.stream) {
      process.stdout.write(item.candidates[0].content.parts[0].text);
    }

### Go

    package streamtextbasic

    import (
      "context"
      "errors"
      "fmt"
      "io"

      "cloud.google.com/go/vertexai/genai"
      "google.golang.org/api/iterator"
    )

    model := client.GenerativeModel(modelName)

    iter := model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContentStream(
      ctx,
      genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text("Write a story about a magic backpack."),
    )
    for {
      resp, err := iter.Next()
      fmt.Fprint(w, "generated response: ")
      for _, c := range resp.Candidates {
        for _, p := range c.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Content.Parts {
          fmt.Fprintf(w, "%s ", p)
        }
      }
    }

**之後**

### Python

**同步串流**

    for chunk in client.models.generate_content_stream(
      model='gemini-2.5-flash', contents='Tell me a story in 300 words.'
    ):
      print(chunk.text, end='')

**非同步串流**

    async for chunk in await client.aio.models.generate_content_stream(
      model='gemini-2.5-flash', contents='Tell me a story in 300 words.'
    ):
      print(chunk.text, end='')

### Java

匯入 `ResponseStream` 與 `GenerateContentResponse` 模組：

    import com.google.genai.ResponseStream;
    import com.google.genai.types.GenerateContentResponse;

向模型提供提示詞，並串流傳回結果：

    ResponseStream<GenerateContentResponse> responseStream =
      client.models.generateContentStream(
        "gemini-2.5-flash", "Tell me a story in 300 words.", null);

    System.out.println("Streaming response: ");
    for (GenerateContentResponse res : responseStream) {
      System.out.print(res.text());
    }

如需完整實作，請參閱
[GenerateContentAsync.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContentStream.java).

### JavaScript

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });

    const response = await ai.models.generateContentStream({
      model: 'gemini-2.5-flash-exp',
      contents:
        'Generate a story about a cute baby turtle in a 3d digital art style. For each scene, generate an image.',
      config: {
        responseModalities: [Modality.IMAGE, Modality.TEXT],
      },
    });

    let i = 0;
    for await (const chunk of response) {
      const text = chunk.text;
      const data = chunk.data;
      if (text) {
        console.debug(text);
      } else if (data) {
        const fileName = `generate_content_streaming_image_${i++}.png`;
        console.debug(`Writing response image to file: ${fileName}.`);
        fs.writeFileSync(fileName, data);
      }
    }

### Go

    client, err := genai.NewClient(ctx, nil)
    var config *genai.GenerateContentConfig = &genai.GenerateContentConfig{SystemInstruction: &genai.Content{Parts: []*genai.Part{&genai.Part{Text: "You are a story writer."}}}}
    // Call the GenerateContent method.
    for result, err := range client.Models.GenerateContentStream(ctx, *model, genai.Text("Tell me a story in 300 words."), config) {
      if err != nil {
        log.Fatal(err)
      }
      fmt.Print(result.Text())
    }

### 圖片生成

圖片生成是模型根據文字說明或其他輸入模態建立圖片的過程。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的實作。

**之前**

### Python

    model = ImageGenerationModel.from_pretrained("imagegeneration@002")
    response = model.generate_images(
        prompt="Astronaut riding a horse",
        # Optional:
        number_of_images=1,
        seed=0,
    )
    response[0].show()
    response[0].save("image1.png")

### Java

Java 版 Vertex AI SDK 不支援圖片生成，但 Google Gen AI SDK 支援。

### JavaScript

JavaScript 版 Vertex AI SDK 不支援圖片生成，但 Google Gen AI SDK 支援。

### Go

Go 版 Vertex AI SDK 不支援圖片生成，但 Google Gen AI SDK 支援。

**之後**

### Python

    from google.genai import types

    # Generate Image
    response1 = client.models.generate_images(
        model='imagen-3.0-generate-002',
        prompt='An umbrella in the foreground, and a rainy night sky in the background',
        config=types.GenerateImagesConfig(
            number_of_images=1,
            include_rai_reason=True,
            output_mime_type='image/jpeg',
        ),
    )
    response1.generated_images[0].image.show()

### Java

    import com.google.genai.types.GenerateImagesConfig;
    import com.google.genai.types.GenerateImagesResponse;
    import com.google.genai.types.Image;

    GenerateImagesConfig generateImagesConfig =
        GenerateImagesConfig.builder()
            .numberOfImages(1)
            .outputMimeType("image/jpeg")
            .includeSafetyAttributes(true)
            .build();

    GenerateImagesResponse generatedImagesResponse =
        client.models.generateImages(
            "imagen-3.0-generate-002", "Robot holding a red skateboard", generateImagesConfig);

    Image generatedImage = generatedImagesResponse.generatedImages().get().get(0).image().get();

### JavaScript

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });
    const response = await ai.models.generateImages({
      model: 'imagen-3.0-generate-002',
      prompt: 'Robot holding a red skateboard',
      config: {
        numberOfImages: 1,
        includeRaiReason: true,
      },
    });

    console.debug(response?.generatedImages?.[0]?.image?.imageBytes);

### Go

    import (
      "encoding/json"
      "google.golang.org/genai"
    )

    fmt.Println("Generate image example.")
    response1, err := client.Models.GenerateImages(
      ctx, "imagen-3.0-generate-002",
      /*prompt=*/ "An umbrella in the foreground, and a rainy night sky in the background",
      &genai.GenerateImagesConfig{
        IncludeRAIReason:        true,
        IncludeSafetyAttributes: true,
        OutputMIMEType:          "image/jpeg",
      },
    )

### 受控生成

受控生成是指引導模型輸出遵循特定限制、格式、風格或屬性的過程，而非產生自由形式的文字。請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的實作。

**之前**

### Python

    _RESPONSE_SCHEMA_STRUCT = {
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
            },
        },
        "required": ["location"],
    }

    response = model.generate_content(
        contents="Why is sky blue? Respond in JSON Format.",
        generation_config=generative_models.GenerationConfig(
            ...
            response_schema=_RESPONSE_SCHEMA_STRUCT,
        ),
    )

### Java

    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Schema.html;
    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Type.html;
    import com.google.cloud.vertexai.generativeai.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.ContentMaker.html;
    import com.google.cloud.vertexai.generativeai.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.PartMaker.html;

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerationConfig.html generationConfig = https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerationConfig.html.newBuilder()
      .https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerationConfig.Builder.html#com_google_cloud_vertexai_api_GenerationConfig_Builder_setResponseMimeType_java_lang_String_("application/json")
      .https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerationConfig.Builder.html#com_google_cloud_vertexai_api_GenerationConfig_Builder_setResponseSchema_com_google_cloud_vertexai_api_Schema_(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Schema.html.newBuilder()
        .setType(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Type.html.ARRAY)
        .https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Schema.Builder.html#com_google_cloud_vertexai_api_Schema_Builder_setItems_com_google_cloud_vertexai_api_Schema_(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Schema.html.newBuilder()
          .setType(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Type.html.OBJECT)
          .https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Schema.Builder.html#com_google_cloud_vertexai_api_Schema_Builder_putProperties_java_lang_String_com_google_cloud_vertexai_api_Schema_("object", https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Schema.html.newBuilder().setType(https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.Type.html.STRING).build())
          .build())
        .build())
      .build();

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html model = new https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html(modelName, vertexAI)
      .withGenerationConfig(generationConfig);

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html response = model.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.generativeai.GenerativeModel.html#com_google_cloud_vertexai_generativeai_GenerativeModel_generateContent_com_google_cloud_vertexai_api_Content_(
      ContentMaker.fromMultiModalData(
        PartMaker.fromMimeTypeAndData("image/jpeg",
          "gs://cloud-samples-data/generative-ai/image/office-desk.jpeg"),
        PartMaker.fromMimeTypeAndData("image/jpeg",
          "gs://cloud-samples-data/generative-ai/image/gardening-tools.jpeg"),
        "Generate a list of objects in the images."
      )
    );

### JavaScript

    // Initialize Vertex with your Cloud project and location
    const vertex_ai = new VertexAI({project: project, location: location});

    // Instantiate the model
    const responseSchema = {
      type: 'ARRAY',
      items: {
        type: 'OBJECT',
        properties: {
          'recipeName': {
            type: 'STRING',
            description: 'Name of the recipe',
            nullable: false,
          },
        },
        required: ['recipeName'],
      },
    };

    const generativeModel = vertex_ai.getGenerativeModel({
        model: 'gemini-2.5-flash',
        generationConfig: {
          responseSchema: responseSchema,
          responseMimeType: 'application/json',
        }
      });

    async function generateContentControlledOutput() {

      const req = {
        contents: [{role: 'user', parts: [{text: 'list 3 popular cookie recipe'}]}],
      };

      const resp = await generativeModel.generateContent(req);

      console.log('aggregated response: ', JSON.stringify(resp.response));
    };

    generateContentControlledOutput();

### Go

    import (
      "context"
      "cloud.google.com/go/vertexai/genai"
    )

    model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerationConfig.ResponseMIMEType = "application/json"

    // Build an OpenAPI schema, in memory
    model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerationConfig.ResponseSchema = &genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Schema{
      Type: genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_TypeUnspecified_TypeString_TypeNumber_TypeInteger_TypeBoolean_TypeArray_TypeObject,
      Items: &genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Schema{
        Type: genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_TypeUnspecified_TypeString_TypeNumber_TypeInteger_TypeBoolean_TypeArray_TypeObject,
        Items: &genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Schema{
          Type: genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_TypeUnspecified_TypeString_TypeNumber_TypeInteger_TypeBoolean_TypeArray_TypeObject,
          Properties: map[string]*genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Schema{
            "object": {
              Type: genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_TypeUnspecified_TypeString_TypeNumber_TypeInteger_TypeBoolean_TypeArray_TypeObject,
            },
          },
        },
      },
    }

    img1 := genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_FileData{
      MIMEType: "image/jpeg",
      FileURI:  "gs://cloud-samples-data/generative-ai/image/office-desk.jpeg",
    }

    img2 := genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_FileData{
      MIMEType: "image/jpeg",
      FileURI:  "gs://cloud-samples-data/generative-ai/image/gardening-tools.jpeg",
    }

    prompt := "Generate a list of objects in the images."

    res, err := model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContent(ctx, img1, img2, genai.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_Text(prompt))

**之後**

### Python

    response_schema = {
      "type": "ARRAY",
      "items": {
        "type": "OBJECT",
        "properties": {
          "recipe_name": {"type": "STRING"},
          "ingredients": {"type": "ARRAY", "items": {"type": "STRING"}},
        },
        "required": ["recipe_name", "ingredients"],
      },
    }

    prompt = """
      List a few popular cookie recipes.
    """

    response = client.models.generate_content(
      model="gemini-2.5-flash",
      contents=prompt,
      config={
        "response_mime_type": "application/json",
        "response_schema": response_schema,
      },
    )

### Java

匯入 `Schema` 與 `Type` 模組：

    import com.google.genai.types.Schema;
    import com.google.genai.types.Type;

建立回應結構定義：

    Schema schema =
      Schema.builder()
        .type(Type.Known.ARRAY)
        .items(
          Schema.builder()
            .type(Type.Known.OBJECT)
            .properties(
              ImmutableMap.of(
                "recipe_name",
                Schema.builder().type(Type.Known.STRING).build(),
                "ingredients",
                Schema.builder()
                  .type(Type.Known.ARRAY)
                  .items(Schema.builder().type(Type.Known.STRING))
                  .build()))
            .required("recipe_name", "ingredients"))
        .build();

將結構定義加入內容設定：

    GenerateContentConfig config =
      GenerateContentConfig.builder()
        .responseMimeType("application/json")
        .candidateCount(1)
        .responseSchema(schema)
        .build();

使用該設定產生回應：

    GenerateContentResponse response =
    client.models.generateContent(
        "gemini-2.5-flash", "List a few popular cookie recipes.", config);

如需完整實作，請參閱
[GenerateContentWithResponseSchema.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/GenerateContentWithResponseSchema.java).

### JavaScript

    const ai = new GoogleGenAI({
      vertexai: true,
      project: GOOGLE_CLOUD_PROJECT,
      location: GOOGLE_CLOUD_LOCATION,
    });

    const response = await ai.models.generateContent({
      model: 'gemini-2.5-flash',
      contents: 'List 3 popular cookie recipes.',
      config: {
        responseMimeType: 'application/json',
        responseSchema: {
          type: Type.ARRAY,
          items: {
            type: Type.OBJECT,
            properties: {
              'recipeName': {
                type: Type.STRING,
                description: 'Name of the recipe',
                nullable: false,
              },
            },
            required: ['recipeName'],
          },
        },
      },
    });

    console.debug(response.text);

### Go

    import (
      "context"
      "encoding/json"

      genai "google.golang.org/genai"
    )

    cacheContents := []*genai.Content{
      {
        Parts: []*genai.Part{
          {FileData: &genai.FileData{
            FileURI:  "gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf",
            MIMEType: "application/pdf",
          }},
          {FileData: &genai.FileData{
            FileURI:  "gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf",
            MIMEType: "application/pdf",
          }},
        },
        Role: "user",
      },
    }

    config := &genai.CreateCachedContentConfig{
      Contents: cacheContents,
      SystemInstruction: &genai.Content{
        Parts: []*genai.Part{
          {Text: systemInstruction},
        },
      },
      DisplayName: "example-cache",
      TTL:         "86400s",
    }

    res, err := client.Caches.Create(ctx, modelName, config)
    if err != nil {
      return "", fmt.Errorf("failed to create content cache: %w", err)
    }

    cachedContent, err := json.MarshalIndent(res, "", "  ")
    if err != nil {
      return "", fmt.Errorf("failed to marshal cache info: %w", err)
    }

### 計算 token

token 是模型處理、分析與生成的文字基本單位（字母、單字、片語）。若要計算或運算回應中的 token，請以下列使用 Google Gen AI SDK 的程式碼，替換 Vertex AI SDK 的實作。

**之前**

### Python

    content = ["Why is sky blue?", "Explain it like I'm 5."]

    response = model.count_tokens(content)

### Java

    import com.google.cloud.vertexai.api.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.CountTokensResponse.html;

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.CountTokensResponse.html response = model.countTokens(textPrompt);

    int promptTokenCount = response.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.CountTokensResponse.html#com_google_cloud_vertexai_api_CountTokensResponse_getTotalTokens__();
    int promptCharCount = response.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.CountTokensResponse.html#com_google_cloud_vertexai_api_CountTokensResponse_getTotalBillableCharacters__();

    https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html contentResponse = model.generateContent(textPrompt);

    int tokenCount = contentResponse.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html#com_google_cloud_vertexai_api_GenerateContentResponse_getUsageMetadata__().getPromptTokenCount();
    int candidateTokenCount = contentResponse.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html#com_google_cloud_vertexai_api_GenerateContentResponse_getUsageMetadata__().getCandidatesTokenCount();
    int totalTokenCount = contentResponse.https://docs.cloud.google.com/java/docs/reference/google-cloud-vertexai/latest/com.google.cloud.vertexai.api.GenerateContentResponse.html#com_google_cloud_vertexai_api_GenerateContentResponse_getUsageMetadata__().getTotalTokenCount();

### JavaScript

    const request = {
        contents: [{role: 'user', parts: [{text: 'How are you doing today?'}]}],
      };
    const response = await generativeModel.countTokens(request);
    console.log('count tokens response: ', JSON.stringify(response));

### Go

    package tokencount

    import (
      "context"
      "fmt"
      "cloud.google.com/go/vertexai/genai"
    )

    resp, err := model.CountTokens(ctx, prompt)

    fmt.Fprintf(w, "Number of tokens for the prompt: %d\n", resp.TotalTokens)

    resp2, err := model.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_GenerativeModel_GenerateContent(ctx, prompt)

    fmt.Fprintf(w, "Number of tokens for the prompt: %d\n", resp2.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_UsageMetadata.PromptTokenCount)
    fmt.Fprintf(w, "Number of tokens for the candidates: %d\n", resp2.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_UsageMetadata.CandidatesTokenCount)
    fmt.Fprintf(w, "Total number of tokens: %d\n", resp2.https://docs.cloud.google.com/go/docs/reference/cloud.google.com/go/vertexai/latest/genai.html#cloud_google_com_go_vertexai_genai_UsageMetadata.TotalTokenCount)

**之後**

### Python

**計算 token**

    response = client.models.count_tokens(
        model='gemini-2.5-flash',
        contents='why is the sky blue?',
    )
    print(response)

**運算 token**

    response = client.models.compute_tokens(
        model='gemini-2.5-flash',
        contents='why is the sky blue?',
    )
    print(response)

### Java

匯入 `CountTokensResponse` 與 `ComputeTokensResponse` 模組：

    import com.google.genai.types.CountTokensResponse;
    import com.google.genai.types.ComputeTokensResponse;

使用 `countTokens` 計算提示詞所使用的 token 數量：

    CountTokensResponse response =
      client.models.countTokens("gemini-2.5-flash", "What is your name?", null);

使用 `computeTokens`，以更精細的方式分析提示詞如何被切分為 token：

    ComputeTokensResponse response =
      client.models.computeTokens("gemini-2.5-flash", "What is your name?", null);

如需完整實作，請參閱
[CountTokens.java](https://github.com/googleapis/java-genai/blob/main/examples/src/main/java/com/google/genai/examples/CountTokens.java).

### JavaScript

    const response = await ai.models.countTokens({
      model: 'gemini-2.5-flash',
      contents: 'The quick brown fox jumps over the lazy dog.',
    });

### Go

    import (
      "context"
      "flag"
      "fmt"
      "log"

      "google.golang.org/genai"
    )

    client, err := genai.NewClient(ctx, &genai.ClientConfig{Backend: genai.BackendVertexAI})

    fmt.Println("Count tokens example.")
    countTokensResult, err := client.Models.CountTokens(ctx, *model, genai.Text("What is your name?"), nil)

    fmt.Println(countTokensResult.TotalTokens)
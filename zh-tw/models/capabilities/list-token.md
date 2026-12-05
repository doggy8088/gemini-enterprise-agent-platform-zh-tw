---
title: "列出 token"
original_title: "List Tokens"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/list-token"
lastmod: "2026-12-04T15:58:50+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本頁說明如何使用 Google Gen AI SDK 列出提示詞的 tokens 及其 token ID，以及如何取得提示詞的 token 總數。

## token 與 token 列舉及計數的重要性

生成式 AI 模型會將提示詞中的文字與其他資料拆解為稱為 tokens 的單位來處理。資料轉換為 tokens 的方式取決於所使用的 tokenizer。一個 token 可以是字元、單字或片語。

每個模型在提示詞與回應中可處理的 tokens 都有數量上限。瞭解提示詞的 token 數量，就能知道自己是否已超出這個上限。

列舉 tokens 會傳回提示詞被拆解成的 tokens 清單。每個列出的 token 都會對應一個 token ID，有助於您進行疑難排解並分析模型行為。

## 支援的模型

下表列出支援 token 列舉與 token 計數的模型：

#### 點按以展開支援的模型

- [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt) preview
- [Gemini Omni Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-flash-preview.md.txt) preview
- [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-2-flash.md.txt)
- [Gemini Omni 1.1 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/omni-1-1-flash.md.txt) preview
- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt#cyber)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon Cyber Permissive](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt#cyber)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash Cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash-cyber.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3.1 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-pro.md.txt) preview
- [Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [Gemini 3.1 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite.md.txt)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview
- [Gemini 2.5 Pro](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-pro.md.txt)
- [Gemini 2.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-lite.md.txt)
- [Gemini 2.5 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)
- [Gemini 2.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash.md.txt)

## 取得提示詞的 token 與 token ID 清單

下列程式碼範例說明如何取得提示詞的 token 與 token ID 清單。提示詞只能包含文字，不支援多模態提示詞。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))
    response = client.models.compute_tokens(
        model="gemini-3.8-flash",
        contents="What's the longest word in the English language?",
    )

    print(response)
    # Example output:
    # tokens_info=[TokensInfo(
    #    role='user',
    #    token_ids=[1841, 235303, 235256, 573, 32514, 2204, 575, 573, 4645, 5255, 235336],
    #    tokens=[b'What', b"'", b's', b' the', b' longest', b' word', b' in', b' the', b' English', b' language', b'?']
    #  )]

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如要瞭解詳情，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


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
    	"encoding/json"
    	"fmt"
    	"io"

    	genai "google.golang.org/genai"
    )

    // computeWithTxt shows how to compute tokens with text input.
    func computeWithTxt(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	contents := []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: "What's the longest word in the English language?"},
    		},
    			Role: genai.RoleUser},
    	}

    	resp, err := client.Models.ComputeTokens(ctx, modelName, contents, nil)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	type tokenInfoDisplay struct {
    		IDs    []int64  `json:"token_ids"`
    		Tokens []string `json:"tokens"`
    	}
    	// See the documentation: https://pkg.go.dev/google.golang.org/genai#ComputeTokensResponse
    	for _, instance := range resp.TokensInfo {
    		display := tokenInfoDisplay{
    			IDs:    instance.TokenIDs,
    			Tokens: make([]string, len(instance.Tokens)),
    		}
    		for i, t := range instance.Tokens {
    			display.Tokens[i] = string(t)
    		}

    		data, err := json.MarshalIndent(display, "", "  ")
    		if err != nil {
    			return fmt.Errorf("failed to marshal token info: %w", err)
    		}
    		fmt.Fprintln(w, string(data))
    	}

    	// Example response:
    	// {
    	// 	"ids": [
    	// 		1841,
    	// 		235303,
    	// 		235256,
    	//    ...
    	// 	],
    	// 	"values": [
    	// 		"What",
    	// 		"'",
    	// 		"s",
    	//    ...
    	// 	]
    	// }

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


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

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function countTokens(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
        httpOptions: {apiVersion: 'v1'},
      });

      const response = await client.models.computeTokens({
        model: 'gemini-3.8-flash',
        contents: "What's the longest word in the English language?",
      });

      console.log(response);

      return response.tokensInfo;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如要瞭解詳情，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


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
    import com.google.genai.types.ComputeTokensResponse;
    import com.google.genai.types.HttpOptions;
    import com.google.genai.types.TokensInfo;
    import java.nio.charset.StandardCharsets;
    import java.util.List;
    import java.util.Optional;

    public class CountTokensComputeWithText {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        computeTokens(modelId);
      }

      // Computes tokens with text input
      public static Optional<List<TokensInfo>> computeTokens(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          ComputeTokensResponse response = client.models.computeTokens(
                  modelId, "What's the longest word in the English language?", null);

          // Print TokensInfo
          response.tokensInfo().ifPresent(tokensInfoList -> {
            for (TokensInfo info : tokensInfoList) {
              info.role().ifPresent(role -> System.out.println("role: " + role));
              info.tokenIds().ifPresent(tokenIds -> System.out.println("tokenIds: " + tokenIds));
              // print tokens input as strings since they are in a form of byte array
              System.out.println("tokens: ");
              info.tokens().ifPresent(tokens ->
                  tokens.forEach(token ->
                      System.out.println(new String(token, StandardCharsets.UTF_8))
                  )
              );
            }
          });
          // Example response.tokensInfo()
          // role: user
          // tokenIds: [1841, 235303, 235256, 573, 32514, 2204, 575, 573, 4645, 5255, 235336]
          // tokens:
          // What
          // '
          // s
          // the
          return response.tokensInfo();
        }
      }
    }

<br />

## 取得提示詞的 token 數量

下列程式碼範例說明如何取得提示詞的 token 數量。純文字與多模態提示詞皆支援。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google import genai
    from google.genai.types import HttpOptions

    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    prompt = "Why is the sky blue?"

    # Send text to Gemini
    response = client.models.generate_content(model="gemini-3.8-flash", contents=prompt)

    # Prompt and response tokens count
    print(response.usage_metadata)

    # Example output:
    #  cached_content_token_count=None
    #  candidates_token_count=311
    #  prompt_token_count=6
    #  total_token_count=317

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如要瞭解詳情，請參閱
[SDK 參考文件](https://pkg.go.dev/google.golang.org/genai).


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
    	"encoding/json"
    	"fmt"
    	"io"

    	genai "google.golang.org/genai"
    )

    // generateTextAndCount shows how to generate text and obtain token count metadata from the model response.
    func generateTextAndCount(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-3.8-flash"
    	contents := []*genai.Content{
    		{Parts: []*genai.Part{
    			{Text: "Why is the sky blue?"},
    		},
    			Role: genai.RoleUser},
    	}

    	resp, err := client.Models.GenerateContent(ctx, modelName, contents, nil)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	usage, err := json.MarshalIndent(resp.UsageMetadata, "", "  ")
    	if err != nil {
    		return fmt.Errorf("failed to convert usage metadata to JSON: %w", err)
    	}
    	fmt.Fprintln(w, string(usage))

    	// Example response:
    	// {
    	// 	 "candidatesTokenCount": 339,
    	// 	 "promptTokenCount": 6,
    	// 	 "totalTokenCount": 345
    	// }

    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/js-genai/).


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

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION || 'global';

    async function countTokens(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
        httpOptions: {apiVersion: 'v1'},
      });

      const response = await client.models.generateContent({
        model: 'gemini-3.8-flash',
        contents: 'Why is the sky blue?',
      });

      console.log(response.usageMetadata);

      return response.usageMetadata;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview).


如要瞭解詳情，請參閱
[SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai).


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
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.GenerateContentResponseUsageMetadata;
    import com.google.genai.types.HttpOptions;
    import java.util.Optional;

    public class CountTokensResponseWithText {

      public static void main(String[] args) {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash";
        countTokens(modelId);
      }

      // Generates content response usage metadata that contains prompt and response token counts
      public static Optional<GenerateContentResponseUsageMetadata> countTokens(String modelId) {
        // Initialize client that will be used to send requests. This client only needs to be created
        // once, and can be reused for multiple requests.
        try (Client client =
            Client.builder()
                .location("global")
                .vertexAI(true)
                .httpOptions(HttpOptions.builder().apiVersion("v1").build())
                .build()) {

          GenerateContentResponse response =
                  client.models.generateContent(modelId, "Why is the sky blue?", null);

          response.usageMetadata().ifPresent(System.out::println);
          // Example response:
          // GenerateContentResponseUsageMetadata{cacheTokensDetails=Optional.empty,
          // cachedContentTokenCount=Optional.empty, candidatesTokenCount=Optional[569],
          // candidatesTokensDetails=Optional[[ModalityTokenCount{modality=Optional[TEXT],
          // tokenCount=Optional[569]}]], promptTokenCount=Optional[6],
          // promptTokensDetails=Optional[[ModalityTokenCount{modality=Optional[TEXT],
          // tokenCount=Optional[6]}]], thoughtsTokenCount=Optional[1132],
          // toolUsePromptTokenCount=Optional.empty, toolUsePromptTokensDetails=Optional.empty,
          // totalTokenCount=Optional[1707], trafficType=Optional[ON_DEMAND]}
          return response.usageMetadata();
        }
      }
    }

## 在本機計算 token 數量

對於大型提示詞，使用 Count Tokens API 計算 tokens 可能相當耗費記憶體。Google Gen AI SDK 也支援在本機計算 token 數量，以簡化這類作業。

若只要計算 tokens 數量，請使用 `count_tokens`：

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google.genai.local_tokenizer import LocalTokenizer

    tokenizer = LocalTokenizer(model_name="gemini-3.5-flash")
    response = tokenizer.count_tokens("What's the highest mountain in Africa?")
    print(response)
    # Example output:
    #   total_tokens=10

若要計算 tokens 並取得其 token ID，請改用 `compute_tokens`：

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如要瞭解詳情，請參閱
[SDK 參考文件](https://googleapis.github.io/python-genai/).


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    from google.genai.local_tokenizer import LocalTokenizer

    tokenizer = LocalTokenizer(model_name="gemini-3.5-flash")
    response = tokenizer.compute_tokens("What's the longest word in the English language?")
    print(response)
    # Example output:
    # tokens_info=[TokensInfo(
    #     role='user',
    #     token_ids=[3689, 236789, 236751, 506,
    #               27801, 3658, 528, 506, 5422, 5192, 236881],
    #     tokens=[b'What', b"'", b's', b' the', b' longest',
    #            b' word', b' in', b' the', b' English', b' language', b'?']
    #     )]
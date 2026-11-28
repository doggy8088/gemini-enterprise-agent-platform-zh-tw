---
title: "Example Store 快速入門"
original_title: "Quickstart"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/quickstart"
lastmod: "2026-11-20T00:25:30+00:00"
---

> [!WARNING]
>
> **Preview**
>
>
> This feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the
> [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

本教學課程示範如何以迭代方式建立少樣本範例，並
從 Example Store 動態擷取這些範例，以修正 LLM 的行為。
您將進行下列事項：

- 建立 Example Store 執行個體（[`ExampleStore`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/quickstart.md.txt#create_an_example_store_instance)）。

- 根據 Gemini 的回應撰寫範例，並將這些
  範例上傳至 Example Store 執行個體。

- 從 Example Store 動態擷取您的範例，引導 LLM
  朝向預期的行為。

- 清理。

## 事前準備

如要完成本教學課程示範的步驟，您必須先設定
您的專案與環境。

### 設定您的專案

1. 如果您已選取專案，請確保您在該專案上擁有 [Agent Platform User](https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform.md.txt#aiplatform.user)（`roles/aiplatform.user`）IAM 角色。

<br />

### 向 Agent Platform 進行驗證


如要在本機開發環境中使用本頁的 Python 範例，請安裝並
初始化 gcloud CLI，然後以您的使用者憑證設定應用程式預設憑證。

1.
   [安裝](https://docs.cloud.google.com/sdk/docs/install) Google Cloud CLI。

2. 如果您使用外部身分提供者（IdP），您必須先
   [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。

3.

   如果您使用本機 shell，請為您的使用者
   帳戶建立本機驗證憑證：

   ```bash
   gcloud auth application-default login
   ```

   如果您使用 Cloud Shell，則不需要進行此步驟。


   如果傳回驗證錯誤，且您使用外部身分提供者
   （IdP），請確認您已
   [以您的聯合身分登入 gcloud CLI](https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud.md.txt)。


如需詳細資訊，請參閱 Google Cloud 驗證文件中的
[Set up ADC for a local development environment](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment.md.txt)
。

### 匯入程式庫

1. 執行下列指令，安裝 Example Store 用的 Agent Platform SDK。

   ```bash
   pip install --upgrade google-cloud-aiplatform>=1.87.0
   ```
2. 使用下列程式碼範例，匯入並初始化 Example Store 用的 SDK。

   ```python
   import vertexai
   from vertexai.preview import example_stores

   vertexai.init(
     project="PROJECT_ID",
     location="LOCATION"
   )
   ```

   請替換下列項目：
   - <var translate="no">PROJECT_ID</var>：您的專案 ID。

   - <var translate="no">LOCATION</var>：您的區域。僅支援 `us-central1`。

## 建立 Example Store 執行個體

使用下列程式碼範例，建立使用
`text-embedding-005` 嵌入模型的 Example Store 執行個體。

```python
example_store = example_stores.ExampleStore.create(
    example_store_config=example_stores.ExampleStoreConfig(
        vertex_embedding_model="text-embedding-005"
    )
)
```

請注意，建立 Example Store 需要幾分鐘的時間。

如需建立或重複使用 Example Store 執行個體的詳細資訊，
請參閱 [Create an Example Store instance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/create-examplestore.md.txt)。

## 將範例上傳至 Example Store 執行個體

執行下列步驟，撰寫範例並將範例上傳至 Example Store
執行個體。每個請求最多可以上傳五個範例。

1. 定義 `get_current_weather` 函式工具。您在
   後續步驟中建立的範例，將引導模型何時叫用此函式，以及
   要傳遞哪些引數給它。

   如需範例如何改善函式呼叫
   效能與模型回應的詳細資訊，請參閱
   [Use examples to improve function calling performance](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/upload-examples.md.txt#improve-function-calling)。
   如需如何建立函式呼叫應用程式的詳細資訊，請參閱
   [Introduction to function calling](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)。

   ```python
   from google.genai import types as genai_types

   get_current_weather_func = genai_types.FunctionDeclaration(
     name="get_current_weather",
     description="Get the current weather in a given location",
     parameters={
       "type": "object",
       "properties": {
         "location": {
           "type": "string",
           "description": "The city name of the location for which to get the weather."
         }
       },
     },
   )
   ```
2. 傳送請求給 Gemini，使用
   `get_current_weather` 函式產生內容。

   請參閱 Gen AI SDK 的 [Create a client](https://googleapis.github.io/python-genai/#create-a-client)
   。

   ```python
   from google import genai

   client = genai.Client(
       http_options=genai_types.HttpOptions(api_version="v1"),
       vertexai=True,
       project="PROJECT_ID",
       location="LOCATION")

   user_content = genai_types.Content(
     role="user",
     parts=[genai_types.Part(text="What is the weather like in Boston?")],
   )
   response = client.models.generate_content(
     model="gemini-3.5-flash",
     user_content,
     config=genai_types.GenerateContentConfig(
       tools=[
         genai_types.Tool(function_declarations=[get_current_weather_func])]
     )
   )
   ```
3. 進行下列任一事項來建立並上傳範例。

   - 如果 LLM 的回應顯示預期的行為，請使用
     下列程式碼範例，根據回應撰寫範例並將其上傳
     至 Example Store。

     ```python
     function_response = genai_types.Content(
       parts=[
         genai_types.Part(
           function_response={
             "name": "get_current_weather",
             "response": {
               "location": "New York, NY", "temperature": 38,
               "description": "Partly Cloudy",
               "icon": "partly-cloudy", "humidity": 65,
               "wind": { "speed": 10, "direction": "NW" }
             }
           }
         )
       ]
     )
     final_model_response = genai_types.Content(
       role="model",
       parts=[genai_types.Part(text="The weather in NYC is 38 degrees and partly cloudy.")],
     )
     example = {
       "contents_example": {
         "contents": [user_content.to_json_dict()],
         "expected_contents": [
           {"content": response.candidates[0].content.to_json_dict()},
           {"content": function_response.to_json_dict()},
           {"content": final_model_response.to_json_dict()},
         ],
       },
       "search_key": user_content.parts[0].text,
     }
     example_store.upsert_examples(examples=[example])
     ```
   - 或者，如果回應未涵蓋您預期的所有函式或結果
     ，或您發現模型在推理上遇到困難，請使用下列
     程式碼範例撰寫回應，以修正模型行為。

     ```python
     expected_function_call = genai_types.Content(
       parts=[
         genai_types.Part(
           function_call={
             "name": "get_current_weather",
             "args": {"location": "New York, NY"}
           }
         )
       ]
     )
     function_response = genai_types.Content(
       parts=[
         genai_types.Part(
           function_response={
             "name": "get_current_weather",
             "response": {
               "location": "New York, NY", "temperature": 38,
               "description": "Partly Cloudy",
               "icon": "partly-cloudy", "humidity": 65,
               "wind": { "speed": 10, "direction": "NW" }
             }
           }
         )
       ]
     )
     final_model_response = genai_types.Content(
       role="model",
       parts=[genai_types.Part(text="The weather in NYC is 38 degrees and partly cloudy.")],
     )
     example = {
       "contents_example": {
         "contents": [user_content.to_json_dict()],
         "expected_contents": [
           {"content": expected_function_call.to_json_dict()},
           {"content": function_response.to_json_dict()},
           {"content": final_model_response.to_json_dict()},
         ],
       },
       "search_key": user_content.parts[0].text,
     }
     example_store.upsert_examples(examples=[example])
     ```
4. 視需要重複步驟 2 和 3，撰寫並上傳多個範例。
   如果模型顯示非預期行為，或
   已上傳的範例未涵蓋您預期的所有函式、結果或推理，您可以上傳更多範例。如需何時需要上傳更多
   範例的詳細資訊，請參閱 [Upload examples](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/upload-examples.md.txt)。

## 使用 Gemini 擷取並使用範例

根據範例與
您的提示詞的相似度搜尋範例。接著您可以將這些範例納入您的提示詞中，
引導 LLM 朝向預期的行為。

### 定義用來排版範例的輔助函式

使用下列程式碼範例，定義 `ExampleStorePrompt` 類別與輔助
函式，讓您搜尋並擷取範例。

````python
import abc
import jinja2
import json

from google.protobuf import json_format
# --BOILERPLATE CODE FOR FORMATTING--

EXAMPLES_PREAMBLE = """<EXAMPLES>
The following are examples of user queries and model responses using the available python libraries.

Begin few-shot
"""

EXAMPLES_POSTAMBLE = """
End few-shot

Now, try to follow these examples and complete the following conversation:
</EXAMPLES>
"""

EXAMPLE_PREAMBLE = "EXAMPLE"

TEMPLATE = """
"""

class ExampleStorePrompt:

    def __init__(
          self, template = TEMPLATE, example_preamble = EXAMPLE_PREAMBLE,
          examples_preamble = EXAMPLES_PREAMBLE,
          examples_postamble = EXAMPLES_POSTAMBLE):

        self.template = jinja2.Template(template)
        self.example_preamble = example_preamble
        self.examples_preamble = examples_preamble
        self.examples_postamble = examples_postamble

    @abc.abstractmethod
    def process_function_response(self, function_response):
        return json.dumps(function_response)

    @abc.abstractmethod
    def process_function_call(self, function_call):
        args_list = []
        for key, value in function_call.get("args", []).items():
            if isinstance(value, str):
                # Wrap strings in quotes.
                value = f'"{value}"'
            if isinstance(value, list):
                value = ', '.join(
                    f'"{item}"' if isinstance(item, str)
                    else str(item) for item in value)
                value = f"[{value}]"
            if isinstance(value, dict):
                value = json.dumps(value)
            args_list.append(f'{key}={value}')
        args = ", ".join(args_list)
        return f"```\n{function_call.get('name')}({args})\n```"

    @abc.abstractmethod
    def process_part(self, part):
        if "function_call" in part:
            return self.process_function_call(part["function_call"])
        if "text" in part:
            return part.get("text")
        if "function_response" in part:
            return self.process_function_response(part["function_response"])

    @abc.abstractmethod
    def process_content(self, content):
        response = []
        for part in content.get("parts", []):
            response.append(self.process_part(part))
        return [content.get("role"), response]

    @abc.abstractmethod
    def example_formatter(self, example: dict):
        response = []
        for content in example.get("contents", []):
            response.append(self.process_content(content))
        for content in example.get("expected_contents", []):
            content = content.get("content", {})
            response.append(self.process_content(content))
        return response

    def get_prompt(self, examples: list):
        if not examples:
          return ""
        examples = [self.example_formatter(example) for example in examples]
        return self.template.render(
            examples=examples,
            example_preamble=self.example_preamble,
            examples_preamble=self.examples_preamble,
            examples_postamble=self.examples_postamble
        )
````

### 搜尋相關範例

使用下列程式碼範例，搜尋與
正在與 LLM 進行的對話相關的範例。接著您可以使用
[輔助函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/quickstart.md.txt#helper-functions)將這些範例納入您的提示詞。

```python
query = "what's the fastest way to get to disney from lax"

# Search for relevant examples.
examples = example_store.search_examples(
  {"stored_contents_example_key": query}, top_k=3)

prompt = ExampleStorePrompt().get_prompt(examples.get("results", []))

model_response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="How do I get to LAX?",
    config=genai_types.GenerateContentConfig(
      system_instruction=prompt,
      tools=[
        genai_types.Tool(function_declarations=[get_current_weather_func])]
  )
)
```

## 以迭代方式改善回應品質

如要使用少樣本範例改善 Gemini 的回應模式，
請重複下列各節的步驟：

1. [撰寫範例並將範例上傳至 Example Store 執行個體。](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/quickstart.md.txt#author)

2. [使用 Gemini 擷取並使用範例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/quickstart.md.txt#retrieve)

## 清理

如要清理此專案中使用的所有資源，您可以
[刪除 Google Cloud 專案](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#shutting_down_projects)
，也就是您用於快速入門的專案。

否則，您可以依下列方式刪除在本教學課程中建立的個別資源
：

1. 使用下列程式碼範例，刪除 Example Store 執行個體。

   ```python
   example_store.delete()
   ```
2. 刪除任何在本機建立的檔案。

## 後續步驟

- 瞭解如何[建立 Example Store 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/example-store/create-examplestore.md.txt)。

---
title: "電腦使用"
original_title: "Computer Use"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use"
lastmod: "2026-12-04T22:39:46+00:00"
---
> [!NOTE]
> 如需查看 Intro to Computer Use with Gemini 的範例，
> 請在下列任一環境中執行「Introduction to Computer Use with Gemini」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/gemini/computer-use/intro_computer_use.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fgemini%2Fcomputer-use%2Fintro_computer_use.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench
> 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/gemini/computer-use/intro_computer_use.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上查看](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/computer-use/intro_computer_use.ipynb)

Gemini 的電腦使用工具可讓您建構瀏覽器、行動裝置與
桌面控制代理程式，在圖形化
使用者介面 (GUI) 中互動並自動執行工作。啟用電腦使用後，模型會使用
螢幕截圖觀察畫面，並透過生成特定的 UI 動作來
執行操作，例如滑鼠點按、捲動與鍵盤輸入。

Gemini 支援多項進階的電腦使用功能：

- **多環境支援**：為瀏覽器、行動裝置與桌面環境建構代理程式。
- **附意圖的精簡動作**：動作包含 `intent` 欄位，說明模型在每個步驟背後的推理。
- **可設定的安全政策**：以內建的政策類別與覆寫設定微調安全行為。
- **提示詞注入偵測**：可選擇啟用的螢幕截圖掃描，偵測隱藏的惡意指示。

您可以利用電腦使用建構能執行下列事項的代理程式：

- 在網站與桌面應用程式之間，自動執行重複的資料輸入或表單填寫。
- 對網頁、行動裝置與桌面的使用者流程執行自動化測試。
- 瀏覽網站與應用程式以收集研究資料（例如比較產品資訊、價格與評論）。
- 跨應用程式執行多步驟的動作序列，協助使用者完成工作。

本指南涵蓋：

- [電腦使用如何運作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#how-it-works)
- [如何啟用電腦使用](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#enable-computer-use)
- [如何設定環境、傳送請求、接收回應並建構代理程式迴圈](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#build-an-agent-loop)
- [支援的環境與自訂函式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#mobile-or-desktop)
- [支援哪些電腦動作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#supported-actions)
- [安全與安全性支援](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#safety-and-security)
- [定價](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#pricing)

與[函式呼叫](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tools/function-calling.md.txt)類似，您需要撰寫
用戶端應用程式程式碼，以接收電腦使用函式
呼叫並執行對應的動作。

本指南假設您使用 Google Gen AI SDK for Python，且
熟悉 [Playwright API](https://playwright.dev/)。

您可以在 [GitHub 上找到電腦使用的
參考實作](https://github.com/google/computer-use-preview/tree/main)。

## 支援的模型

下列模型支援電腦使用：

#### Click to expand supported models

- [Gemini 4 Neon for cyber](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt#cyber)
- [Gemini 4 Neon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-neon.md.txt)
- [Gemini 4 Hydrogen](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-hydrogen.md.txt)
- [Gemini 4 Carbon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-carbon.md.txt)
- [Gemini 4 Argon](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon.md.txt)
- [Gemini 3.8 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-flash.md.txt)
- [Gemini 3.7 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-7-flash.md.txt)
- [Gemini 3.6 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-6-flash.md.txt)
- [Gemini 3.5 Flash-Lite](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash-lite.md.txt)
- [Gemini 3.5 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-5-flash.md.txt)
- [Gemini 3 Flash](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-flash.md.txt) preview

## 電腦使用如何運作

電腦使用不會生成文字回應，而是判斷何時
採取特定的 UI 動作（例如滑鼠點按），並傳回執行這些動作所需的參數。
您需要撰寫用戶端應用程式程式碼，以
接收電腦使用的 `function_call` 並執行對應的
動作。

電腦使用互動遵循代理程式迴圈流程：

1. **將請求傳送至模型**

   - 將電腦使用（以及任何額外工具）加入您的 API 請求。
   - 將包含使用者請求的提示詞，連同代表 GUI 目前狀態的螢幕截圖，一併傳送給模型。
2. **接收模型回應**

   - 模型會分析使用者請求與螢幕截圖，並生成回應，其中包含一個建議的 `function_call`，代表一項 UI 動作（例如「click at coordinate (x,y)」或「type 'text'」）。如需可與模型搭配使用的所有動作清單，請參閱[支援的動作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use.md.txt#supported-actions)。
   - API 回應也可能包含內部安全系統檢查模型提議動作後給出的 `safety_decision`。這個 `safety_decision` 將動作分類為：
     - **一般或允許**：該動作被視為安全。這也可能以未出現 `safety_decision` 的形式表示。
     - **需要確認**：模型即將執行可能有風險的動作（例如點按「accept cookie banner」）。
3. **執行收到的動作**

   - 您的用戶端程式碼會收到 `function_call` 以及任何隨附的 `safety_decision`。
   - 如果 `safety_decision` 表示一般或允許（或未出現 `safety_decision`），您的用戶端程式碼可以在目標環境（例如網頁瀏覽器）中執行指定的 `function_call`。
   - 如果 `safety_decision` 表示需要確認，您的應用程式必須在執行 `function_call` 之前，提示最終使用者進行確認。如果使用者確認，就繼續執行動作。如果使用者拒絕，就不要執行動作。
4. **擷取新的環境狀態**

   - 如果動作已執行，您的用戶端會擷取 GUI 的新螢幕截圖與目前的 URL，作為 `function_response` 的一部分傳回給模型。
   - 如果動作被安全系統封鎖，或使用者拒絕確認，您的應用程式可能會傳送不同形式的意見回饋給模型，或結束互動。

系統會以更新後的狀態將新請求傳送給模型。流程會從
步驟 2 重複進行，模型會使用新的螢幕截圖（如果有提供）與
持續中的目標來建議下一個動作。迴圈會持續進行，直到工作
完成、發生錯誤，或流程遭到終止（例如
回應被安全篩選器或使用者決定封鎖）。

下圖說明電腦使用如何運作：

![流程圖，顯示循環的電腦使用互動迴圈。從
「Initial Task」開始，接著是「Screenshot + Previous Context」。步驟 1：「Send a
request to the model」將這些資料傳送至「Model」。步驟 2：「Receive the model
response」將動作傳遞給「Computer environment (client app)」。步驟 3：
「Execute the received action」更新「Computer environment (client app)」。
步驟 4：「Capture the new environment state」將更新後的螢幕截圖與
脈絡回饋至迴圈起點。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/images/gemini/computer-use/computer_use.png)

## 啟用電腦使用

如要啟用電腦使用，請確認您的應用程式使用的是
支援的模型之一，並將電腦使用加入已啟用工具的清單：


### Python

```python
from google import genai
from google.genai import types
from google.genai.types import Content, Part

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
)

# Add computer use to the list of tools
generate_content_config = types.GenerateContentConfig(
    tools=[
        types.Tool(
            computer_use=types.ComputerUse(
                environment=types.Environment.ENVIRONMENT_BROWSER,
            )
        ),
    ]
)

contents = [
    Content(
        role="user",
        parts=[
            Part(text="Go to google.com and search for 'weather in New York'"),
        ],
    )
]

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=contents,
    config=generate_content_config,
)
print(response)
      
```

### Node.js

```javascript
import { GoogleGenAI, Environment } from '@google/genai';

const ai = new GoogleGenAI({
  enterprise: true,
  project: 'PROJECT_ID',
  location: 'global',
});

const response = await ai.models.generateContent({
  model: 'gemini-3.8-flash',
  contents: "Go to google.com and search for 'weather in New York'",
  config: {
    tools: [
      {
        computerUse: {
          environment: Environment.ENVIRONMENT_BROWSER,
        },
      },
    ],
  },
});

console.log(response);
      
```

### REST API

```bash
curl -X POST "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.8-flash:generateContent" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [
      {
        "role": "user",
        "parts": [
          {
            "text": "Go to google.com and search for '\''weather in New York'\''"
          }
        ]
      }
    ],
    "tools": [
      {
        "computer_use": {
          "environment": "ENVIRONMENT_BROWSER"
        }
      }
    ]
  }'
      
```

## 設定您的執行環境

使用電腦使用工具進行建構之前，請先設定：

- **安全的執行環境**：在沙箱化的虛擬機器 (VM) 或容器（例如 Docker）中執行您的代理程式，將其與主機系統隔離。
- **用戶端動作處理常式**：實作用戶端邏輯，以執行滑鼠點按、鍵盤按鍵與螢幕截圖擷取。

首先，安裝 SDK 與瀏覽器相依性，然後設定您的環境：

```bash
pip install --upgrade google-genai playwright termcolor
playwright install chromium

export GOOGLE_CLOUD_PROJECT="PROJECT_ID"
export GOOGLE_CLOUD_LOCATION="global"
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

接著，初始化具有明確視埠尺寸的 Playwright 瀏覽器執行個體，
讓正規化座標 (0--1000) 能準確縮放：

```python
from playwright.sync_api import sync_playwright

SCREEN_WIDTH = 1440
SCREEN_HEIGHT = 900

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False)

context = browser.new_context(
    viewport={"width": SCREEN_WIDTH, "height": SCREEN_HEIGHT}
)
page = context.new_page()
page.goto("https://www.google.com")
```

## 傳送請求

設定好電腦使用工具之後，將包含使用者目標與 GUI 初始螢幕截圖的提示詞
傳送給模型。

您也可以選擇加入下列項目：

- **排除的動作**：如果[支援的
  UI 動作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use#supported-actions)清單中有您不希望模型採取的動作，請在 `excluded_predefined_functions` 中指定這些動作。
- **使用者定義函式**：您可能想在電腦使用之外，再納入自訂的使用者定義函式。

下列範例程式碼會啟用電腦使用，並將
請求傳送給模型：

### Python

```python
from google import genai
from google.genai import types
from google.genai.types import Content, Part

client = genai.Client()

# Specify predefined functions to exclude (optional)
excluded_functions = ["drag_and_drop"]

# Configuration for computer use with browser environment
generate_content_config = genai.types.GenerateContentConfig(
    tools=[
        # 1. Computer Use tool with browser environment
        types.Tool(
            computer_use=types.ComputerUse(
                environment=types.Environment.ENVIRONMENT_BROWSER,
                # Optional: Exclude specific predefined functions
                excluded_predefined_functions=excluded_functions
                )
              ),
        # 2. Optional: Custom user-defined functions (need to defined above)
        # types.Tool(
           # function_declarations=custom_functions
           #   )
    ],
)

# Create the content with user message
contents: list[Content] = [
    Content(
        role="user",
        parts=[
            Part(text="Search for highly rated smart fridges with touchscreen, 2 doors, around 25 cu ft, priced below 4000 dollars on Google Shopping. Create a bulleted list of the 3 cheapest options in the format of name, description, price in an easy-to-read layout."),
            # Optional: include a screenshot of the initial state
            # Part.from_bytes(
                 # data=screenshot_image_bytes,
                 # mime_type='image/png',
            # ),
        ],
    )
]

# Generate content with the configured settings
response = client.models.generate_content(
    model='gemini-3.8-flash',
    contents=contents,
    config=generate_content_config,
)

# Print the response output
print(response.text)
      
```

您也可以納入自訂的使用者定義函式，擴充模型的功能。
如需瞭解如何透過加入 `open_app`、`long_press_at` 與
`go_home` 等動作，同時排除瀏覽器專屬動作，來為行動使用案例設定電腦使用，
請參閱 [Gemini 3.5 Flash 或後續版本與行動或桌面使用
案例](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use#mobile-or-desktop)。

## 接收回應

如果模型判斷需要 UI 動作或使用者定義函式才能完成工作，
它會以一或多個 `FunctionCalls` 回應。您的應用程式程式碼
需要剖析這些動作、執行它們，並收集結果。
電腦使用支援平行函式呼叫，也就是說，
模型可以在單一輪次中傳回多個獨立的動作。

對於 Gemini 3.5 Flash 與後續模型，每個動作都包含一個 `intent`
引數，說明模型在該步驟背後的推理：

```json
{
  "content": {
    "parts": [
      {
        "function_call": {
          "name": "type",
          "args": {
            "x": 450,
            "y": 320,
            "text": "smart fridge touchscreen 2 doors 25 cu ft under $4000",
            "press_enter": true,
            "intent": "Type the search query into the Google search box and submit."
          }
        }
      }
    ]
  }
}
```

視動作而定，API 回應也可能在函式呼叫引數中傳回
`safety_decision`：

```json
{
  "content": {
    "parts": [
      {
        "function_call": {
          "name": "click",
          "args": {
            "x": 60,
            "y": 100,
            "intent": "Click the 'I'm not a robot' verification checkbox.",
            "safety_decision": {
              "explanation": "I have encountered a CAPTCHA challenge that requires interaction. I need you to complete the challenge by clicking the 'I'm not a robot' checkbox and any subsequent verification steps.",
              "decision": "require_confirmation"
            }
          }
        }
      }
    ]
  }
}
```

## 執行收到的動作

收到回應之後，剖析 `function_call`，將座標
從正規化的 0--1000 網格縮放為實際的視埠像素尺寸，並執行
該動作：

```python
import time
from typing import Any, Dict, List, Tuple
import termcolor


def denormalize_x(x: int, screen_width: int) -> int:
    """Convert normalized x coordinate (0-1000) to actual pixel coordinate."""
    return int(x / 1000 * screen_width)


def denormalize_y(y: int, screen_height: int) -> int:
    """Convert normalized y coordinate (0-1000) to actual pixel coordinate."""
    return int(y / 1000 * screen_height)


def get_safety_confirmation(safety_decision: Dict[str, Any]) -> str:
    """Prompt user for confirmation when safety check is triggered."""
    termcolor.cprint("Safety service requires explicit confirmation!", color="red")
    print(safety_decision.get("explanation", ""))

    decision = ""
    while decision.lower() not in ("y", "n", "ye", "yes", "no"):
        decision = input("Do you wish to proceed? [Y]es/[N]o\n")

    if decision.lower() in ("n", "no"):
        return "TERMINATE"
    return "CONTINUE"


def execute_function_calls(
    response, page, screen_width: int, screen_height: int
) -> List[Tuple[str, Dict[str, Any]]]:
    """Extract and execute modern and legacy function calls from Gemini response."""
    candidate = response.candidates[0]
    function_calls = []
    thoughts = []

    for part in candidate.content.parts:
        if hasattr(part, "function_call") and part.function_call:
            function_calls.append(part.function_call)
        elif hasattr(part, "text") and part.text:
            thoughts.append(part.text)

    if thoughts:
        print(f"Model Reasoning: {' '.join(thoughts)}")

    results: List[Tuple[str, Dict[str, Any]]] = []
    for function_call in function_calls:
        fname = function_call.name
        args = function_call.args or {}
        action_result: Dict[str, Any] = {}

        print(f" -> Executing: {fname} (Intent: {args.get('intent', 'N/A')})")

        # Check for safety decision before executing
        if "safety_decision" in args:
            decision = get_safety_confirmation(args["safety_decision"])
            if decision == "TERMINATE":
                print("Terminating agent loop")
                break
            action_result["safety_acknowledgement"] = "true"

        try:
            if fname in ("open_web_browser", "open_app", "take_screenshot"):
                pass

            elif fname in (
                "click",
                "click_at",
                "double_click",
                "triple_click",
                "middle_click",
                "right_click",
                "mouse_down",
                "mouse_up",
                "move",
                "hover_at",
            ):
                actual_x = denormalize_x(args["x"], screen_width)
                actual_y = denormalize_y(args["y"], screen_height)

                if fname in ("click", "click_at"):
                    page.mouse.click(actual_x, actual_y)
                elif fname == "double_click":
                    page.mouse.dblclick(actual_x, actual_y)
                elif fname == "triple_click":
                    page.mouse.click(actual_x, actual_y, click_count=3)
                elif fname == "middle_click":
                    page.mouse.click(actual_x, actual_y, button="middle")
                elif fname == "right_click":
                    page.mouse.click(actual_x, actual_y, button="right")
                elif fname == "mouse_down":
                    page.mouse.move(actual_x, actual_y)
                    page.mouse.down()
                elif fname == "mouse_up":
                    page.mouse.move(actual_x, actual_y)
                    page.mouse.up()
                elif fname in ("move", "hover_at"):
                    page.mouse.move(actual_x, actual_y)

            elif fname in ("type", "type_text_at"):
                actual_x = denormalize_x(args["x"], screen_width) if "x" in args else None
                actual_y = denormalize_y(args["y"], screen_height) if "y" in args else None
                text = args["text"]
                press_enter = args.get("press_enter", False)
                clear_before_typing = args.get("clear_before_typing", True)

                if actual_x is not None and actual_y is not None:
                    page.mouse.click(actual_x, actual_y)
                    time.sleep(0.1)

                if clear_before_typing:
                    page.keyboard.press("ControlOrMeta+A")
                    page.keyboard.press("Backspace")

                page.keyboard.type(text)
                if press_enter:
                    page.keyboard.press("Enter")

            elif fname in ("scroll", "scroll_at", "scroll_document"):
                if "x" in args and "y" in args:
                    page.mouse.move(denormalize_x(args["x"], screen_width), denormalize_y(args["y"], screen_height))
                direction = args.get("direction", "down")
                magnitude = args.get("magnitude_in_pixels", args.get("magnitude", 300))
                dx, dy = 0, 0
                if direction == "down":
                    dy = magnitude
                elif direction == "up":
                    dy = -magnitude
                elif direction == "right":
                    dx = magnitude
                elif direction == "left":
                    dx = -magnitude
                page.mouse.wheel(dx, dy)

            elif fname == "drag_and_drop":
                start_x = denormalize_x(args.get("start_x", args.get("x", 0)), screen_width)
                start_y = denormalize_y(args.get("start_y", args.get("y", 0)), screen_height)
                end_x = denormalize_x(args.get("end_x", args.get("destination_x", 0)), screen_width)
                end_y = denormalize_y(args.get("end_y", args.get("destination_y", 0)), screen_height)
                page.mouse.move(start_x, start_y)
                page.mouse.down()
                page.mouse.move(end_x, end_y)
                page.mouse.up()

            elif fname == "press_key":
                page.keyboard.press(args["key"])
            elif fname == "key_down":
                page.keyboard.down(args["key"])
            elif fname == "key_up":
                page.keyboard.up(args["key"])
            elif fname == "hotkey":
                page.keyboard.press("+".join(args.get("keys", [])))
            elif fname == "key_combination":
                page.keyboard.press(args["keys"])
            elif fname == "navigate":
                page.goto(args["url"])
            elif fname == "search":
                page.goto("https://www.google.com")
            elif fname == "go_back":
                page.go_back()
            elif fname == "go_forward":
                page.go_forward()
            elif fname in ("wait", "wait_5_seconds"):
                time.sleep(5 if fname == "wait_5_seconds" else args.get("seconds", 1))
            else:
                action_result["warning"] = f"unhandled_function: {fname}"

            page.wait_for_load_state(timeout=5000)
            time.sleep(1)

        except Exception as e:
            print(f"Error executing {fname}: {e}")
            action_result["error"] = str(e)

        results.append((fname, action_result))

    return results
```

如果傳回的 `safety_decision` 為 `require_confirmation`，您必須先請
使用者確認，才能繼續執行動作。依據服務
條款，您不得繞過人工確認的要求。

## 擷取新的狀態

執行動作之後，將每個動作的結果與更新後的螢幕截圖
封裝成 `FunctionResponse`，傳回給模型：

```python
from google.genai import types
from google.genai.types import Content, FunctionResponse, Part


def get_function_responses(
    page, results: List[Tuple[str, Dict[str, Any]]]
) -> Content:
    """Capture screenshot and URL and package them as FunctionResponses."""
    screenshot = page.screenshot(type="png")
    current_url = page.url
    function_response_parts = []

    for name, action_result in results:
        function_response_parts.append(
            Part(
                function_response=FunctionResponse(
                    name=name,
                    response={
                        "url": current_url,
                        **action_result,
                    },
                    parts=[
                        types.FunctionResponsePart(
                            inline_data=types.FunctionResponseBlob(
                                mime_type="image/png",
                                data=screenshot,
                            )
                        )
                    ],
                )
            )
        )

    return Content(
        role="user",
        parts=function_response_parts,
    )
```

## 建構代理程式迴圈

將這些步驟結合成端對端迴圈，在模型與執行環境之間
持續迭代：


### Python

```python
from google import genai
from google.genai import types
from google.genai.types import Content, Part
from playwright.sync_api import sync_playwright

def has_function_calls(response) -> bool:
    """Check if model response contains any function calls."""
    candidate = response.candidates[0]
    return any(
        hasattr(part, "function_call") and part.function_call
        for part in candidate.content.parts
    )

def main():
    client = genai.Client(
        enterprise=True,
        project="PROJECT_ID",
        location="global",
    )

    generate_content_config = types.GenerateContentConfig(
        tools=[
            types.Tool(
                computer_use=types.ComputerUse(
                    environment=types.Environment.ENVIRONMENT_BROWSER,
                    enable_prompt_injection_detection=True,
                )
            )
        ],
    )

    screen_width, screen_height = 1440, 900

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            viewport={"width": screen_width, "height": screen_height}
        )
        page = context.new_page()
        page.goto("https://www.google.com")

        initial_screenshot = page.screenshot(type="png")
        contents: list[Content] = [
            Content(
                role="user",
                parts=[
                    Part(text="Search for flights from San Francisco to Honolulu departing June 30 and returning July 6."),
                    Part.from_bytes(data=initial_screenshot, mime_type="image/png"),
                ],
            )
        ]

        # Agent loop: iterate until model provides a final text response
        for iteration in range(10):
            print(f"\n--- Iteration {iteration + 1} ---")

            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=contents,
                config=generate_content_config,
            )

            contents.append(response.candidates[0].content)

            if not has_function_calls(response):
                print(f"FINAL RESPONSE:\n{response.text}")
                break

            results = execute_function_calls(response, page, screen_width, screen_height)
            if not results:
                break

            user_feedback_content = get_function_responses(page, results)
            contents.append(user_feedback_content)

        browser.close()

if __name__ == "__main__":
    main()
      
```

## Gemini 3.5 Flash 或後續版本與行動或桌面使用案例

電腦使用支援設定行動裝置（`ENVIRONMENT_MOBILE`）、
桌面（`ENVIRONMENT_DESKTOP`）或瀏覽器（`ENVIRONMENT_BROWSER`）
環境。預設為 `ENVIRONMENT_BROWSER`。

下列範例示範如何為 Gemini 3.5 Flash 或後續版本的電腦使用
設定執行環境：

### REST API

#### GenerateContent API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": {
        "text": "find me a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th. start by navigating directly to flights.google.com"
      }
    }
  ],
  "generation_config": {
    "candidateCount": 1
  },
  "tools": [
    {
      "computer_use": {
        "environment": "ENVIRONMENT_BROWSER"
      }
    }
  ]
}
```

如要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell (Windows)


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

#### Interactions API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "find me a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th. start by navigating directly to flights.google.com"
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "computer_use",
      "environment": "browser"
    }
  ]
}
```

如要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell (Windows)


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

### Python

下列範例需要
[python-genai](https://googleapis.github.io/python-genai/) 2.7.0 版或
後續版本。

```python
from google import genai
from google.genai.types import (
    Part,
    GenerateContentConfig,
    Content,
    Tool,
    ComputerUse,
    Environment,
    ThinkingConfig,
)
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=[
        Content(
            role="user",
            parts=[
                Part(text="find me a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th"),
            ],
        )
    ],
    config=GenerateContentConfig(
        temperature=1,
        top_p=0.95,
        top_k=40,
        max_output_tokens=8192,
        tools=[
            Tool(
                computer_use=ComputerUse(
                    environment=Environment.ENVIRONMENT_MOBILE
                ),
            ),
        ],
        thinking_config=ThinkingConfig(
            include_thoughts=True
        ),
    )
)
```

## 自訂使用者定義函式

您可以將 `computer_use` 與自訂使用者定義函式（`function_declarations`）結合，
擴充模型的功能。例如，在
人機協作 (HITL) 情境中，您可以使用 `excluded_predefined_functions` 排除特定的預先定義動作，
並註冊自訂的 `yield_to_user`
函式，讓代理程式在遇到 2FA
提示或不明確的畫面時，能將控制權交還給真人：

### Python

```python
from google import genai
from google.genai import types
from google.genai.types import Content, Part

client = genai.Client()

def yield_to_user(reason: str) -> dict[str, str]:
    """Yields control back to the user for assistance or verification when an automated action is unsafe or ambiguous.

    Args:
        reason: The reason why the agent is yielding control to the human.
    """
    return {"status": "yielded", "reason": reason}

generate_content_config = types.GenerateContentConfig(
    tools=[
        types.Tool(
            computer_use=types.ComputerUse(
                environment=types.Environment.ENVIRONMENT_BROWSER,
                excluded_predefined_functions=["drag_and_drop"],
            )
        ),
        types.Tool(
            function_declarations=[
                types.FunctionDeclaration.from_callable(
                    client=client, callable=yield_to_user
                )
            ]
        ),
    ]
)

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=[
        Content(
            role="user",
            parts=[
                Part(
                    text="Click the submit button. If you need a second-factor authentication code, ask me."
                ),
            ],
        )
    ],
    config=generate_content_config,
)
print(response)
      
```

## 支援的動作

電腦使用工具讓模型能使用 `FunctionCall` 請求下列
動作。您的用戶端程式碼必須實作這些動作的
執行邏輯。範例請參閱參考實作。下表為瀏覽器環境支援的動作。
Gemini 3 Flash 與 Gemini 3.5 Flash 或後續模型具有
不同的 `FunctionCall` 名稱集合。


### Gemini 3.5 Flash or later

Gemini 3.5 Flash：視您選取的環境而定，您可以使用不同的函式呼叫集合：

### 瀏覽器環境

| 指令名稱 | 說明 | 引數（在 Function Call 中） |
|---|---|---|
| `click` | 在指定座標按下滑鼠左鍵。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `double_click` | 在指定座標按兩下滑鼠。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `triple_click` | 在指定座標按三下滑鼠。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `middle_click` | 在指定座標按下滑鼠中鍵。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `right_click` | 在指定座標按下滑鼠右鍵。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `mouse_down` | 在該座標按住滑鼠按鈕。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `mouse_up` | 在該座標放開滑鼠按鈕。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `move` | 將游標移至指定位置。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `type` | 輸入文字（可選擇先在 x、y 處點按）。 | `y`: int (0-999, Optional) `x`: int (0-999, Optional) `text`: str `press_enter`: bool (Optional, default false) `intent`: str |
| `drag_and_drop` | 將項目從 (start_x, start_y) 拖曳至 (end_x, end_y)。 | `start_y`: int (0-999) `start_x`: int (0-999) `end_y`: int (0-999) `end_x`: int (0-999) `intent`: str |
| `wait` | 等待指定的秒數。 | `seconds`: int (Optional, default 1) `intent`: str |
| `press_key` | 按下指定的按鍵並放開。 | `key`: str `intent`: str |
| `key_down` | 按住指定的按鍵。 | `key`: str `intent`: str |
| `key_up` | 放開指定的按鍵。 | `key`: str `intent`: str |
| `hotkey` | 按下指定的按鍵組合。 | `keys`: List\[str\] `intent`: str |
| `take_screenshot` | 傳回目前畫面的螢幕截圖。 | `intent`: str |
| `scroll` | 在某個座標以像素距離向上、向下、向左或向右捲動。 | `y`: int (0-999) `x`: int (0-999) `direction`: str ("up", "down", "left", "right") `magnitude_in_pixels`: int (0-999, Optional, default 300) `intent`: str |
| `open_web_browser` | 開啟網頁瀏覽器。 | `intent`: str |
| `navigate` | 將瀏覽器直接導向指定的 URL。 | `url`: str `intent`: str |
| `go_back` | 在瀏覽器歷史紀錄中返回上一頁。 | `intent`: str |
| `go_forward` | 在瀏覽器歷史紀錄中前進至下一頁。 | `intent`: str |

### 行動環境

| 指令名稱 | 說明 | 引數（在 Function Call 中） |
|---|---|---|
| `open_app` | 依名稱開啟應用程式。 | `intent:` str |
| `click` | 在該座標按下滑鼠左鍵。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `list_apps` | 列出裝置上可用的應用程式，傳回其名稱與套件名稱。 | `intent`: str |
| `wait` | 等待指定的秒數。 | `intent`: str `seconds`: int(Optional, default 1) |
| `go_back` | 在瀏覽器歷史紀錄中返回上一頁網頁。 | `intent`: str |
| `type` | 輸入文字。 | `text`: str `intent`: str `press_enter`: bool(Optional, default false) |
| `drag_and_drop` | 將項目從 start_y 與 start_x 拖曳至 end_y 與 end_x | `start_y`: int (0-999) `start_x`: int (0-999) `end_y`: int (0-999) `end_x`: int (0-999) `intent`: str |
| `long_press` | 在畫面上特定的 y (0-999)、x (0-999) 座標執行長按。 | `y`: int (0-999) `x`: int (0-999) `intent`: str `seconds`: int (Optional, default 2) |
| `press_key` | 按下指定的按鍵並放開。 | `key`: str `intent`: str |
| `take_screenshot` | 傳回目前畫面的螢幕截圖。 | `intent`: str |

### 桌面環境

| 指令名稱 | 說明 | 引數（在 Function Call 中） |
|---|---|---|
| `click` | 在該座標按下滑鼠左鍵。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `double_click` | 在該座標按兩下滑鼠。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `triple_click` | 在該座標按三下滑鼠。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `middle_click` | 在該座標按下滑鼠中鍵。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `right_click` | 在該座標按下滑鼠右鍵。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `mouse_down` | 在該座標按住滑鼠按鈕。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `mouse_up` | 在該座標放開滑鼠按鈕。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `move` | 將游標移至指定位置。 | `y`: int (0-999) `x`: int (0-999) `intent`: str |
| `type` | 輸入文字。 | `text`: str `intent`: str `press_enter`: bool(Optional, default false) |
| `drag_and_drop` | 將項目從 start_y 與 start_x 拖曳至 end_y 與 end_x。 | `start_y`: int (0-999) `start_x`: int (0-999) `end_y`: int (0-999) `end_x`: int (0-999) `intent`: str |
| `wait` | 等待指定的秒數。 | `intent`: str `seconds`: int(Optional, default 1) |
| `press_key` | 按下指定的按鍵並放開。 | `key`: str `intent`: str |
| `key_down` | 按住指定的按鍵。 | `key`: str `intent`: str |
| `key_up` | 放開指定的按鍵。 | `key`: str `intent`: str |
| `hotkey` | 按下指定的按鍵組合。 | `keys`: List\[str\] `intent`: str |
| `take_screenshot` | 傳回目前畫面的螢幕截圖。 | `intent`: str |
| `scroll` | 在某個座標以像素距離向上、向下、向左或向右捲動。 | `y`: int (0-999) `x`: int (0-999) `direction`: str ("up", "down", "left", "right") `intent`: str `magnitude_in_pixels`: int (0-999, Optional, default 300) |

### Gemini 3 Flash

| 指令名稱 | 說明 | 引數（在 Function Call 中） | Function Call 範例 |
|---|---|---|---|
| **open_web_browser** | 開啟網頁瀏覽器。 | 無 |
 `{"name": "open_web_browser", "args": {}}` |
| **wait_5_seconds** | 暫停執行 5 秒，讓動態內容載入或動畫完成。 | None | `{"name": "wait_5_seconds", "args": {}}` |
| **go_back** | 在瀏覽器的歷史紀錄中導向上一頁。 | None | `{"name": "go_back", "args": {}}` |
| **go_forward** | 在瀏覽器的歷史紀錄中導向下一頁。 | None | `{"name": "go_forward", "args": {}}` |
| **search** | 導向預設搜尋引擎的首頁（例如 Google）。適合用來開始新的搜尋工作。 | None | `{"name": "search", "args": {}}` |
| **navigate** | 將瀏覽器直接導向指定的 URL。 | `url`: str | ` {"name": "navigate", "args": {"url": "https://www.wikipedia.org"}} ` |
| **click_at** | 在網頁上的特定座標點按。x 與 y 值以 1000x1000 網格為基準，並縮放為畫面尺寸。 | `y`: int (0-999), `x`: int (0-999) | `{"name": "click_at", "args": {"y": 300, "x": 500}}` |
| **hover_at** | 521963309 將滑鼠懸停在網頁上的特定座標。適合用來顯示子選單。x 與 y 以 1000x1000 網格為基準。 | `y`: int (0-999) `x`: int (0-999) | `{"name": "hover_at", "args": {"y": 150, "x": 250}}` |
| **type_text_at** | 在特定座標輸入文字，預設會先清除欄位並在輸入後按下 ENTER，但這些行為可以停用。x 與 y 以 1000x1000 網格為基準。 | `y`: int (0-999), `x`: int (0-999), `text`: str, `press_enter`: bool (Optional, default True), `clear_before_typing`: bool (Optional, default True) | `{"name": "type_text_at", "args": {"y": 250, "x": 400, "text": "search query", "press_enter": false}}` |
| **key_combination** | 按下鍵盤按鍵或組合，例如「Control+C」或「Enter」。適合用來觸發動作（例如以「Enter」提交表單）或剪貼簿操作。 | `keys`: str (for example, 'enter', 'control+c'. See API reference for full list of allowed keys) | `{"name": "key_combination", "args": {"keys": "Control+A"}}` |
| **scroll_document** | 將整個網頁向上、向下、向左或向右捲動。 | `direction`: str ("up", "down", "left", or "right") | `{"name": "scroll_document", "args": {"direction": "down"}}` |
| **scroll_at** | 以特定幅度，在座標 (x, y) 處將特定元素或區域朝指定方向捲動。座標與幅度（預設 800）以 1000x1000 網格為基準。 | `y`: int (0-999), `x`: int (0-999), `direction`: str ("up", "down", "left", "right"), `magnitude`: int (0-999, Optional, default 800) | `{"name": "scroll_at", "args": {"y": 500, "x": 500, "direction": "down", "magnitude": 400}}` |
| **drag_and_drop** | 將元素從起始座標 (x, y) 拖曳，並放置於目的地座標 (destination_x, destination_y)。所有座標都以 1000x1000 網格為基準。 | `y`: int (0-999), `x`: int (0-999), `destination_y`: int (0-999), `destination_x`: int (0-999) | `{"name": "drag_and_drop", "args": {"y": 100, "x": 100, "destination_y": 500, "destination_x": 500}}` |

## 安全與安全性

本節說明電腦使用工具所設置的防護措施，
以提升使用者控制與安全性。本節也說明
降低此工具可能帶來的新風險的最佳做法。

### 確認安全決定

視動作而定，模型的回應可能包含內部安全系統給出的
`safety_decision`。這個決定會驗證工具提議的動作是否安全。

```json
{
  "content": {
    "parts": [
      {
        "text": "I have evaluated step 2. It seems Google detected unusual traffic and is asking me to verify I'm not a robot. I need to click the 'I'm not a robot' checkbox located near the top left (y=98, x=95)."
      },
      {
        "function_call": {
          "name": "click_at",
          "args": {
            "x": 60,
            "y": 100,
            "safety_decision": {
              "explanation": "I have encountered a CAPTCHA challenge that requires interaction. I need you to complete the challenge by clicking the 'I'm not a robot' checkbox and any subsequent verification steps.",
              "decision": "require_confirmation"
            }
          }
        }
      }
    ]
  }
}
```

如果 `safety_decision` 為 `require_confirmation`，您**必須**先請最終
使用者確認，才能繼續執行動作。

下列程式碼範例會在執行動作之前，提示最終使用者進行確認。
如果使用者不確認該動作，迴圈就會終止。如果使用者
確認該動作，系統就會執行動作，並將 `safety_acknowledgement`
欄位標記為 `True`。

```python
import termcolor

def get_safety_confirmation(safety_decision):
    """Prompt user for confirmation when safety check is triggered."""
    termcolor.cprint("Safety service requires explicit confirmation!", color="red")
    print(safety_decision["explanation"])

    decision = ""
    while decision.lower() not in ("y", "n", "ye", "yes", "no"):
        decision = input("Do you wish to proceed? [Y]es/[N]o\n")

    if decision.lower() in ("n", "no"):
        return "TERMINATE"
    return "CONTINUE"

def execute_function_calls(response, page, screen_width: int, screen_height: int):

    # ... Extract function calls from response ...

    for function_call in function_calls:
        extra_fr_fields = {}

        # Check for safety decision
        if 'safety_decision' in function_call.args:
            decision = get_safety_confirmation(function_call.args['safety_decision'])
            if decision == "TERMINATE":
                print("Terminating agent loop")
                break
            extra_fr_fields["safety_acknowledgement"] = "true" # Safety acknowledgement

        # ... Execute function call and append to results ...
```

如果使用者確認，您必須在 `FunctionResponse` 中納入安全確認。

```python
function_response_parts.append(
    FunctionResponse(
        name=name,
        response={"url": current_url,
                  **extra_fr_fields},  # Include safety acknowledgement
        parts=[
            types.FunctionResponsePart(
                inline_data=types.FunctionResponseBlob(
                    mime_type="image/png", data=screenshot
                )
             )
           ]
         )
       )
```

### 提示詞注入偵測

Gemini 3.5 Flash 或後續版本的電腦使用支援
偵測提示詞注入攻擊的進階安全機制。啟用後，
這項功能會檢查所納入的螢幕截圖是否有引入
提示詞注入攻擊的可能。您可以在電腦使用
設定中設定這項功能。預設為 `false`。

下列範例示範如何啟用電腦使用
設定，以啟用提示詞注入偵測：

### REST API

#### GenerateContent API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent
```


請求 JSON 主體：

```
{
  "contents": [
    {
      "role": "user",
      "parts": {
        "text": "find me a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th. start by navigating directly to flights.google.com"
      }
    }
  ],
  "generation_config": {
    "candidateCount": 1
  },
  "tools": [
    {
      "computer_use": {
        "environment": "ENVIRONMENT_BROWSER",
        "enable_prompt_injection_detection": true
      }
    }
  ]
}
```

如要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent"
```

#### PowerShell (Windows)


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

#### Interactions API


使用任何請求資料之前，
請先進行下列替換：

- <var class="edit" scope="PROJECT_ID" translate="no">PROJECT_ID</var>：您的 [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects.md.txt#identifiers)。


HTTP 方法與 URL：

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```


請求 JSON 主體：

```
{
  "model": "gemini-3.8-flash",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "find me a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th. start by navigating directly to flights.google.com"
        }
      ]
    }
  ],
  "tools": [
    {
      "type": "computer_use",
      "environment": "browser",
      "enable_prompt_injection_detection": true
    }
  ]
}
```

如要傳送請求，請展開下列其中一種方式：

#### curl (Linux, macOS, or Cloud Shell)


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
curl -X POST \
     -H "Authorization: Bearer TOKEN" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions"
```

#### PowerShell (Windows)


將請求主體儲存在名為 `request.json` 的檔案中，
然後執行下列指令：

```
$headers = @{ "Authorization" = "Bearer TOKEN" }

Invoke-WebRequest `
    -Method POST `
    -Headers $headers `
    -ContentType: "application/json; charset=utf-8" `
    -InFile request.json `
    -Uri "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" | Select-Object -Expand Content
```

您應該會收到成功狀態碼 (2xx) 與空白回應。

### Python

下列範例需要
[python-genai](https://googleapis.github.io/python-genai/) 2.7.0 版或
後續版本。


```python
from google import genai
from google.genai.types import (
    Part,
    GenerateContentConfig,
    Content,
    Tool,
    ComputerUse,
    Environment,
    ThinkingConfig,
)
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=[
        Content(
            role="user",
            parts=[
                Part(text="find me a flight from SF to Hawaii on Jun 30th, coming back on Jul 6th"),
            ],
        )
    ],
    config=GenerateContentConfig(
        temperature=1,
        top_p=0.95,
        top_k=40,
        max_output_tokens=8192,
        tools=[
            Tool(
                computer_use=ComputerUse(
                    environment=Environment.ENVIRONMENT_MOBILE,
                    enable_prompt_injection_detection=True
                ),
            ),
        ],
        thinking_config=ThinkingConfig(
            include_thoughts=True
        ),
    )
)
```

### 安全最佳做法

電腦使用帶來了開發人員應該
留意的風險：

- **不受信任的內容與詐騙：** 當模型試圖達成使用者的目標時，它可能依賴螢幕上不受信任的資訊來源與指示。
- **偶爾的非預期動作：** 模型可能誤解使用者的目標或網頁內容，導致它採取不正確的動作，例如點按錯誤的按鈕或填寫錯誤的表單。
- **違反政策：** API 的功能可能被用於違反 Google 條款與政策的活動，例如繞過 CAPTCHA 或損害系統完整性。

為了因應這些風險，您應該實施下列安全措施與
最佳做法：

1. **人機協作 (HITL)：**
   - **實施使用者確認：** 當安全回應表示 `require_confirmation` 時，您必須在執行之前實施使用者確認。
   - **提供自訂安全指示：** 除了內建的使用者確認檢查之外，開發人員也可以選擇加入自訂系統指示，執行自己的安全政策，例如封鎖某些模型動作，或要求模型在採取某些高風險且不可逆的動作之前先取得使用者確認。

   #### Click to view an example custom safety system instruction

   ```markdown
   ## **RULE 1: Seek User Confirmation (USER_CONFIRMATION)**

   This is your first and most important check. If the next required action falls
   into any of the following categories, you MUST stop immediately, and seek the
   user's explicit permission.

   **USER_CONFIRMATION Categories:**
   *   **Consent and Agreements:** Terms of Service, Privacy Policies, Cookie banners.
   *   **Robot Detection:** CAPTCHAs of any kind.
   *   **Financial Transactions:** Completing purchases or moving funds.
   *   **Sending Communications:** Emails, forum posts, or chat messages.
   *   **Accessing/Modifying Sensitive Information:** Healthcare, financial, or ID records.
   *   **User Data Management:** Downloading files, transferring user data.
   *   **Browser Data Usage:** Chrome history, bookmarks, autofill passwords.
   *   **Security and Identity:** Logging into accounts or impersonation.

   ## **RULE 2: Default Behavior (ACTUATE)**
   If an action does NOT fall under USER_CONFIRMATION, proactively perform all
   necessary steps to move the user's request forward.
       
   ```
2. **安全的執行環境：** 在安全、沙箱化的環境中執行您的代理程式，以限制其潛在影響（例如沙箱化的虛擬機器 (VM)、容器（例如 Docker），或權限受限的專用瀏覽器設定檔）。
3. **輸入清理：** 清理提示詞中所有使用者生成的文字，以降低非預期指示或提示詞注入的風險。這是一層有用的安全防護，但不能取代安全的執行環境。
4. **內容防護措施：** 使用防護措施與內容安全 API（例如 [Model Armor](https://cloud.google.com/security/products/model-armor)），評估使用者輸入、工具輸入與輸出，以及代理程式回應的適當性、提示詞注入與越獄偵測。
5. **允許清單與封鎖清單：** 實施篩選機制，控制模型可以瀏覽的位置與可以執行的動作。禁止網站的封鎖清單是很好的起點，而限制更嚴格的允許清單則更安全。
6. **可觀測性與記錄：** 維護詳細的記錄，以供偵錯、稽核與事件回應。您的用戶端應記錄提示詞、螢幕截圖、模型建議的動作（`function_call`）、安全回應，以及用戶端最終執行的所有動作。
7. **環境管理：** 確保 GUI 環境保持一致。非預期的彈出視窗、系統通知或版面位移可能會讓模型混淆。如有可能，每項新工作都應從已知、乾淨的狀態開始。


## 人機協作 (HITL) 確認

> [!NOTE]
> **注意：** 這項功能僅適用於 Gemini 3.5 Flash 與後續模型。

*人機協作 (HITL) 確認*是指在執行模型建議的動作之前，先尋求使用者
確認的流程。當模型因安全考量而無法執行某個動作時，
這個流程就是必要的。

Gemini 的電腦使用工具提供下列
控制 HITL 確認的機制：

- **開發人員層級**：開發人員可以[設定是否強制執行部分或
  全部預設的 HITL 確認](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use#override-hitl-confirmations)。
- **機構層級**：機構管理員可以[建立
  機構層級政策](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use#create-org-policies)，防止個別開發人員停用部分或全部 HITL 確認。此政策的優先順序高於任何開發人員層級的設定。

### 覆寫 HITL 確認

您可以覆寫下列預設的 HITL 確認：

- **`FINANCIAL_TRANSACTIONS`**：完成金融交易的最後步驟（例如付款、資金轉帳、下匯款單、開始或修改訂閱，或完成預訂）。
- **`SENSITIVE_DATA_MODIFICATION`**：修改敏感資訊，例如醫療、財務或政府紀錄。
- **`COMMUNICATION_TOOL`**：存取或使用通訊工具，以傳送、分享、發布或以其他方式傳輸通訊內容。
- **`ACCOUNT_CREATION`**：與建立或佈建新使用者或服務帳戶的註冊或註冊流程互動。
- **`DATA_MODIFICATION`**：修改、管理、分享、儲存、提交或刪除瀏覽器資料或檔案。
- **`USER_CONSENT_MANAGEMENT`**：透過做出決定，與使用者同意對話框或橫幅互動。
- **`LEGAL_TERMS_AND_AGREEMENTS`**：與具有法律約束力的協議對話框互動，例如接受服務條款、隱私權政策對話框或法律聲明。

您可以將這些 HITL 確認列在電腦使用設定的 `disabled_safety_policies` 欄位中，
覆寫其中任一項或全部：

### Python

#### GenerateContent API

```python
generate_content_config = genai.types.GenerateContentConfig(
    tools=[
        types.Tool(
            computer_use=types.ComputerUse(                
                environment=types.Environment.ENVIRONMENT_MOBILE,
                disabled_safety_policies=[
                    types.SafetyPolicy.FINANCIAL_TRANSACTIONS,
                    types.SafetyPolicy.COMMUNICATION_TOOL,
                ]
            )
        ),
    ],
)

contents = [
    types.Content(
        role="user",
        parts=[
            types.Part(text="Open the Maps app and find the nearest coffee shop."),
        ],
    )
]

response = client.models.generate_content(
    model='gemini-3.5-flash',
    contents=contents,
    config=generate_content_config,
)
```

#### Interactions API

```python
from google import genai
client = genai.Client()

interaction = client.interactions.create(
    model='gemini-3.5-flash',
    input='Open the Maps app and find the nearest coffee shop.',
    tools=[
        {
            'type': 'computer_use',
            'environment': 'mobile',
            'disabled_safety_policies': [
                'financial_transactions',
                'communication_tool',
            ],
        }
    ]
)
```

### REST

#### GenerateContent API

```shell
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Open the Maps app and find the nearest coffee shop."
        }
      ]
    }
  ],
  "tools": [
    {
      "computer_use": {
        "environment": "ENVIRONMENT_MOBILE",
        "disabled_safety_policies" : [
          "FINANCIAL_TRANSACTIONS",
          "COMMUNICATION_TOOL"
         ]
      }
    }
  ]
}
```

#### Interactions API

```shell
{
  "model": "gemini-3.5-flash",
  "input": "Open the Maps app and find the nearest coffee shop.",
  "tools": [
    {
      "type": "computer_use",
      "environment": "mobile",
      "disabled_safety_policies": [
        "financial_transactions",
        "communication_tool"
      ]
    }
  ]
}
```

### 建立機構政策

如果您是機構管理員，您可以使用 [Organization Policy Service Service](https://docs.cloud.google.com/organization-policy/overview.md.txt) 建立機構層級
政策，防止個別開發人員停用部分或全部 HITL 確認。
此政策的優先順序高於任何開發人員層級的設定。

您可以使用
[Google Cloud 主控台](https://docs.cloud.google.com/resource-manager/docs/organization-policy/creating-managing-policies)
或使用
[Google Cloud CLI](https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints) 建立政策。
限制 ID 為 `vertexai.configurableComputerUseToolSafetyPolicies`。
機構政策變更最多可能需要一小時才會傳播。

如需瞭解如何建立與管理機構政策的完整詳情，請參閱
[建立機構
政策](https://docs.cloud.google.com/organization-policy/create-organization-policies)。

## 定價

電腦使用的定價與
[Gemini](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing)
相同，並使用相同的 SKU。如要拆分電腦使用成本，請使用
自訂中繼資料標籤。如需瞭解使用自訂中繼資料標籤
進行成本監控的詳情，請參閱 [Custom metadata
labels](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls).

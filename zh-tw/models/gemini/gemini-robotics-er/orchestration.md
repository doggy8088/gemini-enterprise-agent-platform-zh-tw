---
title: "任務編排"
original_title: "Task Orchestration"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/orchestration"
lastmod: "2026-11-20T00:25:09+00:00"
---

> [!NOTE]
> **注意：** 本頁是 [Gemini Robotics ER 2](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt) 文件的一部分。執行這些範例之前，請先完成[開始使用前](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt#before-you-begin)的設定。

Gemini Robotics ER 2 能規劃任務並推理空間，推斷應採取哪些動作、應移動哪些物件來達成目標。本頁展示一個範例，透過自訂機器人 API [驅動取放操作](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/orchestration.md.txt#calling-custom-robot-api)，編排將物品放入碗中的任務。

如需完整可執行的程式碼，請參閱
[Robotics cookbook](https://github.com/google-gemini/robotics-samples/blob/main/Getting%20Started/gemini_robotics_er.ipynb)。

## 呼叫自訂機器人 API

本範例示範如何以自訂機器人 API 進行任務編排，介紹一個專為取放操作設計的模擬 API。任務是拿起藍色方塊並放入橘色碗中：

![方塊與碗的圖片](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/images/robot-api-example.png)

本範例使用下列模擬機器人 API 與工具定義。模型不以文字傳回動作序列，而是透過 Google Gen AI SDK 的函式呼叫介面呼叫這些函式：

### Python

```python
from google import genai
from google.genai import types

client = genai.Client(
    enterprise=True,
    project="your-project-id",
    location="global",
)

def move(x, y, high):
    print(f"Mock Robot: Moving to coordinates: {x}, {y}, {'high above table' if high else 'down at table level'}")

def setGripperState(opened):
    print(f"Mock Robot: {'Opening gripper' if opened else 'Closing gripper'}")

robot_origin_y = 300
robot_origin_x = 500

move_declaration = types.FunctionDeclaration(
    name="move",
    description="Moves the arm to the given coordinates.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "x": types.Schema(type=types.Type.INTEGER, description="X coordinate relative to the origin"),
            "y": types.Schema(type=types.Type.INTEGER, description="Y coordinate relative to the origin"),
            "high": types.Schema(type=types.Type.BOOLEAN, description="Set to True to lift the robot arm above the scene. Set to False to place the gripper on the surface."),
        },
        required=["x", "y", "high"],
    ),
)

set_gripper_state_declaration = types.FunctionDeclaration(
    name="setGripperState",
    description="Opens or closes the robot's gripper.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "opened": types.Schema(type=types.Type.BOOLEAN, description="True opens the gripper, False closes the gripper."),
        },
        required=["opened"],
    ),
)

robot_tools = types.Tool(function_declarations=[move_declaration, set_gripper_state_declaration])
```

下列範例將提示詞與圖片連同工具定義一起傳送給模型，然後執行一個代理迴圈：每次模型回應後，執行模型請求的任何函式呼叫（`move`、`setGripperState`），將結果傳回模型，並重複此過程，直到模型不再呼叫函式或達到步驟上限為止。

### Python

```python
with open("robot-api-example.png", "rb") as f:
    img_bytes = f.read()

prompt = (
    "You are a robotic arm with six degrees-of-freedom. "
    f"The origin point for calculating the moves is at normalized point y={robot_origin_y}, x={robot_origin_x}. "
    "Use this as the new (0,0) for calculating moves, allowing x and y to be negative.\n\n"
    "Find the blue block and the orange bowl. Calculate their coordinates relative to the origin.\n"
    "Perform a pick and place operation where you pick up the blue block and place it into the orange bowl. "
    "Call the appropriate sequence of functions to complete this operation."
)

contents = [
    types.Content(role="user", parts=[
        types.Part.from_bytes(data=img_bytes, mime_type="image/png"),
        types.Part(text=prompt),
    ])
]

print("\n--- Executing Orchestrated Plan ---")

max_steps = 15  # Safety limit to prevent infinite loops
step_count = 0

# The agentic loop
while step_count < max_steps:
    step_count += 1

    response = client.models.generate_content(
        model="gemini-robotics-er-2-preview",
        contents=contents,
        config=types.GenerateContentConfig(
            tools=[robot_tools],
            thinking_config=types.ThinkingConfig(
                thinking_level=types.ThinkingLevel.LOW
            ),
        ),
    )

    # Add the model response to the conversation history
    contents.append(response.candidates[0].content)

    # Check for function calls
    function_calls = [
        part for part in response.candidates[0].content.parts if part.function_call
    ]

    if not function_calls:
        # The model is done calling functions
        print("Sequence complete.")
        print(f"Model Summary: {response.text}")
        break

    # Execute function calls and collect results
    function_response_parts = []
    for part in function_calls:
        fc = part.function_call
        if fc.name == "move":
            move(**fc.args)
        elif fc.name == "setGripperState":
            setGripperState(**fc.args)

        function_response_parts.append(
            types.Part.from_function_response(
                name=fc.name,
                response={"status": "success"},
            )
        )

    # Send the function results back to the model
    contents.append(types.Content(role="user", parts=function_response_parts))
```

以下顯示模型根據提示詞與模擬機器人 API 可能產生的輸出。輸出包含模型依序串連的機器人函式呼叫結果：

    --- Executing Orchestrated Plan ---
    Mock Robot: Opening gripper
    Mock Robot: Moving to coordinates: 160, 440, high above table
    Mock Robot: Moving to coordinates: 160, 440, down at table level
    Mock Robot: Closing gripper
    Mock Robot: Moving to coordinates: 160, 440, high above table
    Mock Robot: Moving to coordinates: -250, 60, high above table
    Mock Robot: Moving to coordinates: -250, 60, down at table level
    Mock Robot: Opening gripper
    Mock Robot: Moving to coordinates: -250, 60, high above table
    Sequence complete.
    Model Summary: I have completed the task of picking up the blue block and placing it into the orange bowl.

## 後續步驟

如需進一步瞭解 Gemini Robotics ER 2，請參閱下列資源：

- [影片理解](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/video-understanding.md.txt)：從影片追蹤任務進度。
- [空間推理](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/spatial.md.txt)：指向、追蹤與邊界框範例。
- [代理能力](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er/agentic.md.txt)：程式碼執行、儀器讀取與圖片標註。
- [Gemini Robotics ER 2 總覽](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/gemini-robotics-er.md.txt)：功能與快速入門。
- [Gemini Robotics ER 2 模型資訊](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/robotics-er-2.md.txt)：技術規格、token 限制與支援的功能。

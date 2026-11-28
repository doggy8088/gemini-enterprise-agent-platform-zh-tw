---
title: "圖片生成"
original_title: "Image Generation"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/image-generation"
lastmod: "2026-11-24T17:57:18+00:00"
---

> [!NOTE]
> 如需 Gemini 圖片生成的範例，請在下列任一環境中執行「Gemini Nano Banana 2.1 in Gemini Enterprise Agent Platform」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fvision%2Fgetting-started%2Fgemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/vision/getting-started/gemini_nano_banana_2_1_image_gen.ipynb)

您可以使用 Gemini 根據文字提示詞生成圖片。支援的介面包括 Google Cloud 主控台與 Agent Platform API。

下列 Gemini 模型支援圖片生成：

#### 點按展開支援的模型

- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)

如需 Gemini 模型功能的詳細資訊，請參閱 [Gemini 模型](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models#gemini-models)。

## 生成圖片

以下說明如何使用 Agent Studio 或 API 生成圖片。

如需提示詞最佳實務的詳細資訊，請參閱[設計多模態提示詞](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/design-multimodal-prompts#fundamentals)。

### Console

如要使用 Gemini 生成圖片，請執行下列步驟：

1. 開啟 [**Agent Studio \> Create prompt**](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)。
2. 點按 **Switch model**，然後選取顯示的其中一個模型。
3. 在 **Outputs** 面板中，從下拉式選單選取 **Image and text**。
4. 在 **Write a prompt** 文字區域中，寫下您要生成的圖片描述。
5. 點按 **Prompt** () 按鈕。


Gemini 會根據您的描述生成圖片。此過程需要幾秒鐘，但視容量而定，速度可能相對較慢。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需詳細資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    import os
    from io import BytesIO

    from google import genai
    from google.genai.types import GenerateContentConfig, Modality
    from PIL import Image

    client = genai.Client()

    response = client.models.generate_content(
        model="gemini-3.1-flash-image",
        contents=("Generate an image of the Eiffel tower with fireworks in the background."),
        config=GenerateContentConfig(
            response_modalities=[Modality.TEXT, Modality.IMAGE],
        ),
    )
    for part in response.candidates[0].content.parts:
        if part.text:
            print(part.text)
        elif part.inline_data:
            image = Image.open(BytesIO((part.inline_data.data)))
            # Ensure the output directory exists
            output_dir = "output_folder"
            os.makedirs(output_dir, exist_ok=True)
            image.save(os.path.join(output_dir, "example-image-eiffel-tower.png"))

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需詳細資訊，請參閱 [SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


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
    	"os"

    	"google.golang.org/genai"
    )

    // generateMMFlashWithText demonstrates how to generate both text and image outputs.
    func generateMMFlashWithText(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-2.5-flash-image"
    	contents := []*genai.Content{
    		{
    			Parts: []*genai.Part{
    				{Text: "Generate an image of the Eiffel tower with fireworks in the background."},
    			},
    			Role: genai.RoleUser,
    		},
    	}

    	resp, err := client.Models.GenerateContent(ctx,
    		modelName,
    		contents,
    		&genai.GenerateContentConfig{
    			ResponseModalities: []string{
    				string(genai.ModalityText),
    				string(genai.ModalityImage),
    			},
    			CandidateCount: int32(1),
    			SafetySettings: []*genai.SafetySetting{
    				{Method: genai.HarmBlockMethodProbability},
    				{Category: genai.HarmCategoryDangerousContent},
    				{Threshold: genai.HarmBlockThresholdBlockMediumAndAbove},
    			},
    		},
    	)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil {
    		return fmt.Errorf("no candidates returned")
    	}
    	var fileName string
    	for _, part := range resp.Candidates[0].Content.Parts {
    		if part.Text != "" {
    			fmt.Fprintln(w, part.Text)
    		} else if part.InlineData != nil {
    			fileName = "example-image-eiffel-tower.png"
    			if err := os.WriteFile(fileName, part.InlineData.Data, 0o644); err != nil {
    				return fmt.Errorf("failed to save image: %w", err)
    			}
    		}
    	}
    	fmt.Fprintln(w, fileName)

    	// Example response:
    	// I will generate an image of the Eiffel Tower at night, with a vibrant display of
    	// colorful fireworks exploding in the dark sky behind it.
    	// ....
    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如需詳細資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const fs = require('fs');
    const {GoogleGenAI, Modality} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION =
      process.env.GOOGLE_CLOUD_LOCATION || 'us-central1';

    async function generateImage(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const response = await client.models.generateContentStream({
        model: 'gemini-2.5-flash-image',
        contents:
          'Generate an image of the Eiffel tower with fireworks in the background.',
        config: {
          responseModalities: [Modality.TEXT, Modality.IMAGE],
        },
      });

      const generatedFileNames = [];
      let imageIndex = 0;

      for await (const chunk of response) {
        const text = chunk.text;
        const data = chunk.data;
        if (text) {
          console.debug(text);
        } else if (data) {
          const outputDir = 'output-folder';
          if (!fs.existsSync(outputDir)) {
            fs.mkdirSync(outputDir, {recursive: true});
          }
          const fileName = `${outputDir}/generate_content_streaming_image_${imageIndex++}.png`;
          console.debug(`Writing response image to file: ${fileName}.`);
          try {
            fs.writeFileSync(fileName, data);
            generatedFileNames.push(fileName);
          } catch (error) {
            console.error(`Failed to write image file ${fileName}:`, error);
          }
        }
      }

      // Example response:
      //  I will generate an image of the Eiffel Tower at night, with a vibrant display of
      //  colorful fireworks exploding in the dark sky behind it. The tower will be
      //  illuminated, standing tall as the focal point of the scene, with the bursts of
      //  light from the fireworks creating a festive atmosphere.

      return generatedFileNames;
    }

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需詳細資訊，請參閱 [SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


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
    import com.google.genai.types.Blob;
    import com.google.genai.types.Candidate;
    import com.google.genai.types.Content;
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.Part;
    import com.google.genai.types.SafetySetting;
    import java.awt.image.BufferedImage;
    import java.io.ByteArrayInputStream;
    import java.io.File;
    import java.io.IOException;
    import java.util.ArrayList;
    import java.util.List;
    import javax.imageio.ImageIO;

    public class ImageGenMmFlashWithText {

      public static void main(String[] args) throws IOException {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash-image";
        String outputFile = "resources/output/example-image-eiffel-tower.png";
        generateContent(modelId, outputFile);
      }

      // Generates an image with text input
      public static void generateContent(String modelId, String outputFile) throws IOException {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client = Client.builder().location("global").vertexAI(true).build()) {

          GenerateContentConfig contentConfig =
              GenerateContentConfig.builder()
                  .responseModalities("TEXT", "IMAGE")
                  .candidateCount(1)
                  .safetySettings(
                      SafetySetting.builder()
                          .method("PROBABILITY")
                          .category("HARM_CATEGORY_DANGEROUS_CONTENT")
                          .threshold("BLOCK_MEDIUM_AND_ABOVE")
                          .build())
                  .build();

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId,
                  "Generate an image of the Eiffel tower with fireworks in the background.",
                  contentConfig);

          // Get parts of the response
          List<Part> parts =
              response
                  .candidates()
                  .flatMap(candidates -> candidates.stream().findFirst())
                  .flatMap(Candidate::content)
                  .flatMap(Content::parts)
                  .orElse(new ArrayList<>());

          // For each part print text if present, otherwise read image data if present and
          // write it to the output file
          for (Part part : parts) {
            if (part.text().isPresent()) {
              System.out.println(part.text().get());
            } else if (part.inlineData().flatMap(Blob::data).isPresent()) {
              BufferedImage image =
                  ImageIO.read(new ByteArrayInputStream(part.inlineData().flatMap(Blob::data).get()));
              ImageIO.write(image, "png", new File(outputFile));
            }
          }

          System.out.println("Content written to: " + outputFile);
          // Example response:
          // Here is the Eiffel Tower with fireworks in the background...
          //
          // Content written to: resources/output/example-image-eiffel-tower.png
        }
      }
    }

### REST


在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${API_ENDPOINT}:generateContent \
  -d '{
    "contents": {
      "role": "USER",
      "parts": [
        {
          "text": "Create a tutorial explaining how to make a peanut butter and jelly sandwich in three easy steps."
        }
      ]
    },
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"],
      "imageConfig": {
        "aspectRatio": "16:9",
      },
     },
     "safetySettings": {
      "method": "PROBABILITY",
      "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
      "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
  }' 2>/dev/null >response.json
```


Gemini 會根據您的描述生成圖片。此過程需要幾秒鐘，但視容量而定，速度可能相對較慢。

<br />

## 生成交錯的圖片與文字

您可以使用 Gemini 生成與文字回應交錯的圖片。例如，您可以為生成的食譜的每個步驟生成圖片，無須向模型提出個別請求。

下列 Gemini 模型支援生成交錯的圖片與文字：

#### 點按展開支援的模型

- [`gemini-nano-banana-2.1`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt)
- [`gemini-3.1-flash-lite-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt)
- [`gemini-3.1-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt)
- [`gemini-3-pro-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt)
- [`gemini-2.5-flash-image`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/2-5-flash-image.md.txt)

### Console

如要生成與文字回應交錯的圖片，請執行下列步驟：

1. 開啟 [**Agent Studio \> Create prompt**](https://console.cloud.google.com/agent-platform/studio/multimodal;mode=prompt)。
2. 點按 **Switch model**，然後選取顯示的其中一個模型。
3. 在 **Outputs** 面板中，從下拉式選單選取 **Image and text**。
4. Write a description of the image you want to generate in the text area of the **Write a prompt** text area. For example, "Create a tutorial explaining how to make a peanut butter and jelly sandwich in three steps. For each step, provide a title with the number of the step, an explanation, and also generate an image, generate each image in a 1:1 aspect ratio."
5. 點按 **Prompt** () 按鈕。


Gemini 會根據您的描述生成回應。此過程需要幾秒鐘，但視容量而定，速度可能相對較慢。

### Python

#### 安裝

```
pip install --upgrade google-genai
```


如需詳細資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/python-genai/)。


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
    from google.genai.types import GenerateContentConfig, Modality
    from PIL import Image
    from io import BytesIO

    client = genai.Client()

    response = client.models.generate_content(
        model="gemini-3.1-flash-image",
        contents=(
            "Generate an illustrated recipe for a paella."
            "Create images to go alongside the text as you generate the recipe"
        ),
        config=GenerateContentConfig(response_modalities=[Modality.TEXT, Modality.IMAGE]),
    )
    with open("output_folder/paella-recipe.md", "w") as fp:
        for i, part in enumerate(response.candidates[0].content.parts):
            if part.text is not None:
                fp.write(part.text)
            elif part.inline_data is not None:
                image = Image.open(BytesIO((part.inline_data.data)))
                image.save(f"output_folder/example-image-{i+1}.png")
                fp.write(f"![image](example-image-{i+1}.png)")

### Java

瞭解如何安裝或更新 [Java](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需詳細資訊，請參閱 [SDK 參考文件](https://central.sonatype.com/artifact/com.google.genai/google-genai)。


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
    import com.google.genai.types.Blob;
    import com.google.genai.types.Candidate;
    import com.google.genai.types.Content;
    import com.google.genai.types.GenerateContentConfig;
    import com.google.genai.types.GenerateContentResponse;
    import com.google.genai.types.Part;
    import java.awt.image.BufferedImage;
    import java.io.BufferedWriter;
    import java.io.ByteArrayInputStream;
    import java.io.File;
    import java.io.FileWriter;
    import java.io.IOException;
    import java.util.ArrayList;
    import java.util.List;
    import javax.imageio.ImageIO;

    public class ImageGenMmFlashTextAndImageWithText {

      public static void main(String[] args) throws IOException {
        // TODO(developer): Replace these variables before running the sample.
        String modelId = "gemini-2.5-flash-image";
        String outputFile = "resources/output/paella-recipe.md";
        generateContent(modelId, outputFile);
      }

      // Generates text and image with text input
      public static void generateContent(String modelId, String outputFile) throws IOException {
        // Client Initialization. Once created, it can be reused for multiple requests.
        try (Client client = Client.builder().location("global").vertexAI(true).build()) {

          GenerateContentResponse response =
              client.models.generateContent(
                  modelId,
                  Content.fromParts(
                      Part.fromText("Generate an illustrated recipe for a paella."),
                      Part.fromText(
                          "Create images to go alongside the text as you generate the recipe.")),
                  GenerateContentConfig.builder().responseModalities("TEXT", "IMAGE").build());

          try (BufferedWriter writer = new BufferedWriter(new FileWriter(outputFile))) {

            // Get parts of the response
            List<Part> parts =
                response
                    .candidates()
                    .flatMap(candidates -> candidates.stream().findFirst())
                    .flatMap(Candidate::content)
                    .flatMap(Content::parts)
                    .orElse(new ArrayList<>());

            int index = 1;
            // For each part print text if present, otherwise read image data if present and
            // write it to the output file
            for (Part part : parts) {
              if (part.text().isPresent()) {
                writer.write(part.text().get());
              } else if (part.inlineData().flatMap(Blob::data).isPresent()) {
                BufferedImage image =
                    ImageIO.read(new ByteArrayInputStream(part.inlineData().flatMap(Blob::data).get()));
                ImageIO.write(
                    image, "png", new File("resources/output/example-image-" + index + ".png"));
                writer.write("![image](example-image-" + index + ".png)");
              }
              index++;
            }

            System.out.println("Content written to: " + outputFile);

            // Example response:
            // A markdown page for a Paella recipe(`paella-recipe.md`) has been generated.
            // It includes detailed steps and several images illustrating the cooking process.
            //
            // Content written to:  resources/output/paella-recipe.md
          }
        }
      }
    }

### Go

瞭解如何安裝或更新 [Go](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/sdks/overview)。


如需詳細資訊，請參閱 [SDK 參考文件](https://pkg.go.dev/google.golang.org/genai)。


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
    	"os"
    	"path/filepath"

    	"google.golang.org/genai"
    )

    // generateMMFlashTxtImgWithText demonstrates how to generate an illustrated recipe
    // combining text and image outputs into a markdown file.
    func generateMMFlashTxtImgWithText(w io.Writer) error {
    	ctx := context.Background()

    	client, err := genai.NewClient(ctx, &genai.ClientConfig{
    		HTTPOptions: genai.HTTPOptions{APIVersion: "v1"},
    	})
    	if err != nil {
    		return fmt.Errorf("failed to create genai client: %w", err)
    	}

    	modelName := "gemini-2.5-flash-image"
    	contents := []*genai.Content{
    		{
    			Parts: []*genai.Part{
    				{Text: "Generate an illustrated recipe for a paella. " +
    					"Create images to go alongside the text as you generate the recipe."},
    			},
    			Role: genai.RoleUser,
    		},
    	}

    	resp, err := client.Models.GenerateContent(ctx,
    		modelName,
    		contents,
    		&genai.GenerateContentConfig{
    			ResponseModalities: []string{
    				string(genai.ModalityText),
    				string(genai.ModalityImage),
    			},
    			CandidateCount: int32(1),
    		},
    	)
    	if err != nil {
    		return fmt.Errorf("failed to generate content: %w", err)
    	}

    	if len(resp.Candidates) == 0 || resp.Candidates[0].Content == nil {
    		return fmt.Errorf("no candidates returned")
    	}

    	outputFolder := ""

    	// Create the markdown file
    	mdFile := filepath.Join(outputFolder, "paella-recipe.md")
    	fp, err := os.Create(mdFile)
    	if err != nil {
    		return fmt.Errorf("failed to create markdown file: %w", err)
    	}
    	defer fp.Close()

    	for i, part := range resp.Candidates[0].Content.Parts {
    		if part.Text != "" {
    			if _, err := fp.WriteString(part.Text); err != nil {
    				return fmt.Errorf("failed to write text: %w", err)
    			}
    		} else if part.InlineData != nil {
    			imgFile := filepath.Join(outputFolder, fmt.Sprintf("example-image-%d.png", i+1))
    			if err := os.WriteFile(imgFile, part.InlineData.Data, 0644); err != nil {
    				return fmt.Errorf("failed to save image: %w", err)
    			}
    			if _, err := fp.WriteString(fmt.Sprintf("![image](%s)", filepath.Base(imgFile))); err != nil {
    				return fmt.Errorf("failed to write image reference: %w", err)
    			}
    		}
    	}

    	fmt.Fprintln(w, mdFile)

    	// Example response:
    	//  A markdown page for a Paella recipe (`paella-recipe.md`) has been generated.
    	//  It includes detailed steps and several images illustrating the cooking process.
    	return nil
    }

### Node.js

#### 安裝

```
npm install @google/genai
```


如需詳細資訊，請參閱 [SDK 參考文件](https://googleapis.github.io/js-genai/)。


設定環境變數，以便搭配 Vertex AI 使用 Google Gen AI SDK：

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

<br />

    const fs = require('fs');
    const {GoogleGenAI, Modality} = require('@google/genai');

    const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
    const GOOGLE_CLOUD_LOCATION =
      process.env.GOOGLE_CLOUD_LOCATION || 'us-central1';

    async function savePaellaRecipe(response) {
      const parts = response.candidates[0].content.parts;

      let mdText = '';
      const outputDir = 'output-folder';

      for (let i = 0; i < parts.length; i++) {
        const part = parts[i];

        if (part.text) {
          mdText += part.text + '\n';
        } else if (part.inlineData) {
          if (!fs.existsSync(outputDir)) {
            fs.mkdirSync(outputDir, {recursive: true});
          }
          const imageBytes = Buffer.from(part.inlineData.data, 'base64');
          const imagePath = `example-image-${i + 1}.png`;
          const saveImagePath = `${outputDir}/${imagePath}`;

          fs.writeFileSync(saveImagePath, imageBytes);
          mdText += `![image](./${imagePath})\n`;
        }
      }
      const mdFile = `${outputDir}/paella-recipe.md`;

      fs.writeFileSync(mdFile, mdText);
      console.log(`Saved recipe to: ${mdFile}`);
    }

    async function generateImage(
      projectId = GOOGLE_CLOUD_PROJECT,
      location = GOOGLE_CLOUD_LOCATION
    ) {
      const client = new GoogleGenAI({
        vertexai: true,
        project: projectId,
        location: location,
      });

      const response = await client.models.generateContent({
        model: 'gemini-2.5-flash-image',
        contents:
          'Generate an illustrated recipe for a paella. Create images to go alongside the text as you generate the recipe',
        config: {
          responseModalities: [Modality.TEXT, Modality.IMAGE],
        },
      });
      console.log(response);

      await savePaellaRecipe(response);

      return response;
    }
    // Example response:
    //  A markdown page for a Paella recipe(`paella-recipe.md`) has been generated.
    //  It includes detailed steps and several images illustrating the cooking process.

### REST


在終端機中執行下列指令，即可在目前目錄中建立或覆寫此檔案：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://${API_ENDPOINT}:generateContent \
  -d '{
    "contents": {
      "role": "USER",
      "parts": [
        {
          "text": "Generate an illustrated recipe for a paella. Create images to
          go alongside the text as you generate the recipe."
        }
      ]
    },
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"],
      "imageConfig": {
        "aspectRatio": "16:9",
      },
    },
    "safetySettings": {
      "method": "PROBABILITY",
      "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
      "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
  }' 2>/dev/null >response.json
```


Gemini 會根據您的描述生成圖片。此過程需要幾秒鐘，但視容量而定，速度可能相對較慢。

<br />

## 將生成的圖片儲存至 Cloud Storage

您不必在回應中內嵌傳回原始的 base64 編碼圖片位元組，而是可以設定 `generateContent` 與 `streamGenerateContent` 請求，將生成的圖片直接寫入 Cloud Storage 值區，並在 `fileData.fileUri` 中傳回物件 URI。

下列 Gemini 模型支援 Cloud Storage 輸出保存：

- [Gemini Nano Banana 2.1](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/nano-banana-2-1.md.txt) (`gemini-nano-banana-2.1`)
- [Gemini 3.1 Flash Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image.md.txt) (`gemini-3.1-flash-image`)
- [Gemini 3.1 Flash-Lite Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-lite-image.md.txt) (`gemini-3.1-flash-lite-image`)
- [Gemini 3 Pro Image](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image.md.txt) (`gemini-3-pro-image`)

### 必要條件

在送出啟用 Cloud Storage 輸出保存的請求之前，請確認驗證該請求的主體在目的地 Cloud Storage 值區上具有下列 Identity and Access Management 權限：

- `storage.objects.create`（包含於 Storage Object Creator 角色等角色中，`roles/storage.objectCreator`）

在生成圖片之前，服務會使用呼叫者的憑證，驗證目標 Cloud Storage 值區上的 `storage.objects.create` 權限。如果 Cloud Storage 值區不存在、呼叫者缺少寫入權限，或 VPC Service Controls 邊界封鎖了寫入，請求會在生成前失敗，並傳回 `403 PERMISSION_DENIED` 錯誤。

### 送出啟用 Cloud Storage 輸出的請求

如要將生成的圖片直接寫入 Cloud Storage，請在 `generateContent` 或 `streamGenerateContent` 請求中設定下列兩個欄位：

- 將 `outputConfig.outputUriPrefix` 設定為您的目的地 Cloud Storage 值區或資料夾前置字串（例如 `gs://BUCKET_NAME/PREFIX/`）。
- 將 `generationConfig.responseFormat[].image.delivery` 設定為 `"URI"`。

下列 REST 請求會生成一張圖片，並將其直接寫入 Cloud Storage 值區：

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-nano-banana-2.1:generateContent" \
  -d '{
    "contents": [
      {
        "role": "USER",
        "parts": [
          {
            "text": "Create an architectural rendering of a sustainable glass greenhouse in alpine snow."
          }
        ]
      }
    ],
    "generationConfig": {
      "responseModalities": ["TEXT", "IMAGE"],
      "responseFormat": [
        {
          "image": {
            "delivery": "URI"
          }
        }
      ]
    },
    "outputConfig": {
      "outputUriPrefix": "gs://BUCKET_NAME/PREFIX/"
    }
  }'
```

請取代下列值：

- <var translate="no">PROJECT_ID</var>：您的 Google Cloud 專案 ID。
- <var translate="no">BUCKET_NAME</var>：目的地 Cloud Storage 值區的名稱。
- <var translate="no">PREFIX</var>：Cloud Storage 值區內選用的資料夾路徑前置字串（例如 `outputs`）。

服務會使用命名模式 `gs://BUCKETNAME/PREFIX/imageGENERATIONID.EXTENSION`，將每個生成的圖片部分寫入 Cloud Storage（當回應包含多個候選結果時*附加* `CANDIDATEINDEX`，當候選結果包含多張圖片時*附加* `IMAGE_INDEX`），並在 `fileData` 中傳回 URI：

```json
{
  "candidates": [
    {
      "content": {
        "role": "model",
        "parts": [
          {
            "fileData": {
              "mimeType": "image/png",
              "fileUri": "gs://my-bucket/outputs/image_1234567890.png"
            }
          }
        ]
      }
    }
  ]
}
```

當您設定 Cloud Storage 輸出傳遞時，服務會以下列方式處理回應：

- **混合文字與圖片回應**：`TEXT` 與 `IMAGE` 回應中的文字部分會維持內嵌於 `parts[].text`。只有生成的圖片部分會寫入 Cloud Storage，並以 `parts[].fileData` 物件傳回。
- **思考圖片**：當 `generationConfig.thinkingConfig.includeThoughts` 設定為 `true` 時，中間思考圖片（`parts[].thought: true`）也會使用 `thoughtimageGENERATION_ID` 前置字串寫入 Cloud Storage，並以 `parts[].fileData` 物件傳回。
- **串流回應（`streamGenerateContent`）**：每張生成的圖片都會在參照其 `fileData.fileUri` 的回應區塊送出之前，先寫入 Cloud Storage。
- **無圖片回應**：如果請求只傳回文字，或被安全篩選器封鎖，則不會有任何物件寫入 Cloud Storage。
- **加密與保留**：寫入的物件會繼承目的地 Cloud Storage 值區的加密設定，包括客戶管理的加密金鑰 (CMEK)，並遵循 Cloud Storage 值區的生命週期管理規則。

### 限制

Cloud Storage 輸出有下列限制：

- **使用跨專案 Cloud Storage 值區的多回合編輯**：
  服務會使用送出請求之主體的憑證寫入生成的圖片。然而，當多回合對話中的後續請求以 `fileData.fileUri` 參照某張生成的圖片時，服務會使用呼叫專案的 Gemini Enterprise Agent Platform 服務代理程式（`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`）讀取該物件。如果目的地 Cloud Storage 值區位於不同的專案，且服務代理程式在該 Cloud Storage 值區上不具有 `storage.objects.get` 權限，即使原始寫入成功，後續請求仍會失敗，並傳回 `403 PERMISSION_DENIED` 錯誤。

  如要在多回合編輯中將生成的圖片用作輸入，請授予服務代理程式目的地 Cloud Storage 值區的讀取權限（例如 Storage Object Viewer 角色，`roles/storage.objectViewer`）。
## 後續步驟

如需 Gemini 圖片生成的詳細資訊，請參閱下列連結：

- [使用 Gemini 編輯圖片](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-edit-images)

- [Gemini 圖片生成最佳實務](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-best-practices)

- [Gemini 圖片生成限制](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-generation-limitations)

- [Gemini 圖片生成與負責任的 AI](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/gemini-image-responsible-ai.md.txt)
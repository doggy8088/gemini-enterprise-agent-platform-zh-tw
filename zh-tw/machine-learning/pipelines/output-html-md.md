---
title: "輸出 HTML 和 Markdown"
original_title: "Output HTML Md"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/output-html-md"
lastmod: "2026-11-20T00:25:24+00:00"
---

Gemini Enterprise Agent Platform Pipelines 提供一組預先定義的視覺化類型，
用於評估管線工作的結果（例如 `Metrics`、`ClassificationMetrics`）。不過，在許多情況下
需要自訂視覺化內容。Gemini Enterprise Agent Platform Pipelines 提供兩種主要方法
來輸出自訂視覺化成品：Markdown 與 HTML 檔案。

### 匯入必要的相依元件

在開發環境中匯入必要的相依元件。

```python
from kfp import dsl
from kfp.dsl import (
    Output,
    HTML,
    Markdown
)
```

### 輸出 HTML

如要匯出 HTML 檔案，請使用 `Output[HTML]` 成品定義元件。
您也必須將 HTML 內容寫入成品的路徑。在這個範例中，
您使用字串變數來表示 HTML 內容。


> [!NOTE]
> **注意：**HTML 和 Markdown 檔案會儲存在 Cloud Storage 中 `pipeline_root` 路徑下。您必須具備足夠的 Cloud Storage bucket 權限，才能查看視覺化內容。

<br />

```python
@dsl.component
def html_visualization(html_artifact: Output[HTML]):
    public_url = 'https://user-images.githubusercontent.com/37026441/140434086-d9e1099b-82c7-4df8-ae25-83fda2929088.png'
    html_content = \
      '<html><head></head><body><h1>Global Feature Importance</h1>\n<img src="{}" width="97%"/></body></html>'.format(public_url)
    with open(html_artifact.path, 'w') as f:
        f.write(html_content)
```

**Google Cloud 控制台中的 HTML 成品：**

![HTML artifact in the console](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/pipeline-html-artifact.png)

**Google Cloud 控制台中的 HTML 成品資訊：**

![HTML artifact info in the console](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/html-artifact-info.png)

**按一下「View HTML」，在新分頁中開啟 HTML 檔案**

![HTML artifact info in the console](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/open-html.png)

### 輸出 Markdown

如要匯出 Markdown 檔案，請使用 `Output[Markdown]` 成品定義元件。
您也必須將 Markdown 內容寫入成品的路徑。在這個範例中，
您使用字串變數來表示 Markdown 內容。


> [!NOTE]
> **注意：**HTML 和 Markdown 檔案會儲存在 Cloud Storage 中 `pipeline_root` 路徑下。您必須具備足夠的 Cloud Storage bucket 權限，才能查看視覺化內容。

<br />

```python
@dsl.component
def markdown_visualization(markdown_artifact: Output[Markdown]):
    import urllib.request

    with urllib.request.urlopen('https://gist.githubusercontent.com/zijianjoy/a288d582e477f8021a1fcffcfd9a1803/raw/68519f72abb59152d92cf891b4719cd95c40e4b6/table_visualization.md') as table:
        markdown_content = table.read().decode('utf-8')
        with open(markdown_artifact.path, 'w') as f:
            f.write(markdown_content)
```

**Google Cloud 控制台中的 Markdown 成品：**

![Markdown artifact in the console](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/pipeline-markdown-artifact.png)

**Google Cloud 控制台中的 Markdown 成品資訊：**

![Markdown artifact info in the console](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/machine-learning/pipelines/images/md-artifact-info.png)

### 建立管線

定義好使用 HTML 或 Markdown 成品的元件後，請建立並執行使用該元件的管線。

```python
@dsl.pipeline(
    name=f'metrics-visualization-pipeline')
def metrics_visualization_pipeline():
    html_visualization_op = html_visualization()
    markdown_visualization_op = markdown_visualization()
```

提交管線執行後，您可以在 Google Cloud 控制台中查看這次執行的圖表。
這張圖表包含您在對應元件中宣告的 HTML 和 Markdown 成品，
您可以選取這些成品來查看詳細的視覺化內容。
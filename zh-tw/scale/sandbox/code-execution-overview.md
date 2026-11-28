---
title: "程式碼執行總覽"
original_title: "Code Execution overview"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-overview"
lastmod: "2026-11-20T00:25:38+00:00"
---

許多代理程式工作，例如財務計算與資料科學工作流程，都需要代理程式產生並執行程式碼。Code Execution 可讓您的代理程式在安全、隔離且受代管的沙箱環境中執行程式碼。

Code Execution 的功能包括：

- 沙箱可在不到一秒內建立並執行程式碼。

- 沙箱支援檔案輸入與輸出，整個請求或回應上限為 100MB。

- 沙箱可維持其執行狀態（記憶體）最長達 14 天。這個存留時間（TTL）設定可以調整。

> [!NOTE]
> 若要查看使用 Code Execution 的範例，
> 請在下列任一環境中執行「Get started with Code Execution」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)Open in Colab](https://colab.research.google.com/github/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_get_started_with_code_execution.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)Open in Colab Enterprise](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fgenerative-ai%2Fmain%2Fagents%2Fagent_engine%2Ftutorial_get_started_with_code_execution.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)Open
> in Agent Platform Workbench](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/generative-ai/main/agents/agent_engine/tutorial_get_started_with_code_execution.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)View on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/agents/agent_engine/tutorial_get_started_with_code_execution.ipynb)

您不需要將代理程式部署至 Agent Platform 就能使用 Code Execution。您的代理程式可以在任何地方執行，甚至在本機執行。

Code Execution 可搭配任何代理程式框架與任何生成式模型使用。

以下是使用 Code Execution 沙箱的主要操作：

- **Create sandbox**：建立安全、隔離的空間，
  用於執行不受信任或可能有害的程式碼。這種隔離能防止程式碼接觸您系統的資源、
  檔案或網路，從而降低安全風險。當您需要安全地執行程式碼時，
  沙箱至關重要，例如資料科學代理程式、協調指令碼，或開發測試期間。
  沙箱提供受限的檔案系統，且沒有網路存取。

- **Get sandbox**：顯示特定
  Code Execution 沙箱的設定與狀態。您可以查看其目前
  狀態（例如執行中或已停止）與存留時間（TTL）等詳細資訊。這讓您能
  追蹤您的沙箱，並在執行程式碼之前或之後確認其狀態。

- **List sandboxes**：列出您
  專案中的所有 Code Execution 沙箱。您可以依沙箱狀態或類型等條件篩選結果。
  這有助於檢查、監控與管理專案中的眾多沙箱。

- **Execute code**：將您的程式碼連同任何必要的輸入檔案傳送至
  沙箱安全地執行。回應包含執行結果，例如
  標準輸出（`stdout`）、標準錯誤（`stderr`），以及程式碼產生的任何檔案。
  沙箱也可以維持*狀態*，讓後續的
  `Execute Code` 呼叫能接續先前的呼叫。這對
  互動式工作階段，或需要在多次程式碼執行之間維持環境狀態的複雜工作至關重要。

> [!NOTE]
> **注意：** Code Execution 沙箱不支援快照。

## 支援的程式庫

Code Execution 沙箱包含下列依使用情境分類的程式庫。您無法在沙箱環境中安裝自己的程式庫。

### 資料科學與機器學習

本節包含資料分析、操作、機器學習與數值運算不可或缺的程式庫。

#### 核心資料處理與數值運算

- **numpy** (2.1.3)：Python 數值運算的基礎套件，支援大型多維陣列與矩陣，並提供大量可在這些陣列上運作的高階數學函式。
- **pandas** (2.2.3)：強大的資料分析與操作程式庫，提供 DataFrame 與 Series 等資料結構來處理結構化資料。
- **scipy** (1.15.2)：用於數學、科學與工程的開放原始碼軟體生態系。它建立在 NumPy 之上，提供大量易用且高效率的數值常式。
- **pyarrow** (18.1.0)：用於記憶體內資料的跨語言開發平台。特別適合高效率的資料處理與系統間的互通。
- **numexpr** (2.14.1)：NumPy 的快速數值運算式求值器，可最佳化陣列運算。
- **narwhals** (2.19.0)：提供一種撰寫方式，讓程式碼能在多種 DataFrame 程式庫（例如 pandas 與 Polars）上運作。

#### 機器學習框架

- **scikit-learn** (1.6.1)：簡單且高效率的資料探勘與資料分析工具，建立在 NumPy、SciPy 與 matplotlib 之上。
- **tensorflow** (2.20.0)：端對端的開放原始碼機器學習平台。
- **keras** (3.14.0)：高階神經網路 API，以 Python 撰寫，可在 TensorFlow、CNTK 或 Theano 之上執行。
- **xgboost** (3.2.0)：最佳化的分散式梯度提升程式庫，設計目標為高效率、彈性與可攜性。
- **thinc** (8.3.13)：輕量級深度學習程式庫，提供優雅、具型別檢查、函數式程式設計風格的 API 來組合模型。

#### 自然語言處理（NLP）

- **nltk** (3.9.1)：建構 Python 程式處理人類語言資料的領先平台。
- **spacy** (3.8.14)：用於 Python 與 Cython 進階自然語言處理的程式庫。
- **spacy-legacy** (3.0.12)：spaCy 的舊版元件。
- **spacy-loggers** (1.0.5)：spaCy 專案的記錄工具。
- **textblob** (0.19.0)：簡化的文字處理程式庫，為常見的 NLP 工作提供簡單的 API。
- **catalogue** (2.0.10)：用於函式登錄的微型程式庫，常用於 NLP 管線。
- **confection** (1.3.3)：設定系統，常用於 spaCy。
- **cymem** (2.0.13)：Cython 的記憶體管理，供 spaCy 使用。
- **murmurhash** (1.0.15)：MurmurHash 的 Cython 繫結，供 spaCy 使用。
- **preshed** (3.0.13)：Cython 雜湊表與布隆過濾器，供 spaCy 使用。
- **srsly** (2.5.3)：現代高效能的 Python 序列化工具。
- **wasabi** (1.1.3)：輕量級主控台輸出與格式化工具。
- **weasel** (1.0.0)：spaCy 專案的命令列介面。

#### 科學與符號運算

- **mpmath** (1.3.0)：用於任意精度實數與複數浮點運算的 Python 程式庫。
- **sympy** (1.13.3)：用於符號數學的 Python 程式庫。
- **networkx** (3.6.1)：用於建立、操作與研究複雜網路的結構、動態與函式的套件。

#### 效能與最佳化

- **numba** (0.64.0)：Python 的即時編譯器，可將一部分 Python 與 NumPy 程式碼轉譯為快速的機器碼。
- **llvmlite** (0.46.0)：輕量級 LLVM Python 繫結，供 Numba 使用。
- **blis** (1.3.3)：BLAS 風格的線性代數程式庫，常用作數值套件的依附元件。
- **opt_einsum** (3.4.0)：最佳化 NumPy、TensorFlow 與其他陣列程式庫中的 einsum 運算式。
- **optree** (0.19.0)：JAX 中最佳化的 PyTree 操作。
- **nvidia-nccl-cu12** (2.29.7)：NVIDIA Collective Communication Library，用於多 GPU 通訊。

#### 統計建模

- **statsmodels** (0.14.6)：提供用於估計多種統計模型的類別與函式，以及進行統計檢定與統計資料探索的功能。
- **patsy** (1.0.2)：用於描述統計模型與建構設計矩陣的 Python 程式庫。

#### 作業研究

- **ortools** (9.14.6206)：Google Optimization Tools，一套用於組合最佳化的工具。

### 視覺化

用於建立靜態、動畫與互動式視覺化的程式庫。

- **matplotlib** (3.10.1)：用於在 Python 中建立靜態、動畫與互動式視覺化的全方位程式庫。
- **matplotlib-inline** (0.2.1)：將 matplotlib 圖表嵌入 Jupyter 筆記本的後端。
- **matplotlib-venn** (1.1.2)：用於繪製文氏圖的程式庫。
- **seaborn** (0.13.2)：以 matplotlib 為基礎的統計資料視覺化程式庫。提供高階介面，可繪製美觀且資訊豐富的統計圖形。
- **plotly** (6.1.2)：互動式繪圖程式庫，可輕鬆在線上與離線建立精美、出版品質的圖表。
- **bokeh** (3.8.2)：互動式視覺化程式庫，以現代網頁瀏覽器為呈現目標。
- **mizani** (0.13.5)：Python 圖形的尺度工具，靈感來自 ggplot2。
- **contourpy** (1.3.1)：提供等高線產生演算法。
- **cycler** (0.12.1)：matplotlib 的可組合樣式循環。
- **fonttools** (4.62.1)：用於操作字型的程式庫。
- **kiwisolver** (1.5.0)：Cassowary 約束求解演算法的高效率 C++ 實作。

### 影像與影片處理

用於處理影像與影片資料的程式庫。

- **opencv-python** (4.11.0.86)：OpenCV 的 Python 繫結；OpenCV 是主要用於即時電腦視覺的程式設計函式庫。
- **pillow** (11.1.0)：Python Imaging Library (PIL) 的友善分支，支援開啟、操作與儲存多種不同的影像檔案格式。
- **imageio** (2.37.0)：用於讀寫各種影像資料的程式庫，包括動畫影像、影片與立體資料。
- **scikit-image** (0.25.2)：影像處理演算法的集合。
- **tifffile** (2026.4.11)：讀寫 TIFF 檔案。

### 檔案處理與 I/O

用於讀取、寫入與操作各種檔案格式的程式庫。

#### Excel

- **openpyxl** (3.1.5)：讀寫 Excel 2010 xlsx/xlsm/xltx/xltm 檔案的程式庫。
- **xlrd** (2.0.1)：供開發人員從 Microsoft Excel (tm) 試算表檔案中擷取資料的程式庫。
- **XlsxWriter** (3.2.0)：用於建立 XSLX 格式 Excel 檔案的模組。

#### PDF

- **PyPDF2** (3.0.1)：純 Python 的 PDF 程式庫，可分割、合併、裁切與轉換 PDF 檔案的頁面。
- **fpdf** (1.7.2)：用於產生 PDF 的簡易程式庫。
- **reportlab** (4.3.1)：用於建立 PDF 的強大程式庫。
- **PyLaTeX** (1.4.2)：用於建立與編譯 LaTeX 檔案的程式庫。

#### Word

- **python-docx** (1.1.2)：用於建立與更新 Microsoft Word (.docx) 檔案的程式庫。

#### PowerPoint

- **python-pptx** (1.0.2)：用於建立與更新 PowerPoint (.pptx) 檔案的程式庫。

#### XML/HTML

- **lxml** (5.3.1)：功能豐富且易於使用的 XML 與 HTML 處理程式庫。
- **et_xmlfile** (2.0.0)：用於建立大型 XML 檔案的低記憶體程式庫。

#### Markdown

- **Markdown** (3.10.2)：John Gruber 的 Markdown 的 Python 實作。
- **markdown-it-py** (4.0.0)：正確實作的 Markdown 解析器。100% 支援 CommonMark。
- **mdurl** (0.1.2)：Markdown 的 URL 工具。

#### YAML

- **PyYAML** (6.0.3)：YAML 解析器與產生器，適用於 Python。

#### RTF

- **striprtf** (0.0.28)：從 RTF 文件中擷取純文字的程式庫。

#### 一般檔案 I/O

- **h5py** (3.16.0)：HDF5 二進位資料格式的 Python 風格介面。
- **smart_open** (7.6.0)：用於串流大型檔案的工具（S3、HDFS、Cloud Storage 等）。
- **cloudpathlib** (0.23.0)：雲端儲存的 Pathlib 風格類別。

### Web 與網路

用於 Web 請求、伺服器開發與網路通訊的程式庫。

- **requests** (2.33.1)：優雅且簡單的 Python HTTP 程式庫，為人類而打造。
- **httpx** (0.28.1)：功能完整的 Python HTTP 用戶端，支援 HTTP/1.1 與 HTTP/2，並具備非同步功能。
- **httpcore** (1.0.9)：低階 HTTP 用戶端，構成 HTTPX 的核心。
- **urllib3** (2.6.3)：強大且易用的 Python HTTP 用戶端。
- **grpcio** (1.80.0)：Python gRPC (Google Remote Procedure Call) 程式庫。
- **h11** (0.16.0)：純 Python、自備 I/O 的 HTTP/1.1 實作。
- **idna** (3.11)：支援 Internationalized Domain Names in Applications (IDNA) 2008。
- **certifi** (2026.2.25)：提供 Mozilla 精心彙整的根憑證集合，用於驗證 SSL 憑證的可信度。
- **tornado** (6.5.5)：Web 框架與非同步網路程式庫。
- **Werkzeug** (3.1.8)：全方位的 WSGI Web 應用程式程式庫。
- **Jinja2** (3.1.6)：現代且對設計師友善的 Python 範本語言。
- **MarkupSafe** (3.0.3)：安全地將不受信任的字串加入 HTML/XML 標記。

### 開發工具與公用程式

一般公用程式、建構應用程式的工具與開發輔助工具。

#### 封裝與散佈

- **pip** (24.2)：Python 的套件安裝程式。
- **setuptools** (82.0.1)：用於封裝 Python 專案的程式庫。
- **wheel** (0.46.3)：Python 的建置套件格式。
- **packaging** (24.0)：Python 套件的核心公用程式。

#### 命令列介面（CLI）

- **click** (8.3.2)：可組合的命令列介面建立工具組。
- **typer** (0.24.1)：使用型別提示建構 CLI 應用程式的程式庫。
- **rich** (15.0.0)：在終端機中提供豐富文字與精美格式化的程式庫。
- **termcolor** (3.3.0)：終端機輸出的 ANSII 色彩格式化。
- **tqdm** (4.67.3)：快速、可擴充的進度列，適用於 Python 與 CLI。
- **shellingham** (1.5.4)：偵測使用者 shell 的工具。

#### 資料驗證與結構定義

- **pydantic** (2.13.1)：使用 Python 型別註記進行資料驗證與設定管理。
- **pydantic_core** (2.46.1)：Pydantic 的核心驗證邏輯。
- **annotated-types** (0.7.0)：可重複使用的約束型別，用於函式引數、變數與 dataclass 欄位。
- **jsonschema** (4.23.0)：Python 的 JSON Schema 實作。
- **jsonschema-specifications** (2024.10.1)：JSON Schema 的後設結構定義與詞彙。
- **referencing** (0.37.0)：JSON Reference 解析。

#### 序列化

- **protobuf** (6.31.1)：Google 的 Protocol Buffers。
- **flatbuffers** (25.12.19)：高效率的跨平台序列化程式庫。

#### 並行與平行處理

- **anyio** (4.13.0)：非同步相容層，讓您撰寫能在不同非同步事件迴圈上運作的非同步程式碼。
- **joblib** (1.4.2)：輕量級管線工具：將 Python 函式作為管線執行的工具。
- **threadpoolctl** (3.6.0)：Python 介面，用於控制常見程式庫執行緒集區所使用的執行緒數量。

#### 解析

- **pyparsing** (3.2.1)：建立與執行簡單文法的另一種方法，與標準的 lex/yacc 方法不同。
- **astunparse** (1.6.3)：Python 抽象語法樹的反解析器。

#### 低階與外部函式介面（FFI）

- **libclang** (18.1.1)：Clang Python 繫結。

#### 日期與時間

- **python-dateutil** (2.9.0.post0)：標準 datetime 模組的擴充。
- **pytz** (2025.2)：世界時區定義，包含現代與歷史資料。
- **tzdata** (2025.3)：時區資料。

#### 一般公用程式

- **attrs** (25.3.0)：免樣板程式碼的類別。
- **toolz** (1.0.0)：函數式標準程式庫。
- **six** (1.17.0)：Python 2 與 3 相容性工具。
- **wrapt** (2.1.2)：用於裝飾器、包裝器與 monkey patching 的模組。
- **immutabledict** (4.3.1)：不可變的字典。
- **ordered-set** (4.1.0)：兼具清單與集合特性的可變資料結構。
- **lazy-loader** (0.5)：延遲匯入 Python 模組。
- **google-pasta** (0.2.0)：重構 Python 程式碼的程式庫。
- **traitlets** (5.14.3)：Python 應用程式的設定系統。
- **regex** (2026.4.4)：替代的正規運算式模組，用以取代 Python 的 `re` 模組。
- **chardet** (7.4.3)：通用字元編碼偵測器。
- **charset-normalizer** (3.4.7)：真正第一個通用字元集偵測器。
- **typing_extensions** (4.15.0)：回溯移植與實驗性的型別提示，適用於 Python 3.7 以上版本。
- **typing-inspection** (0.4.2)：型別的執行階段檢查。
- **Pygments** (2.20.0)：Python 語法醒目提示工具。
- **ml_dtypes** (0.5.4)：機器學習用的資料型別。
- **rpds-py** (0.30.0)：Rust Persistent Data Structures for Python。
- **annotated-doc** (0.0.4)：文件註記程式庫。
- **namex** (0.1.0)：公用程式庫。

#### 偵錯與效能分析

- **tensorboard** (2.20.0)：TensorFlow 的視覺化工具組。
- **tensorboard-data-server** (0.7.2)：TensorBoard 的資料伺服器。

### 地理空間

專為處理地理空間資料而設計的程式庫。

- **geopandas** (1.0.1)：擴充 pandas 使用的資料型別，讓幾何型別能進行空間運算。
- **pyogrio** (0.12.1)：地理空間向量檔案格式的向量化 I/O。
- **pyproj** (3.7.2)：PROJ（地圖投影與座標轉換程式庫）的 Python 介面。
- **shapely** (2.1.2)：用於操作與分析平面幾何物件的套件。
- **xyzservices** (2026.3.0)：XYZ 圖磚提供者的來源。

### 其他

- **chess** (1.11.2)：純 Python 的西洋棋程式庫，具備走法產生與驗證、PGN 解析與寫入等功能。
- **gast** (0.7.0)：通用的 AST 轉 AST 轉換器。

## 後續步驟

- [Code Execution quickstart](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/code-execution-quickstart.md.txt)

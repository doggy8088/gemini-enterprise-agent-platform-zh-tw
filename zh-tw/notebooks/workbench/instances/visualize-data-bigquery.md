---
title: "在 BigQuery 中視覺化資料"
original_title: "Visualize data in BigQuery"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/visualize-data-bigquery"
lastmod: "2026-11-20T00:25:16+00:00"
---

本頁說明如何從 Gemini Enterprise Agent Platform Workbench 執行個體的 JupyterLab 介面中，探索並視覺化儲存在 BigQuery 中的資料。

## 開始之前

如果您尚未建立執行個體，請[建立 Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart)。

### 必要角色


為確保您執行個體的服務帳戶具備查詢 BigQuery 資料所需的權限，

請要求管理員將 Service Usage Consumer ([`roles/serviceusage.serviceUsageConsumer`](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage.md.txt#serviceusage.serviceUsageConsumer)
IAM 角色授予專案中您執行個體的服務帳戶。


**重要事項：**您必須將此角色授予執行個體的服務帳戶，*而非*授予您的使用者帳戶。如果授予錯誤的主體，可能會導致權限錯誤。如要進一步瞭解如何授予角色，請參閱[管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

<br />


您的管理員或許也能透過[自訂角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他[預先定義的角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，授予您執行個體的服務帳戶所需權限。

## 開啟 JupyterLab

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在您的 Agent Platform Workbench 執行個體名稱旁邊，按一下「**Open JupyterLab**」。

   您的 Agent Platform Workbench 執行個體隨即開啟 JupyterLab。

## 從 BigQuery 讀取資料

在接下來的兩個小節中，您將讀取 BigQuery 中的資料，稍後再用來視覺化。這些步驟與[在 JupyterLab 中查詢 BigQuery 資料](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/bigquery)中的步驟相同，因此如果您已經完成這些步驟，可以直接跳到[取得 BigQuery 資料表的資料摘要](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/visualize-data-bigquery.md.txt#summary)。

### 使用 %%bigquery 魔法指令查詢資料

在本節中，您將直接在筆記本儲存格中撰寫 SQL，並將資料從 BigQuery 讀入 Python 筆記本。

使用單一或雙百分號字元（`%` 或 `%%`）的魔法指令，可讓您在筆記本中使用最精簡的語法與 BigQuery 互動。BigQuery Python 用戶端程式庫已自動安裝在 Agent Platform Workbench 執行個體中。在幕後，`%%bigquery` 魔法指令會使用 BigQuery Python 用戶端程式庫來執行指定的查詢、將結果轉換為 pandas DataFrame、視需要將結果儲存到變數中，然後顯示結果。

**注意**：自 `google-cloud-bigquery` Python 套件 1.26.0 版起，預設會使用 [BigQuery Storage API](https://docs.cloud.google.com/bigquery/docs/reference/storage.md.txt)從 `%%bigquery` 魔法指令下載結果。

1. 如要開啟筆記本檔案，請依序選取「**File \> New \> Notebook**」。

2. 在「**Select Kernel**」對話方塊中，選取「**Python 3**」，然後按一下「**Select**」。

   新的 IPYNB 檔案隨即開啟。
3. 如要取得 `international_top_terms` 資料集中各國家／地區的數量，請輸入下列陳述式：

   ```sql
   %%bigquery
   SELECT
     country_code,
     country_name,
     COUNT(DISTINCT region_code) AS num_regions
   FROM
     `bigquery-public-data.google_trends.international_top_terms`
   WHERE
     refresh_date = DATE_SUB(CURRENT_DATE, INTERVAL 1 DAY)
   GROUP BY
     country_code,
     country_name
   ORDER BY
     num_regions DESC;
   ```
4. 按一下「**Run cell**」。

   輸出內容與下列類似：

   ```
   Query complete after 0.07s: 100%|██████████| 4/4 [00:00<00:00, 1440.60query/s]
   Downloading: 100%|██████████| 41/41 [00:02<00:00, 20.21rows/s]
   country_code      country_name    num_regions
   0   TR  Turkey         81
   1   TH  Thailand       77
   2   VN  Vietnam        63
   3   JP  Japan          47
   4   RO  Romania        42
   5   NG  Nigeria        37
   6   IN  India          36
   7   ID  Indonesia      34
   8   CO  Colombia       33
   9   MX  Mexico         32
   10  BR  Brazil         27
   11  EG  Egypt          27
   12  UA  Ukraine        27
   13  CH  Switzerland    26
   14  AR  Argentina      24
   15  FR  France         22
   16  SE  Sweden         21
   17  HU  Hungary        20
   18  IT  Italy          20
   19  PT  Portugal       20
   20  NO  Norway         19
   21  FI  Finland        18
   22  NZ  New Zealand    17
   23  PH  Philippines    17
   ...
   ```

   > [!NOTE]
   > **注意：**您的結果可能與上述內容不同，因為所查詢的 `google_trends` 資料集會持續以新資料重新整理。

5. 在下一個儲存格（上一個儲存格輸出內容的下方）中，輸入下列指令，以執行相同的查詢，但這次將結果儲存到名為 `regions_by_country` 的新 pandas DataFrame。您可以透過 `%%bigquery` 魔法指令的引數提供該名稱。

   ```sql
   %%bigquery regions_by_country
   SELECT
     country_code,
     country_name,
     COUNT(DISTINCT region_code) AS num_regions
   FROM
     `bigquery-public-data.google_trends.international_top_terms`
   WHERE
     refresh_date = DATE_SUB(CURRENT_DATE, INTERVAL 1 DAY)
   GROUP BY
     country_code, country_name
   ORDER BY
     num_regions DESC;
   ```

   **注意：**如要進一步瞭解 `%%bigquery` 指令可用的引數，請參閱[用戶端程式庫魔法指令文件](https://docs.cloud.google.com/python/docs/reference/bigquery/latest/magics.md.txt)。
6. 按一下「**Run cell**」。

7. 在下一個儲存格中，輸入下列指令，查看剛才讀入的查詢結果的前幾列：

       regions_by_country.head()

8. 按一下「**Run cell**」。

   pandas DataFrame `regions_by_country` 已可供繪製圖表。

### 直接使用 BigQuery 用戶端程式庫查詢資料

在本節中，您將直接使用 BigQuery Python 用戶端程式庫，將資料讀入 Python 筆記本。

用戶端程式庫可讓您更精細地控制查詢，並為查詢和工作使用更複雜的設定。該程式庫與 pandas 的整合功能，可讓您結合宣告式 SQL 與命令式程式碼 (Python) 的優勢，協助您分析、視覺化及轉換資料。

**注意：**您可以使用多種 Python 資料分析、資料整理和視覺化程式庫，例如 `numpy`、`pandas`、`matplotlib` 等。其中有數個程式庫是建立在 DataFrame 物件之上。

1. 在下一個儲存格中，輸入下列 Python 程式碼，以匯入 BigQuery Python 用戶端程式庫並初始化用戶端：

       from google.cloud import bigquery

       client = bigquery.Client()

   BigQuery 用戶端可用來傳送訊息至 BigQuery API，以及從 BigQuery API 接收訊息。
2. 按一下「**Run cell**」。

3. 在下一個儲存格中，輸入下列程式碼，以擷取美國每日熱門詞彙 [`top_terms`](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_trends&t=top_terms&page=table) 依相隔天數重疊的百分比。這個做法是查看每一天的熱門詞彙，並瞭解其中有多少百分比與前一天、2 天前、3 天前等（約一個月期間內所有日期組合）的熱門詞彙重疊。

   ```sql
   sql = """
   WITH
     TopTermsByDate AS (
       SELECT DISTINCT refresh_date AS date, term
       FROM `bigquery-public-data.google_trends.top_terms`
     ),
     DistinctDates AS (
       SELECT DISTINCT date
       FROM TopTermsByDate
     )
   SELECT
     DATE_DIFF(Dates2.date, Date1Terms.date, DAY)
       AS days_apart,
     COUNT(DISTINCT (Dates2.date || Date1Terms.date))
       AS num_date_pairs,
     COUNT(Date1Terms.term) AS num_date1_terms,
     SUM(IF(Date2Terms.term IS NOT NULL, 1, 0))
       AS overlap_terms,
     SAFE_DIVIDE(
       SUM(IF(Date2Terms.term IS NOT NULL, 1, 0)),
       COUNT(Date1Terms.term)
       ) AS pct_overlap_terms
   FROM
     TopTermsByDate AS Date1Terms
   CROSS JOIN
     DistinctDates AS Dates2
   LEFT JOIN
     TopTermsByDate AS Date2Terms
     ON
       Dates2.date = Date2Terms.date
       AND Date1Terms.term = Date2Terms.term
   WHERE
     Date1Terms.date <= Dates2.date
   GROUP BY
     days_apart

   ORDER BY
     days_apart;
   """
   pct_overlap_terms_by_days_apart = client.query(sql).to_dataframe()

   pct_overlap_terms_by_days_apart.head()
   ```

   所使用的 SQL 會封裝在 Python 字串中，然後傳遞給 [`query()` 方法](https://docs.cloud.google.com/python/docs/reference/bigquery/latest/google.cloud.bigquery.client.Client.md.txt#google_cloud_bigquery_client_Client_query)以執行查詢。[`to_dataframe` 方法](https://docs.cloud.google.com/python/docs/reference/bigquery/latest/google.cloud.bigquery.job.QueryJob.md.txt#google_cloud_bigquery_job_QueryJob_to_dataframe)會等待查詢完成，並使用 BigQuery Storage API 將結果下載到 pandas DataFrame。
4. 按一下「**Run cell**」。

   查詢結果的前幾列會顯示在程式碼儲存格下方。

   ```
      days_apart   num_date_pairs  num_date1_terms overlap_terms   pct_overlap_terms
    0          0             32               800            800            1.000000
    1          1             31               775            203            0.261935
    2          2             30               750             73            0.097333
    3          3             29               725             31            0.042759
    4          4             28               700             23            0.032857
   ```

   > [!NOTE]
   > **注意：**您的結果可能與上述內容不同，因為所查詢的 `google_trends` 資料集會持續以新資料重新整理。

如要進一步瞭解如何使用 BigQuery 用戶端程式庫，請參閱快速入門指南[使用用戶端程式庫](https://docs.cloud.google.com/bigquery/docs/quickstarts/quickstart-client-libraries.md.txt)。

## 取得 BigQuery 資料表的資料摘要


在本節中，您將使用筆記本快速鍵，取得 BigQuery 資料表所有欄位的摘要統計資料和視覺化內容。這是在進一步探索之前，快速分析資料的一種方式。

BigQuery 用戶端程式庫提供魔法指令 `%bigquery_stats`，您可以搭配特定資料表名稱呼叫該指令，以取得該資料表的總覽，以及資料表中各欄的詳細統計資料。

1. 在下一個儲存格中，輸入下列程式碼，針對美國的 [`top_terms` 資料表](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_trends&t=top_terms&page=table)執行該分析：

       %bigquery_stats bigquery-public-data.google_trends.top_terms

2. 按一下「**Run cell**」。

   執行一段時間後，畫面會顯示一張圖片，其中包含 `top_terms` 資料表中 7 個變數各自的統計資料。以下圖片顯示部分範例輸出內容：

   ![國際熱門詞彙統計總覽。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/jupyter-overview-of-statistics.png)

> [!NOTE]
> **注意：**您的結果可能與上述內容不同，因為所查詢的 `google_trends` 資料集會持續以新資料重新整理。

## 視覺化 BigQuery 資料

在本節中，您將使用繪圖功能，視覺化先前在 Jupyter 筆記本中執行查詢所得到的結果。

1. 在下一個儲存格中，輸入下列程式碼，使用 pandas `DataFrame.plot()` 方法建立長條圖，以視覺化依國家／地區統計數量的查詢結果：

       regions_by_country.plot(kind="bar", x="country_name", y="num_regions", figsize=(15, 10))

2. 按一下「**Run cell**」。

   圖表與下列類似：

   ![國際熱門詞彙依國家／地區統計結果](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/jupyter-trends-country-name.png)
3. 在下一個儲存格中，輸入下列程式碼，使用 pandas `DataFrame.plot()` 方法建立散布圖，以視覺化依相隔天數統計的熱門搜尋詞彙重疊百分比查詢結果：

       pct_overlap_terms_by_days_apart.plot(
         kind="scatter",
         x="days_apart",
         y="pct_overlap_terms",
         s=len(pct_overlap_terms_by_days_apart["num_date_pairs"]) * 20,
         figsize=(15, 10)
         )

4. 按一下「**Run cell**」。

   圖表與下列類似。每個點的大小反映了資料中相隔該天數的日期組合數量。舉例來說，相隔 1 天的組合比相隔 30 天的組合多，因為熱門搜尋詞彙是在約一個月的期間內每天發布。

   ![國際熱門詞彙依相隔天數統計圖表。](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/jupyter-chart-of-terms-v-days.png)

如要進一步瞭解資料視覺化，請參閱 [pandas 文件](https://pandas.pydata.org/pandas-docs/stable/visualization.html)。

## 後續步驟

> [!NOTE]
> 如要查看在 Agent Platform Workbench 中探索並視覺化 BigQuery 資料的完整工作流程範例，請在下列任一環境中執行「Interactive exploratory analysis of BigQuery data in a notebook」筆記本：
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-logo-32px.png)在 Colab 中開啟](https://colab.research.google.com/github/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/exploratory_data_analysis/explore_data_in_bigquery_with_workbench.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/colab-enterprise-logo-32px.png)在 Colab Enterprise 中開啟](https://console.cloud.google.com/agent-platform/colab/import/https%3A%2F%2Fraw.githubusercontent.com%2FGoogleCloudPlatform%2Fvertex-ai-samples%2Fmain%2Fnotebooks%2Fofficial%2Fworkbench%2Fexploratory_data_analysis%2Fexplore_data_in_bigquery_with_workbench.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/vertex-ai-workbench-logo-32px.png)在 Agent Platform Workbench 中開啟](https://console.cloud.google.com/agent-platform/workbench/deploy-notebook?download_url=https://raw.githubusercontent.com/GoogleCloudPlatform/vertex-ai-samples/main/notebooks/official/workbench/exploratory_data_analysis/explore_data_in_bigquery_with_workbench.ipynb)
>
>
> \|
>
> [![](https://docs.cloud.google.com/static/vertex-ai/images/github-logo-32px.png)在 GitHub 上檢視](https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/main/notebooks/official/workbench/exploratory_data_analysis/explore_data_in_bigquery_with_workbench.ipynb)

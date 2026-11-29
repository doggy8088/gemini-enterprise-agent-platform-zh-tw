---
title: "BigQuery"
original_title: "BigQuery"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/bigquery"
lastmod: "2026-11-20T00:25:24+00:00"
---

[影片](https://www.youtube.com/watch?v=0Ys52DsiNk8)

本頁說明如何從 Gemini Enterprise Agent Platform Workbench 執行個體的 JupyterLab 介面中，查詢儲存在 BigQuery 中的資料。

## 在筆記本 (IPYNB) 檔案中查詢 BigQuery 資料的方法

如要在 JupyterLab 筆記本檔案中查詢 BigQuery 資料，
您可以使用 `%%bigquery` 魔法指令和
BigQuery Python 用戶端程式庫。

Agent Platform Workbench 執行個體也
包含 BigQuery 整合功能，可讓您
在 JupyterLab 介面中瀏覽及查詢資料。

本頁說明如何使用上述每種方法。

## 開始之前

如果您尚未建立執行個體，請先
[建立
Agent Platform Workbench 執行個體](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart)。

### 必要角色


為確保執行個體的服務帳戶具備查詢 BigQuery 資料所需的
權限，

請要求管理員在專案中授予執行個體的服務帳戶
Service Usage Consumer ([`roles/serviceusage.serviceUsageConsumer`](https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage.md.txt#serviceusage.serviceUsageConsumer)
IAM 角色。


**重要事項：** 您必須將此角色授予執行個體的服務帳戶，*而非*授予您的使用者帳戶。將角色授予錯誤的主體可能會導致權限錯誤。如需授予角色的更多資訊，請參閱 [管理專案、資料夾和機構的存取權](https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access.md.txt)。

<br />


管理員或許也可以透過 [自訂
角色](https://docs.cloud.google.com/iam/docs/creating-custom-roles)或其他 [預先定義的
角色](https://docs.cloud.google.com/iam/docs/roles-overview#predefined)，授予執行個體的服務帳戶
所需權限。

## 開啟 JupyterLab

1. 在 Google Cloud 控制台中，前往「**Instances**」頁面。

   [前往 Instances](https://console.cloud.google.com/agent-platform/workbench/instances?project)
2. 在您的 Agent Platform Workbench 執行個體名稱旁邊，
   按一下「**Open JupyterLab**」。

   您的 Agent Platform Workbench 執行個體隨即開啟 JupyterLab。

## 瀏覽 BigQuery 資源

BigQuery 整合功能提供一個窗格，可瀏覽
您有權存取的 BigQuery 資源。

1. 在 JupyterLab 導覽選單中，按一下
   ![BigQuery](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-bigquery.png)「**BigQuery in Notebooks**」。

   「**BigQuery**」窗格會列出可用的專案和資料集，您可以
   執行下列工作：
   - 如要查看資料集的說明，請按兩下資料集名稱。
   - 如要顯示資料集的資料表、檢視表和模型，請展開資料集。
   - 如要在 JupyterLab 中以分頁開啟摘要說明，請按兩下資料表、檢視表或模型。

   **注意：** 在資料表的摘要說明中，按一下「**Preview**」
   分頁，即可預覽資料表的資料。下圖顯示
   `bigquery-public-data` 專案中 `google_trends` 資料集裡
   [`international_top_terms` 資料表](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_trends&t=international_top_terms&page=table)
   的預覽：

   ![International top terms list.](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/international_top_terms.png)

## 使用 %%bigquery 魔法指令查詢資料

在本節中，您會直接在筆記本儲存格中撰寫 SQL，並從
BigQuery 讀取資料到 Python 筆記本中。

使用單一或雙百分號字元 (`%` 或 `%%`) 的魔法指令，
可讓您以最少的語法在
筆記本中與 BigQuery 互動。BigQuery Python 用戶端程式庫會自動
安裝在 Agent Platform Workbench 執行個體中。在幕後，`%%bigquery` 魔法
指令會使用 BigQuery Python 用戶端程式庫來執行
指定的查詢、將結果轉換為 pandas DataFrame、視需要將結果儲存
至變數，然後顯示結果。

**注意**：自 `google-cloud-bigquery` Python 套件 1.26.0 版起，
[BigQuery Storage API](https://docs.cloud.google.com/bigquery/docs/reference/storage.md.txt)
預設用於從 `%%bigquery` 魔法指令下載結果。

1. 如要開啟筆記本檔案，請選取「**File \> New \>
   Notebook**」。

2. 在「**Select Kernel**」對話方塊中，選取「**Python 3**」，然後按一下
   「**Select**」。

   您的新 IPYNB 檔案隨即開啟。
3. 如要取得 `international_top_terms`
   資料集中各國家的地區數，請輸入下列陳述式：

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

   輸出內容類似下列：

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
   > **注意：** 您的結果可能與上述內容不同，因為所查詢的 `google_trends` 資料集會持續以新資料重新整理。

5. 在下一個儲存格（前一個儲存格輸出結果的下方）輸入
   下列指令，執行相同的查詢，但這次將結果儲存到
   名為 `regions_by_country` 的新 pandas DataFrame。您可以透過在 `%%bigquery` 魔法指令中使用引數來提供該名稱。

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

   **注意：** 如需 `%%bigquery` 指令可用引數的更多資訊，請參閱 [用戶端程式庫魔法指令文件](https://docs.cloud.google.com/python/docs/reference/bigquery/latest/magics.md.txt)。
6. 按一下「**Run cell**」。

7. 在下一個儲存格中，輸入下列指令，查看您剛剛讀入的查詢結果的前幾列：

       regions_by_country.head()

8. 按一下「**Run cell**」。

   pandas DataFrame `regions_by_country` 已可供繪圖使用。

## 直接使用 BigQuery 用戶端程式庫查詢資料

在本節中，您會直接使用 BigQuery Python 用戶端程式庫
將資料讀入 Python 筆記本。

用戶端程式庫可讓您更精細地控制查詢，並為查詢和工作使用
更複雜的設定。此程式庫與 pandas 的整合功能
可讓您結合宣告式 SQL 的強大功能與命令式
程式碼 (Python)，協助您分析、視覺化及轉換資料。

**注意：** 您可以使用許多 Python 資料分析、資料處理和
視覺化程式庫，例如 `numpy`、`pandas`、`matplotlib` 等。
其中數個程式庫都是以 DataFrame 物件為基礎建立。

1. 在下一個儲存格中，輸入下列 Python 程式碼，匯入
   BigQuery Python 用戶端程式庫並初始化用戶端：

       from google.cloud import bigquery

       client = bigquery.Client()

   BigQuery 用戶端用於傳送及接收
   來自 BigQuery API 的訊息。
2. 按一下「**Run cell**」。

3. 在下一個儲存格中，輸入下列程式碼，擷取美國
   [`top_terms`](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_trends&t=top_terms&page=table)
   每日熱門詞彙中，相隔天數不同時重疊的百分比。這個做法是查看
   每天的熱門詞彙，並瞭解它們與前一天、2 天前、3 天前等（約一個月期間內的所有日期組合）的熱門詞彙重疊的百分比。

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

   所使用的 SQL 會封裝在 Python 字串中，再傳遞給
   [`query()` 方法](https://docs.cloud.google.com/python/docs/reference/bigquery/latest/google.cloud.bigquery.client.Client.md.txt#google_cloud_bigquery_client_Client_query)
   來執行查詢。[`to_dataframe` 方法](https://docs.cloud.google.com/python/docs/reference/bigquery/latest/google.cloud.bigquery.job.QueryJob.md.txt#google_cloud_bigquery_job_QueryJob_to_dataframe)
   會等待查詢完成，並使用 BigQuery Storage API 將結果下載到 pandas
   DataFrame。
4. 按一下「**Run
   cell**」。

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
   > **注意：** 您的結果可能與上述內容不同，因為所查詢的 `google_trends` 資料集會持續以新資料重新整理。

如需使用 BigQuery 用戶端程式庫的更多資訊，請參閱
快速入門指南 [使用用戶端程式庫](https://docs.cloud.google.com/bigquery/docs/quickstarts/quickstart-client-libraries.md.txt)。

## 在 Agent Platform Workbench 中使用 BigQuery 整合功能查詢資料

BigQuery 整合功能另外提供兩種
查詢資料的方法。這些方法與使用
`%%bigquery` 魔法指令的方式不同。

- 「**In-cell query editor**」是可在
  筆記本檔案中使用的儲存格類型。

- 「**Stand-alone query editor**」會在 JupyterLab 中以獨立分頁開啟。

### In-cell

如要使用儲存格內查詢編輯器查詢
BigQuery 資料表中的資料，請完成下列步驟：

1. 在 JupyterLab 中，開啟筆記本 (IPYNB) 檔案或 [建立新檔案
   ](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/create-console-quickstart#open-a-new-notebook-file)。

2. 如要建立儲存格內查詢編輯器，請按一下儲存格，
   然後在儲存格右側按一下
   ![](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-bigquery.png)「**BigQuery Integration**」按鈕。
   或在 Markdown 儲存格中輸入 `#@BigQuery`。

   BigQuery 整合功能會將儲存格轉換為
   儲存格內查詢編輯器。
3. 在 `#@BigQuery` 下方的新行中，使用
   [BigQuery 支援的陳述式和 SQL 方言
   ](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/introduction)撰寫查詢。
   如果查詢中偵測到錯誤，錯誤訊息會出現在
   查詢編輯器右上角。如果查詢有效，
   則會顯示預估要處理的位元組數。

4. 按一下「**Submit Query**」。查詢結果隨即出現。
   根據預設，查詢結果每頁顯示 100 列
   ，總共限制為 1,000 列，但您可以在
   結果表格底部變更這些設定。在
   查詢編輯器中，請將查詢限制為僅包含您需要用來
   驗證查詢的資料。您會在筆記本儲存格中再次執行此查詢，
   屆時可以調整限制，擷取
   完整結果集。

   > [!NOTE]
   > **注意：** 關閉並重新開啟筆記本檔案後，查詢文字和結果仍會保留。

5. 您可以按一下「**Query and load as DataFrame**」，自動
   新增一個儲存格，其中包含的程式碼片段
   會匯入 BigQuery Python 用戶端程式庫、
   在筆記本儲存格中執行您的查詢，並將結果儲存
   至名為 `df` 的 pandas DataFrame。

### Stand-alone

如要使用獨立查詢編輯器查詢
BigQuery 資料表中的資料，請完成下列步驟：

1. 在 JupyterLab 的「**BigQuery in Notebooks**」窗格中，在
   資料表上按一下滑鼠右鍵，然後選取「**Query table**」，
   或按兩下資料表以在獨立分頁中開啟說明，
   然後按一下「**Query table**」連結。

2. 使用 [BigQuery 支援的陳述式和 SQL 方言
   ](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/introduction)撰寫查詢。
   如果查詢中偵測到錯誤，錯誤訊息會出現在
   查詢編輯器右上角。如果查詢有效，
   則會顯示預估要處理的位元組數。

3. 按一下「**Submit Query**」。查詢結果隨即出現。
   根據預設，查詢結果每頁顯示 100 列
   ，總共限制為 1,000 列，但您可以在
   結果表格底部變更這些設定。在
   查詢編輯器中，請將查詢限制為僅包含您需要用來
   驗證查詢的資料。您會在筆記本儲存格中再次執行此查詢，
   屆時可以調整限制，擷取
   完整結果集。

4. 您可以按一下「**Copy code for DataFrame**」，複製一段程式碼
   來匯入 BigQuery Python 用戶端程式庫、
   在筆記本儲存格中執行您的查詢，並將結果儲存
   至名為 `df` 的 pandas DataFrame。將此程式碼貼到您要執行它的筆記本儲存格中。

## 查看查詢記錄並重複使用查詢

如要在 JupyterLab 中以分頁查看查詢記錄，請執行下列步驟：

1. 在 JupyterLab 導覽選單中，按一下
   ![BigQuery](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/icon-bigquery.png)「**BigQuery in Notebooks**」，開啟
   「**BigQuery**」窗格。

2. 在「**BigQuery**」窗格中，向下捲動並按一下「**Query history**」。

   ![Highlighted query history at bottom of left-nav](https://docs.cloud.google.com/static/gemini-enterprise-agent-platform/notebooks/workbench/images/jupyter-notebook-query-history.png)

   您的查詢清單會在新分頁中開啟，您可以執行下列工作：
   - 如要查看查詢的詳細資料，例如工作 ID、查詢執行時間和耗時，請按一下該查詢。
   - 如要修改查詢、再次執行，或將其複製到筆記本以供日後使用，請按一下「**Open query in editor**」。

> [!NOTE]
> **注意：** 如果您在開啟此分頁後執行查詢，請按一下「**Refresh**」以顯示最新查詢。

## 後續步驟

- 如要查看如何視覺化
  BigQuery 資料表資料的範例，請參閱 [在 JupyterLab 中探索及視覺化
  BigQuery 資料
  ](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/visualize-data-bigquery)。

- 如要進一步瞭解如何為 BigQuery 撰寫查詢，請參閱
  [執行互動式和批次查詢工作](https://docs.cloud.google.com/bigquery/docs/running-queries.md.txt)。

- 瞭解如何 [控制 BigQuery 資料集的
  存取權](https://docs.cloud.google.com/bigquery/docs/control-access-to-resources-iam)。

- 瞭解如何 [從 JupyterLab 內存取 Cloud Storage 值區和檔案
  ](https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/cloud-storage)。

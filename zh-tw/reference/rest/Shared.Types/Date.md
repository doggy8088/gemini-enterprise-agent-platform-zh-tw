---
title: "Date"
original_title: "Date"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Date"
lastmod: "2026-06-09T17:57:02+00:00"
---

# Date

代表完整或部分的曆日日期，例如生日。一天中的時間與時區不是在別處指定，就是不重要。此日期以公曆為準。此日期可以代表下列其中一種：

- 完整日期，年、月、日的值皆不為零。
- 月和日，年為零（例如週年紀念日）。
- 只有年，月和日皆為零。
- 年和月，日為零（例如信用卡到期日）。

相關類型：

- `google.type.TimeOfDay`
- `google.type.DateTime`
- `https://protobuf.dev/reference/protobuf/google.protobuf#timestamp`
欄位 `year` `integer` 該日期的年。必須介於 1 到 9999 之間，或為 0 以表示沒有年的日期。
`month` `integer` 一年中的月。必須介於 1 到 12 之間，或為 0 以表示只有年、沒有月和日的日期。
`day` `integer` 一個月中的日。必須介於 1 到 31 之間，且對該年和月而言有效，或為 0 以表示只有年，或年和月而日不重要的日期。

| JSON 表示法 |
|---|
| ``` { "year": integer, "month": integer, "day": integer } ``` |
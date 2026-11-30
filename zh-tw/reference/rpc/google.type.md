---
title: "套件 google.type"
original_title: "Package google.type"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.type"
lastmod: "2026-06-09T17:56:36+00:00"
---

# 套件 google.type

## 索引

- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.type#google.type.Color` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.type#google.type.Date` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.type#google.type.Expr` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.type#google.type.Interval` （訊息）
- `https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rpc/google.type#google.type.LatLng` （訊息）

## Color

代表 RGBA 色彩空間中的一種顏色。這個表示法的設計著重於在各種語言的色彩表示法之間轉換時的簡便性，而非精簡程度。例如，這個表示法的欄位可以直接提供給 Java 中 `java.awt.Color` 的建構子，也可以直接提供給 iOS 中 UIColor 的 `+colorWithRed:green:blue:alpha` 方法；只要稍加處理，也能輕鬆格式化為 JavaScript 中的 CSS `rgba()` 字串。

本參考頁面未提供用於解讀 RGB 值的絕對色彩空間相關資訊，例如 sRGB、Adobe RGB、DCI-P3 和 BT.2020。預設情況下，應用程式應假設使用 sRGB 色彩空間。

需要判斷顏色是否相等時，除非另有說明，實作應將兩個顏色視為相等，前提是其紅色、綠色、藍色和 Alpha 值各自的差異皆不超過 `1e-5`。

範例 (Java)：

     import com.google.type.Color;

     // ...
     public static java.awt.Color fromProto(Color protocolor) {
       float alpha = protocolor.hasAlpha()
           ? protocolor.getAlpha().getValue()
           : 1.0;

       return new java.awt.Color(
           protocolor.getRed(),
           protocolor.getGreen(),
           protocolor.getBlue(),
           alpha);
     }

     public static Color toProto(java.awt.Color color) {
       float red = (float) color.getRed();
       float green = (float) color.getGreen();
       float blue = (float) color.getBlue();
       float denominator = 255.0;
       Color.Builder resultBuilder =
           Color
               .newBuilder()
               .setRed(red / denominator)
               .setGreen(green / denominator)
               .setBlue(blue / denominator);
       int alpha = color.getAlpha();
       if (alpha != 255) {
         result.setAlpha(
             FloatValue
                 .newBuilder()
                 .setValue(((float) alpha) / denominator)
                 .build());
       }
       return resultBuilder.build();
     }
     // ...

範例 (iOS / Obj-C)：

     // ...
     static UIColor* fromProto(Color* protocolor) {
        float red = [protocolor red];
        float green = [protocolor green];
        float blue = [protocolor blue];
        FloatValue* alpha_wrapper = [protocolor alpha];
        float alpha = 1.0;
        if (alpha_wrapper != nil) {
          alpha = [alpha_wrapper value];
        }
        return [UIColor colorWithRed:red green:green blue:blue alpha:alpha];
     }

     static Color* toProto(UIColor* color) {
         CGFloat red, green, blue, alpha;
         if (![color getRed:&red green:&green blue:&blue alpha:&alpha]) {
           return nil;
         }
         Color* result = [[Color alloc] init];
         [result setRed:red];
         [result setGreen:green];
         [result setBlue:blue];
         if (alpha <= 0.9999) {
           [result setAlpha:floatWrapperWithValue(alpha)];
         }
         [result autorelease];
         return result;
    }
    // ...

範例 (JavaScript)：

    // ...

    var protoToCssColor = function(rgb_color) {
       var redFrac = rgb_color.red || 0.0;
       var greenFrac = rgb_color.green || 0.0;
       var blueFrac = rgb_color.blue || 0.0;
       var red = Math.floor(redFrac * 255);
       var green = Math.floor(greenFrac * 255);
       var blue = Math.floor(blueFrac * 255);

       if (!('alpha' in rgb_color)) {
          return rgbToCssColor(red, green, blue);
       }

       var alphaFrac = rgb_color.alpha.value || 0.0;
       var rgbParams = [red, green, blue].join(',');
       return ['rgba(', rgbParams, ',', alphaFrac, ')'].join('');
    };

    var rgbToCssColor = function(red, green, blue) {
      var rgbNumber = new Number((red << 16) | (green << 8) | blue);
      var hexString = rgbNumber.toString(16);
      var missingZeros = 6 - hexString.length;
      var resultBuilder = ['#'];
      for (var i = 0; i < missingZeros; i++) {
         resultBuilder.push('0');
      }
      resultBuilder.push(hexString);
      return resultBuilder.join('');
    };

    // ...

| Fields ||
|---|---|
| `red` | `float` 顏色中紅色的量，取值範圍為 \[0, 1\] 區間。 |
| `green` | `float` 顏色中綠色的量，取值範圍為 \[0, 1\] 區間。 |
| `blue` | `float` 顏色中藍色的量，取值範圍為 \[0, 1\] 區間。 |
| `alpha` | `https://protobuf.dev/reference/protobuf/google.protobuf#float-value` 應套用至像素的這個顏色比例。也就是說，最終像素顏色由以下方程式定義：`pixel color = alpha * (this color) + (1.0 - alpha) * (background color)` 這表示值為 1.0 時對應不透明顏色，值為 0.0 時則對應完全透明的顏色。此處使用包裝訊息而非單純的浮點數純量，是為了能夠區分預設值與未設定值的情況。若省略此欄位，此顏色物件會以不透明顏色呈現（就如同 Alpha 值已明確指定為 1.0）。 |

## Date

代表完整或部分的曆日日期，例如生日。一天中的時間與時區不是在別處指定，就是不重要。此日期以公曆為準。此日期可以代表下列其中一種：

- 完整日期，年、月、日的值皆不為零。
- 月和日，年為零（例如週年紀念日）。
- 只有年，月和日皆為零。
- 年和月，日為零（例如信用卡到期日）。

相關類型：

- `google.type.TimeOfDay`
- `google.type.DateTime`
- `https://protobuf.dev/reference/protobuf/google.protobuf#timestamp`

| Fields ||
|---|---|
| `year` | `int32` 日期的年份。必須介於 1 到 9999 之間，或為 0，表示不指定年份的日期。 |
| `month` | `int32` 一年中的月。必須介於 1 到 12 之間，或為 0 以表示只有年、沒有月和日的日期。 |
| `day` | `int32` 一個月中的日。必須介於 1 到 31 之間，且對該年和月而言有效，或為 0 以表示只有年，或年和月而日不重要的日期。 |

## Expr

代表以通用運算式語言 (Common Expression Language, CEL) 語法撰寫的文字運算式。CEL 是一種類似 C 的運算式語言。CEL 的語法和語意記載於 <https://github.com/google/cel-spec>。

範例（比較）：

    title: "Summary size limit"
    description: "Determines if a summary is less than 100 chars"
    expression: "document.summary.size() < 100"

範例（相等）：

    title: "Requestor is owner"
    description: "Determines if requestor is the document owner"
    expression: "document.owner == request.auth.claims.email"

範例（邏輯）：

    title: "Public documents"
    description: "Determine whether the document should be publicly visible"
    expression: "document.type != 'private' && document.type != 'internal'"

範例（資料操作）：

    title: "Notification string"
    description: "Create a notification string with a timestamp."
    expression: "'New message received at ' + string(document.create_time)"

運算式中可參照的確切變數和函式由評估運算式的服務決定。詳情請參閱服務說明文件。

| Fields ||
|---|---|
| `expression` | `string` 以通用運算式語言語法表示的運算式文字形式。 |
| `title` | `string` 選填。運算式的 title，也就是描述其用途的簡短字串。例如，可用於允許輸入運算式的 UI 中。 |
| `description` | `string` 選填。運算式的 description。這是一段較長的文字，用於描述運算式，例如在 UI 中將滑鼠懸停於其上時顯示。 |
| `location` | `string` 選填。指出運算式位置的字串，用於錯誤回報，例如檔案名稱和檔案中的位置。 |

## Interval

表示一段時間區間，以 Timestamp 起點（含）與 Timestamp 終點（不含）編碼。

起點必須小於或等於終點。起點等於終點時，區間為空（不匹配任何時間）。起點與終點皆未指定時，區間匹配任何時間。

| Fields ||
|---|---|
| `start_time` | `https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` 必填。區間的含括起點。如有指定，符合此區間的 Timestamp 必須與起點相同或晚於起點。 |
| `end_time` | `https://protobuf.dev/reference/protobuf/google.protobuf#timestamp` 選填。區間的不含括終點。如有指定，符合此區間的 Timestamp 必須早於終點。 |

## LatLng

代表緯度／經度配對的物件。以一對 double 表示緯度與經度的度數。除非另有指定，否則此物件必須符合 [WGS84 標準](https://en.wikipedia.org/wiki/World_Geodetic_System#1984_version).

| Fields ||
|---|---|
| `latitude` | `double` 以度數表示的緯度。必須在 \[-90.0, +90.0\] 範圍內。 |
| `longitude` | `double` 以度數表示的經度。必須在 \[-180.0, +180.0\] 範圍內。 |
---
title: "Color"
original_title: "Color"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/Color"
lastmod: "2026-06-09T17:57:34+00:00"
---

# Color

代表 RGBA 色彩空間中的一種顏色。這個表示法的設計著重於在各種語言的色彩表示法之間轉換時的簡便性，而非精簡程度。例如，這個表示法的欄位可以直接提供給 Java 中 `java.awt.Color` 的建構子，也可以直接提供給 iOS 中 UIColor 的 `+colorWithRed:green:blue:alpha` 方法；只要稍加處理，也能輕鬆格式化為 JavaScript 中的 CSS `rgba()` 字串。

本參考頁面未提供用於解讀 RGB 值的絕對色彩空間相關資訊，例如 sRGB、Adobe RGB、DCI-P3 和 BT.2020。預設情況下，應用程式應假設使用 sRGB 色彩空間。

需要判斷顏色是否相等時，除非另有說明，實作應將兩個顏色視為相等，前提是其紅色、綠色、藍色和 Alpha 值各自的差異皆不超過 `1e-5`。

範例 (Java)：

     import com.google.type.Color;

     // ...
     public static java.awt.Color fromProto(color protocolor) {
       float alpha = protocolor.hasAlpha()
           ? protocolor.getAlpha().getValue()
           : 1.0;

       return new java.awt.Color(
           protocolor.getRed(),
           protocolor.getGreen(),
           protocolor.getBlue(),
           alpha);
     }

     public static color toProto(java.awt.Color color) {
       float red = (float) color.getRed();
       float green = (float) color.getGreen();
       float blue = (float) color.getBlue();
       float denominator = 255.0;
       color.Builder resultBuilder =
           color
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
     static UIColor* fromProto(color* protocolor) {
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

     static color* toProto(UIColor* color) {
         CGFloat red, green, blue, alpha;
         if (![color getRed:&red green:&green blue:&blue alpha:&alpha]) {
           return nil;
         }
         color* result = [[color alloc] init];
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

欄位 `red` `number` 顏色中紅色的量，取值範圍為 \[0, 1\] 區間。
`green` `number` 顏色中綠色的量，取值範圍為 \[0, 1\] 區間。
`blue` `number` 顏色中藍色的量，取值範圍為 \[0, 1\] 區間。
`alpha` `number` 應套用至像素的這個顏色比例。也就是說，最終像素顏色由以下方程式定義：

`pixel color = alpha * (this color) + (1.0 - alpha) * (background color)`

這表示值為 1.0 時對應不透明顏色，值為 0.0 時則對應完全透明的顏色。此處使用包裝訊息而非單純的浮點數純量，是為了能夠區分預設值與未設定值的情況。若省略此欄位，此顏色物件會以不透明顏色呈現（就如同 Alpha 值已明確指定為 1.0）。

| JSON representation |
|---|
| ``` { "red": number, "green": number, "blue": number, "alpha": number } ``` |

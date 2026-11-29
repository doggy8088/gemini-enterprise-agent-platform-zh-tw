---
title: "AspectRatio"
original_title: "AspectRatio"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/AspectRatio"
lastmod: "2026-07-15T04:32:36+00:00"
---

* [Home](https://docs.cloud.google.com/)
* [Documentation](https://docs.cloud.google.com/docs)
* [AI and ML](https://docs.cloud.google.com/docs/ai-ml)
* [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform)
* [API reference](https://docs.cloud.google.com/gemini-enterprise-agent-platform/apis)

Send feedback

# AspectRatio Stay organized with collections Save and categorize content based on your preferences.



@media screen and (max-width: 2099px) {
devsite-toc.devsite-toc,devsite-toc[visible].devsite-toc {
display:none
}
devsite-toc.devsite-toc-embedded:not(:empty) {
display: block;
margin: 28px 0 24px
}
body[layout][concierge] devsite-toc.devsite-toc-embedded {
display: none
}
devsite-toc.devsite-toc-embedded:not(:empty)~.devsite-article-body>:first-child {
margin-top: 0
}
body[template=landing] devsite-toc.devsite-toc-embedded:not(:empty) {
margin: 20px 40px 24px
}
}
body[layout=docs] .devsite-main-content[has-book-nav],
body[layout=docs] .devsite-main-content[has-book-nav][has-sidebar],
body[layout=docs][concierge] .devsite-main-content[has-book-nav],
body[layout=docs][concierge] .devsite-main-content[has-book-nav][has-sidebar] {
grid-template-columns: minmax(269px, 1fr) minmax(365px, 1600px) 1fr;
}
body[layout=docs] devsite-content,
body[layout=docs][concierge] devsite-content {
width: 100%;
max-width: 1600px;
}
.prototype {
code {
padding: 0;
word-break: break-all;
}
devsite-selector {
font-size: 0.9rem;
devsite-tabs tab > a {
font-size: 0.9rem;
}
devsite-selector {
margin: 12px -23px 0;
}
}
devsite-code pre {
margin: 0;
padding-block: 12px;
padding-inline: 12px;
max-height: 600px;
font-size: 0.8rem;
code {
font-size: 0.8rem;
}
}
devsite-code .devsite-code-buttons-container + pre {
padding-block: var(--devsite-code-button-size, 24px) 0;
}
.endpoint {
display: inline-flex;
flex-wrap: nowrap;
flex-direction: row;
align-items: baseline;
justify-content: flex-start;
column-gap: 12px;
padding: 4px 8px;
color: var(--devsite-ref-palette--grey800, #3c4043);
background: var(--devsite-code-background, #f1f3f4);
border: 1px solid var(--devsite-ref-palette--grey500, #9aa0a6);
border-radius: 4px;
/\* Sys > Typography > Core Composites - Desktop/Overline-s \*/
font-family: Roboto;
font-size: 14px;
font-style: normal;
font-weight: 500;
line-height: 16px; /\* 145.455% \*/
letter-spacing: 0.8px;
.http-method {
color: var(--devsite-ref-palette--green600, #1e8e3e);
font-size: 12px;
text-transform: uppercase;
}
.endpoint-url {
display: inline-block;
}
}
.field-entry {
display: flex;
flex-direction: column;
align-items: initial;
justify-content: initial;
overflow: hidden;
margin: 24px 0 0 12px;
p {
margin: 0;
font-family: Roboto;
font-size: 14px;
font-style: normal;
font-weight: 400;
line-height: 20px; /\* 166.667% \*/
}
.signature {
display: flex;
flex-direction: row;
flex-wrap: wrap;
align-items: flex-end;
justify-content: initial;
overflow: hidden;
column-gap: 12px;
row-gap: 0;
.field-name {
display: inline-block;
padding-block: 2px;
padding-inline: 0;
font-weight: 500;
}
.field-type {
display: inline-block;
padding-block: 2px;
padding-inline: 0;
opacity: 0.85;
font-size: 0.9em;
}
.field-nessesity {
display: inline-block;
padding: 2px 0;
&.required {
color: red;
}
&.optional {
color: rgba(0, 0, 0, 0.66);
}
}
}
.field-description {
display: inline-block;
margin-top: 4px;
}
&.union-type {
.union-type-preamble {
display: flex;
flex-direction: column;
align-items: initial;
justify-content: initial;
row-gap: 12px;
}
/\* nested field-entry styles \*/
.field-entry {
border-left: solid 1px #a8a8a8;
padding-inline: 12px 0;
}
}
}
.column-container {
display: flex;
flex-direction: row;
flex-wrap: wrap;
align-items: initial;
justify-content: initial;
max-width: 1600px;
gap: 0 24px;
.reference {
flex: 1 1 0;
min-width: 400px;
}
.second-column {
flex: 1 1 0;
min-width: 350px;
max-width: 600px;
position: sticky;
top: var(--devsite-js-header-height, 110px);
height: 100%;
}
}
}

支援的圖片輸出長寬比。

| 列舉 | |
| --- | --- |
| `ASPECT_RATIO_UNSPECIFIED` | 預設值。此值未使用。 |
| `ASPECT_RATIO_ONE_BY_ONE` | 1:1 長寬比。 |
| `ASPECT_RATIO_TWO_BY_THREE` | 2:3 長寬比。 |
| `ASPECT_RATIO_THREE_BY_TWO` | 3:2 長寬比。 |
| `ASPECT_RATIO_THREE_BY_FOUR` | 3:4 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_THREE` | 4:3 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_FIVE` | 4:5 長寬比。 |
| `ASPECT_RATIO_FIVE_BY_FOUR` | 5:4 長寬比。 |
| `ASPECT_RATIO_NINE_BY_SIXTEEN` | 9:16 長寬比。 |
| `ASPECT_RATIO_SIXTEEN_BY_NINE` | 16:9 長寬比。 |
| `ASPECT_RATIO_TWENTY_ONE_BY_NINE` | 21:9 長寬比。 |
| `ASPECT_RATIO_ONE_BY_EIGHT` | 1:8 長寬比。 |
| `ASPECT_RATIO_EIGHT_BY_ONE` | 8:1 長寬比。 |
| `ASPECT_RATIO_ONE_BY_FOUR` | 1:4 長寬比。 |
| `ASPECT_RATIO_FOUR_BY_ONE` | 4:1 長寬比。 |




Send feedback

---
title: "PhishBlockThreshold"
original_title: "PhishBlockThreshold"
source_url: "https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/Shared.Types/PhishBlockThreshold"
lastmod: "2026-06-09T17:56:40+00:00"
---

# PhishBlockThreshold

使用者可以設定這些可用的信心水準，以封鎖達到所選信心水準及以上的惡意網址。如需瞭解 webrisk 的不同信心水準，請參閱 <https://cloud.google.com/web-risk/docs/reference/rpc/google.cloud.webrisk.v1eap1#confidencelevel>

| 列舉 | |
| --- | --- |
| `PHISH_BLOCK_THRESHOLD_UNSPECIFIED` | 預設為未指定。 |
| `BLOCK_LOW_AND_ABOVE` | 封鎖信心水準為低及以上且具有風險的網址。 |
| `BLOCK_MEDIUM_AND_ABOVE` | 封鎖信心水準為中及以上且具有風險的網址。 |
| `BLOCK_HIGH_AND_ABOVE` | 封鎖信心水準為高及以上且具有風險的網址。 |
| `BLOCK_HIGHER_AND_ABOVE` | 封鎖信心水準為較高及以上且具有風險的網址。 |
| `BLOCK_VERY_HIGH_AND_ABOVE` | 封鎖信心水準為非常高及以上且具有風險的網址。 |
| `BLOCK_ONLY_EXTREMELY_HIGH` | 封鎖信心水準為極高且具有風險的網址。 |
---
title: "powl(3): power functions - Linux man page"
source: "https://linux.die.net/man/3/powl"
---

# powl(3) - Linux man page

## Name

pow, powf, powl - power functions

## Synopsis

```
#include <math.h>

double pow(double   x  , double   y  );
float powf(float   x  , float   y  );
long double powl(long double   x  , long double   y  );
```

Link with *-lm* .

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**powf** (), **powl** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNQR3R5OXVQdHBRREZSdXhPZ1VkbHJjTWdRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES4BAK0RBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0VGNTT0xpWmltUlR6WlNXWnNWLXh6d3QtV0toaDNVNlZ0cWJ3cXJ4ZjE3VHJIVDZFc1NvalRESHg5bDNFbXN6a19PcU9mdWdEQmtxX3lvODhUZW5vSEVjc1ZjczhLakNxTW8wcXFIQnZ2UG1lVWI0TFZaYlkzVTJjRDMycmd0Um5XQkN1OWpYaWw2MFVZT0xBRXI4UTlJVDZQX2dqLVIxWGluN2RySVFUV3k4cUhSazgweEN5eUo4MFh3azBWV3FQTmZacklva0hPY3hRdjJrOElJZDlQbHMzbTh0VzNPNzNCVXJiaGJLelR2ZzdkRVprTGh6QmxOUXdOVHA2TGk3LXZsNnVwd0FkYVljNXcyRnlSSzVPXzJ0YjVJcmRxQ3ZUTDZRbVoxN0JPYjk0RG0xU3gybnNJUjU1U0E3eWh1TGpqOWxBVk1zWHdxZ2FzVF96NVAyZUl0NVpxRXVHYlE3cTQwdC0wczVwVkFFd3NycjVtWU5qbHg0b2NmRWc4Z25zTURBTDJvNkw3Qy1fLUpGQUl1R29YUW12emtZdW1DbzR2NWpNSEQ2Z0tiT2xTWmhTZ2RBdDdWU2Y1UHJpc1hmdlN5NzAydDhIQU5ZcmNGZGdnMkVfdnlkMWRNbTdiYlg1dk00YlZBVXQybVZFb3FkejRadUFTSDJTOFhsa3I1amlmUjBGczctSmtPbmQ3WXJOVFNMX2FTVXBBNmI0T2tSS1pzNGl2cGV2UG5ObHRjMGJfemZ6dkloZy0xYUcwYUprVXk0bG0zTC1YaGFpMXpLOU5rMDBtLVJZMEY0bThQM3R1WHluTXdsUTN4YmhaeDcyaGJfXy1YYUFDWnVmaFBMd0l6NlE5dVVpWEY3WlJmS1hUeEQ2WUlPSDZmdWNfRDBTQkNCdFh5enZzS1BvRGNqX3ZHUGQ1dVdrVXozREtBSWpiemtSR2dXeklUcjZEQWpCQnZvaTJ0VEpFdTQyTEQzMnhrX3JDVG5wbExWaWtRU2VOWnk1ZmVKNUpETXRWY0pLMzhnMV9JbXNva1BINHdSVXlPeUtHZDRKbGR0REx2S3RlWW80ZkF2Sm9CTGVZUU9BRE5LRGk2MUdaOWJIZTIwVGVEeEJjeVZXWTR6VFRJM01jXzZBT1BCU1pra1J4V2hwM3NqajVyV0J6cG0td05scDZHdjB1T0tlOGt2ZmxucWhkTXE4X2tmdXlrcDRhYnRpdnEtRVFjRFJQWmg4d0x3QUJwM01ESGN4elBWTkVMSC1CSXZWdTRDRFBsTDNvWGpTYU9IZDQ5RDAxWDlSbngxVG1HTExacVFHNk5fSHdSUUVtSFBmckFlRGNiRTVKdG1WcmdiUXdZWVMwV2VOdC00SHQ2Szg4QXlud2lIMkFjUXhOdGM2NkE4Y3FZamFVLTFBUTdIWE9SMHhWdF9uaHJ2bTVZNnRLTFBPOFFJbzJGNmN0MDRaWWxjMUdvN2tvSm94U2pINERyNkJNY2Zna09BMGFSanR3Ql8tYVhfeDJzS2Q0b3hHM2xJTzZxYTNWTGJ5d2ViSWRhYlRqZmk1SS1BX0JhVVlPLXc0X1dhM3ZjN21qXzdkTjRfV3Ixc29KYmlVLUk0UU9uS3lfQkdjZk13aV9FWjhfQXpHaXozQUh4WlY2SGNSVmlzdTZNRFVqQmFHRU5vbXdnRHdtOENudWpnelFoc0VPbHkzdGxpNGRZbEJhenlxYWxPb1JlS0tMQmxBeUVTUUd0X3pQUlU5Y2VNN2dFNHhvRC1mRlRnLUJJOHJaYkVFT2hocjlEd0hBSl9NeTlUR0I1SE1PTTYzU0c3N3V3Q1VGckNIMXRNUWFYSl9SSFI2V3BDWXJGVnBzJnNhaT1BTWZsLVlRdS1Tb1NuemZOLW55bGx5X0xGWmU1NThOc3ZYMnMwcmpqdGF6UWNvS3dYaFR5eFhzWXVmTlFwRFhEQ2xRX3kwbWpRX182d09wY0NVeTJvSFJmTXQzbHN0cVBqN2YtTFR1UGpodVdlV3Z1bHMtQVJqV24yS1Z2ZWl6c1JqejlUWTJtNmJWOGFtV2FnbFQwLXlmUS1pUEtfNmE0Z01HUXp5MnJIVlZvZlc4dUJsNjFJbm5fcklTMmRwdDVjWS14N21tMUI1ckNLWUYzZXRIaGlYSWVQNk5zTWpBZl9wN0I0OGNGWDdPbzRmNm1hdTU2bjZaVU5qeXppVWpmLUdWWkJxcGVmVDB1NThhSk11Y2sxYnhMdFQ1TG15RFIxc0xXQ1U4dl9DT2p5T1FEaG40SWs2SUVjOUN6b0t2TnlXUnNkOHVZSHZaUTlxWDlicFhScExTQ0xJNzJoQSZzaWc9Q2cwQXJLSlN6SGpIZUt4QUZXcWlFQUUmY2lkPUNBUVMwUUVBQmF1Z2ZUZXJXcVVaaVY5b1Btcm1qYWV4T2Jqem5BM3FaZHhlaC1kRVpadFY4RmIzRTZDLUhMTWJybEQ1MHktb0NoVkJDQ0d6S1FSRU9uZGMwX3Y0ZHo1UXRxUFdPeE40eFByT1RTNGtNTXd3TjVZMjBFQk9SWk4wMlNBZ2RSQ3B5U21iZ0lWNVhwMWNYTnZoTkRqQTJUcDlVTi1xb2JTbVlhQ3l5VlBCM0tNRllvc1NHZzB1VURiYThEWDEwbjJLYlN6Y3ZzVXZlWVRFSmFqQ24yT0FoeUMxdmZLd1RUTk1SSXpaTDVoQVVGNTVKcGdGY0tXNTBxNlFMRlA5VUpnbi0wa1V4QVp6dVYtWmE4NHZmZzdlcUJnQhIAGgAgASgAMAQ4ABoeChpDUEd0eTl1UHRwUURGUnV4T2dVZGxyY01nURAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CSSTpYlsEavH0Opvi6tkPlu-yiAie4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE4AFP0EbvgPnL2euc6jdJKbPMJqLgj37G6X6uEmiHBph2L5ZdAjB06r6GbZep4SObtr9tUdRpjkFRmDAYlMNS6-65tO1AHV47F3K8-MJ9g24aZh4IH2fJXX-ZwO4JcKsrD4iUlljeMdqMORNaPdxoBBcjzU3pf-VauncQKKfEdGBIt7VPLoCJzWd9dgkSfpv-KH-QH8yTPfpdoCbYmh5leuW5zYmUpCitfiIn5L3J_QoWUXBzDtt9m4Wlpb-2qEMB5M5nkgh4y7bvbuYvNGCKnG48TVSvTMB1m-4TbjofOBWxv8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPCVy9uPtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJSzy9uPtpQDFRuxOgUdlrcMgfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACI7QBBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE&num=1&cid=CAQS0QEABaugfTerWqUZiV9oPmrmjaexObjznA3qZdxeh-dEZZtV8Fb3E6C-HLMbrlD50y-oChVBCCGzKQREOndc0_v4dz5QtqPWOxN4xPrOTS4kMMwwN5Y20EBORZN02SAgdRCpySmbgIV5Xp1cXNvhNDjA2Tp9UN-qobSmYaCyyVPB3KMFYosSGg0uUDba8DX10n2KbSzcvsUveYTEJajCn2OAhyC1vfKwTTNMRIzZL5hAUF55JpgFcKW50q6QLFP9UJgn-0kUxAZzuV-Za84vfg7eqBgB&sig=AOD64_1o6-ZN_MeFfp7gSKctXwq0ZQoByw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CSSTpYlsEavH0Opvi6tkPlu-yiAie4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE4AFP0EbvgPnL2euc6jdJKbPMJqLgj37G6X6uEmiHBph2L5ZdAjB06r6GbZep4SObtr9tUdRpjkFRmDAYlMNS6-65tO1AHV47F3K8-MJ9g24aZh4IH2fJXX-ZwO4JcKsrD4iUlljeMdqMORNaPdxoBBcjzU3pf-VauncQKKfEdGBIt7VPLoCJzWd9dgkSfpv-KH-QH8yTPfpdoCbYmh5leuW5zYmUpCitfiIn5L3J_QoWUXBzDtt9m4Wlpb-2qEMB5M5nkgh4y7bvbuYvNGCKnG48TVSvTMB1m-4TbjofOBWxv8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPCVy9uPtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJSzy9uPtpQDFRuxOgUdlrcMgfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACI7QBBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE&num=1&cid=CAQS0QEABaugfTerWqUZiV9oPmrmjaexObjznA3qZdxeh-dEZZtV8Fb3E6C-HLMbrlD50y-oChVBCCGzKQREOndc0_v4dz5QtqPWOxN4xPrOTS4kMMwwN5Y20EBORZN02SAgdRCpySmbgIV5Xp1cXNvhNDjA2Tp9UN-qobSmYaCyyVPB3KMFYosSGg0uUDba8DX10n2KbSzcvsUveYTEJajCn2OAhyC1vfKwTTNMRIzZL5hAUF55JpgFcKW50q6QLFP9UJgn-0kUxAZzuV-Za84vfg7eqBgB&sig=AOD64_1o6-ZN_MeFfp7gSKctXwq0ZQoByw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CSSTpYlsEavH0Opvi6tkPlu-yiAie4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE4AFP0EbvgPnL2euc6jdJKbPMJqLgj37G6X6uEmiHBph2L5ZdAjB06r6GbZep4SObtr9tUdRpjkFRmDAYlMNS6-65tO1AHV47F3K8-MJ9g24aZh4IH2fJXX-ZwO4JcKsrD4iUlljeMdqMORNaPdxoBBcjzU3pf-VauncQKKfEdGBIt7VPLoCJzWd9dgkSfpv-KH-QH8yTPfpdoCbYmh5leuW5zYmUpCitfiIn5L3J_QoWUXBzDtt9m4Wlpb-2qEMB5M5nkgh4y7bvbuYvNGCKnG48TVSvTMB1m-4TbjofOBWxv8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPCVy9uPtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJSzy9uPtpQDFRuxOgUdlrcMgfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACI7QBBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE&num=1&cid=CAQS0QEABaugfTerWqUZiV9oPmrmjaexObjznA3qZdxeh-dEZZtV8Fb3E6C-HLMbrlD50y-oChVBCCGzKQREOndc0_v4dz5QtqPWOxN4xPrOTS4kMMwwN5Y20EBORZN02SAgdRCpySmbgIV5Xp1cXNvhNDjA2Tp9UN-qobSmYaCyyVPB3KMFYosSGg0uUDba8DX10n2KbSzcvsUveYTEJajCn2OAhyC1vfKwTTNMRIzZL5hAUF55JpgFcKW50q6QLFP9UJgn-0kUxAZzuV-Za84vfg7eqBgB&sig=AOD64_1o6-ZN_MeFfp7gSKctXwq0ZQoByw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CSSTpYlsEavH0Opvi6tkPlu-yiAie4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE4AFP0EbvgPnL2euc6jdJKbPMJqLgj37G6X6uEmiHBph2L5ZdAjB06r6GbZep4SObtr9tUdRpjkFRmDAYlMNS6-65tO1AHV47F3K8-MJ9g24aZh4IH2fJXX-ZwO4JcKsrD4iUlljeMdqMORNaPdxoBBcjzU3pf-VauncQKKfEdGBIt7VPLoCJzWd9dgkSfpv-KH-QH8yTPfpdoCbYmh5leuW5zYmUpCitfiIn5L3J_QoWUXBzDtt9m4Wlpb-2qEMB5M5nkgh4y7bvbuYvNGCKnG48TVSvTMB1m-4TbjofOBWxv8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPCVy9uPtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJSzy9uPtpQDFRuxOgUdlrcMgfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACI7QBBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE&num=1&cid=CAQS0QEABaugfTerWqUZiV9oPmrmjaexObjznA3qZdxeh-dEZZtV8Fb3E6C-HLMbrlD50y-oChVBCCGzKQREOndc0_v4dz5QtqPWOxN4xPrOTS4kMMwwN5Y20EBORZN02SAgdRCpySmbgIV5Xp1cXNvhNDjA2Tp9UN-qobSmYaCyyVPB3KMFYosSGg0uUDba8DX10n2KbSzcvsUveYTEJajCn2OAhyC1vfKwTTNMRIzZL5hAUF55JpgFcKW50q6QLFP9UJgn-0kUxAZzuV-Za84vfg7eqBgB&sig=AOD64_1o6-ZN_MeFfp7gSKctXwq0ZQoByw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CSSTpYlsEavH0Opvi6tkPlu-yiAie4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE4AFP0EbvgPnL2euc6jdJKbPMJqLgj37G6X6uEmiHBph2L5ZdAjB06r6GbZep4SObtr9tUdRpjkFRmDAYlMNS6-65tO1AHV47F3K8-MJ9g24aZh4IH2fJXX-ZwO4JcKsrD4iUlljeMdqMORNaPdxoBBcjzU3pf-VauncQKKfEdGBIt7VPLoCJzWd9dgkSfpv-KH-QH8yTPfpdoCbYmh5leuW5zYmUpCitfiIn5L3J_QoWUXBzDtt9m4Wlpb-2qEMB5M5nkgh4y7bvbuYvNGCKnG48TVSvTMB1m-4TbjofOBWxv8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPCVy9uPtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJSzy9uPtpQDFRuxOgUdlrcMgfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACI7QBBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE&num=1&cid=CAQS0QEABaugfTerWqUZiV9oPmrmjaexObjznA3qZdxeh-dEZZtV8Fb3E6C-HLMbrlD50y-oChVBCCGzKQREOndc0_v4dz5QtqPWOxN4xPrOTS4kMMwwN5Y20EBORZN02SAgdRCpySmbgIV5Xp1cXNvhNDjA2Tp9UN-qobSmYaCyyVPB3KMFYosSGg0uUDba8DX10n2KbSzcvsUveYTEJajCn2OAhyC1vfKwTTNMRIzZL5hAUF55JpgFcKW50q6QLFP9UJgn-0kUxAZzuV-Za84vfg7eqBgB&sig=AOD64_1o6-ZN_MeFfp7gSKctXwq0ZQoByw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CSSTpYlsEavH0Opvi6tkPlu-yiAie4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE4AFP0EbvgPnL2euc6jdJKbPMJqLgj37G6X6uEmiHBph2L5ZdAjB06r6GbZep4SObtr9tUdRpjkFRmDAYlMNS6-65tO1AHV47F3K8-MJ9g24aZh4IH2fJXX-ZwO4JcKsrD4iUlljeMdqMORNaPdxoBBcjzU3pf-VauncQKKfEdGBIt7VPLoCJzWd9dgkSfpv-KH-QH8yTPfpdoCbYmh5leuW5zYmUpCitfiIn5L3J_QoWUXBzDtt9m4Wlpb-2qEMB5M5nkgh4y7bvbuYvNGCKnG48TVSvTMB1m-4TbjofOBWxv8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPCVy9uPtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJSzy9uPtpQDFRuxOgUdlrcMgfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACI7QBBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE&num=1&cid=CAQS0QEABaugfTerWqUZiV9oPmrmjaexObjznA3qZdxeh-dEZZtV8Fb3E6C-HLMbrlD50y-oChVBCCGzKQREOndc0_v4dz5QtqPWOxN4xPrOTS4kMMwwN5Y20EBORZN02SAgdRCpySmbgIV5Xp1cXNvhNDjA2Tp9UN-qobSmYaCyyVPB3KMFYosSGg0uUDba8DX10n2KbSzcvsUveYTEJajCn2OAhyC1vfKwTTNMRIzZL5hAUF55JpgFcKW50q6QLFP9UJgn-0kUxAZzuV-Za84vfg7eqBgB&sig=AOD64_1o6-ZN_MeFfp7gSKctXwq0ZQoByw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8a3L24-2lAMVG7E6BR2WtwyBEAEYASAAEgKiYvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX-29y0mzYy3zeyahUbeCxwusO6QzY64bHr6WBIxs05_ekaMHKZ9F0CDfvMjzjDjPe6cR3Ia0zGNiYhqBH9lLaUddTFGCQeBrwTgwHYO0kxfD_vLNChGUXTQLNTge_4A9OFQrawy4j-eH-yIgcu_K14M11g7jJFm6VLUQIGLK-5-jHIcJtk_-4ixKOMtagF9b6xxcyGZ6m0UAn_59KU5X2GHomzN2oUVZcRJaJ9NCigD97Ztg5PdPRxEMhDVbUoW9YNEEQqPvYxn0JXM_skQvFW1OHr04n2suXhwjwAazz7v5umfSuSjF5iXKqwOFvBqBpkkLghYLk08g0Kg5HlWLUuxhsDmoqr4dHtVL7oYVkMB5EtNIbDec7y9Muh3HH51gSYDA5-MGQZC9MV5316rXBJhmMMUuKV6B-GuCKIYjYnkVst5kWEmln7imNBXRXNXK67co9_O-z111XW-XaQY6Yw191dQdkgmgt7mL0NDwHFVbK8CXlPoMdskEy8jxNj8vFMlB-7OYHbHN2u7-fxwgaxTkX_B466ewiTv0ECIFMtWyeJ_pqFSU9IL9csw6oLjjKkUN3trc23Jvp2XCh3u6cqizDu0D2nTy5oEP4i9z03M5xbry_saFroKy8vPdi-b9EBQ8p63Iw1Ie8mODAsqihBShTaMx9xpQTRZa6jOjcuhIxFIu2KffD0oNvev_5MLeeeciJ3Wr9TiMi94EjwbsNn3p7GUOiCjhV-WKrf3o0L1h3DNCoI4FllFbsVJvNlzM304uPzLtnYhFRK1qzDdfaVrort8k1zfOvRqw-mmDUGMkJyAeTS78VaCl78TWptWESormOMbVWjaB58CafCsV9NOrEbgxZuD6R_UfHPFcwEnUmplYKWuZz8ewTChdAK7-y3lryy_7rgbMD9cz4Pv_7g4kdHkiO4HeaHGFYvigOUs5YGciDteLhfEAya1TWnTvsMbk5gYVtc5vyK7q0marBeffWlrGjwOf7PEwfLcWHle9luCx6Yo3tn0kvU8ArtInMViu39MEm0kytlZlOy4wFcKyzexAc_O12HXkKllgx44sxWND3RpMm1fXguBw4afCcnRulouwN2-UFhBi_MgttRYINGcg22m-Q274rpRk1ByO0kWxnLq02-NDbKQqGeEGOvHb8MPL8IDWqhHWUhqgYEXr_O4BprkwwSfhfUtmug6WTHo0Q2769YceMl3mHJVjQUD0CrwyWmhf0OcNKK6sU4pqm1wwhF9JyMqQIbNPNxafbgt6xxUv6ZGthEcpyBnE7TODCgdzihPN2OyD61f1tXh42TSTl47iGeipPdntIsLg_3mFg9W8ciZnr42O6XV5U7YA6YEJGjFViFcTl4GC2Qt-KCX2h7xH0d0m66vSbOO8awbFUKn7C2jYnVaLKvdV-NuvLzem_pS32iOt-6DklhGPbYJKsCNZu8q_EScK_jh2rkbGEg4Ro6wiELhXcxGgcf0nEMDfAZ8kXUOfYnWE3yg2psvIeSB99bQLfmDugzYaKtNDP8wAsbOBzk7gE63G3c-YcNG6XW7DXnVc0Ca-BpGXLzn0oAgA80Be4GTI2A6mzbJ2HksryfE-QiP_7XTGIJ59O7Pq2WOsvTa-2tfb6giOYMSs3Z8ohROoamExlVoRm42NFb3lHEHmSWvCRVrej5UusELt0bC_j8gsGWuYD-l87zrxNZghGErO405QspHYyjv_X8nTXWf5UmczjlvWm8y4A1e1fpOlf5DzQ-1yZ9bproEtUUfF4OqoF4OzNV4TttmTQEDv-fMW2lcfnJTih9Z--ER3UGjsFclyZXI9F24cVhA6M7wUPwcHvQWwaHcLoy9KNooPvQY2xugm_7yXQyj-BFUzEwMkmEMopTEKVsJAPmJEan0DGYS31XkHmRa2ocCVPiggoH3bmcEyBBshcln1w2mcIWJ7iGhXqBNTPzhP1lSPKQOX9RSYiSDm5ZjaKZJelY4VoZrhclSTCS23j4kIRhfgsQMWE6f2UIZ5i7JwkMSZIPf8m5kIr4OBzWl6zis09rnckmBiVauQK5ZpkpY4lN-tl-aoQ2bADzPwmi8f_7VQvaNxgXDs4hPkGBq0WLHfR3n-faxfpqvkCISDb-GhB6qq_n_bG-4kTDy1z_nSoOwVdOAN1NNmwUS3_231o0AiuIoI71gJmQNeYISgNCGpgkA19jhuXxLBHLdOFLQSIy28G6QgTChujkk9qTYLd2nFy8Wfkp5Q7S2LkSbb7kSzWe46AsyBFMJc8cSDz-HAkEcl4NX-9UF_u_VrNA_CUywlhFv_XevSf4buMwRvNrCfVQEKYWvZJiLhEVclkQ4CnERzGcOOg4q-5l-uOEdE05-4u4FlMcctHDwdIQdQmQl5eqt-P1iZCkHjoHZXTexa1lcNye6A0gkJ1VFOAeQ7p4&opi=122715837)

The **pow** () function returns the value of *x* raised to the power of *y* .

## Return Value

On success, these functions return the value of *x* to the power of *y* .

If *x* is a finite value less than 0, and *y* is a finite noninteger, a domain error occurs, and a NaN is returned.

If the result overflows, a range error occurs, and the functions return **HUGE_VAL** , **HUGE_VALF** , or **HUGE_VALL** , respectively, with the mathematically correct sign.

If result underflows, and is not representable, a range error occurs, and 0.0 is returned.

Except as specified below, if *x* or *y* is a NaN, the result is a NaN.

If *x* is +1, the result is 1.0 (even if *y* is a NaN).

If *y* is 0, the result is 1.0 (even if *x* is a NaN).

If *x* is +0 (-0), and *y* is an odd integer greater than 0, the result is +0 (-0).

If *x* is 0, and *y* greater than 0 and not an odd integer, the result is +0.

If *x* is -1, and *y* is positive infinity or negative infinity, the result is 1.0.

If the absolute value of *x* is less than 1, and *y* is negative infinity, the result is positive infinity.

If the absolute value of *x* is greater than 1, and *y* is negative infinity, the result is +0.

If the absolute value of *x* is less than 1, and *y* is positive infinity, the result is +0.

If the absolute value of *x* is greater than 1, and *y* is positive infinity, the result is positive infinity.

If *x* is negative infinity, and *y* is an odd integer less than 0, the result is -0.

If *x* is negative infinity, and *y* less than 0 and not an odd integer, the result is +0.

If *x* is negative infinity, and *y* is an odd integer greater than 0, the result is negative infinity.

If *x* is negative infinity, and *y* greater than 0 and not an odd integer, the result is positive infinity.

If *x* is positive infinity, and *y* less than 0, the result is +0.

If *x* is positive infinity, and *y* greater than 0, the result is positive infinity.

If *x* is +0 or -0, and *y* is an odd integer less than 0, a pole error occurs and **HUGE_VAL** , **HUGE_VALF** , or **HUGE_VALL** , is returned, with the same sign as *x* .

If *x* is +0 or -0, and *y* is less than 0 and not an odd integer, a pole error occurs and + **HUGE_VAL** , + **HUGE_VALF** , or + **HUGE_VALL** , is returned.

## Errors

See **[math_error](https://linux.die.net/man/7/math_error)** (7) for information on how to determine whether an error has occurred when calling these functions.

The following errors can occur:

Domain error: *x* is negative, and *y* is a finite noninteger
: *errno* is set to **EDOM** . An invalid floating-point exception ( **FE_INVALID** ) is raised.

Pole error: *x* is zero, and *y* is negative
: *errno* is set to **ERANGE** (but see BUGS). A divide-by-zero floating-point exception ( **FE_DIVBYZERO** ) is raised.

Range error: the result overflows
: *errno* is set to **ERANGE** . An overflow floating-point exception ( **FE_OVERFLOW** ) is raised.

Range error: the result underflows
: *errno* is set to **ERANGE** . An underflow floating-point exception ( **FE_UNDERFLOW** ) is raised.

## Conforming To

C99, POSIX.1-2001. The variant returning *double* also conforms to SVr4, 4.3BSD, C89.

## Bugs

In glibc 2.9 and earlier, when a pole error occurs, *errno* is set to **EDOM** instead of the POSIX-mandated **ERANGE** . Since version 2.10, glibc does the right thing.

If *x* is negative, then large negative or positive *y* values yield a NaN as the function result, with *errno* set to **EDOM** , and an invalid ( **FE_INVALID** ) floating-point exception. For example, with **pow** (), one sees this behavior when the absolute value of *y* is greater than about 9.223373e18.

In version 2.3.2 and earlier, when an overflow or underflow error occurs, glibc's **pow** () generates a bogus invalid floating-point exception ( **FE_INVALID** ) in addition to the overflow or underflow exception.

## See Also

**[cbrt](https://linux.die.net/man/3/cbrt)** (3), **[cpow](https://linux.die.net/man/3/cpow)** (3), **[sqrt](https://linux.die.net/man/3/sqrt)** (3)
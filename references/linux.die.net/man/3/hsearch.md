---
title: "hsearch(3): hash table management - Linux man page"
source: "https://linux.die.net/man/3/hsearch"
---

# hsearch(3) - Linux man page

## Name

hcreate, hdestroy, hsearch, hcreate_r, hdestroy_r, hsearch_r - hash table management

## Synopsis

```
#include <search.h>

int hcreate(size_t   nel  );

ENTRY *hsearch(ENTRY   item  , ACTION   action  );

void hdestroy(void);

#define _GNU_SOURCE          /* See  feature_test_macros (7) */
 #include <search.h>

int hcreate_r(size_t   nel  , struct hsearch_data *  htab  );

int hsearch_r(ENTRY   item  , ACTION   action  , ENTRY **  retval  ,
              struct hsearch_data *  htab  );

void hdestroy_r(struct hsearch_data *  htab  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJcjJfcjJWdHBRREZkdkFfUVVkRzhvRjJ3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES5hEK1xFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2cFlvNk5MUkRUV29ZZDhhcktyNkJEQXhRNi1CNXFwSGE3U3hLY2FQdjFVRk1LM1pxVmFLY0J2WW1GblZkOVFBY3FmUFZQVjJZLXZaS0RoNmJJdUw0cTlNWkFNYkhpcUpfVFdjTmItcmJVMmVLaTA5Wmpoc0FhQlBzd3puSFZfQ3h4cXRNc05vZ3BXQlJ4VERSLUNnd1ZIQlRuR1pfTThZRUpZT1ZabjRRWGprZHZWaGlqTUJPTU02djhOTk1RRmxLVzVGaTNxZFkyZ0RkVGxkRUxUdnRyN016NC1SYjhDSmxxNDkycHhaQTM4Z19JSTk5SE16Yno1ZGNoQXkzRlFyNWFyTUMweTdNMmwzbnlWdnA5VUQxcmRXcTNUYS1yZTNOdTdMUkxfUlJoZHdEY0NlNnROaFpwWmcyWWk2RHVoV1JvMVRsSTd0OEs0ckhRSkRtUUtUeEhIWjE2c1NEVW9BNUhWcXhPWk5QTzJlQkJoOW54NzVlOS00aEpWa0dXMHVmU01UVDhYNVB1dmdYdWpoQ2xlT0p6dWpFRE1UbmdtRHNNeEJoT2xFN3Nxd2k3NllqT3RBYXFKT0ViVkYtZThXazc1dk9uUUp5eFVZaTBoWHVsZXJBcEQ3SnE0ZW1GQnhva0FWS0NuZkg3X1lfNEY5NFJUUXFHcWJQaUhURUVZV2s0QWlrbHlFaUxyTnNfNEtIMmdkUllBQzlYc1FjRU0xY3ZHRkhhVjUxYUVOczQ5R3JINDd2aGtlN0o5REJOaFFXWXI5X0JrUEhLaEpPSC0xRG9ZbC1BX01VVGZBNkJsWmhMZ05QUHhXT0ttWkZKM2tFV3RLM3RnOVJWRGd1M2d1Q1FRVVBIZzVJWThfNnhJQ0gtdVN2VmVUdzFBQWR2SzZzZXRGWkJmaEpXZXlKUmt6bG9sVktINTk4TUhpeVpTVHBWLWVVb2lZRjJqVUJud1k5Q1B0NUk0bEZsRW1UTjg5U2RqM25nRXZUV1BaSWVrSUdaR3hJVWRiS3NMdXJoRm9yV3lNbEdOVGl4RHRCM3g2S1FBaGFOLUdRUkZaYlp4V0NlSU1qTU1Nd1NXeG9FVGk5MUhfTlI4bjAtdzBLbF92QXdpX29fSE5yazJvbmFhYmZDUDJmWjhjb1NYdjc1T1hZQmZYYld6UHFGVVhETy1rc0EzRTRvUGV2eTJJTkdnME1nN3JnSVUyRnQ0Q3AyenBvMjROaExnQUY1b1drYm1YN1dWYWhheHhVNHlVVExKVDUyd0xGanRzOHZKLXBUNF9wbndXUlJTc1NSS19mUENQYVplVXdrdTgzSGthSGQwUkZYTk11V3IxWGFFNVVnNXJyYXZ0cEh3Um4wNWpmMHJldjgxa0dXWE9rT01kV0NOaWplOWNFbFd0M2twVW51dXptSmxHOHN5WkFGdGlsNkxvcFRubElwa2RWaDc1TlJKUm03MUVuV1g0MjFMb2RyVlpDSU1aOXkwcno2bXlQajJva2lpck5STWMxUGdBcmF5M2hObTB5Z2twbVd1b2NzbUFUaElqYVF6eW9Xd0c1RmxGYWZnc094ZnBOTGszVkwtS2ZEQi1NMTJMelFYZnNPY2IyRUhESjhNeHJrRmZLdkZqdzF3Q3VBZGVBOThxb2Q2NnFVMzJlMzN6VkpDUXQ2QWZWU3dKVHFHWHU3bW40bHptQVgzVWxnSW1WXy1jZ1VYWDlyb3dIYjBQSVFQR2VnRHpLZVpsTzB2c2hzMDZfRWxJUzNZMUpoVXFWQ1oxTHFNSVhOSC04a200Z19mVzlLcUxFOTkwdkhTUnBURWZPSm5lMjl6NDFVMldCTDlqU2NxRUo0ZjZtWHdzUjIxVTVONzNfc08tNEppQ3FEOThEMVRWOHJrRmZ6VEJiUmQ4OXkzUXdDSWcmc2FpPUFNZmwtWVFDdGlSRmpsckJUUldOT01UVGlZN1A5c21HdnZmSlRDQXpkeV96WTBRWUNKOGpHYWRxalNKS2ZQTkhjaWlySnBGVkxOX2hpUE1oanMwRHNEQjhkMlRqLTlabklZMTRlc0FuNXZ1Unh1S2NRcGw2LUYzanBaalN3dGcyTHpkaGxtTFJwaDR6b0kxQzA3UC1hVlotb2w3aFUyUFBJVElmRG85NXo1UUI0ZU9CbmUzTVVYdXlRc0N0RGlvY1ZKNnJDQV9PLU1RdlAxZmg1OGZGOU9yUU51RE1yVEJuUWE0SGhsNGVFcGRXenlldXpCRVlUNVFUeExibGROZENNWjlTRlFGS2hhNWM1ZmVOQ2Z5ZnJTWjRIVUh0bEpxd0xsdmRXQUtPZE80VFdJRVFUZGpOenNvTnYtTXZOZHBQcnhEZ0ItTjlJZHdEMWk4OW9yRmE5bjZuaEh6QWlxdy1xd01ZSEdfVjFEM0xuV1NmWHNzUGFJWVlJUDQ3Vm9zeGJwaHdqc001MlkwWkZnJnNpZz1DZzBBcktKU3pQdHdQQlVMNGtJUkVBRSZjaWQ9Q0FRUzlRRUFCYXVnZlFONkNOV1BCeWhudUJLdjlfX2p6U1dUd1Mtd1dpNGhEMFZqZWp0V1pQcDgxaUd2X2ZjeWdqSVRacl8wM3VXdVRKYW1HRmpyaGVsdnFGVEJCNHZiY3FqNkl5NkdBTnd5dVdVVjJhdENYdm9xb2lGUUQ4bG1mSEx1THc0cFNjcVlzaHY4TUxTTTJ0X1RabFlnWFNXUWNFWU5TQklVeEUwdWpZenh2SWtVU2xMU1VZZUpSMEh0TTVfT3NiZzIxWXp1dGthRkhDYlg0YVg1T29sTTBWYUswLVBEa1dOZEQ1SzhSUmo3czZlaVdOSlpabEhqdTRycnJLek5LX2VUWnMtd09PWTFyT3cxYVRiNTNfRjhrZWNGUXNUbXI2aEx3UmNXQ1Q0dHFOd1RkVThkcTF3NW0zY01mRUd5cndQVkM0dFlPeGdCEgAaACABKAAwBDgAGh4KGkNJcjJfcjJWdHBRREZkdkFfUVVkRzhvRjJ3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDdFDb2EEasqCH9uB998Pm5SX2A2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE9QFP0PBS0F6OJYBFe5JDN2Lgb4TdD8Yqm7-UyOF-PFX5OcuSOMVdnV7KbTbQTlRx99XFrbwLLtKGLAKlljcrpizrMBYZNSZ9GK0M0udCtGmaVPd1vZqWUYIGbAk0zu-O8IEbx9JOmbdIYnJLTIkIVusOFaTVTNT4R2oGCN_9-DCRaOuogzvv14P65kOw080h0maq7uKB9Kr6zYU7B8BX4dgy-6hIw5FHR8WMyRwHV9QH0B0sOy7BHwdh-ZKWbx0C4XGVV6mvlMd7e7m2WTwHADKe90ctbYjDRFoOuB6aRQsyX7h9Jlbvh7ez9SFoAK3Hq28_W4KuNMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrd_r2VtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJn9_r2VtpQDFdvA_QUdG8oF2_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE&num=1&cid=CAQS9QEABaugfQN6CNWPByhnuBKv9__jzSWTwS-wWi4hD0VjejtWZPp81iGv_fcygjITZr_03uWuTJamGFjrhelvqFTBB4vbcqj6Iy6GANwyuWUV2atCXvoqoiFQD8lmfHLuLw4pScqYshv8MLSM2t_TZlYgXSWQcEYNSBIUxE0ujYzxvIkUSlLSUYeJR0HtM5_Osbg21YzutkaFHCbX4aX5OolM0VaK0-PDkWNdD5K8RRj7s6eiWNJZZlHju4rrrKzNK_eTZs-wOOY1rOw1aTb53_F8kecFQsTmr6hLwRcWCT4tqNwTdU8dq1w5m3cMfEGyrwPVC4tYOxgB&sig=AOD64_3G1FCvkKs2l-RLPeTZ4jFyCUBPUg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDdFDb2EEasqCH9uB998Pm5SX2A2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE9QFP0PBS0F6OJYBFe5JDN2Lgb4TdD8Yqm7-UyOF-PFX5OcuSOMVdnV7KbTbQTlRx99XFrbwLLtKGLAKlljcrpizrMBYZNSZ9GK0M0udCtGmaVPd1vZqWUYIGbAk0zu-O8IEbx9JOmbdIYnJLTIkIVusOFaTVTNT4R2oGCN_9-DCRaOuogzvv14P65kOw080h0maq7uKB9Kr6zYU7B8BX4dgy-6hIw5FHR8WMyRwHV9QH0B0sOy7BHwdh-ZKWbx0C4XGVV6mvlMd7e7m2WTwHADKe90ctbYjDRFoOuB6aRQsyX7h9Jlbvh7ez9SFoAK3Hq28_W4KuNMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrd_r2VtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJn9_r2VtpQDFdvA_QUdG8oF2_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE&num=1&cid=CAQS9QEABaugfQN6CNWPByhnuBKv9__jzSWTwS-wWi4hD0VjejtWZPp81iGv_fcygjITZr_03uWuTJamGFjrhelvqFTBB4vbcqj6Iy6GANwyuWUV2atCXvoqoiFQD8lmfHLuLw4pScqYshv8MLSM2t_TZlYgXSWQcEYNSBIUxE0ujYzxvIkUSlLSUYeJR0HtM5_Osbg21YzutkaFHCbX4aX5OolM0VaK0-PDkWNdD5K8RRj7s6eiWNJZZlHju4rrrKzNK_eTZs-wOOY1rOw1aTb53_F8kecFQsTmr6hLwRcWCT4tqNwTdU8dq1w5m3cMfEGyrwPVC4tYOxgB&sig=AOD64_3G1FCvkKs2l-RLPeTZ4jFyCUBPUg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDdFDb2EEasqCH9uB998Pm5SX2A2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE9QFP0PBS0F6OJYBFe5JDN2Lgb4TdD8Yqm7-UyOF-PFX5OcuSOMVdnV7KbTbQTlRx99XFrbwLLtKGLAKlljcrpizrMBYZNSZ9GK0M0udCtGmaVPd1vZqWUYIGbAk0zu-O8IEbx9JOmbdIYnJLTIkIVusOFaTVTNT4R2oGCN_9-DCRaOuogzvv14P65kOw080h0maq7uKB9Kr6zYU7B8BX4dgy-6hIw5FHR8WMyRwHV9QH0B0sOy7BHwdh-ZKWbx0C4XGVV6mvlMd7e7m2WTwHADKe90ctbYjDRFoOuB6aRQsyX7h9Jlbvh7ez9SFoAK3Hq28_W4KuNMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrd_r2VtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJn9_r2VtpQDFdvA_QUdG8oF2_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE&num=1&cid=CAQS9QEABaugfQN6CNWPByhnuBKv9__jzSWTwS-wWi4hD0VjejtWZPp81iGv_fcygjITZr_03uWuTJamGFjrhelvqFTBB4vbcqj6Iy6GANwyuWUV2atCXvoqoiFQD8lmfHLuLw4pScqYshv8MLSM2t_TZlYgXSWQcEYNSBIUxE0ujYzxvIkUSlLSUYeJR0HtM5_Osbg21YzutkaFHCbX4aX5OolM0VaK0-PDkWNdD5K8RRj7s6eiWNJZZlHju4rrrKzNK_eTZs-wOOY1rOw1aTb53_F8kecFQsTmr6hLwRcWCT4tqNwTdU8dq1w5m3cMfEGyrwPVC4tYOxgB&sig=AOD64_3G1FCvkKs2l-RLPeTZ4jFyCUBPUg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDdFDb2EEasqCH9uB998Pm5SX2A2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE9QFP0PBS0F6OJYBFe5JDN2Lgb4TdD8Yqm7-UyOF-PFX5OcuSOMVdnV7KbTbQTlRx99XFrbwLLtKGLAKlljcrpizrMBYZNSZ9GK0M0udCtGmaVPd1vZqWUYIGbAk0zu-O8IEbx9JOmbdIYnJLTIkIVusOFaTVTNT4R2oGCN_9-DCRaOuogzvv14P65kOw080h0maq7uKB9Kr6zYU7B8BX4dgy-6hIw5FHR8WMyRwHV9QH0B0sOy7BHwdh-ZKWbx0C4XGVV6mvlMd7e7m2WTwHADKe90ctbYjDRFoOuB6aRQsyX7h9Jlbvh7ez9SFoAK3Hq28_W4KuNMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrd_r2VtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJn9_r2VtpQDFdvA_QUdG8oF2_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE&num=1&cid=CAQS9QEABaugfQN6CNWPByhnuBKv9__jzSWTwS-wWi4hD0VjejtWZPp81iGv_fcygjITZr_03uWuTJamGFjrhelvqFTBB4vbcqj6Iy6GANwyuWUV2atCXvoqoiFQD8lmfHLuLw4pScqYshv8MLSM2t_TZlYgXSWQcEYNSBIUxE0ujYzxvIkUSlLSUYeJR0HtM5_Osbg21YzutkaFHCbX4aX5OolM0VaK0-PDkWNdD5K8RRj7s6eiWNJZZlHju4rrrKzNK_eTZs-wOOY1rOw1aTb53_F8kecFQsTmr6hLwRcWCT4tqNwTdU8dq1w5m3cMfEGyrwPVC4tYOxgB&sig=AOD64_3G1FCvkKs2l-RLPeTZ4jFyCUBPUg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDdFDb2EEasqCH9uB998Pm5SX2A2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE9QFP0PBS0F6OJYBFe5JDN2Lgb4TdD8Yqm7-UyOF-PFX5OcuSOMVdnV7KbTbQTlRx99XFrbwLLtKGLAKlljcrpizrMBYZNSZ9GK0M0udCtGmaVPd1vZqWUYIGbAk0zu-O8IEbx9JOmbdIYnJLTIkIVusOFaTVTNT4R2oGCN_9-DCRaOuogzvv14P65kOw080h0maq7uKB9Kr6zYU7B8BX4dgy-6hIw5FHR8WMyRwHV9QH0B0sOy7BHwdh-ZKWbx0C4XGVV6mvlMd7e7m2WTwHADKe90ctbYjDRFoOuB6aRQsyX7h9Jlbvh7ez9SFoAK3Hq28_W4KuNMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrd_r2VtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJn9_r2VtpQDFdvA_QUdG8oF2_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE&num=1&cid=CAQS9QEABaugfQN6CNWPByhnuBKv9__jzSWTwS-wWi4hD0VjejtWZPp81iGv_fcygjITZr_03uWuTJamGFjrhelvqFTBB4vbcqj6Iy6GANwyuWUV2atCXvoqoiFQD8lmfHLuLw4pScqYshv8MLSM2t_TZlYgXSWQcEYNSBIUxE0ujYzxvIkUSlLSUYeJR0HtM5_Osbg21YzutkaFHCbX4aX5OolM0VaK0-PDkWNdD5K8RRj7s6eiWNJZZlHju4rrrKzNK_eTZs-wOOY1rOw1aTb53_F8kecFQsTmr6hLwRcWCT4tqNwTdU8dq1w5m3cMfEGyrwPVC4tYOxgB&sig=AOD64_3G1FCvkKs2l-RLPeTZ4jFyCUBPUg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDdFDb2EEasqCH9uB998Pm5SX2A2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE9QFP0PBS0F6OJYBFe5JDN2Lgb4TdD8Yqm7-UyOF-PFX5OcuSOMVdnV7KbTbQTlRx99XFrbwLLtKGLAKlljcrpizrMBYZNSZ9GK0M0udCtGmaVPd1vZqWUYIGbAk0zu-O8IEbx9JOmbdIYnJLTIkIVusOFaTVTNT4R2oGCN_9-DCRaOuogzvv14P65kOw080h0maq7uKB9Kr6zYU7B8BX4dgy-6hIw5FHR8WMyRwHV9QH0B0sOy7BHwdh-ZKWbx0C4XGVV6mvlMd7e7m2WTwHADKe90ctbYjDRFoOuB6aRQsyX7h9Jlbvh7ez9SFoAK3Hq28_W4KuNMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrd_r2VtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJn9_r2VtpQDFdvA_QUdG8oF2_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE&num=1&cid=CAQS9QEABaugfQN6CNWPByhnuBKv9__jzSWTwS-wWi4hD0VjejtWZPp81iGv_fcygjITZr_03uWuTJamGFjrhelvqFTBB4vbcqj6Iy6GANwyuWUV2atCXvoqoiFQD8lmfHLuLw4pScqYshv8MLSM2t_TZlYgXSWQcEYNSBIUxE0ujYzxvIkUSlLSUYeJR0HtM5_Osbg21YzutkaFHCbX4aX5OolM0VaK0-PDkWNdD5K8RRj7s6eiWNJZZlHju4rrrKzNK_eTZs-wOOY1rOw1aTb53_F8kecFQsTmr6hLwRcWCT4tqNwTdU8dq1w5m3cMfEGyrwPVC4tYOxgB&sig=AOD64_3G1FCvkKs2l-RLPeTZ4jFyCUBPUg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIivb-vZW2lAMV28D9BR0bygXbEAEYASAAEgLoR_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUFzrdx8yVEuBmuv-lmh1VWTdvKhfGfe5lH-GRzNfaqvVPO_bfTNEPvxLCfGD5YL_TDwm73vvEXyzRJU2UhRwd_-fAsFspUUsGIoMqtMI--IC62NcF2ZbF6QKrPLIJ8d99YNX0oq93iK5tdAMlxnYG8BOGTbCtU-V6f3qAnSuGeHxhnD52aC9aYmqvW27xvCkdv90FVCS-T8ixpXpKuZCJxzQAO7FaFezZCKuDdi5gByRS3Wn_q9L24mlbm_u0MdgXzXvvk9BMEKxFBS8dbo7FsQ83NMWpMeZGWWI35g5lAT_JrrXQiH8s-0cxTEYEf4uPmSuESDMgjOtORx7o9GEaGlsE2Hqm5855_c4HN1FwV2TPLOD4cv9OCdg5Smm11ZFrhfncjEPHRGL-SKHvSMx1I3_HoqEQCCCMFF0Xxa37SGdcajE1BhHeuGsteAPK3bWZ8BzzGjnS8pBlpRq570UAdAT5kUZonGl9WFKKDrkpXcH-ChrX8hxnxwBKh8PwmYfUnEOGNx8ve5Ph2fp3kkDQF590jB4ZaSwr69X-2QUnZwWT3qrudgn0dxuZ2vC4NLZG9hqWyYgVrfWQb1rGn173D6mNKwuiA1a-Zwu9HEJRDd0H-5i3txZDl8SIst34rY0gKXJ1hFU9gj0EP6QMITFNj9quRVq-r8fgqStCL3NGns5SOYQi2ui5EuZHpDkhSodTZX9xMYseIA270XJLDHPaGWDDTOKTHl4EBCNR05WXJO5NBAD2GCmCkMpYMlY0J3ghlq8X_m6fnnyaeY8DUbJDCCgsQDky4KxCF-1uPrieNo0RRkPaRoJDPiXW-I5vtG7sq7uy4ZkeO2q1TgtBGjj-tnw1hud1CYngCfjewizXbvhQsLPNayBhj3sFvgHQAKrqf0kON0zsCwDWlBYt4TRI4VNkLJ0lXNI9KS2duSNATeS1RF7FvsJE0KYsarg5OYmq5bmgt2ORmrWYkIKZJebhZO7kOIxpG5TDVZ3Eb0LwsX_L0RSH4d2MkoXBUvXDEPChkYTPJ-jRu6ps-A2OuXmFXeIuuTS-fKKaCg-2OT0fY4P85sH-gCoqCE4xdPRLnU18YP-UClIZCGUADHUZxogGaJbDzGD-ZX1CI6chKSNZF0I7F1kMshskeVM92lgxpvI_v-_m-ot4Ksdtiaud1fy61D7oSLfqO9h4MG1901xKlMGNzJ7n0HOFzN46p_qpRiI8bhhkX4eHxgs9h57HnZGchzFRHTroZdknsxBj5QhY3v0MHBf7dc2Mv93vXSXThrhaoH1V6Tf7EJDGpDCYLPH4m7YYNnGX90CVvI3kJsC7APVfb807onyC-C3K4ddo9tZYjc2nXm0wEfrOeOZO7pZ7oQTRMEEsDV4Oye0HrU-XvpnqyOKoypTPu51X6kHx-YMelx_8VLeYqBvKCcN2TtDXClMZVeVp_bp8vEx5p4fmTFdEbkH1iDUCoQpbsP_s-f3-NtC7VPKp6AUKof05UloRLz5LY2PrQ10Bxgepk7PuAzqUUKVKZIJf-D9op6z4W8IAO8N6wG-lAz_nN_cx0D2vXDMEZchYyRPDmFABfdAt2hnHSZPf95qgeXZ0VT9Pzo_N_UidVLwix6vkvSPAyFzpq81uWF7wknpt7G7-kWzjTbHnHQVbXnNVDClpy9uSXW8F4rbLNZtZbJ0XB8WNWdluTDQec9-YYyfVYZu8yHNeryu6LI0i0LPUjXUm8_Selbhyr6D6ONlWRQ2bmxTQuXPWV298MHAvSi4mutT3OeEcGg8W3IA8cQwKiNjGOZz8k44_f-RV5emHsQ3-QPfWoGXHESbjQMUasppRFfsCwWRt9Q4dfOpO5zy7YX6wlpGD8P2RI2aDeRCUnAEEw5BeWFmNOdDY1IGM1uFGm-mDlZmzWHkN_Y3F2vAgTQALG7C1zltw-Gbc-n5lNF5QznvpRqxqIdRtF4Try4vug-SLokYU5hO92rVWwyfMzJaaM6L2fYeP4R-PA92Y26BabLdJXdqn7igN5aaSORPnL2Ke5oR9mhCsmlPu7Dnh7Buns0RB4dLhtperYSi0ZfwxZhG35ZblE26gW2LHZW7NdaC7gV4AyhIpSqUw2TQrKVdncxLMy4MEuSZNR4RPDN674F4WfbaTJJV7h5r5e_PNPMfk77Iud421OvqND4ZfI6K3-I4t25ATj1r9lsMcFmvKKILnNIkzZ7BpqN_62mAru0ltvsJWZn8dYEsPmEo9D4hpWrlE9GcyDAmAoVlncniMzrehqZHuRwIrCFvfh_UDSGG3zTff_el8X_x22IdSn0A4wSDDygPkt_hr3LP_l7KVNSkKXZnb6hhg91kq77l5HiHQrsWjFs0fviQW8wNJ6iQ3p7-D5zn9tdc4cXPd01VFfTrFABsA1PU1WdduUM7FQ2QnuBXDlUoTvDNg-ahBF40zLDHRvYMWyz7-fAKO03d_GhQdjV9ImyqcjPP_SQdl4Xy7XTp-SMMvWvJdkodZZ7MUyB7AJiIF8-Fwpb92nry_-p7braQ&opi=122715837)

The three functions **hcreate** (), **hsearch** (), and **hdestroy** () allow the caller to create and manage a hash search table containing entries consisting of a key (a string) and associated data. Using these functions, only one hash table can be used at a time.

The three functions **hcreate_r** (), **hsearch_r** (), **hdestroy_r** () are reentrant versions that allow a program to use more than one hash search table at the same time. The last argument, *htab* , points to a structure that describes the table on which the function is to operate. The programmer should treat this structure as opaque (i.e., do not attempt to directly access or modify the fields in this structure).

First a hash table must be created using **hcreate** (). The argument *nel* specifies the maximum number of entries in the table. (This maximum cannot be changed later, so choose it wisely.) The implementation may adjust this value upward to improve the performance of the resulting hash table.

The **hcreate_r** () function performs the same task as **hcreate** (), but for the table described by the structure **htab* . The structure pointed to by *htab* must be zeroed before the first call to **hcreate_r** ().

The function **hdestroy** () frees the memory occupied by the hash table that was created by **hcreate** (). After calling **hdestroy** () a new hash table can be created using **hcreate** (). The **hdestroy_r** () function performs the analogous task for a hash table described by **htab* , which was previously created using **hcreate_r** ().

The **hsearch** () function searches the hash table for an item with the same key as *item* (where "the same" is determined using **[strcmp](https://linux.die.net/man/3/strcmp)** (3)), and if successful returns a pointer to it.

The argument *item* is of type *ENTRY* , which is defined in *<[search.h](https://linux.die.net/include/search.h)>* as follows:

: 
  ```
  typedef struct entry {
      char *key;
      void *data;
  } ENTRY;
  ```
  
  The field *key* points to a null-terminated string which is the search key. The field *data* points to data that is associated with that key.
  
  The argument *action* determines what **hsearch** () does after an unsuccessful search. This argument must either have the value **ENTER** , meaning insert a copy of *item* (and return a pointer to the new hash table entry as the function result), or the value **FIND** , meaning that NULL should be returned. (If *action* is **FIND** , then *data* is ignored.)
  
  The **hsearch_r** () function is like **hsearch** () but operates on the hash table described by **htab* . The **hsearch_r** () function differs from **hsearch** () in that a pointer to the found item is returned in **retval* , rather than as the function result.

## Return Value

**hcreate** () and **hcreate_r** () return nonzero on success. They return 0 on error.

On success, **hsearch** () returns a pointer to an entry in the hash table. **hsearch** () returns NULL on error, that is, if *action* is **ENTER** and the hash table is full, or *action* is **FIND** and *item* cannot be found in the hash table. **hsearch_r** () returns nonzero on success, and 0 on error.

## Errors

**hcreate_r** () and **hdestroy_r** () can fail for the following reasons:

**EINVAL**

*htab* is NULL.
**hsearch** () and **hsearch_r** () can fail for the following reasons:
**ENOMEM**

*action* was **ENTER** , *key* was not found in the table, and there was no room in the table to add a new entry.

**ESRCH**

*action* was **FIND** , and *key* was not found in the table.
POSIX.1-2001 only specifies the **ENOMEM** error.

## Conforming To

The functions **hcreate** (), **hsearch** (), and **hdestroy** () are from SVr4, and are described in POSIX.1-2001. The functions **hcreate_r** (), **hsearch_r** (), and **hdestroy_r** () are GNU extensions.

## Notes

Hash table implementations are usually more efficient when the table contains enough free space to minimize collisions. Typically, this means that *nel* should be at least 25% larger than the maximum number of elements that the caller expects to store in the table.

The **hdestroy** () and **hdestroy_r** () functions do not free the buffers pointed to by the *key* and *data* elements of the hash table entries. (It can't do this because it doesn't know whether these buffers were allocated dynamically.) If these buffers need to be freed (perhaps because the program is repeatedly creating and destroying hash tables, rather than creating a single table whose lifetime matches that of the program), then the program must maintain bookkeeping data structures that allow it to free them.

## Bugs

SVr4 and POSIX.1-2001 specify that *action* is significant only for unsuccessful searches, so that an **ENTER** should not do anything for a successful search. In libc and glibc (before version 2.3), the implementation violates the specification, updating the *data* for the given *key* in this case.

Individual hash table entries can be added, but not deleted.

## Example

The following program inserts 24 items into a hash table, then prints some of them.

```
#include <stdio.h>
#include <stdlib.h>
#include <search.h>

char *data[] = { "alpha", "bravo", "charlie", "delta",
     "echo", "foxtrot", "golf", "hotel", "india", "juliet",
     "kilo", "lima", "mike", "november", "oscar", "papa",
     "quebec", "romeo", "sierra", "tango", "uniform",
     "victor", "whisky", "x-ray", "yankee", "zulu"
};

int
main(void)
{
    ENTRY e, *ep;
    int i;

    hcreate (30);

   for (i = 0; i < 24; i++) {
        e.key = data[i];
        /* data is just an integer, instead of a
           pointer to something */
        e.data = (void *) i;
        ep = hsearch(e, ENTER);
        /* there should be no failures */
        if (ep == NULL) {
            fprintf(stderr, "entry failed\n");
            exit(EXIT_FAILURE);
        }
    }

   for (i = 22; i < 26; i++) {
        /* print two entries from the table, and
           show that two are not in the table */
        e.key = data[i];
        ep = hsearch(e, FIND);
        printf("%9.9s -> %9.9s:%d\n", e.key,
               ep ? ep->key : "NULL", ep ? (int)(ep->data) : 0);
    }
    hdestroy();
    exit(EXIT_SUCCESS);
}
```

## See Also

**[bsearch](https://linux.die.net/man/3/bsearch)** (3), **[lsearch](https://linux.die.net/man/3/lsearch)** (3), **[malloc](https://linux.die.net/man/3/malloc)** (3), **[tsearch](https://linux.die.net/man/3/tsearch)** (3)
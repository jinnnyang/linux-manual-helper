---
title: nsswitch.conf(5) - Linux man page
source: "https://linux.die.net/man/5/nsswitch.conf"
---

# nsswitch.conf(5) - Linux man page

## Name

nsswitch.conf - Name Service Switch configuration file

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLenprLXVpdHBRREZTa0k3d0lkTnRnV21BGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAESgBEK8RBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1UEJFUWl3MHYzeUtnSHJTbXQ1eHpHT1lmcDFVZEgxcUU4TDlZd2hZcFpYbUhPeDZ6UWJoZ3ZRMWpDOWZnbEhCMlJPTTZEN1Blai1zczFwSktVZnJlMHJiQjBPaVQxR3hpS1ppMEhtNnFsVkhVejcwWU5veG9XMGN6c25LMDdheEd4WWdvcTNFWjBOQ1lrWlctRHRjWV84ZHBIWUVoeUxsUTJsVlZZMW5fNF9OdktDOUFkbFc3M3RVeVd4UlRtRHgxSzRLQnVOcEV6dF9WamR4SnFtTHl6ampGNjRyb0Y0QnV1STZrSjFCU0pHb0RDNGRvUkZ5RDZiMzA0MVdjcnJVU1Vfcmp3NEo5OWk2RHNPcXJDLTYtd1NBcUlFLXJJUTNLQjFBOW5ZNEVCWS1ya0VEQ1FzQ0tlOVVnbE5lVUl3OHBqZ3Z2VFVHYS1fdnQxMWNNSnhzcEdWYnhzUzNCQzNDb2l5NTZvS2xfMHROUU9pcjR1WUZ1c01DalpZN0s3VkQ4aXdwdm45cFRYRHYySzZBaDgxUUlKbkxYbjBZT0ZaTjJoUVVoYUp6VTNuN21naHpnVHhia2VVTDZsOVU2RmtXRjc1cHdzOERhMlVYcW9BTENaeDd6REY1ZDVpeHpYanpEbkhxXzliTGRpTjJfdVVMTWtaLTlxWWJWR25ZZ3pQWkNXclVXakpwRjRLQnliakRPSklqSHpBMEZRc2RMQ3BPbjNfQmlsWS1BdDlkbG1Hc09fWGNKU1FRUkFiMkxkSXRUcks3WnhScFhTVzVuNTNfT3FlV1huS0lXZTlpVmdkVFdlTFEzMTZYaU4yU0hma243YmN1NmUzTURWMFliYXIwN1JTYWFST1lHdFdFVEFDSjZGSmpUc2gzNlNmd1V1RzA1clhxbEw0TVlGeVRtV0ZiZTNONHVoN3lGcTBfM2Z2SUZnejVfWV8yd0JfclpheG8yWDZiWGppRUVIaDFCYXBuRGlKcEN6WUpUVkt6c2pSTTBlUG14QllWeWQwYUJzQmlmM3oxdmtpdkhoUXFBdllvVnpuSnJicmY1azBiT2R0X0dxdy1lSUdialZpdlFGZmE1RGNWX1dMN1NMMkNpQ1JxQ0tHamFWVy04SWh6YldUdk92dXlKMXY5b1JFSG9VUjlWRjRQZXNPeW5aVU1pU2RFbERvTnFjdUJVMl80eUo1MmFsY19VVC1ubWw1ZGdEMVJHVlJIVG9seUZTQmdyTy1zYmxTQ0s4UHh4NlZlSy1iSG8zMjNZU3AxMHNnQXBiUndDMGZhSlFWS21JZ0pwdE1vWmNoZHFITnZoNHgxc1M4eHB2Ymg5RUFRVUFmRk9CWTE5OTRmRmhENHJETkd4LThkWUQwWUpiVTkzOXlHVy0zbEtRTXZCYmJhbHlRQS16bURWTVlyRWI2SS1paGM0cnFYU1g3ZlhRNFpDVHBYb1lLaHlXYjF6R3g3dkg3bE80dEIyX3o5THh0ZXhMZ0xoUy1QRGtjalFfcGhxNzdFV1dqc0UyMDhVM1VzMExKZWxCcGlHRVQ1Tk9jbzhFU2pPVlFiRTZwX3BGcGllXzQyRExTTDRocFJ4TURFOWlrUDlTb3VYRzB6MXA0cmNzU1gxVDR2aE9KOWw0QlNjQTAyOW5WcTJhSnhYUlVKejNSaENuN2J2cF9nZkhxbHgxNEc1WVQ3cHp0VDFuSDFud09JWnNHZmhyNkJyS0VWS2J6TFI2YUVadnp0UG9hSUdTbk1GRzVJMHpGYnE2V2ZGMW1xbmF1ODdrRW5Cb2x3WGlTZTJEVXliZC1yY2tiUzhxNTFBWS0xcjBObVMzYmpFTVFUdm00R3lOQl8zLUNGWFg5TEtoOC0ydFN5THpRdmFfdWZlUTJ5QlFWQ2JGNzBQWlRQaUEmc2FpPUFNZmwtWVRlV2s0dTZSWGlkNjNlTDRpWnUzelNBM0MtTVNQQVJXSUNKRDZ2c1ZFZWZqdVRzNTVLVEpTdXRST0hFYUdkdWF0N3l1U0ZOYXRoS0VVZGZkbGszaWhibGJjLUM3V2xLczViYVZwZG01NlJZX2tPNjNEbWcwaU5LSGg4SFB3QlhNckdDVzkxRnZjeGR6T19kSHlNUk9Pd3pjdEtjUDF4QXVYcldpWEY0ZFFBNTNvWmJVYVhibEJwdFZDRV9WZTJfMWNZaW0tTGdIR1hqVEtzZTgzQXdBTmluUFI4ZjA0OTRZcVFEWWFxQVU3ck9ZMi1wU256TDdPN0hjby1GSndFczZYZW01VzRKNWd3aE1sWEotS0lqdEN4WDlvb05YV2h4NVJPQ2VfdU1EZXpIRWI3TEtIU1RvN3RQX1Y1WThxeXJOWDhxYkxSZ1BCZmthSldCVTdOd0tEVjNnJnNpZz1DZzBBcktKU3pHNU1XWGlCZG10MkVBRSZjaWQ9Q0FRUzBRRUFCYXVnZmVzQk80ZzNPY2dvdVdBMnRUWk9iYUtGWDdLMXpwQXRZeEY3MmFRUTB4U0J4aXBYY3dRNzBEcWtFOG5MYnF5SVcyZDdIcjY4LURqbGxNRFpkYnFVRm5nX1g2d0ZRUEJ4ZEV6OVFmTS0zZHF2UzJRbThsclhWNlV5czUwQ3kxcXdOZkNxaWtzald4RkM4WTh2SlRBVmN2ZWJkN3dCakxvMGlsa0hUMXJzTGlZczNJZE5ZVVlzVEFYdDlNSWtsTWhGWWdIdXNLQ0I0OXYwWEF6WURNdENwdk5DYUJ1dHdPRll0X3Z5cUtfY2p3ejZ5ZEZodU9QWFNKblVZMVZ0OEQ0c1hzRTZBZ29WeWZPVFFFc1V4QmdCEgAaACABKAAwBDgAGh4KGkNLenprLXVpdHBRREZTa0k3d0lkTnRnV21BEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COYwub28Eauz_NamQvMcPtrDbwAme4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4wFP0HPH0OYDU6hTMZvSIH9t9NoWHSR7lU2_DbIY1Q7Gt_2ou1UUw-sNhq8pRfhNOvMWGOr5ufFc2Tf3V4sNse6VYIzZh_kI4e2htUxUia5cKbcpHw_muZqmxqSIkYIq8iqVUWcf_XzK6p2c7CzfPMfM9t5CkCYNZ5-XtPruJbcCrXYNjTMarG71G-ftMtwqat4FUJ-mVOtrmEF8bKf-WCAKcxYAJgR4g-S_A6teAHn5D0uRT7D3jBwWCOG3x07wzV9BXktx3P_6bDruhmvs_2xWxJ-JEx88Wou3_qE8_PBgbHMj8MAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLnZk-uitpQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCLP5k-uitpQDFSkI7wIdNtgWmPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE&num=1&cid=CAQS0QEABaugfesBO4g3OcgouWA2tTZObaKFX7K1zpAtYxF72aQQ0xSBxipXcwQ70DqkE8nLbqyIW2d7Hr68-DjllMDZdbqUFng_X6wFQPBxdEz9QfM-3dqvS2Qm8lrXV6Uys50Cy1qwNfCqiksjWxFC8Y8vJTAVcvebd7wBjLo0ilkHT1rsLiYs3IdNYUYsTAXt9MIklMhFYgHusKCB49v0XAzYDMtCpvNCaButwOFYt_vyqK_cjwz6ydFhuOPXSJnUY1Vt8D4sXsE6AgoVyfOTQEsUxBgB&sig=AOD64_2Lncw_nTGe7KKmuK7Q-PtOuYLK-A&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COYwub28Eauz_NamQvMcPtrDbwAme4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4wFP0HPH0OYDU6hTMZvSIH9t9NoWHSR7lU2_DbIY1Q7Gt_2ou1UUw-sNhq8pRfhNOvMWGOr5ufFc2Tf3V4sNse6VYIzZh_kI4e2htUxUia5cKbcpHw_muZqmxqSIkYIq8iqVUWcf_XzK6p2c7CzfPMfM9t5CkCYNZ5-XtPruJbcCrXYNjTMarG71G-ftMtwqat4FUJ-mVOtrmEF8bKf-WCAKcxYAJgR4g-S_A6teAHn5D0uRT7D3jBwWCOG3x07wzV9BXktx3P_6bDruhmvs_2xWxJ-JEx88Wou3_qE8_PBgbHMj8MAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLnZk-uitpQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCLP5k-uitpQDFSkI7wIdNtgWmPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE&num=1&cid=CAQS0QEABaugfesBO4g3OcgouWA2tTZObaKFX7K1zpAtYxF72aQQ0xSBxipXcwQ70DqkE8nLbqyIW2d7Hr68-DjllMDZdbqUFng_X6wFQPBxdEz9QfM-3dqvS2Qm8lrXV6Uys50Cy1qwNfCqiksjWxFC8Y8vJTAVcvebd7wBjLo0ilkHT1rsLiYs3IdNYUYsTAXt9MIklMhFYgHusKCB49v0XAzYDMtCpvNCaButwOFYt_vyqK_cjwz6ydFhuOPXSJnUY1Vt8D4sXsE6AgoVyfOTQEsUxBgB&sig=AOD64_2Lncw_nTGe7KKmuK7Q-PtOuYLK-A&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COYwub28Eauz_NamQvMcPtrDbwAme4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4wFP0HPH0OYDU6hTMZvSIH9t9NoWHSR7lU2_DbIY1Q7Gt_2ou1UUw-sNhq8pRfhNOvMWGOr5ufFc2Tf3V4sNse6VYIzZh_kI4e2htUxUia5cKbcpHw_muZqmxqSIkYIq8iqVUWcf_XzK6p2c7CzfPMfM9t5CkCYNZ5-XtPruJbcCrXYNjTMarG71G-ftMtwqat4FUJ-mVOtrmEF8bKf-WCAKcxYAJgR4g-S_A6teAHn5D0uRT7D3jBwWCOG3x07wzV9BXktx3P_6bDruhmvs_2xWxJ-JEx88Wou3_qE8_PBgbHMj8MAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLnZk-uitpQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCLP5k-uitpQDFSkI7wIdNtgWmPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE&num=1&cid=CAQS0QEABaugfesBO4g3OcgouWA2tTZObaKFX7K1zpAtYxF72aQQ0xSBxipXcwQ70DqkE8nLbqyIW2d7Hr68-DjllMDZdbqUFng_X6wFQPBxdEz9QfM-3dqvS2Qm8lrXV6Uys50Cy1qwNfCqiksjWxFC8Y8vJTAVcvebd7wBjLo0ilkHT1rsLiYs3IdNYUYsTAXt9MIklMhFYgHusKCB49v0XAzYDMtCpvNCaButwOFYt_vyqK_cjwz6ydFhuOPXSJnUY1Vt8D4sXsE6AgoVyfOTQEsUxBgB&sig=AOD64_2Lncw_nTGe7KKmuK7Q-PtOuYLK-A&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COYwub28Eauz_NamQvMcPtrDbwAme4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4wFP0HPH0OYDU6hTMZvSIH9t9NoWHSR7lU2_DbIY1Q7Gt_2ou1UUw-sNhq8pRfhNOvMWGOr5ufFc2Tf3V4sNse6VYIzZh_kI4e2htUxUia5cKbcpHw_muZqmxqSIkYIq8iqVUWcf_XzK6p2c7CzfPMfM9t5CkCYNZ5-XtPruJbcCrXYNjTMarG71G-ftMtwqat4FUJ-mVOtrmEF8bKf-WCAKcxYAJgR4g-S_A6teAHn5D0uRT7D3jBwWCOG3x07wzV9BXktx3P_6bDruhmvs_2xWxJ-JEx88Wou3_qE8_PBgbHMj8MAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLnZk-uitpQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCLP5k-uitpQDFSkI7wIdNtgWmPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE&num=1&cid=CAQS0QEABaugfesBO4g3OcgouWA2tTZObaKFX7K1zpAtYxF72aQQ0xSBxipXcwQ70DqkE8nLbqyIW2d7Hr68-DjllMDZdbqUFng_X6wFQPBxdEz9QfM-3dqvS2Qm8lrXV6Uys50Cy1qwNfCqiksjWxFC8Y8vJTAVcvebd7wBjLo0ilkHT1rsLiYs3IdNYUYsTAXt9MIklMhFYgHusKCB49v0XAzYDMtCpvNCaButwOFYt_vyqK_cjwz6ydFhuOPXSJnUY1Vt8D4sXsE6AgoVyfOTQEsUxBgB&sig=AOD64_2Lncw_nTGe7KKmuK7Q-PtOuYLK-A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COYwub28Eauz_NamQvMcPtrDbwAme4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4wFP0HPH0OYDU6hTMZvSIH9t9NoWHSR7lU2_DbIY1Q7Gt_2ou1UUw-sNhq8pRfhNOvMWGOr5ufFc2Tf3V4sNse6VYIzZh_kI4e2htUxUia5cKbcpHw_muZqmxqSIkYIq8iqVUWcf_XzK6p2c7CzfPMfM9t5CkCYNZ5-XtPruJbcCrXYNjTMarG71G-ftMtwqat4FUJ-mVOtrmEF8bKf-WCAKcxYAJgR4g-S_A6teAHn5D0uRT7D3jBwWCOG3x07wzV9BXktx3P_6bDruhmvs_2xWxJ-JEx88Wou3_qE8_PBgbHMj8MAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLnZk-uitpQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCLP5k-uitpQDFSkI7wIdNtgWmPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE&num=1&cid=CAQS0QEABaugfesBO4g3OcgouWA2tTZObaKFX7K1zpAtYxF72aQQ0xSBxipXcwQ70DqkE8nLbqyIW2d7Hr68-DjllMDZdbqUFng_X6wFQPBxdEz9QfM-3dqvS2Qm8lrXV6Uys50Cy1qwNfCqiksjWxFC8Y8vJTAVcvebd7wBjLo0ilkHT1rsLiYs3IdNYUYsTAXt9MIklMhFYgHusKCB49v0XAzYDMtCpvNCaButwOFYt_vyqK_cjwz6ydFhuOPXSJnUY1Vt8D4sXsE6AgoVyfOTQEsUxBgB&sig=AOD64_2Lncw_nTGe7KKmuK7Q-PtOuYLK-A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=COYwub28Eauz_NamQvMcPtrDbwAme4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4wFP0HPH0OYDU6hTMZvSIH9t9NoWHSR7lU2_DbIY1Q7Gt_2ou1UUw-sNhq8pRfhNOvMWGOr5ufFc2Tf3V4sNse6VYIzZh_kI4e2htUxUia5cKbcpHw_muZqmxqSIkYIq8iqVUWcf_XzK6p2c7CzfPMfM9t5CkCYNZ5-XtPruJbcCrXYNjTMarG71G-ftMtwqat4FUJ-mVOtrmEF8bKf-WCAKcxYAJgR4g-S_A6teAHn5D0uRT7D3jBwWCOG3x07wzV9BXktx3P_6bDruhmvs_2xWxJ-JEx88Wou3_qE8_PBgbHMj8MAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLnZk-uitpQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCLP5k-uitpQDFSkI7wIdNtgWmPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE&num=1&cid=CAQS0QEABaugfesBO4g3OcgouWA2tTZObaKFX7K1zpAtYxF72aQQ0xSBxipXcwQ70DqkE8nLbqyIW2d7Hr68-DjllMDZdbqUFng_X6wFQPBxdEz9QfM-3dqvS2Qm8lrXV6Uys50Cy1qwNfCqiksjWxFC8Y8vJTAVcvebd7wBjLo0ilkHT1rsLiYs3IdNYUYsTAXt9MIklMhFYgHusKCB49v0XAzYDMtCpvNCaButwOFYt_vyqK_cjwz6ydFhuOPXSJnUY1Vt8D4sXsE6AgoVyfOTQEsUxBgB&sig=AOD64_2Lncw_nTGe7KKmuK7Q-PtOuYLK-A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIrPOT66K2lAMVKQjvAh022BaYEAEYASAAEgKizfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVZTK0K75T5dvCzbZ4yoLc5ZQhB6wy2VkkOM1vKhElRa5U4UNnGdeYIN7PyfS5cCiMLNGGF7TST08eMyHW7-WoxeiMQujYRr-4Y4RHfJbizD7VNUXcPbAaUpZM762231whDYBdFu464jLQu2BYfBLJBIV16TU8pBSp8YeeW0FprH2GeA2BDYA9RxbdZRaarY1wXO4SBBmOOM_J0wNP4yunVa3MsP0gicDPhyUA5xIE8kgGabjDaX6kKTkBo1meBX5HuuqAnhqgK7oPD4eAHVAY7id-8GS9brwOIse7XCZUMwEcOYZ6YkD9n04KIrW_Gfhg7ECjwFWbVHPH02zvFCg71qe9CFELKf6sdZUJHwGuFMmFl_8nufmVURkobiQ9CbZ4xRZGbegBAJh9x80m1VSpHKWyRyhNFvL3eIpVuVGTiEmLUIp-3tkpd4vwjS0xU--CCYtuphHWabH_4K0GWi4wlAL1ic2_Uf4AcU9I34CN9iOQ4d5m8kIeygWqz1YXfqd6L85LDvcWpdZzrObq4pWbZCFgWVM9b8PeFeXYEkGTG2xs2deueAP08x6Rl_viiOeevtrn8aeleHZX0T61MF34BvS2K7tJfRMxd_J7pnucIFdeHk8JWO6ZXfl-ph22IE0_MgXTFH5_Z2Ry7EyuGAjV-5LWRB6Vrk9f5kUsqUztTSLp0raddP5B1Hv5lsZkiuEXRTLPOBiBSmI4fNrf6GG-b-txL1Me4NHfkxTPAYEg-bj_g3hVkyR9RGp54Q7Fzv6MxvvEUWlWantki09EnykjwnTFm3l5T0Mr05R0erwpqL0Oq0IBRUAZqKTui0Fc7SrzP9fAValzHHQyOHEAd5DUhc-5VEAHg5J8LArlw70m6M-_AXBc9IsOg2IzOakAzTV16BDz6M03r8i24ebBdvE5Xf6YpJpsuob9dk6VkM5y5TebsSErZee7RaQdx8ymovlPboI0R_3Ba8_-MdAV_KZFSDmiaKoR34hcSzHmalGY4TGVxKTPwlmCu6C-xwIVPe10A2yJhZSIlAmdl-3CDdZpXRPuBhIxnY5d-R2GoKU7ORXEM4Hhhz6W7r6DbVNR2Ubq2lr_FxP8jLdP_4Y6iO88JStsXgOyroN816Qn4nYWQBKlUCdhoW03BaOv6CvyxKH0ul0f8i5WTSab9kF-iCAXg4JAKSSsCUsbOlFTMI8r3l5PcXxbAHLSYJlc-hwyJ7FdEBH3ShI0SKfSvHTPxNJh_ovK1B_82CPWod-vVkMcCiAIQHGefjjntkqTB2BA1aby1AUJCEBx4v7jnd0on50AnNsfISLznMK2bvbdN4-NUJy-eF2WNjRk-lBkBh8dgNCqTiSuDOK8fY3-PfZDTIOU3uq-4gNF-KohXrfZNrcxGFxUATIkzE0hE410a9_7dw92UbvVl991j_MsuZccFh5WjeQc44NnIOZgV6IIjgG3pv4I8ZUlA5IRpSWd309Wq0t9oG5lmf5Us2dCmVXc-GFpU5RLKVTHphL_kMbrRmAyzoN6oWDtb-LjdX1QvXpGOQ97RV2H4cnFMoW6ISzodyAWFzcA2ge4XBuuYNQUHLKI4dZvUKiuhsA6YiHtyfBnFfGNniqdf5pACb9Vvz0vSCXwkyQeaE2gWFmvtJntvUUGGvL4_B2_0hHM4EMfCEpp_hc-xAwTbN9LSssL9GUc0wU3rGhScycHlwPrb0yDXo5s0pC8whJ_U6D786uPE8ACV_pOaSjGqXwAPuYJldbJFLMOKL5lqOxvDiqcm4EacJ7poAuP62-3OvOwW0ATkwMVRqFbgcTEcRO4EdeoBvA_0j0TUNxo9zSrNknwQx1NxbYgEKhz-_P3AuVpbzqmY_MCDi62rG2QvjUuQQkIeuVeF5Dp3YLMSTZ6c-MvshtFcn0Dp2DKwnfRHIwNJmmQHHMNkUuXUFJPe7wPJ0eLSj1Cb3v7jj1BFfMXehFiVM14KUsLx4Io6xlRMKAdDjuljH8cztDGL4cNAbj1Mebq1xXf9Y7CLiGNJpY9k2PRzk5fKBPet6fJQHugoSsQ4oRBkUjaqDc45XG0wvC6joMhc3A6HLB2s0Mm-5lT2iT9gE4J9m66FmjnYNWP0BX2FRZJK8LbY815FFZcM4SzEgLklrlT0XkqZtc8sH8MAmzbc-MIimwTbTj6x10JSYdg8qIJ4W8tZ4PZUCmUuzicEuoioX8GlV1ztAkAX9jmIjj3W-bcH_8cFbZLvzTjxOwG-qAU1LpeVQ5iCjgMsnsJ-4f1eYtpwV5eoJCKo73-FDDejVJUnWqPpXbw-5ohCVd4CmjkHe4wUBntP-Sn4R5UrpTX8XaLN0DA6qeZuFSorqiCdVMjTuj37f2oe_0E96eWT7F3gy7WRpZr_WWh9EIjOEHU0_stQWblEWpX3ZEOADUEOfH4A4YLKdlTSjYkJMNWkRdk23_LBNexM12xzgDhHFglf&opi=122715837)

The Name Service Switch (NSS) configuration file, */etc/nsswitch.conf* , is used by the GNU C Library to determine the sources from which to obtain name-service information in a range of categories, and in what order. Each category of information is identified by a database name.

The file is plain ASCII text, with columns separated by spaces or tab characters. The first column specifies the database name. The remaining columns describe the order of sources to query and a limited set of actions that can be performed by lookup result.

The following databases are understood by the GNU C Library:

**aliases**

Mail aliases, used by **[getaliasent](https://linux.die.net/man/3/getaliasent)** (3) and related functions.

**ethers**

Ethernet numbers.

**group**

Groups of users, used by **[getgrent](https://linux.die.net/man/3/getgrent)** (3) and related functions.

**hosts**

Host names and numbers, used by **[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3) and related functions.

**initgroups**

Supplementary group access list, used by **[getgrouplist](https://linux.die.net/man/3/getgrouplist)** (3) function.

**netgroup**

Network-wide list of hosts and users, used for access rules. C libraries before glibc 2.1 supported netgroups only over NIS.

**networks**

Network names and numbers, used by **[getnetent](https://linux.die.net/man/3/getnetent)** (3) and related functions.

**passwd**

User passwords, used by **[getpwent](https://linux.die.net/man/3/getpwent)** (3) and related functions.

**protocols**

Network protocols, used by **[getprotoent](https://linux.die.net/man/3/getprotoent)** (3) and related functions.

**publickey**

Public and secret keys for Secure_RPC used by NFS and NIS+.

**rpc**

Remote procedure call names and numbers, used by **[getrpcbyname](https://linux.die.net/man/3/getrpcbyname)** (3) and related functions.

**services**

Network services, used by **[getservent](https://linux.die.net/man/3/getservent)** (3) and related functions.

**shadow**

Shadow user passwords, used by **[getspnam](https://linux.die.net/man/3/getspnam)** (3) and related functions.
Here is an example */etc/nsswitch.conf* file:
: 
  passwd:
  
  compat
  
  group:
  
  compat
  
  shadow:
  
  compat
  
  hosts:
  
  dns [!UNAVAIL=return] files
  
  networks:
  
  nis [NOTFOUND=return] files
  
  ethers:
  
  nis [NOTFOUND=return] files
  
  protocols:
  
  nis [NOTFOUND=return] files
  
  rpc:
  
  nis [NOTFOUND=return] files
  
  services:
  
  nis [NOTFOUND=return] files

The first column is the database name. The remaining columns specify:
*

One or more service specifications e.g., "files", "db", or "nis". The order of the services on the line determines the order in which those services will be queried, in turn, until a result is found.

*

Optional actions to perform if a particular result is obtained from the preceding service, e.g., "[NOTFOUND=return]".
The service specifications supported on your system depend on the presence of shared libraries, and are therefore extensible. Libraries called */lib/libnss_SERVICE.so.* **X** will provide the named *SERVICE* . On a standard installation, you can use "files", "db", "nis", and "nisplus". For the **hosts** database, you can additionally specify "dns". For the **passwd** , **group** , and **shadow** databases, you can additionally specify "compat" (see **Compatibility mode** below). The version number **X** may be 1 for glibc 2.0, or 2 for glibc 2.1 and later. On systems with additional libraries installed, you may have access to further services such as "hesiod", "ldap", "winbind" and "wins".

An action may also be specified following a service specification. The action modifies the behavior following a result obtained from the preceding data source. Action items take the general form:
: [ *STATUS* = *ACTION* ]  
  [! *STATUS* = *ACTION* ]

where
: *STATUS* => **success** | **notfound** | **unavail** | **tryagain** *  
  ACTION* => **return** | **continue**

The ! negates the test, matching all possible results except the one specified. The case of the keywords is not significant.

The *STATUS* value is matched against the result of the lookup function called by the preceding service specification, and can be one of:
: 
  **success**
  
  No error occurred and the requested entry is returned. The default action for this condition is "return".
  
  **notfound**
  
  The lookup succeeded, but the requested entry was not found. The default action for this condition is "continue".
  
  **unavail**
  
  The service is permanently unavailable. This can mean either that the required file cannot be read, or, for network services, that the server is not available or does not allow queries. The default action for this condition is "continue".
  
  **tryagain**
  
  The service is temporarily unavailable. This could mean a file is locked or a server currently cannot accept more connections. The default action for this condition is "continue".

The *ACTION* value can be one of:
: 
  **return**
  
  Return a result now. Do not call any further lookup functions. However, for compatibility reasons, if this is the selected action for the **group** database and the **notfound** status, and the configuration file does not contain the **initgroups** line, the next lookup function is always called, without affecting the search result.
  
  **continue**
  
  Call the next lookup function.

**Compatibility mode (compat)**

The NSS "compat" service is similar to "files" except that it additionally permits special entries in */etc/passwd* for granting users or members of netgroups access to the system. The following entries are valid in this mode:
: 
  **+** *user*
  
  Include the specified *user* from the NIS passwd map.
  
  **+@** *netgroup*
  
  Include all users in the given *netgroup* .
  
  **-** *user*
  
  Exclude the specified *user* from the NIS passwd map.
  
  **-@** *netgroup*
  
  Exclude all users in the given *netgroup* .
  
  **+**
  
  Include every user, except previously excluded ones, from the NIS passwd map.

By default the source is "nis", but this may be overridden by specifying "nisplus" as the source for the pseudo-databases **passwd_compat** , **group_compat** , and **shadow_compat** .

## Files

A service named *SERVICE* is implemented by a shared object library named *libnss_SERVICE.so.* **X** that resides in */lib* .

: 
  */etc/nsswitch.conf*
  
  NSS configuration file.
  
  */lib/libnss_compat.so.*
: **X** implements "compat" source.
: */lib/libnss_db.so.* **X** implements "db" source.
: */lib/libnss_dns.so.* **X** implements "dns" source.
: */lib/libnss_files.so.* **X** implements "files" source.
: */lib/libnss_hesiod.so.*
: **X** implements "hesiod" source.
: */lib/libnss_nis.so.* **X** implements "nis" source.

*/lib/libnss_nisplus.so.* **X**

implements "nisplus" source.

## Notes

Within each process that uses **nsswitch.conf** , the entire file is read only once. If the file is later changed, the process will continue using the old configuration.

Traditionally, there was only a single source for service information, often in the form of a single configuration file (e.g., */etc/passwd* ). However, as other name services, such as the Network Information Service (NIS) and the Domain Name Service (DNS), became popular, a method was needed that would be more flexible than fixed search orders coded into the C library. The Name Service Switch mechanism, which was based on the mechanism used by Sun Microsystems in the Solaris 2 C library, introduced a cleaner solution to the problem.

## See Also

**[getent](https://linux.die.net/man/1/getent)** (1), **[nss](https://linux.die.net/man/5/nss)** (5)

## Referenced By

**[authconfig](https://linux.die.net/man/8/authconfig)** (8), **[ether-wake](https://linux.die.net/man/8/ether-wake)** (8), **[nscd](https://linux.die.net/man/8/nscd)** (8), **[nslcd.conf](https://linux.die.net/man/5/nslcd.conf)** (5), **[nss-icmp](https://linux.die.net/man/7/nss-icmp)** (7), **[nss_ldap](https://linux.die.net/man/5/nss_ldap)** (5), **[nsscache](https://linux.die.net/man/1/nsscache)** (1), **[nsscache.conf](https://linux.die.net/man/5/nsscache.conf)** (5), **[sssd-sudo](https://linux.die.net/man/5/sssd-sudo)** (5), **[winbindd](https://linux.die.net/man/8/winbindd)** (8)
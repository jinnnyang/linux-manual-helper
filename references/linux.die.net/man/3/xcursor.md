---
title: "xcursor(3): Cursor management library - Linux man page"
source: "https://linux.die.net/man/3/xcursor"
---

# xcursor(3) - Linux man page

## Name

XCURSOR - Cursor management library

## Synopsis

```
#include <X11/Xcursor/Xcursor.h>
```

## Description

**Xcursor** is a simple library designed to help locate and load cursors. Cursors can be loaded from files or memory. A library of common cursors exists which map to the standard X cursor names. Cursors can exist in several sizes and the library automatically picks the best size.

## Functional Overview

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPelhvNEszdHBRREZhWlhDQVFkeVNvZEhBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiazszw-v____8BMJrOzPACOAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0Ym90M3c4ZDJnSzUwNVR0UXJTc052MU5BLWhPX2ttdmFwM2VOUEVLc0s2WVd6dVlRTWQyQU41MUZLbkdHTGM3ajV0dXZ3enJnRFVqcURwMERILXhsTXg5eTFsaHZlZS1OMktWVFBmcGh2OWljcDlXdkNNZGZMc3FJdlpRaC0zWjZ5cXZ4cFI1enRWVVdWSER2a2JKZ0tmMEdiQ3BfZ29kUjV6TERFTzQtd1RDNEMtRFh0RzVLc09JM1EzbnZkUndYR1dSQVpRWDIwSmc3QWk0djh3SEUmc2FpPUFNZmwtWVRhVVVNOWhlVkVmYWtzXzcwNjhHQWFhWWJUcHRwNWNyZi1yb3JIVl9BMkxtd1R6NTlZaC00elFVbTR2TGstd2FmQVBOcURGalpWb3U3emZfX1NfcnhtT1NVQmFvODBNbXdrdHZxQWZmbExTVDNnY3FrQnBtLXJYdFhWUlNWeUtaZVQ2NWxIRGNWVlQyTUdpbndMdXJ1YmVXdGo3NzlWbWl0S2hrWjliVGZBVlhBR1ctcnJiTm5SNVlueVMyd2YtaTdyRC11bXAwVlM0VDQ0VlkxemtSSUZpUDJjQUYyLUlJQVQ5ZVNuVUhmTFJHRl92c0N6NGVSckc5eGxqaVRSWnJTZW56UnVkS3d5QVUxb0FkSTdaVzhoODZlNmRrM3NVNWxjczdWZ0tkTW04b0MtQlVoVjBVWlM1SXQtOE1XNmg4bU5la3dRJnNpZz1DZzBBcktKU3pNcm1sc3pQU0NqLUVBRSZjaWQ9Q0FRUzBRRUFCYXVnZlY4YmJrc0V5N2pKNzcybktFcjA0WXVKbFNRX1JYWExQaEVPMHg3b083MGZjdlF2cjJLbnZ5c0dyZ1V6RlpyUnk3ei15ZlI2Wm03a05YLWZNUVZTVGRUX1Jybnl1SjBNb2RQNHRvTDFiWGJ4Nkhfb0ltT0l6RWVTYnMwblhpakJoNlJKXzZiWkRJS3o4ZmFHbERNREcyRVNlX2FwYjJBTWJMVGxjVHI0Sm1KMnUyVVE0ZHZwSWFDUVRoX2plalBVVnJPNHlCX1JpQ0F4RnVUVGs5M25SMVY3MkVNZENLWW5wMTBvMmdsUnY0Q3lHQVViT3Y5a1ZVX3V0Wm9ta2xKWlc0UjFqTXRHMzVhdG1tZUg5QmdCEgAaACABKAAwBDgAGh4KGkNPelhvNEszdHBRREZhWlhDQVFkeVNvZEhBEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[解锁全球网络  
畅享自由](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CBco1mYQEaqynBaavodAPydX04AGEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5AFP0GHnXPelfllqUqmQTXyoa9NnzG1QRNulbS7kJuwW-6W6S_KH2wxS_wbX3E5L31_JH9hp96LKNwhPYp1xDp6cEb-VNzjXftvQFKsCUQAxufUFJL6X13SkbAU0Sb4I_amrYbU7KVHRlJ4NoxF-R5bQ03qyW7h8vdgNhfo-q-fgxdftX-ZlIza5q2iOeY7hU1pOpxej81FE00GaI0CnGVUBZz412G2tfsJPUHv8-avRkuOPDjUbQ6IIDKNFvB_BL-QEbbEl1h3FsK195THvfukr_OOzOLv5ysf2L1iZVZ1jqqHTdj7ABJ_rivvLBYgF-cqt8FeAB5iUgc4CqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9u6OCt7aUA7EJycOxGgTe0fCACgGYCwHICwGqDQJDTsgNAeoNEwif3aOCt7aUAxWmVwgEHckqHRzwDQKIDgmwDvnshvAY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAECg9EASCjE4NjI3Nzk2NDIYAbIYCRICu08YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI7Nejgre2lAMVplcIBB3JKh0cEAEYASAAEgLFc_D_BwE&num=1&cid=CAQS0QEABaugfV8bbksEy7jJ772nKEr04YuJlSQ_RXXLPhEO0x7oO70fcvQvr2KnvysGrgUzFZrRy7z-yfR6Zm7kNX-fMQVSTdT_RrnyuJ0ModP4toL1bXbx6H_oImOIzEeSbs0nXijBh6RJ_6bZDIKz8faGlDMDG2ESe_apb2AMbLTlcTr4JmJ2u2UQ4dvpIaCQTh_jejPUVrO4yB_RiCAxFuTTk93nR1V72EMdCKYnp10o2glRv4CyGAUbOv9kVU_utZomklJZW4R1jMtG35atmmeH9BgB&sig=AOD64_3rb7tpP8LY_Bjc4OxVDRA-iWlIdw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI7Nejgre2lAMVplcIBB3JKh0cEAEYASAAEgLFc_D_BwE)[我们的合作伙伴遍布全球,资深技术  
团队24/7实时服务,全球195个国家  
拥有超过3400万IP,](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CBco1mYQEaqynBaavodAPydX04AGEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5AFP0GHnXPelfllqUqmQTXyoa9NnzG1QRNulbS7kJuwW-6W6S_KH2wxS_wbX3E5L31_JH9hp96LKNwhPYp1xDp6cEb-VNzjXftvQFKsCUQAxufUFJL6X13SkbAU0Sb4I_amrYbU7KVHRlJ4NoxF-R5bQ03qyW7h8vdgNhfo-q-fgxdftX-ZlIza5q2iOeY7hU1pOpxej81FE00GaI0CnGVUBZz412G2tfsJPUHv8-avRkuOPDjUbQ6IIDKNFvB_BL-QEbbEl1h3FsK195THvfukr_OOzOLv5ysf2L1iZVZ1jqqHTdj7ABJ_rivvLBYgF-cqt8FeAB5iUgc4CqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9u6OCt7aUA7EJycOxGgTe0fCACgGYCwHICwGqDQJDTsgNAeoNEwif3aOCt7aUAxWmVwgEHckqHRzwDQKIDgmwDvnshvAY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAECg9EASCjE4NjI3Nzk2NDIYAbIYCRICu08YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI7Nejgre2lAMVplcIBB3JKh0cEAEYASAAEgLFc_D_BwE&num=1&cid=CAQS0QEABaugfV8bbksEy7jJ772nKEr04YuJlSQ_RXXLPhEO0x7oO70fcvQvr2KnvysGrgUzFZrRy7z-yfR6Zm7kNX-fMQVSTdT_RrnyuJ0ModP4toL1bXbx6H_oImOIzEeSbs0nXijBh6RJ_6bZDIKz8faGlDMDG2ESe_apb2AMbLTlcTr4JmJ2u2UQ4dvpIaCQTh_jejPUVrO4yB_RiCAxFuTTk93nR1V72EMdCKYnp10o2glRv4CyGAUbOv9kVU_utZomklJZW4R1jMtG35atmmeH9BgB&sig=AOD64_3rb7tpP8LY_Bjc4OxVDRA-iWlIdw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI7Nejgre2lAMVplcIBB3JKh0cEAEYASAAEgLFc_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CBco1mYQEaqynBaavodAPydX04AGEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5AFP0GHnXPelfllqUqmQTXyoa9NnzG1QRNulbS7kJuwW-6W6S_KH2wxS_wbX3E5L31_JH9hp96LKNwhPYp1xDp6cEb-VNzjXftvQFKsCUQAxufUFJL6X13SkbAU0Sb4I_amrYbU7KVHRlJ4NoxF-R5bQ03qyW7h8vdgNhfo-q-fgxdftX-ZlIza5q2iOeY7hU1pOpxej81FE00GaI0CnGVUBZz412G2tfsJPUHv8-avRkuOPDjUbQ6IIDKNFvB_BL-QEbbEl1h3FsK195THvfukr_OOzOLv5ysf2L1iZVZ1jqqHTdj7ABJ_rivvLBYgF-cqt8FeAB5iUgc4CqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9u6OCt7aUA7EJycOxGgTe0fCACgGYCwHICwGqDQJDTsgNAeoNEwif3aOCt7aUAxWmVwgEHckqHRzwDQKIDgmwDvnshvAY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAECg9EASCjE4NjI3Nzk2NDIYAbIYCRICu08YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI7Nejgre2lAMVplcIBB3JKh0cEAEYASAAEgLFc_D_BwE&num=1&cid=CAQS0QEABaugfV8bbksEy7jJ772nKEr04YuJlSQ_RXXLPhEO0x7oO70fcvQvr2KnvysGrgUzFZrRy7z-yfR6Zm7kNX-fMQVSTdT_RrnyuJ0ModP4toL1bXbx6H_oImOIzEeSbs0nXijBh6RJ_6bZDIKz8faGlDMDG2ESe_apb2AMbLTlcTr4JmJ2u2UQ4dvpIaCQTh_jejPUVrO4yB_RiCAxFuTTk93nR1V72EMdCKYnp10o2glRv4CyGAUbOv9kVU_utZomklJZW4R1jMtG35atmmeH9BgB&sig=AOD64_3rb7tpP8LY_Bjc4OxVDRA-iWlIdw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI7Nejgre2lAMVplcIBB3JKh0cEAEYASAAEgLFc_D_BwE)[IPRoyal](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CBco1mYQEaqynBaavodAPydX04AGEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5AFP0GHnXPelfllqUqmQTXyoa9NnzG1QRNulbS7kJuwW-6W6S_KH2wxS_wbX3E5L31_JH9hp96LKNwhPYp1xDp6cEb-VNzjXftvQFKsCUQAxufUFJL6X13SkbAU0Sb4I_amrYbU7KVHRlJ4NoxF-R5bQ03qyW7h8vdgNhfo-q-fgxdftX-ZlIza5q2iOeY7hU1pOpxej81FE00GaI0CnGVUBZz412G2tfsJPUHv8-avRkuOPDjUbQ6IIDKNFvB_BL-QEbbEl1h3FsK195THvfukr_OOzOLv5ysf2L1iZVZ1jqqHTdj7ABJ_rivvLBYgF-cqt8FeAB5iUgc4CqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9u6OCt7aUA7EJycOxGgTe0fCACgGYCwHICwGqDQJDTsgNAeoNEwif3aOCt7aUAxWmVwgEHckqHRzwDQKIDgmwDvnshvAY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAECg9EASCjE4NjI3Nzk2NDIYAbIYCRICu08YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI7Nejgre2lAMVplcIBB3JKh0cEAEYASAAEgLFc_D_BwE&num=1&cid=CAQS0QEABaugfV8bbksEy7jJ772nKEr04YuJlSQ_RXXLPhEO0x7oO70fcvQvr2KnvysGrgUzFZrRy7z-yfR6Zm7kNX-fMQVSTdT_RrnyuJ0ModP4toL1bXbx6H_oImOIzEeSbs0nXijBh6RJ_6bZDIKz8faGlDMDG2ESe_apb2AMbLTlcTr4JmJ2u2UQ4dvpIaCQTh_jejPUVrO4yB_RiCAxFuTTk93nR1V72EMdCKYnp10o2glRv4CyGAUbOv9kVU_utZomklJZW4R1jMtG35atmmeH9BgB&sig=AOD64_3rb7tpP8LY_Bjc4OxVDRA-iWlIdw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI7Nejgre2lAMVplcIBB3JKh0cEAEYASAAEgLFc_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWk3Z-R3QgxTtYqUg1J0i12ZgKgjB3o9Ygm7kmHyn_B7fNlHIJ8t3QW3VKVu5nAq0YkdcyLBDnqSj4LUWHcV0aeV_RjicQp3wXl7J04PTfCYCYnjuWzGit0yj_dWrqg7WXOw9BbZOjQ9ZE_YQtJIzDlCG7ZV6HZovur0rWJOe-O1eMlNiWafk18NnbD8zGAj-9Z8wW_X-2pjwQpnR2MaJIOB-NtrnHsAmscTf1rhor8ktZqpQ9-sjn4ypmAOh9g_qBDuuMqqbI1GG2dcIbwN4Yf3wHJ1bl8dFD7lURh7hIREO97h8n2tLs2_XjGc26m5MskyynP4rfkCGK9IWJocVymCDowYok-3VQcTlhh-_f2GYPVaITdkIW5vGGGFIyj5z8bNAKB8-aIIt58-9ExmxcacvR1tqq3SB9CnugW2MO524rG8U1_ilV6aOTpvcZVp_FoV8ufKumxtKf-6rPlubdOmhH0_bPQP0288pIiv2DedqRwV_NLTE44uwbc-cCynmlhMO8Cl7C1iuD6olLyWHT1ALFQk4fnn-4ftZYYsifbx-F4fxwU1oYxL_MUWP1cWAo-8XLHwEcWpnjKC_ytYJ9ZZ9Lei4LBPpcAjK3mXX3fOQdCoAOXR361a-T5AGe4wxTfCh72d2dX_hWu6XjN1eO79Q3xpT3ixyTazJgXiVSZFw5_H315O6wTxuQoFizdTJlGkklKcxt4xKTYgwmcyyaNxQhY5GXlWI3-t_jDZcRxsIRdDY5jEqbrU1Q6VOmznA0WMQ4-9FCMGxcvgt-Ynw9cvaPVPr2wQh7kpA6MPHXKI0ZNV2MpUjnJ98goKVs1o3wvqrBzWIdCjWGKjLrfM9qT2WNYMDt3zuwewpI9hC882K8tRqFn2NU-pw_RjcRdjXRspMzxmoEFbCBktAEFdQnJlIf9EUTeJeP4v0PHtBBPEFPV7pcPt37aa0ryMYOQocRAhoZhPLVfqzHFHHK_0Rl6Ql-n0rbobNLp2TBlea3XR5VFpmjgT7VeywRafZWDk9AFKdVuxI6hMxQ47Kn18phRZm8gf6VqIuDXpkWa5ZcvzAW4OnLRTuOWpYh00iVrJqPC1KzftYUxS9nA7SfJwezg4dQcYLlGB8Zk631VfAtzZQvTO7cgic9-NYSo9tRqBceQ_Z1CUHJWh_nPQHS_-KW1dUeQDcQjHYvCvX1cH4dNw_Vk3QDE7R8lHeszGm4_lcAhpRpWclo-H2DJxy4IznuuH3KJ5JZR5Or2-rn2CwhoKEYFKMiWlzpss-Rl3kJBQK4mgxgvxuB8gMt54a4zHR8d5Dd2c0gIsp7p98Sw2Ws9wbUZxoysWnc4v0m_B3zgwZIKELe35i4MnvGWoPWDz092JOejEzAonXhThvfyRr9WvaXukPuTK1TEq7p0uUzIEPKqKa7PILPY2r-cwK8zvADZ29C3iv5WTKSYEls1f6bQWA1GeraurDByPxO8t26k3ANiaTqW7Z13wuMZx0KmRiq-y4lLaYkRLW7qW_FpKmVv_YvpufI8tDo6MIINlheJO5LytlkbUzhDOHlNiA2BAGItB1l1BHYKXn-0E6rVXH5QqpPM7BUxbss0UctmZE_z-dQCwVWHOcbg8SMhqik1_ULxU8cI-__bWKdKIwLw5UZHTYTpJ0So37WsppaAWWtE_sNUy6EI69tiLA3BoFBTFuxgoAW-cRnKb7-_-UHqWDXf3i6q91pqBZHEhT5s21h4N-ljUPdWL0AU2pX1rqueykAwZdDODnyU1vKtgInEONAqrxjy46hGE7Vbr9riTkMBDpteaEgDuGnq27LJHygUh5YMa0IBIwuZ2OxK5lZ1Ss4UlYRYb7RdqYO1vP7lqUR_Uk4r4TEi0l8XdZkeEL6a_Y2WLhWUtyUzRkCYEltIjYd-HGitliL7h-PnheeFMTi8FXEgTs5pVbzlNBlof3gHapua2AAVtjqizrsEGrBvGvf7a12Bf7JBmk8UJfPvYMfi1Mieneu1s_k-2kmd5-R3xqjvuQolUbd8yNjUuiPqIOc4SipRLAU6Z_gnKJOtWMKzXCjz5a6dhOwv0ToXeM3wJeaNI1dZCR8iLdw6kndAFnbRTdo3OmNwQau_yjYHMmFQ7Fvn_MrAnjR6XQcJBb0NjVX8hXoDP0JbcpsqNs-aJR7YDcPSs_zHe_dbCFo-MjafrGxErmL3Bv7Z8youCmhiYRGdwidcMN068eU_vV_f3r3X4m3SphIjefEKnqROYqXcZa2_HDTN39btDuthcyOIy8S748d7sKHJOT5xv8fp8JIvi0PbQ_xdanXv9lM3ME3T8jfRYMENX0bHY5S9mWQHd-I6ar7BhhRezZouBQfEAKTdydIP87xr-ISnkWXCQfXVwYixVn0M3M9zX8aQpvRxgA3EZmGQK3gzA9Kkvi28_yq30jGwWwpIemosf-cE0LURmHzGokIhW--LeiqmMvw&opi=122715837)

Xcursor is built in a couple of layers; at the bottom layer is code which can load cursor images from files. Above that is a layer which locates cursor files based on the library path and theme. At the top is a layer which builds cursors either out of an image loaded from a file or one of the standard X cursors. When using images loaded from files, Xcursor prefers to use the Render extension CreateCursor request if supported by the X server. Where not supported, Xcursor maps the cursor image to a standard X cursor and uses the core CreateCursor request.

**CURSOR FILES**

Xcursor defines a new format for cursors on disk. Each file holds one or more cursor images. Each cursor image is tagged with a nominal size so that the best size can be selected automatically. Multiple cursors of the same nominal size can be loaded together; applications are expected to use them as an animated sequence.

Cursor files are stored as a header containing a table of contents followed by a sequence of chunks. The table of contents indicates the type, subtype and position in the file of each chunk. The file header looks like:
*magic* : CARD32 'Xcur' (0x58, 0x63, 0x75, 0x72) *  
header* : CARD32 bytes in this header *  
version* : CARD32 file version number *  
ntoc* : CARD32 number of toc entries *  
toc* : LISTofTOC table of contents
Each table of contents entry looks like:
*type* : CARD32 entry type *  
subtype* : CARD32 type-specific label - size for images *  
position* : CARD32 absolute byte position of table in file
Each chunk in the file has set of common header fields followed by additional type-specific fields:
*header* : CARD32 bytes in chunk header (including type-specific fields) *  
type* : CARD32 must match type in TOC for this chunk *  
subtype* : CARD32 must match subtype in TOC for this chunk *  
version* : CARD32 version number for this chunk type
There are currently two chunk types defined for cursor files; comments and images. Comments look like:
*header* : 20 Comment headers are 20 bytes *  
type* : 0xfffe0001 Comment type is 0xfffe0001 *  
subtype* : { 1 (COPYRIGHT), 2 (LICENSE), 3 (OTHER) } *  
version* : 1 *  
length* : CARD32 byte length of UTF-8 string *  
string* : LISTofCARD8 UTF-8 string
Images look like:
*header* : 36 Image headers are 36 bytes *  
type* : 0xfffd0002 Image type is 0xfffd0002 *  
subtype* : CARD32 Image subtype is the nominal size *  
version* : 1 *  
width* : CARD32 Must be less than or equal to 0x7fff *  
height* : CARD32 Must be less than or equal to 0x7fff *  
xhot* : CARD32 Must be less than or equal to width *  
yhot* : CARD32 Must be less than or equal to height *  
delay* : CARD32 Delay between animation frames in milliseconds *  
pixels* : LISTofCARD32 Packed ARGB format pixels

**THEMES**

Xcursor (mostly) follows the freedesktop.org spec for theming icons. The default search path it uses is ~/.icons, /usr/share/icons, /usr/share/pixmaps. Within each of these directories, it searches for a directory using the theme name. Within the theme directory, it looks for cursor files in the 'cursors' subdirectory. It uses the first cursor file found along the path.

If necessary, Xcursor also looks for a "index.theme" file in each theme directory to find inherited themes and searches along the path for those themes as well.

If no theme is set, or if no cursor is found for the specified theme, Xcursor checks the "default" theme.

## Datatypes

**XcursorImage**

: 
  holds a single cursor image in memory. Each pixel in the cursor is a 32-bit value containing ARGB with A in the high byte.
  
  ```
  typedef struct _XcursorImage {
      XcursorDim  size;         /∗ nominal size for matching */
      XcursorDim  width;        /∗ actual width */
      XcursorDim  height;       /∗ actual height */
      XcursorDim  xhot;         /∗ hot spot x (must be inside image) */
      XcursorDim  yhot;       /∗ hot spot y (must be inside image) */
      XcursorPixel    *pixels;    /∗ pointer to pixels */
  } XcursorImage;
  ```

**XcursorImages**
: 
  holds multiple XcursorImage structures. They're all freed when the XcursorImages is freed.
  
  ```
  typedef struct _XcursorImages {
      int             nimage;        /∗ number of images */
      XcursorImage    **images;   /∗ array of XcursorImage pointers */
  } XcursorImages;
  ```

**XcursorCursors**
: 
  Holds multiple Cursor objects. They're all freed when the XcursorCursors is freed. These are reference counted so that multiple XcursorAnimate structures can use the same XcursorCursors.
  
  ```
  typedef struct _XcursorCursors {
      Display     *dpy;     /∗ Display holding cursors */
      int        ref;  /∗ reference count */
      int        ncursor;   /∗ number of cursors */
      Cursor     *cursors;  /∗ array of cursors */
  } XcursorCursors;
  ```

**XcursorAnimate**
: 
  References a set of cursors and a sequence within that set. Multiple XcursorAnimate structures may reference the same XcursorCursors; each holds a reference which is removed when the XcursorAnimate is freed.
  
  ```
  typedef struct _XcursorAnimate {
      XcursorCursors   *cursors;  /∗ list of cursors to use */
      int          sequence;  /∗ which cursor is next */
  } XcursorAnimate;
  ```

**XcursorFile**
: 
  Xcursor provides an abstract API for accessing the file data. Xcursor provides a stdio implementation of this abstract API; applications are free to create additional implementations. These functions parallel the stdio functions in return value and expected argument values; the read and write functions flip the arguments around to match the POSIX versions.
  
  ```
  typedef struct _XcursorFile {
      void   *closure;
      int    (*read)  (XcursorFile *file, unsigned char *buf, int len);
      int    (*write) (XcursorFile *file, unsigned char *buf, int len);
      int    (*seek)  (XcursorFile *file, long offset, int whence);
  };
  ```

## Functions

**Object Management**

XcursorImage *XcursorImageCreate (int width, int height)
void XcursorImageDestroy (XcursorImage *image)
: Allocate and free images. On allocation, the hotspot and the pixels are left uninitialized. The size is set to the maximum of width and height.

XcursorImages *XcursorImagesCreate (int size)
void XcursorImagesDestroy (XcursorImages *images)
: Allocate and free arrays to hold multiple cursor images. On allocation, nimage is set to zero.

XcursorCursors *XcursorCursorsCreate (Display *dpy, int size)
void XcursorCursorsDestroy (XcursorCursors *cursors)
: Allocate and free arrays to hold multiple cursors. On allocation, ncursor is set to zero, ref is set to one.

**Reading and writing images.**

XcursorImage *XcursorXcFileLoadImage (XcursorFile *file, int size)
XcursorImages *XcursorXcFileLoadImages (XcursorFile *file, int size)
XcursorImages *XcursorXcFileLoadAllImages (XcursorFile *file)
XcursorBool XcursorXcFileLoad (XcursorFile *file, XcursorComments **commentsp, XcursorImages **imagesp)
XcursorBool XcursorXcFileSave (XcursorFile *file, const XcursorComments *comments, const XcursorImages *images)
: These read and write cursors from an XcursorFile handle. After reading, the file pointer will be left at some random place in the file.

XcursorImage *XcursorFileLoadImage (FILE *file, int size)
XcursorImages *XcursorFileLoadImages (FILE *file, int size)
XcursorImages *XcursorFileLoadAllImages (FILE *file)
XcursorBool XcursorFileLoad (FILE *file, XcursorComments **commentsp, XcursorImages **imagesp)
XcursorBool XcursorFileSaveImages (FILE *file, const XcursorImages *images)
XcursorBool XcursorFileSave (FILE * file, const XcursorComments *comments, const XcursorImages *images)
: These read and write cursors from a stdio FILE handle. Writing flushes before returning so that any errors should be detected.

XcursorImage *XcursorFilenameLoadImage (const char *filename, int size)
XcursorImages *XcursorFilenameLoadImages (const char *filename, int size)
XcursorImages *XcursorFilenameLoadAllImages (FILE *file)
XcursorBool XcursorFilenameLoad (const char *file, XcursorComments **commentsp, XcursorImages **imagesp)
XcursorBool XcursorFilenameSaveImages (const char *filename, const XcursorImages *images)
XcursorBool XcursorFilenameSave (const char *file, const XcursorComments *comments, const XcursorImages *images)
: These parallel the stdio FILE interfaces above, but take filenames.

**Reading library images**

XcursorImage *XcursorLibraryLoadImage (const char *name, const char *theme, int size)
XcursorImages *XcursorLibraryLoadImages (const char *name, const char *theme, int size)
: These search the library path, loading the first file found. If 'theme' is not NULL, these functions first try appending -theme to name and then name alone.

**Cursor APIs**

Cursor XcursorFilenameLoadCursor (Display *dpy, const char *file)
XcursorCursors *XcursorFilenameLoadCursors (Display *dpy, const char *file)
: These load cursors from the specified file.

Cursor XcursorLibraryLoadCursor (Display *dpy, const char *name)
XcursorCursors *XcursorLibraryLoadCursors (Display *dpy, const char *name)
: These load cursors using the specified library name. The theme comes from the display.

**X Cursor Name APIs**

XcursorImage *XcursorShapeLoadImage (unsigned int shape, const char *theme, int size)
XcursorImages *XcursorShapeLoadImages (unsigned int shape, const char *theme, int size)
: These map 'shape' to a library name using the standard X cursor names and then load the images.

Cursor XcursorShapeLoadCursor (Display *dpy, unsigned int shape)
XcursorCursors *XcursorShapeLoadCursors (Display *dpy, unsigned int shape)
: These map 'shape' to a library name and then load the cursors.

**Display Information APIs**

XcursorBool XcursorSupportsARGB (Display *dpy)
: Returns whether the display supports ARGB cursors or whether cursors will be mapped to a core X cursor.

XcursorBool XcursorSetDefaultSize (Display *dpy, int size)
: Sets the default size for cursors on the specified display. When loading cursors, those whose nominal size is closest to this size will be preferred.

int XcursorGetDefaultSize (Display *dpy)
: Gets the default cursor size.

XcursorBool XcursorSetTheme (Display *dpy, const char *theme)
: Sets the current theme name.

char *XcursorGetTheme (Display *dpy)
: Gets the current theme name.

## Environment Variables

**XCURSOR_PATH**

This variable sets the list of paths to look for cursors in. Directories in this path are separated by colons (:).

## Restrictions

**Xcursor** will probably change radically in the future; weak attempts will be made to retain some level of source-file compatibility.

## Author

Keith Packard

## Referenced By

**[xcursorgen](https://linux.die.net/man/1/xcursorgen)** (1), **[xsetroot](https://linux.die.net/man/1/xsetroot)** (1)
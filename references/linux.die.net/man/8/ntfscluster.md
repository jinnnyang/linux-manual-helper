---
title: ntfscluster(8) - Linux man page
source: "https://linux.die.net/man/8/ntfscluster"
---

# ntfscluster(8) - Linux man page

## Name

ntfscluster - identify files in a specified region of an NTFS volume.

## Synopsis

**ntfscluster** [ *options* ] *device*

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNOTHp3ZXJDdHBRREZXZVc3Z0VkbHhnT25RGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiazszw-v____8BMJrOzPACOAFAAUgAUAESuQcKqgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2WE85UkJqU2Z3LWRwQjBJWEt0R2JjbHh2c0MzSDJGSHVZMlJ6WmF2aHNpQU51ZGZQb1FYRjdWMVpVSmI2VXhmQ0E3Uld1dGpBRDRwcmtaMXd0LW1rQm5vVml0MVdTVzhNUHl0bmZ3cFJMOFFjTGZoc2FuYllaLUR3X0ZtUS13OUF4RTl6aU0wZ0RSUzNFZWYtVUw5emFtMDhIcHJFSHkzQ3VWQWVINkQyTHNYZzlPdTNPM1d2MXB5WDB5OTViRW9jNEpqak5ud29tTlZNbjVBWmUzSTAmc2FpPUFNZmwtWVRfNkpMNjFWc1ozc1dvQzBzNXVUVG9hc1lxMjJjUXltak5DeXk3eFRhczdTcm5KTWlqby03YUxhR2xTTHVyYk1aMGNvaXNsalk2ajh1MDFQcUFlaG1Nb1Z1VUlTQ2Y4cFpxOHFHY1p3Z3BwNDM0WG8xN0prMS1yUHJ0akhvMEZoUUN0THlmM0FjdExWRUZaZGpjZFhfT2JHZGc2dFlFSFJoZjNoODVBbHZVNjVPUlJoM1VoMkpUOEkyTVBzaVI4aDdsX1NmSjE5YUZBdWFXNHEyckRTWDVnTktDVU9BemdqVmF0SkdFY0dpMEs3SjVWMlZfbjljanZwdEJpcWFqTnhuRlgxaHAybUZKWVo3a3AxMmVoV3hKNUhWajNaUHpUcUIzekxNY0xOOWtvMU5lV0RuLTRsbmk1OG9ic2I5TVFjTmpsZlZvMlEmc2lnPUNnMEFyS0pTek42Zjg2OEVrYkRORUFFJmNpZD1DQVFTMGdFQUJhdWdmY1JzQzI0aS11SEdUY0JRdUpMS0ZZVHY5d1FVVkhDWUhhT0Izb0w2RVFjTTJqTG9iQzMwSWVhZGFlMHBZTVAwTGVveENidWdvXzBqR3lJeGJTbWdPT0l3YmFhZGczY2F6TlJINGQ5Q1g2QzRMS0JmVE5icnpfMkFtSmFaa1dwT0F2b1FuMXhrc2tUdC1sQWFTOGIwa3VDMEFDT3VwOHduVVEyMXh0Q0UyNVViY1V3bHVXckhvTURHRVAxVElURXdYa2tfa1J3eUFUcmZDMUM1M3hkbDZqMnhzT0tadnJrdXpITTR4cjJSZW1LbHc1T0pYZlpHVW93MDFqNmRQNDlLY1h1TXJYYXJqZ2NTczVJLUxQb1lBURIAGgAgASgAMAQ4ABoeChpDTkx6d2VyQ3RwUURGV2VXN2dFZGx4Z09uURAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[解锁全球网络  
畅享自由](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEseb_JAEatKFHeesur8Pl7G46AmEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE4gFP0Bfo5tRUnP7r8LI8Y6w9AgBpx4nL9fRaGwSJ6BPlKqKn4KZH7iPU5ckgKeOvc8-lXygj9XrStM4NMtWwlhAu78eEEcQsdozQKHPJH2vCnTurSmPyYVquWphysWmRnsZXfSHUQ-QZ4SfZEdemtr7euy3jmzIB2LrL_RZLmkC6W2qrOxpgaKfy0lYI7lb8UTfZ3SIJTuN5N97Eebl37OogEHIABKWjAQ2ZoqVX0mlOZQVS1ts2sgze9rUuT5tEJr7Sz9GBI4_S0JJAElsp5G8d_ZBnwmUFGBhno9cQuHjt3QEWwASf64r7ywWIBfnKrfBXgAeYlIHOAqgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjtvB6sK2lAOxCcnDsRoE3tHwgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI3PjB6sK2lAMVZ5buAR2XGA6d8A0CiA4JsA757IbwGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABowAtBEgoxODYyNzc5NjQyGAGyGAkSArtPGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0vPB6sK2lAMVZ5buAR2XGA6dEAEYASAAEgI30vD_BwE&num=1&cid=CAQS0gEABaugfcRsC24i-uHGTcBQuJLKFYTv9wQUVHCYHaOB3oL6EQcM2jLobC30Ieadae0pYMP0LeoxCbugo_0jGyIxbSmgOOIwbaadg3cazNRH4d9CX6C4LKBfTNbrz_2AmJaZkWpOAvoQn1xkskTt-lAaS8b0kuC0ACOup8wnUQ21xtCE25UbcUwluWrHoMDGEP1TITEwXkk_kRwyATrfC1C53xdl6j2xsOKZvrkuzHM4xr2RemKlw5OJXfZGUow01j6dP49KcXuMrXarjgcSs5I-LPoYAQ&sig=AOD64_3MQxRrGS2rXwo9VUuKX5q1jgq18w&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI0vPB6sK2lAMVZ5buAR2XGA6dEAEYASAAEgI30vD_BwE)[我们的合作伙伴遍布全球,资深技术  
团队24/7实时服务,全球195个国家  
拥有超过3400万IP,](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEseb_JAEatKFHeesur8Pl7G46AmEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE4gFP0Bfo5tRUnP7r8LI8Y6w9AgBpx4nL9fRaGwSJ6BPlKqKn4KZH7iPU5ckgKeOvc8-lXygj9XrStM4NMtWwlhAu78eEEcQsdozQKHPJH2vCnTurSmPyYVquWphysWmRnsZXfSHUQ-QZ4SfZEdemtr7euy3jmzIB2LrL_RZLmkC6W2qrOxpgaKfy0lYI7lb8UTfZ3SIJTuN5N97Eebl37OogEHIABKWjAQ2ZoqVX0mlOZQVS1ts2sgze9rUuT5tEJr7Sz9GBI4_S0JJAElsp5G8d_ZBnwmUFGBhno9cQuHjt3QEWwASf64r7ywWIBfnKrfBXgAeYlIHOAqgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjtvB6sK2lAOxCcnDsRoE3tHwgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI3PjB6sK2lAMVZ5buAR2XGA6d8A0CiA4JsA757IbwGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABowAtBEgoxODYyNzc5NjQyGAGyGAkSArtPGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0vPB6sK2lAMVZ5buAR2XGA6dEAEYASAAEgI30vD_BwE&num=1&cid=CAQS0gEABaugfcRsC24i-uHGTcBQuJLKFYTv9wQUVHCYHaOB3oL6EQcM2jLobC30Ieadae0pYMP0LeoxCbugo_0jGyIxbSmgOOIwbaadg3cazNRH4d9CX6C4LKBfTNbrz_2AmJaZkWpOAvoQn1xkskTt-lAaS8b0kuC0ACOup8wnUQ21xtCE25UbcUwluWrHoMDGEP1TITEwXkk_kRwyATrfC1C53xdl6j2xsOKZvrkuzHM4xr2RemKlw5OJXfZGUow01j6dP49KcXuMrXarjgcSs5I-LPoYAQ&sig=AOD64_3MQxRrGS2rXwo9VUuKX5q1jgq18w&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI0vPB6sK2lAMVZ5buAR2XGA6dEAEYASAAEgI30vD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEseb_JAEatKFHeesur8Pl7G46AmEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE4gFP0Bfo5tRUnP7r8LI8Y6w9AgBpx4nL9fRaGwSJ6BPlKqKn4KZH7iPU5ckgKeOvc8-lXygj9XrStM4NMtWwlhAu78eEEcQsdozQKHPJH2vCnTurSmPyYVquWphysWmRnsZXfSHUQ-QZ4SfZEdemtr7euy3jmzIB2LrL_RZLmkC6W2qrOxpgaKfy0lYI7lb8UTfZ3SIJTuN5N97Eebl37OogEHIABKWjAQ2ZoqVX0mlOZQVS1ts2sgze9rUuT5tEJr7Sz9GBI4_S0JJAElsp5G8d_ZBnwmUFGBhno9cQuHjt3QEWwASf64r7ywWIBfnKrfBXgAeYlIHOAqgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjtvB6sK2lAOxCcnDsRoE3tHwgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI3PjB6sK2lAMVZ5buAR2XGA6d8A0CiA4JsA757IbwGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABowAtBEgoxODYyNzc5NjQyGAGyGAkSArtPGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0vPB6sK2lAMVZ5buAR2XGA6dEAEYASAAEgI30vD_BwE&num=1&cid=CAQS0gEABaugfcRsC24i-uHGTcBQuJLKFYTv9wQUVHCYHaOB3oL6EQcM2jLobC30Ieadae0pYMP0LeoxCbugo_0jGyIxbSmgOOIwbaadg3cazNRH4d9CX6C4LKBfTNbrz_2AmJaZkWpOAvoQn1xkskTt-lAaS8b0kuC0ACOup8wnUQ21xtCE25UbcUwluWrHoMDGEP1TITEwXkk_kRwyATrfC1C53xdl6j2xsOKZvrkuzHM4xr2RemKlw5OJXfZGUow01j6dP49KcXuMrXarjgcSs5I-LPoYAQ&sig=AOD64_3MQxRrGS2rXwo9VUuKX5q1jgq18w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI0vPB6sK2lAMVZ5buAR2XGA6dEAEYASAAEgI30vD_BwE)[IPRoyal](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CEseb_JAEatKFHeesur8Pl7G46AmEv_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE4gFP0Bfo5tRUnP7r8LI8Y6w9AgBpx4nL9fRaGwSJ6BPlKqKn4KZH7iPU5ckgKeOvc8-lXygj9XrStM4NMtWwlhAu78eEEcQsdozQKHPJH2vCnTurSmPyYVquWphysWmRnsZXfSHUQ-QZ4SfZEdemtr7euy3jmzIB2LrL_RZLmkC6W2qrOxpgaKfy0lYI7lb8UTfZ3SIJTuN5N97Eebl37OogEHIABKWjAQ2ZoqVX0mlOZQVS1ts2sgze9rUuT5tEJr7Sz9GBI4_S0JJAElsp5G8d_ZBnwmUFGBhno9cQuHjt3QEWwASf64r7ywWIBfnKrfBXgAeYlIHOAqgHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjtvB6sK2lAOxCcnDsRoE3tHwgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI3PjB6sK2lAMVZ5buAR2XGA6d8A0CiA4JsA757IbwGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABowAtBEgoxODYyNzc5NjQyGAGyGAkSArtPGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0vPB6sK2lAMVZ5buAR2XGA6dEAEYASAAEgI30vD_BwE&num=1&cid=CAQS0gEABaugfcRsC24i-uHGTcBQuJLKFYTv9wQUVHCYHaOB3oL6EQcM2jLobC30Ieadae0pYMP0LeoxCbugo_0jGyIxbSmgOOIwbaadg3cazNRH4d9CX6C4LKBfTNbrz_2AmJaZkWpOAvoQn1xkskTt-lAaS8b0kuC0ACOup8wnUQ21xtCE25UbcUwluWrHoMDGEP1TITEwXkk_kRwyATrfC1C53xdl6j2xsOKZvrkuzHM4xr2RemKlw5OJXfZGUow01j6dP49KcXuMrXarjgcSs5I-LPoYAQ&sig=AOD64_3MQxRrGS2rXwo9VUuKX5q1jgq18w&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMI0vPB6sK2lAMVZ5buAR2XGA6dEAEYASAAEgI30vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXv-IDf78GWxRMI4zVqZM-VjTZEL2sKJWFKo3rxOfaPGlVrPC_asNYXQmHjETaXMUdkgGPvtjY3jjTiJHw_3eDXJvwAh6WY7Enx5-X6u73BmLT2lSReN6Ji8T2Lms5DY7X8NYiLW3J2C7kB2yiyfpvOdd5nglY9hsLMIHiV0WlwnxymGqmmpKctovIWJbi4vLg_bUGGu9XXX_AL6bkqRLesPzkOpZ-LaBsZHF2xEt8s1HHahBlQ0WPRTswXrupxfDIYRw5742RC3ztkrYNfp9AKOlZGO73yhBFDrYy60kMpswMbDksNC8-5p69AHzhJ5-gCjDUu6TXBlxAqQcyHBWzM0p2yRdBLLXjBDT_IOIdRuGy7NW3TS871L0RXxK3jbEnHs5l6_M5I9PyWsQzbkdCr-TgWd-nLckG98mSqILdTTyHh9PWIdqLqvsB4ozbUjXqGHIQr5iMtp6Gxafc_SGxGCT86Z9SS49l1sOHOqc6-ZcR-KbraWtgk7xpVZfcPztFmvXtHsUXynQesDsFXpzchAJIVLsoYH-677iMbwyVNo1KHhTvqJWUb9zm9oOzhMXHBGoEUB87gQJ8JRqAf9duOLtOJHFHbpo3-iP7j3LV5EppstYN1SrgFKrhDu5MnPMpElUkrgbSjEWHaroS7fhGpKBXP29HeX6NBJ4I82sBHbcsDmfPS8w7ACgpFol1MXG5ObYyc5lfjADlFZYKhRRlN-Hc0ziUpwtppBw_FUlp6n6ErIIuvZN4hsxZ-L0EbcOcypB4l1r45yy20_1ZrE_KYD-MopYfbMxhH3A20Rv2Hb6SdOi6YbVf5VKYGi248bQyf9Jf2XVumpweFkxgSCXAECDz2lZUDpL0oTRxhlt3dj9YQdaQuBHniPh_-2caOg2eOPPop4WgN0gYuSbR1GhPvwtOIaKQJCSwddcX1qKml8DD95MgVT1JFMsGyBSTfUmHXc3IfP2h8etMVsWLefKXAYTkvab2K4zzNznVMq7wLMhlVYQiw7TtcsIHpuquwXiG0DhkhM0Hjg7IwFEh6LgbidGsaeLi3NyHiDWi9GbPhScHdivLPeY3ZXaQyXrmT9xAbRh833XkhnRU178zmHUcQFP3l_Ah7kdTmjG6_42F_2ycE4O7RdAqUfHPaCA5XIaDydQcNd4BJ2THxc8191UXmVdO60wyAm7Wqda6u2RiyNcvpuDrvpehltx0M17KC7CLAYh47O-lIxTpX_jVxGpfZzDLtKndIx09Pc142p1nROScJL1I71NpY1BSWSwrGLndr3yWeW9Qt5KxMuFwy_1zcbGPLoL-X_RNQRwWXCRuuYG32DZg95PQrZGogP5gDWnNlJxzjt0HkHSV_CHPV014fytFrg1CDXhMpiFFnn2ENZ7ayWRcoOfOVpSXFErqmHeL47mL0rHKRMNvLXw3yS4jhruL2mt5vBpjkB7KInvSNLhRrGP6L2bdO0XvUvs7Nlu7y3N84bPChqFEHFhYOkks3YI8BXm_UYyAcN2SAziJD5FtYK_yvKNOyiM2F5N4_1TrWq-ZJBPBhh1SEx7ut1wDxR5JCg70TaG62Alw33LJrrd3aJdWagF7JlO0d1HVtlSgUXE8RUsnq9i_b3GNenYanRqnT0hwqMjl7Yhutpk_PWiPpxjX-BsTfX_4rrqgnAPQ1aFEfVUoeaMiZO6LwkIALxNNt-T-E4pk1YEldjkDgjnlAeUnD6qSuipmHXVGvswsclulo_t5YmOKPDY6njOit7-4XDvYKG2xL9ZFQOh3joC_Ay5ibefDNTEl6v0x_eJhROVDwbLxx20V_VZBxSzvMBbyox-IjWSsuQKdpLJClSGp-HtNgw3HXYEk2QsGkFtBKsrT7t_egSXnq6AFbTVU2u9P8L4jnH-TemG85sishtoCNQyGC1xWJQZX1SL0LLkAd8BM3Q_2GUthQf9lWA4O2P1HBFNZJtdBQmoBHehRAvo1y_jeqYgSqf1JnOgTbXEAZRf_GgB3YGQ3GbAtucceGXriDgxnaE_FuLj-CysBKT38R-PfkyJV19Wf5_56B0H01eH8MYHy1JXkqvIb49omuB0EuVK9pUTS8I3DzoDJ_WNxlamU_5zyxfxx845DXZHqx8EuJ1dcviMQIHggExfLENET7XtRiKt_26i52Rf5z8pPOEuUSoueBmHqFC8bjlw26aCFp2rI_OcBmfTp7Lvw---38DLC3x3eCZVcOvx_94nQ6hNMuznolDz37FjmMJh4qAWZkf4qiQ88Q7UP1pd_efsBdr0Jaw1dvlmNe0u4zuUfXo1YsTCuzQFTli6YBXS1yZ2VkfNGbwU6IzGNPMFPpYiT0TjlHJfjT0rnJaFVcVBlnm19vecm4JQzugh6DbaGit2qh_hCgV4aDlta_ZRX59YzeYEwwo__e-hMf0kkXfd2dtYUUgnC-wvruEn95ZXOYBBoIZBSijCQWJhF6YxYpTFVwJ6i-GVQzCHJz5hmX&opi=122715837)

**ntfscluster** has three modes of operation: *info* , *sector* and *cluster* .

**Info**

The default mode, *info* is currently not implemented. It will display general information about the NTFS volume when it is working.

**Sector**

The *sector* mode will display a list of files that have data in the specified range of sectors.

**Cluster**

The *cluster* mode will display a list of files that have data in the specified range of clusters. When the cluster size is one sector, this will be equivalent to the *sector* mode of operation.

## Options

Below is a summary of all the options that **ntfscluster** accepts. Nearly all options have two equivalent names. The short name is preceded by **-** and the long name is preceded by **--** . Any single letter options, that don't take an argument, can be combined into a single command, e.g. **-fv** is equivalent to **-f -v** . Long named options can be abbreviated to any unique prefix of their name.

**-c** , **--cluster** RANGE
: Any files whose data is in this range of clusters will be displayed.

**-F** , **--filename** NAME
: Show information about this file.

**-f** , **--force**
: This will override some sensible defaults, such as not working with a mounted volume. Use this option with caution.

**-h** , **--help**
: Show a list of options with a brief description of each one.

**-I** , **--inode** NUM
: Show information about this inode.

**-i** , **--info**
: This option is not yet implemented.

**-q** , **--quiet**
: Reduce the amount of output to a minimum. Naturally, it doesn't make sense to combine this option with

**-s** , **--sector** RANGE
: Any files whose data is in this range of sectors will be displayed.

**-v** , **--verbose**
: Increase the amount of output that **ntfscluster** prints.

**-V** , **--version**
: Show the version number, copyright and license for **ntfscluster** .

## Examples

Get some information about the volume /dev/hda1.

: **ntfscluster /dev/hda1**

Look for files in the first 500 clusters of /dev/hda1.
: **ntfscluster -c 0-500 /dev/hda1**

## Bugs

The *info* mode isn't implemented yet. **ntfscluster** is quite limited, but it has no known bugs. If you find a bug please send an email describing the problem to the development team:  
[ntfs-3g-devel@lists.sf.net](mailto:ntfs-3g-devel@lists.sf.net)

## Authors

**ntfscluster** was written by Richard Russon, with contributions from Anton Altaparmakov. It was ported to ntfs-3g by Erik Larsson.

## Availability

**ntfscluster** is part of the **ntfs-3g** package and is available from:  
[http://www.tuxera.com/community/](http://www.tuxera.com/community/)

The manual pages are available online at:  
http://man.linux-ntfs.org/

## See Also

**[ntfsinfo](https://linux.die.net/man/8/ntfsinfo)** (8), **[ntfsprogs](https://linux.die.net/man/8/ntfsprogs)** (8)
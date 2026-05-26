---
title: "efibootmgr(8): change EFI Boot Manager - Linux man page"
source: "https://linux.die.net/man/8/efibootmgr"
---

# efibootmgr(8) - Linux man page

## Name

efibootmgr - manipulate the EFI Boot Manager

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNQZmp2SUtqdHBRREZUSS1SQWdkZTlJRlVBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES-hAK6xBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2RHdSZHFTRDliOTM3ZmdfVHdrVXhBMWJmOHptTnBPcjFRWExzUWJBS3JUZFdBQkRIcWk1cHdwMUM0SGU3Z2hlTUotUEpVZl9HajdwZEdKVjdXa2JTWTRWTVlJaFVZaXozNnBlelJtc29DZHBuVTYxbUlkWWw0WURtMDdrTHJaNXJkYzhYZDFQbHJfemlEX1d0NHNWLVEtcko4bXdIZzFKckNTUG82SDEwTVl4LTdJZnhsV2wwOGpCT0JjeEhFMmJrcXc4YzVkdXpDQUJxdlZ4a0xhMDlBWjFqaUNJTEx5R3ZOMm45RkdUWmFoWm5ka1dtaENVU3k3VEpFZS1OUmpEQldteHJUOVQzR0NaX2pXUVpocDZoTlZPQnI3VW1laUFTcmNUbVRna3NTWWRqZmhfa0o1UGV0M1hiV0I0Nm9GazlxNUd1Y3VzRURrajVPZGZ2N3kyekRGb0k5UTFrbm9DQUFtbjd5Q19qYU9KMGw5UjFrYTg3b29lLWxQekxQVHIwUVhPSnJRN21KZlBrbXI5VkdRNkVBYzJnQlRTVl9VQmpldlBhTzN4cFM1U3Rlb2x5XzhDTmprb2Fid01ybEZsMERHZ1dBbWdDbm95ZUp3R0hTanZjYzltN3NYZERrVGNsVzBmeTdIRklDVlVfNm9UUS1MOC1zY3g4MzY1MXpIeFFZdXJDWS03T19sZUY2TjlkSUlZRm8tM2xjazZSS0ROc2pXV0dWcFJBR3RkTDlOOGp0WUZMWXc5OTZhdzJzRzZhTDJBYlpGTjU1bEdZU0Rfaks4QVpoaXVmbGp1RmFsZzJnNmNTTmlOaHpWOGNkLS1DblJzSVZ4aGNNMlZHZzRuei1BVWl4WC1CRXhlLVJaNHQ1UHZDelhlaFZXdXNLRllCTWw4TFFfa0dvU3o4ZzFtb2hiSkhoc0RVZUNfTWtRV0ZmdS0wMjhGR2ZrY2llZENfLWM3bWZhakpNWFA3VXFhcThoV0dJcjZnb1RrUVlRbFAzbEtXSXRZZ21DZmR2SE5tcFprSjgzMkhvdEc0a3loLWRCOHFSRGJLTXdYOWl6NVNSUzM2YnVzelFESURCaVBEYXpzZzBTVlpuZHNEZnhvY2RPLWJKTDlaSENOQ3pINDAzYlplODAxa3k2bEg3VE5DcUVubW1pYmFEVkQwV3RySkVJenBQT25fdWp1aVVkNWZfWTBsMGhBakJnMVRmT19HTEdlTFNJWUUwT0Nta2p0Nm0tcGluYXNtRFlQVndaY2xKSHI4ZkVsd2d1MXNVYkRKN1FReTQwZlZPYkIwbVFtMVR4TXRTT0gzS29JUkx4SDNkbUhjNHA2Yy0wbmVBck5GUGZyay1hUWp4aklnVzFPQW10MVhpLTJNZmxTbkJ5UVo3M2JyczhHcU9reXNoaDVJMWhsUjdEMUZlcUxRYzZQWWdXcTZ2ZjVXMzlaX3paRFlfOXZXYjd1c2k1cUowdjRmSWtuYVBzNWlaRVFxSWdWSklLc1FmRFdxODVjUTQycTdPQzFmOXJmOTlobk1MNFhILTJnWlV5dFFEV1Q4c2xuakxLcVZVOTJSMmVXTHNSOGhWcTFRNjcwQ0wyRXhRbGVCVDJNT2VKYjJVcDVlcVB3NTQwWnZvZklHbDZtTjlrMzJYWDRDZVZhUUxITlhkSTl6QlZSaFZQdGZ0TUp0alJwSkhsck9XWF8wSWx0T1dvN3JNNkdhNHlVQXE4R1RFYnFuVkdSZksxbkVYQzN1RFBHWENyQURpZ0dMdjlMT1pSb19WSlVkM045UTJHZjRTdVR5dUtJR1VMZ00wNzZ5TUtFd1h4eUlpUmxucmRaMnd4ajAzLXpIdS1nSDhBczBINlJDQkVkeHkyWHdNLVItU2NCZFJULU9nancmc2FpPUFNZmwtWVF5YUFhbnh3dml4QTZOUDJkWTduWFJCQUxUcEw0WEhNTXBIMWI5X2VuY3lkU2MtbW41OVBBUlBSUU85a3pYclpZbUV4TGdZYU5wcVJHTHplWHY3NDNyb3VEOEZzam5fbnYyUlBDWThIQkN5clhrTkliUjFZa2U5dnhZbXk4MHYxOGJzXzJzTjF1dllRUzhUM2M0eUtBRGtOc2RZU1N6OTNxWk1UbVMzUm5BZS1tZjlJcFhhODVvRVIxN0pmTGhybU9ZMWVMSV81ZkF0Y3pQelpld0FMeFJid0dxMm5pYXk3bFhZd2RITWtuZ2dvb3hlNjVnNERnMFM0OVVWOEcxcmVpM1lYVlBPdks5T1g5dHBfcEM3VnNoYmxieGZiMEpEN0hkMGwtZkViSXB4TmR2REZCdC1ac1prY3VMbHlGR1FUVmdKNWlNUGNoNXFyNkhXZE9BUzdVM1VBJnNpZz1DZzBBcktKU3pGeGFhTkZjRzFhOUVBRSZjaWQ9Q0FRUzBRRUFCYXVnZlE4ekM1ME1Na3AxT1pjN0JON2VaaURRZU5jTGhnVzZTZTczeGdNOHJjVnI5WE45akpxRFM5M3VramtkNEItQWFGX1BxUTNITVpvM09wbmRQck5tQ2RpTE9MRjh3ZTA1YS1GUTJYQjQ3SmQ3Mm5tSndxSVMtOWtGaURwUjZYcFBlRzJlWGRuNks2bWQxUTczLW9HaDdZcXNkWHhtWTBnTDFzeElzUWFYYkFzbGx5LUg3RE5NaWhiZnlEdFY3d3BtenlwbTNxNi1yT3l6WjhkTVV4RnN4aXN2elp6dEpXeUp1Tm1lbTZWSXJZdm5NN2ozdFFzSG5WWWZsSnRfaTlxbklmNDRqc3F0UGdqUmhZWXFwUmdCEgAaACABKAAwBDgAGh4KGkNQZmp2SUtqdHBRREZUSS1SQWdkZTlJRlVBEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3T8PoG8EaveTMLL8kPIP-6SXgAWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTdAU_QA1EZbboks_WntUNwl-iqmyf610Jn93p6uA9hh5d9bRE_jR3kayK-9xoh4KOex77DjrhQBMaPCfYRf3wetjGLx5GUGlb_Y-fSYI4K8NUrKLawx47BwSfnXlwadXMWa9fNyTuvFP9P056fv02xENw9yJ6iDa6pm-C0_EeyKYuq8aJtKe_gkbyrV2pZ4qfntRkwztSRgQd2B_6KuvFqcx3BuoZ6XKMA-_pBzHUAs6Pyn93oZKKibAiDpd9bWYbHhIOPwrnNgqQ2JGEVcLVdq2JWLXMCTWBD_Utgo57-wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8cm8gqO2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI2Oi8gqO2lAMVMj5ECB170gVQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE&num=1&cid=CAQS0QEABaugfQ8zC50MMkp1OZc7BN7eZiDQeNcLhgW6Se73xgM8rcVr9XN9jJqDS93ukjkd4B-AaF_PqQ3HMZo3OpndPrNmCdiLOLF8we05a-FQ2XB47Jd72nmJwqIS-9kFiDpR6XpPeG2eXdn6K6md1Q73-oGh7YqsdXxmY0gL1sxIsQaXbAslly-H7DNMihbfyDtV7wpmzypm3q6-rOyzZ8dMUxFsxisvzZztJWyJuNmem6VIrYvnM7j3tQsHnVYflJt_i9qnIf44jsqtPgjRhYYqpRgB&sig=AOD64_2XPv_bv8Z3_Ssl76FgDm57iItFmQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3T8PoG8EaveTMLL8kPIP-6SXgAWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTdAU_QA1EZbboks_WntUNwl-iqmyf610Jn93p6uA9hh5d9bRE_jR3kayK-9xoh4KOex77DjrhQBMaPCfYRf3wetjGLx5GUGlb_Y-fSYI4K8NUrKLawx47BwSfnXlwadXMWa9fNyTuvFP9P056fv02xENw9yJ6iDa6pm-C0_EeyKYuq8aJtKe_gkbyrV2pZ4qfntRkwztSRgQd2B_6KuvFqcx3BuoZ6XKMA-_pBzHUAs6Pyn93oZKKibAiDpd9bWYbHhIOPwrnNgqQ2JGEVcLVdq2JWLXMCTWBD_Utgo57-wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8cm8gqO2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI2Oi8gqO2lAMVMj5ECB170gVQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE&num=1&cid=CAQS0QEABaugfQ8zC50MMkp1OZc7BN7eZiDQeNcLhgW6Se73xgM8rcVr9XN9jJqDS93ukjkd4B-AaF_PqQ3HMZo3OpndPrNmCdiLOLF8we05a-FQ2XB47Jd72nmJwqIS-9kFiDpR6XpPeG2eXdn6K6md1Q73-oGh7YqsdXxmY0gL1sxIsQaXbAslly-H7DNMihbfyDtV7wpmzypm3q6-rOyzZ8dMUxFsxisvzZztJWyJuNmem6VIrYvnM7j3tQsHnVYflJt_i9qnIf44jsqtPgjRhYYqpRgB&sig=AOD64_2XPv_bv8Z3_Ssl76FgDm57iItFmQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3T8PoG8EaveTMLL8kPIP-6SXgAWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTdAU_QA1EZbboks_WntUNwl-iqmyf610Jn93p6uA9hh5d9bRE_jR3kayK-9xoh4KOex77DjrhQBMaPCfYRf3wetjGLx5GUGlb_Y-fSYI4K8NUrKLawx47BwSfnXlwadXMWa9fNyTuvFP9P056fv02xENw9yJ6iDa6pm-C0_EeyKYuq8aJtKe_gkbyrV2pZ4qfntRkwztSRgQd2B_6KuvFqcx3BuoZ6XKMA-_pBzHUAs6Pyn93oZKKibAiDpd9bWYbHhIOPwrnNgqQ2JGEVcLVdq2JWLXMCTWBD_Utgo57-wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8cm8gqO2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI2Oi8gqO2lAMVMj5ECB170gVQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE&num=1&cid=CAQS0QEABaugfQ8zC50MMkp1OZc7BN7eZiDQeNcLhgW6Se73xgM8rcVr9XN9jJqDS93ukjkd4B-AaF_PqQ3HMZo3OpndPrNmCdiLOLF8we05a-FQ2XB47Jd72nmJwqIS-9kFiDpR6XpPeG2eXdn6K6md1Q73-oGh7YqsdXxmY0gL1sxIsQaXbAslly-H7DNMihbfyDtV7wpmzypm3q6-rOyzZ8dMUxFsxisvzZztJWyJuNmem6VIrYvnM7j3tQsHnVYflJt_i9qnIf44jsqtPgjRhYYqpRgB&sig=AOD64_2XPv_bv8Z3_Ssl76FgDm57iItFmQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3T8PoG8EaveTMLL8kPIP-6SXgAWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTdAU_QA1EZbboks_WntUNwl-iqmyf610Jn93p6uA9hh5d9bRE_jR3kayK-9xoh4KOex77DjrhQBMaPCfYRf3wetjGLx5GUGlb_Y-fSYI4K8NUrKLawx47BwSfnXlwadXMWa9fNyTuvFP9P056fv02xENw9yJ6iDa6pm-C0_EeyKYuq8aJtKe_gkbyrV2pZ4qfntRkwztSRgQd2B_6KuvFqcx3BuoZ6XKMA-_pBzHUAs6Pyn93oZKKibAiDpd9bWYbHhIOPwrnNgqQ2JGEVcLVdq2JWLXMCTWBD_Utgo57-wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8cm8gqO2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI2Oi8gqO2lAMVMj5ECB170gVQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE&num=1&cid=CAQS0QEABaugfQ8zC50MMkp1OZc7BN7eZiDQeNcLhgW6Se73xgM8rcVr9XN9jJqDS93ukjkd4B-AaF_PqQ3HMZo3OpndPrNmCdiLOLF8we05a-FQ2XB47Jd72nmJwqIS-9kFiDpR6XpPeG2eXdn6K6md1Q73-oGh7YqsdXxmY0gL1sxIsQaXbAslly-H7DNMihbfyDtV7wpmzypm3q6-rOyzZ8dMUxFsxisvzZztJWyJuNmem6VIrYvnM7j3tQsHnVYflJt_i9qnIf44jsqtPgjRhYYqpRgB&sig=AOD64_2XPv_bv8Z3_Ssl76FgDm57iItFmQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3T8PoG8EaveTMLL8kPIP-6SXgAWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTdAU_QA1EZbboks_WntUNwl-iqmyf610Jn93p6uA9hh5d9bRE_jR3kayK-9xoh4KOex77DjrhQBMaPCfYRf3wetjGLx5GUGlb_Y-fSYI4K8NUrKLawx47BwSfnXlwadXMWa9fNyTuvFP9P056fv02xENw9yJ6iDa6pm-C0_EeyKYuq8aJtKe_gkbyrV2pZ4qfntRkwztSRgQd2B_6KuvFqcx3BuoZ6XKMA-_pBzHUAs6Pyn93oZKKibAiDpd9bWYbHhIOPwrnNgqQ2JGEVcLVdq2JWLXMCTWBD_Utgo57-wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8cm8gqO2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI2Oi8gqO2lAMVMj5ECB170gVQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE&num=1&cid=CAQS0QEABaugfQ8zC50MMkp1OZc7BN7eZiDQeNcLhgW6Se73xgM8rcVr9XN9jJqDS93ukjkd4B-AaF_PqQ3HMZo3OpndPrNmCdiLOLF8we05a-FQ2XB47Jd72nmJwqIS-9kFiDpR6XpPeG2eXdn6K6md1Q73-oGh7YqsdXxmY0gL1sxIsQaXbAslly-H7DNMihbfyDtV7wpmzypm3q6-rOyzZ8dMUxFsxisvzZztJWyJuNmem6VIrYvnM7j3tQsHnVYflJt_i9qnIf44jsqtPgjRhYYqpRgB&sig=AOD64_2XPv_bv8Z3_Ssl76FgDm57iItFmQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3T8PoG8EaveTMLL8kPIP-6SXgAWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTdAU_QA1EZbboks_WntUNwl-iqmyf610Jn93p6uA9hh5d9bRE_jR3kayK-9xoh4KOex77DjrhQBMaPCfYRf3wetjGLx5GUGlb_Y-fSYI4K8NUrKLawx47BwSfnXlwadXMWa9fNyTuvFP9P056fv02xENw9yJ6iDa6pm-C0_EeyKYuq8aJtKe_gkbyrV2pZ4qfntRkwztSRgQd2B_6KuvFqcx3BuoZ6XKMA-_pBzHUAs6Pyn93oZKKibAiDpd9bWYbHhIOPwrnNgqQ2JGEVcLVdq2JWLXMCTWBD_Utgo57-wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8cm8gqO2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI2Oi8gqO2lAMVMj5ECB170gVQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE&num=1&cid=CAQS0QEABaugfQ8zC50MMkp1OZc7BN7eZiDQeNcLhgW6Se73xgM8rcVr9XN9jJqDS93ukjkd4B-AaF_PqQ3HMZo3OpndPrNmCdiLOLF8we05a-FQ2XB47Jd72nmJwqIS-9kFiDpR6XpPeG2eXdn6K6md1Q73-oGh7YqsdXxmY0gL1sxIsQaXbAslly-H7DNMihbfyDtV7wpmzypm3q6-rOyzZ8dMUxFsxisvzZztJWyJuNmem6VIrYvnM7j3tQsHnVYflJt_i9qnIf44jsqtPgjRhYYqpRgB&sig=AOD64_2XPv_bv8Z3_Ssl76FgDm57iItFmQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9-O8gqO2lAMVMj5ECB170gVQEAEYASAAEgJPAvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXhTfCxMBUt3X-WT9R63BwGuEQpcnB0oq21qFz_7zbAGyu7gp0eBsoTniuU8_bP7ETeZT1TcV8k2gYrV0-0-74ogq8KN3zgRivIChYDRVKfiVhB8V-hVChIFKGyo30dsZ80FN9BWDNQhZfIWaTuqvYS08d8zHYeAXEH0Z2WgMKFmreqDuAMSJ6YgtYD7uYTof-XE5uRQqropJWbnzPvPzoWYkJ-qcPb8-emFj0_AWjKL1nnWzDijHc8pM877KvcH8fHmi2haFKDbXk9ZoUdjJ5mRPRshgsKYMnJ0o4pqfZaFXFau-I43tJU5ffGRBP1fEg14dUP9qi8hFyyYPKt8X-om5xk8l7NW1WsoDygDKeep6S1SCHysSifkdg88P0zXRdZDLeYnZt9ztCOOYCUoRe1-iRkylZ6jP5uPEZcSH9tiP2gIe2z4gsFIEXx0VoQ72K2zNS9DTLMOqr3I3_mVa0b-rrnGWPmMBJTGCleFzPK0H3ikuqiCaUPEWwEIn7yJabM4kqAyTGZqLPU3oytUkg1i8YIISkcdEFn03GV3njQuJLyN4OhQSih21s_AORg3OkeD0UTFwRZNsHqqsEFyiIHvRS4mPCs6q2AOcH7Tn1tXtaI4NZzqwuUUtJ0YLrRwI5gficPCwdFTGVMGVZkvRLWMi4mYVMaxlz5Qw2Tspckn7NvSiq9NxyZR3FOqJpaS6KAZslmLjy0kvRMY2HoSPDqC_tKtPjMO0qqSAqrYoDmQHGkMRGLMi_SG5Xqc4_s4vLUTe2EebgaLtBAlv5qoczmB3v9O0ko9Gr_MxrwpOzuwzaKC2b9jj4Liy-Jky32drzj7Phb1PJ6EjHFFdMR5qbveZpREMtUcjHcAHDwOls7S2Ku2r3iKsb_r5xN79bcG8q5R3FaGu_Pi-fYpvK_fvUmZJxe8a_BhAQjXnC3WpQmKX7_I7GEbL5cWMFywD6fFpwvdSKzO4e8qtfbfgajQ8KEyoFmfQ7vnmEYP667H_4y4lwg5BdCGpw6v816VgizWtJbegANFIOYvbJvn49Mde4-6xr-VoJ05SAGWjnH9fxbuV3X8i_bYVrKz0YHnx8iZe7R_wO1RoIkHG63fBcJFQFfgHQ5PV1ahYyJKElxX1XARGXwrZpgnu3r76a7PEwcAZTNSSuDhf1FsjB9EefWzRbmZEDh88UsCPXE0r41BhPUJuxzxPET-811wZIRUe7qhZ_qwuNQ_hfPBFjzuO_-YTvzRYMuNLi0IWd5bWfr0yUFSLGO6ZC1yrVKOihkHc4lJq_E6FymUwqBYKhMx7V9DVZwAZyVOl2RKGDemBOKhAlbOxkPLWxGFZDTwXh9IAME14dKitu6hdQtvqfeqtBOnedf9tNMaP8HSVYSjVXyR8nJbJAKR8r4mK5fE9JAfHY33KdmYYDI63ymkF2XhXP8Ej1ssZnITg98XqAVHNoofKzjClHn_odCdgygFvquAhwxtBMzkI7T6TWyAndYdqb3ZflrAmsCWPWdMq4SvLkBpsDYLUeMluieaMednbZT0f5xNgw9esxC1U2SloHwRF8n5YzrKeLXKRHyq4l6UYRo8HsTPNasjn6Kmwz_JO_z5G7jF742IM307knULHgpIp1OQvaORkFETmodu_X7uCp5xdNl4r0KNkUKsCr_m45uJE7m2eAIlaEnzzIJw-Hlom_ZUWCQ7odwPwXTD1HtdcK7cleviexlSi_eH_XAOYI_RLkTtBwPtLK2x3HI30YR1fCZ8u85ShzYD1tXFBpUBO8xqHbT3nprMC4cKGoukzdi9ATpLiDv_UI2u0vYoM2A3dpaJFlxjpv-IeieF1vpx1JCyyFKbchlZZdZKeNtb0rtGCa4IAUt8ryanY5kpp4m1YU1mN7RVBkAlrqgl0DUa62qfVWYizalffhHcKsUK77js62psnup0xKTArXQzGNhNGCe2aWo4nG684N7qWEdw8e01Ee1-jeAPE9_ltocgzv7We7e8ZZh_Lbx19-fnP6Xr1sMIXz42wznwcKExO1Q9nvyOWUXn3QkJl4fK7hkxCZfPaO-vsmhB8PoWKqSNkB9qQJREEDuh4WwjlIKKWQSuC_MKdh1QI-0jNOLyeDjXQ4X47KhfJX8VdbBhmXB3WlTfaxPVolatyK9TN6l_bF84MB0GEjP0k0bn5Tyjjbp1wHGfENXLsOmT5LGueRReKNdf7mfdQ8eRicArWfXCsuggoRl2gL3ZVN7WrM_MTPiqBnunxF2ZE5UHzDicFKuVNUZUchASQ_OktWOWMrVbJ70Nxi_ZQqRq_yACuZ8FzTTYp7rbn5wUj5h7FEEBPxotYqU5gMgCTindhbOsllU1NZdI27vuzwgdJcXJrapSLzX2m9OaCE8YfSRR6_RHKes5kftVCHgG_pfqy-s1Jd-p7R2_cqWoSndTeI_Fi3l5jwpbFXCFymbftpSRTbd&opi=122715837)

**efibootmgr** [ **-a** ] [ **-A** ] [ **-b *XXXX*** ] [ **-B *XXXX*** ] [ **-c** ] [ **-d *DISK*** ] [ **-e *1|3|-1*** ] [ **-E *NUM*** ] [ **-g** ] [ **-H *XXXX*** ] [ **-i *NAME*** ] [ **-l *NAME*** ] [ **-L *LABEL*** ] [ **-n *XXXX*** ] [ **-N** ] [ **-o *XXXX **, *YYYY **, *ZZZZ********* *...* ] [ **-O** ] [ **-p *PART*** ] [ **-q** ] [ **-t *seconds*** ] [ **-T** ] [ **-u** ] [ **-U *XXXX*** ] [ **-v** ] [ **-V** ] [ **-w** ] [ **-@ *file*** ]

## Description

**efibootmgr** is a userspace application used to modify the Intel Extensible Firmware Interface (EFI) Boot Manager. This application can create and destroy boot entries, change the boot order, change the next running boot option, and more.

Details on the EFI Boot Manager are available from the EFI Specification, v1.02 or later, available from: <URL:[http://developer.intel.com](http://developer.intel.com)>

> **Note:** efibootmgr requires that the kernel support access to EFI non-volatile variables (through */proc/efi/vars* on 2.4 kernels, */sys/firmware/efi/vars* on 2.6 kernels). **modprobe efivars** should do the trick.

## Options

The following is a list of options accepted by efibootmgr:

**-a | --active**
: Sets bootnum active

**-A | --inactive**
: Sets bootnum inactive

**-b | --bootnum *XXXX***
: Modify Boot *XXXX* (hex)

**-B | --delete-bootnum**
: Delete bootnum (hex)

**-c | --create**
: Create new variable bootnum and add to bootorder

**-d | --disk *DISK***
: The disk containing the loader (defaults to */dev/sda* )

**-e | --edd *1|3|-1***
: Force EDD 1.0 or 3.0 creation variables, or guess.

**-E | --device *NUM***
: EDD 1.0 device number (defaults to 0x80)

**-g | --gpt**
: Force disk with invalid PMBR to be treated as GPT

**-H | --acpi_hid *XXXX***
: set the ACPI HID (used with **-i** )

**-i | --iface *NAME***
: create a netboot entry for the named interface

**-l | --loader *NAME***
: Specify a loader (defaults to *\\elilo.efi* )

**-L | --label *LABEL***
: Boot manager display label (defaults to "Linux")

**-n | --bootnext *XXXX***
: Set BootNext to XXXX (hex)

**-N | --delete-bootnext**
: Delete BootNext

**-o | --bootorder *XXXX **, *YYYY **, *ZZZZ*********
: Explicitly set BootOrder (hex)

**-O | --delete-bootorder**
: Delete BootOrder

**-p | --part *PART***
: Partition number containing the bootloader (defaults to 1)

**-q | --quiet**
: Quiet mode - supresses output.

**--test *filename***
: Don't write to NVRAM, write to *filename* .

**-t | --timeout *seconds***
: Boot Manager timeout, in *seconds* .

**-T | --delete-timeout**
: Delete Timeout variable.

**-u | --unicode | --UCS-2**
: pass extra command line arguments as UCS-2 (default is ASCII)

**-U | --acpi_uid *XXXX***
: set the ACPI UID (used with **-i** )

**-v | --verbose**
: Verbose mode - prints additional information

**-V | --version**
: Just print version string and exit.

**-w | --write-signature**
: write unique signature to the MBR if needed

**-@ | --append-binary-args**
: append extra variable args from file (use - to read from stdin). Data in file is appended as command line arguments to the boot loader command, with no modification to the data, so you can pass any binary or text data necessary.

## Examples

.

### Displaying the Current Settings (must Be Root).

[root@localhost ~]# efibootmgr BootCurrent: 0004 BootNext: 0003 BootOrder: 0004,0000,0001,0002,0003 Timeout: 30 seconds Boot0000* Diskette Drive(device:0) Boot0001* CD-ROM Drive(device:FF) Boot0002* Hard Drive(Device:80)/HD(Part1,Sig00112233) Boot0003* PXE Boot: **MAC** (00D0B7C15D91) Boot0004* Linux

This shows:

> - BootCurrent - the boot entry used to start the currently running system
> - BootOrder - the boot order as would appear in the boot manager. The boot manager tries to boot the first active entry in this list. If unsuccessful, it tries the next entry, and so on.
> - BootNext - the boot entry which is scheduled to be run on next boot. This supercedes BootOrder for one boot only, and is deleted by the boot manager after first use. This allows you to change the next boot behavior without changing BootOrder.
> - Timeout - the time in seconds between when the boot manager appears on the screen until when it automatically chooses the startup value from BootNext or BootOrder.
> - Five boot entries (0000 - 0004), along with the active/inactive flag (* means active) and the name displayed on the screen.

.

### Creating a New Boot Option

An OS installer would call **efibootmgr -c** . This assumes that */boot/efi* is your EFI System Partition, and is mounted at */dev/sda1* . This creates a new boot option, called "Linux", and puts it at the top of the boot order list. Options may be passed to modify the default behavior. The default OS Loader is *elilo.efi* .

.

### Changing the Boot Order

Assuming the configuration in Example #1, **efibootmgr -o 3,4** could be called to specify PXE boot first, then Linux boot.

.

### Changing the Boot Order for the Next Boot Only

Assuming the configuration in Example #1, **efibootmgr -n 4** could be called to specify that the Linux entry be taken on next boot.

.

### Deleting a Boot Option

Assuming the configuration in Example #1, **efibootmgr -b 4 -B** could be called to delete entry 4 and remove it from the BootOrder.

.

### Creating Network Boot Entries

A system administrator wants to create a boot option to network boot (PXE). Unfortunately, this requires knowing a little more information about your system than can be easily found by efibootmgr, so you've got to pass additional information - the ACPI HID and UID values. These can generally be found by using the EFI Boot Manager (in the EFI environment) to create a network boot entry, then using efibootmgr to print it verbosely. Here's one example: Boot003* Acpi(PNP0A03,0)/PCI(5|0)/ **Mac** (00D0B7F9F510) \ ACPI(a0341d0,0)PCI(0,5)MAC(00d0b7f9f510,0) In this case, the ACPI HID is "0A0341d0" and the UID is "0". For the zx2000 gigE, the HID is "222F" and the UID is "500". For the rx2000 gigE, the HID is "0002" and the UID is "100". You create the boot entry with: **efibootmgr -c -i eth0 -H 222F -U 500 -L netboot**

## Bugs

Please direct any bugs, features, patches, etc. to Matt Domsch <[Matt_Domsch@dell.com](mailto:Matt_Domsch@dell.com)>.

## Author

This man page was generated by dann frazier <[dannf@debian.org](mailto:dannf@debian.org)> for the Debian GNU/Linux operating system, but may be used by others.

## See Also

***elilo** (1)*
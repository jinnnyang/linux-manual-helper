---
title: cxref(1) - Linux man page
source: "https://linux.die.net/man/1/cxref"
---

# cxref(1) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

cxref - generate a C-language program cross-reference table ( **DEVELOPMENT** )

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFXLnyY4Bavf7Fraz_tMPw9Sd2Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QTBkcsww_Sk2V1iQJ66r0njIgjKLXJgNJFIGZegl6KZZRFa56pGXDnjfuwRfW9SKymPehsno0GE9o2VnHk5h8ftDBg-g-z8HhWVfpVVjMBXaOVMIu__Y0olG2wPXY5DyY_wwMeSWQh6UJ-fxR-1fT5RQd94dN3AJeAL4G_s3vDGFLt20EDMbzDIvQ33Ezar9CyWEHGMDl8SJqpkVM2u-uvEHnaNy67X5OiSGZ8djPSCseG0DP4s4gLgAbKA83VZvW4c63uVYODtHEaNcG93OzYb6rGu-nCuVJhNtnlb6mVsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOmQ_afksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCKuLgajksJQDFbaZfwQdQ2ona_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE&num=1&cid=CAQS0gEABaugfWTeu_uPViWP_MtU5xcFSIhCS8KqbPpdaFbGMFQ8QZyIcCQaW4A01NpHNk7qwJYLznV5gSUX1_hMRyLZQQAZufT6z9ZtxUoNGM3Boxlt9l__uJf6rjMhwKAKJWEUNm-21BdhVH0zAHrSO5oXf1bghZDA7BrgbkYcbIF4EOYvIyU6GkQZSrfScZNnj7EW6MyXYE4k4gTNXNLc1eB6n180eYT5kOD43hDHf_bfwOM4WZOtt1ifz9qs7zUZxRO82YfyWvOpNGA9WkrDiLUSHw4YAQ&sig=AOD64_0wGe_RtfHffpRb8c_Lp_9cK4qW6w&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFXLnyY4Bavf7Fraz_tMPw9Sd2Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QTBkcsww_Sk2V1iQJ66r0njIgjKLXJgNJFIGZegl6KZZRFa56pGXDnjfuwRfW9SKymPehsno0GE9o2VnHk5h8ftDBg-g-z8HhWVfpVVjMBXaOVMIu__Y0olG2wPXY5DyY_wwMeSWQh6UJ-fxR-1fT5RQd94dN3AJeAL4G_s3vDGFLt20EDMbzDIvQ33Ezar9CyWEHGMDl8SJqpkVM2u-uvEHnaNy67X5OiSGZ8djPSCseG0DP4s4gLgAbKA83VZvW4c63uVYODtHEaNcG93OzYb6rGu-nCuVJhNtnlb6mVsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOmQ_afksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCKuLgajksJQDFbaZfwQdQ2ona_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE&num=1&cid=CAQS0gEABaugfWTeu_uPViWP_MtU5xcFSIhCS8KqbPpdaFbGMFQ8QZyIcCQaW4A01NpHNk7qwJYLznV5gSUX1_hMRyLZQQAZufT6z9ZtxUoNGM3Boxlt9l__uJf6rjMhwKAKJWEUNm-21BdhVH0zAHrSO5oXf1bghZDA7BrgbkYcbIF4EOYvIyU6GkQZSrfScZNnj7EW6MyXYE4k4gTNXNLc1eB6n180eYT5kOD43hDHf_bfwOM4WZOtt1ifz9qs7zUZxRO82YfyWvOpNGA9WkrDiLUSHw4YAQ&sig=AOD64_0wGe_RtfHffpRb8c_Lp_9cK4qW6w&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFXLnyY4Bavf7Fraz_tMPw9Sd2Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QTBkcsww_Sk2V1iQJ66r0njIgjKLXJgNJFIGZegl6KZZRFa56pGXDnjfuwRfW9SKymPehsno0GE9o2VnHk5h8ftDBg-g-z8HhWVfpVVjMBXaOVMIu__Y0olG2wPXY5DyY_wwMeSWQh6UJ-fxR-1fT5RQd94dN3AJeAL4G_s3vDGFLt20EDMbzDIvQ33Ezar9CyWEHGMDl8SJqpkVM2u-uvEHnaNy67X5OiSGZ8djPSCseG0DP4s4gLgAbKA83VZvW4c63uVYODtHEaNcG93OzYb6rGu-nCuVJhNtnlb6mVsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOmQ_afksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCKuLgajksJQDFbaZfwQdQ2ona_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE&num=1&cid=CAQS0gEABaugfWTeu_uPViWP_MtU5xcFSIhCS8KqbPpdaFbGMFQ8QZyIcCQaW4A01NpHNk7qwJYLznV5gSUX1_hMRyLZQQAZufT6z9ZtxUoNGM3Boxlt9l__uJf6rjMhwKAKJWEUNm-21BdhVH0zAHrSO5oXf1bghZDA7BrgbkYcbIF4EOYvIyU6GkQZSrfScZNnj7EW6MyXYE4k4gTNXNLc1eB6n180eYT5kOD43hDHf_bfwOM4WZOtt1ifz9qs7zUZxRO82YfyWvOpNGA9WkrDiLUSHw4YAQ&sig=AOD64_0wGe_RtfHffpRb8c_Lp_9cK4qW6w&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFXLnyY4Bavf7Fraz_tMPw9Sd2Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QTBkcsww_Sk2V1iQJ66r0njIgjKLXJgNJFIGZegl6KZZRFa56pGXDnjfuwRfW9SKymPehsno0GE9o2VnHk5h8ftDBg-g-z8HhWVfpVVjMBXaOVMIu__Y0olG2wPXY5DyY_wwMeSWQh6UJ-fxR-1fT5RQd94dN3AJeAL4G_s3vDGFLt20EDMbzDIvQ33Ezar9CyWEHGMDl8SJqpkVM2u-uvEHnaNy67X5OiSGZ8djPSCseG0DP4s4gLgAbKA83VZvW4c63uVYODtHEaNcG93OzYb6rGu-nCuVJhNtnlb6mVsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOmQ_afksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCKuLgajksJQDFbaZfwQdQ2ona_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE&num=1&cid=CAQS0gEABaugfWTeu_uPViWP_MtU5xcFSIhCS8KqbPpdaFbGMFQ8QZyIcCQaW4A01NpHNk7qwJYLznV5gSUX1_hMRyLZQQAZufT6z9ZtxUoNGM3Boxlt9l__uJf6rjMhwKAKJWEUNm-21BdhVH0zAHrSO5oXf1bghZDA7BrgbkYcbIF4EOYvIyU6GkQZSrfScZNnj7EW6MyXYE4k4gTNXNLc1eB6n180eYT5kOD43hDHf_bfwOM4WZOtt1ifz9qs7zUZxRO82YfyWvOpNGA9WkrDiLUSHw4YAQ&sig=AOD64_0wGe_RtfHffpRb8c_Lp_9cK4qW6w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFXLnyY4Bavf7Fraz_tMPw9Sd2Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QTBkcsww_Sk2V1iQJ66r0njIgjKLXJgNJFIGZegl6KZZRFa56pGXDnjfuwRfW9SKymPehsno0GE9o2VnHk5h8ftDBg-g-z8HhWVfpVVjMBXaOVMIu__Y0olG2wPXY5DyY_wwMeSWQh6UJ-fxR-1fT5RQd94dN3AJeAL4G_s3vDGFLt20EDMbzDIvQ33Ezar9CyWEHGMDl8SJqpkVM2u-uvEHnaNy67X5OiSGZ8djPSCseG0DP4s4gLgAbKA83VZvW4c63uVYODtHEaNcG93OzYb6rGu-nCuVJhNtnlb6mVsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOmQ_afksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCKuLgajksJQDFbaZfwQdQ2ona_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE&num=1&cid=CAQS0gEABaugfWTeu_uPViWP_MtU5xcFSIhCS8KqbPpdaFbGMFQ8QZyIcCQaW4A01NpHNk7qwJYLznV5gSUX1_hMRyLZQQAZufT6z9ZtxUoNGM3Boxlt9l__uJf6rjMhwKAKJWEUNm-21BdhVH0zAHrSO5oXf1bghZDA7BrgbkYcbIF4EOYvIyU6GkQZSrfScZNnj7EW6MyXYE4k4gTNXNLc1eB6n180eYT5kOD43hDHf_bfwOM4WZOtt1ifz9qs7zUZxRO82YfyWvOpNGA9WkrDiLUSHw4YAQ&sig=AOD64_0wGe_RtfHffpRb8c_Lp_9cK4qW6w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFXLnyY4Bavf7Fraz_tMPw9Sd2Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCtp0J1rC_gz6oAwHIA8sEqgThAU_QTBkcsww_Sk2V1iQJ66r0njIgjKLXJgNJFIGZegl6KZZRFa56pGXDnjfuwRfW9SKymPehsno0GE9o2VnHk5h8ftDBg-g-z8HhWVfpVVjMBXaOVMIu__Y0olG2wPXY5DyY_wwMeSWQh6UJ-fxR-1fT5RQd94dN3AJeAL4G_s3vDGFLt20EDMbzDIvQ33Ezar9CyWEHGMDl8SJqpkVM2u-uvEHnaNy67X5OiSGZ8djPSCseG0DP4s4gLgAbKA83VZvW4c63uVYODtHEaNcG93OzYb6rGu-nCuVJhNtnlb6mVsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOmQ_afksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCKuLgajksJQDFbaZfwQdQ2ona_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE&num=1&cid=CAQS0gEABaugfWTeu_uPViWP_MtU5xcFSIhCS8KqbPpdaFbGMFQ8QZyIcCQaW4A01NpHNk7qwJYLznV5gSUX1_hMRyLZQQAZufT6z9ZtxUoNGM3Boxlt9l__uJf6rjMhwKAKJWEUNm-21BdhVH0zAHrSO5oXf1bghZDA7BrgbkYcbIF4EOYvIyU6GkQZSrfScZNnj7EW6MyXYE4k4gTNXNLc1eB6n180eYT5kOD43hDHf_bfwOM4WZOtt1ifz9qs7zUZxRO82YfyWvOpNGA9WkrDiLUSHw4YAQ&sig=AOD64_0wGe_RtfHffpRb8c_Lp_9cK4qW6w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt4SBqOSwlAMVtpl_BB1DaidrEAEYASAAEgJmCfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWdz86xjosvgmtT9sRCxSqo5j3GPLpAIOBQGETDD-GI54HgsZjzZL22kSIsGYz5TEETRJ0gkn-lp5jsU9KU_4EjWLTQVFDnB10dymUKvP_bb_Lc-aWJdA8Cwak-1bfghPb-WmVhwJe8i8tRbhN7XZthY2J3zSL7UZTGhwFlu4OD5ivdaUydl4521STKcQUmSFILOnBlU9NiWGa0yW_WQV7OlDZXKtt4WV7GC6tf13aPO1rpAcFI7xc1uDT7pN4mHiGRBD_-uu9j-tKSV6zzmIQMT9qObm892eQR9pkscKsHt-sTC-QHgkHDVmpbjlqnEZMyzr_OVPbZlJkk0WrDsdXkYG7B9fYjNQYJWf3vXENa9lVQ1hALRovz1ndFwrihzKe5NlmSuNABbv00m11IEM3ciIMouypDa4wRNYzd6JHaziVZCFzQwzxXQ1BjshdJq_LQPqvFUgNxvVxs07op9mo2rhOYxGvEATXbD12myCDaBR6T8vyOIzimKui23aOGoXjGT6mTHRXpac3tLb_TehgNcCljIsR6fecVpEdilz79sR4Enm7x9KHV_G5CWkWk5wZEuS6DJZVsnIyN9NnRfJl__5-PPel7V1ETqhqhFoSnHHtwpA2GHF2tkPFTN-S6hrv8cH-MGLbjfJQuLTVEM2U4dlVms6EuWcIHjikYxWS7X53CIqxCV22J6KoxHpVcCoytV3A_3HDXmxaR270VEMrrvNxYKFRdouK_DEbEljA1bf6QF5i_SKl-8qTl0SsLB_OI4hcHsNuGJ-BSsi2_Z7DTGgo-6qRF5onGKlcDsXmS1Wb6PezEYSU8ltI2XAdwReMqkdYsaXUzM9n8nwOqiFhy8JnqwLFRGwVwlonzO5b1PPE5gULVkVyRlBCPzDKdLKh4nB_-4fFoIi_al_cuKEo9iqbCrsVURV_G9bP38LDYFSNUiTmNHBVxR9L5FYyeZyqYTN7sU-MVQpR3Jc9lgz16xyNwVHpsWaJir0Msv88beOM0Q5EB21_H5f8tVm2IRGNndAhl5wLGuJAf-2SmzIr7z3KTcjmQy0t-D8dSl7zdwgQGPr_CrPeZqTEu-yZ8PgidssdMiAoalXlhD8eMaAs_gezNW_SKjtKB7JG6iR2kZR5s8heyj6JaMm_eIM41xRCL2IHFFeUajz6kpcivK3tZynmGzhWNn_dUEKlGlVxpO96hD_loIxWB_Fh75VYJrpOhSbeDB25NTI0uut0pl4Z4fU891ATINkkgC4oHL96r-gVz6QXxUo2T0MjBbQ5y5-1K8G5uCiMe9GCKDHrqXndfTPo8VzQLF18Gxu7HGLRb3mkxsknJ6wg542oQmE6tFXJrAYtAz3FvWPEFWfwKs7m0deriz8Q_scx_lPcQI6VUh7e_KJo-7MpTqTntwjSbdjvSBZ_-lYTrSzASK5aD41nDsWspJc-if84niH2X91q2wfJ-ujaxvUhzebHm2G9pgwIDuY8cXX6TBz_DGHSq4M5zZH5F7Xmpq-Bww76BpnGgIOrKdB509rPS1CTdbu6EVZKkgxl27HMqls3ReAwDP4O4fFihkIiJGT2J0Ua3pU_NLyNYaUMS1n-jZuTn2AcV6p1fQjUkwMbCaFXarvJyLZHjHwRKuBdYqgDwk68g8dFSnyy6lCsy0VradF83H3XXI_CUueIZURJb-Fi8NPyaIajfxhrrjUXLiGMm1AD7C1_qHGl3KgFXPWjNqFX996zs0KWLwq4SzVwIje3QOJvI13oa8iAnaUVBHwZEUaXdudX1_Ks940hAKXx8CtmKKAAR9VmxMT-2rZMjc9mIsQqV-L9MG8GHyqjiZXE0_XbU9NR8byfOvwPfUk963rrrlEFaGReqGIVCJLiGOz95-3PtkXoU-UqRvX_KIxGp0Vsu37txcEOCg7Dpj3yWXTPuM14y35tZQGSfSCOFM7b2Ng7DXASTBbfaHtEZTPL5xljW0gjIcpINO9V2563ouIHcjpojCXsVd2oJmEcgrvXLD2LQa4cC-RNSub7-Pj3oB9PQM_CLOeWEqzoe0nw5jAzJyck3uIZVr3nzZM6Uy3Mq1CBxwvn2qN03GmiaN0ExCCEXkrxvvUm5yZC8v2Uu8Wg2tzahrtD-UhxnY2FVdt0PwxqZ2nMr2I6w6_b4XizH8dkF-dhNJ6fd6cIEEblRYb0-fJQAutSunEeYJdh0ZeamJ3pADYTYaNO_hyzrfbLpflmpk5sHoz7y-FWGN8ChVurFnk50roGU77-3b-dN0pN6OBGB0ll71oiG5j8J-Km4mqUnPi3F5nJGT0SOTv6zqQ1mCVn1gg8IgXxHKSkwP-tbiK3aNk2hRbzr-TjnkxZQ82-T-7_ccjVWLlYQl4pZ71A4S4ZFLPuOrb7aLHkTwozl9sheCxbmiRmilSc6V6B108w_6yEXh2NlzQC0zu8&opi=122715837)

**cxref [-cs][-o** *file* **][-w** *num* **] [-D** *name* **[=** *def* **]]...[-I** *dir* **]...  
[-U** *name* **]...** *file* **...**

## Description

The *cxref* utility shall analyze a collection of C-language *file* s and attempt to build a cross-reference table. Information from **#define** lines shall be included in the symbol table. A sorted listing shall be written to standard output of all symbols (auto, static, and global) in each *file* separately, or with the **-c** option, in combination. Each symbol shall contain an asterisk before the declaring reference.

## Options

The *cxref* utility shall conform to the Base Definitions volume of IEEE Std 1003.1-2001, Section 12.2, Utility Syntax Guidelines, except that the order of the **-D** , **-I** , and **-U** options (which are identical to their interpretation by *c99* ) is significant. The following options shall be supported:

**-c**
: Write a combined cross-reference of all input files.

**-s**
: Operate silently; do not print input filenames.

**-o** *file*
: Direct output to named *file* .

**-w** *num*
: Format output no wider than *num* (decimal) columns. This option defaults to 80 if *num* is not specified or is less than 51.

**-D**
: Equivalent to *c99* .

**-I**
: Equivalent to *c99* .

**-U**
: Equivalent to *c99* .

## Operands

The following operand shall be supported:

*file*
: A pathname of a C-language source file.

## Stdin

Not used.

## Input Files

The input files are C-language source files.

## Environment Variables

The following environment variables shall affect the execution of *cxref* :

*LANG*
: Provide a default value for the internationalization variables that are unset or null. (See the Base Definitions volume of IEEE Std 1003.1-2001, Section 8.2, Internationalization Variables for the precedence of internationalization variables used to determine the values of locale categories.)

*LC_ALL*
: If set to a non-empty string value, override the values of all the other internationalization variables.

*LC_COLLATE*
: 
  Determine the locale for the ordering of the output.

*LC_CTYPE*
: Determine the locale for the interpretation of sequences of bytes of text data as characters (for example, single-byte as opposed to multi-byte characters in arguments and input files).

*LC_MESSAGES*
: Determine the locale that should be used to affect the format and contents of diagnostic messages written to standard error.

*NLSPATH*
: Determine the location of message catalogs for the processing of *LC_MESSAGES .*

## Asynchronous Events

Default.

## Stdout

The standard output shall be used for the cross-reference listing, unless the **-o** option is used to select a different output file.

The format of standard output is unspecified, except that the following information shall be included:

*
: If the **-c** option is not specified, each portion of the listing shall start with the name of the input file on a separate line.

*
: The name line shall be followed by a sorted list of symbols, each with its associated location pathname, the name of the function in which it appears (if it is not a function name itself), and line number references.

*
: Each line number may be preceded by an asterisk ( **'*'** ) flag, meaning that this is the declaring reference. Other single-character flags, with implementation-defined meanings, may be included.

## Stderr

The standard error shall be used only for diagnostic messages.

## Output Files

The output file named by the **-o** option shall be used instead of standard output.

## Extended Description

None.

## Exit Status

The following exit values shall be returned:

1. 
2. Successful completion.

   >0
   : An error occurred.

   ## Consequences of Errors

   Default.

   *The following sections are informative.*

   ## Application Usage

   None.

   ## Examples

   None.

   ## Rationale

   None.

   ## Future Directions

   None.

   ## See Also

   *c99*

   ## Copyright

   Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .
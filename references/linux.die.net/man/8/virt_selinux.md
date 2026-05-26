---
title: virt_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/virt_selinux"
---

# virt_selinux(8) - Linux man page

## Name

virtd_selinux - Security Enhanced Linux Policy for the virtd processes

## Description

Security-Enhanced Linux secures the virtd processes via flexible mandatory access control.

The virtd processes execute with the virtd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep virtd_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNYkJ5OW5NdFpRREZYd0hSQWdkc09nUGpBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES4xAK1BBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzZUdlb2hlVGM2bzlhdUNXbFA1WFBRVm1TSnNwRWVpR3BnZUxhZHZSNGI4dGJyaG9WSHFqcFh5ckh6TDAzSGI3UGJZc3lBWWxSUUZWekNqTUphOC1RSnZ1UmR0TFJvbFZRWDA4UWtDOU9qdy1NYzQtRE9mOFR0OGs2U2tNR3BGQTRDS2ItVi03UjJZTWFvSzQ5c0VKVy1yZjNjTkotSnN2M0p6WGo2YUFmaXFCbHo3X0p1Y0w2TVR4c2RZamdJTzhqQ2Y0VFVsSHFCQXIyYk5CZUgtMnExVk5Ob1dSdDZRNmx4RU5LVFZXd0taTHlicEpQT18tT3psSW52aVpQNDdOQlFJTkhQemdYWkdQbC14VEs4Q2h0eDZPcV9hV0ZvNzRFbWRvbVJmd3ZzUEJvVlJ2ek1mVmdtUk1TX3QzTXVtcVFqcHlMdTlGODJOU2tOUVhFcUlKd19XbXplU3hLbEljbGJIS1VPZC0ta0dyMWtLTm1xelBCakI0Zml0VmlsSGlYSWdNQ243U0Vyc1pzNHd3VDB2RkJQbWtzOVByY256STlKajMzc1VLRWtxWkNnT3VnblQ0ekk3Z0tfUVVXS0dYYWVCNFlyQ3dpRmNndm5VX2hONlNtOURCeTkteWQ4X2d2cXRTYlA3dmEyQjhuU0RxaFJmQnBZUGYtYU9TNXpObEZYNHRheFdGRW00cWJOelI3WGVFaThhQ2NTRVRYS3pMLTViVUNoWUl6c3JlbWU1YWUzUHBlbGY4dHpNeW4xYUpKOE42R3VUSnFqSWQ4Z1o3eV9OX0NITlUyOTJPeE91Zk9nZnV5NGtDMmtmQ05IVWdDQmJTcDkwTVFFbVhLSFRPYk16djA5dVZzaGlISTlzUkxCeWpsRGxzU3VCREVzSlNpYXE1NEFfRFhHLUZWNWZ2WVdETEZQNU1Jc3NJc1RZSUVEV3ViclRWcWpVZ29PcWFtYzJWcnJWM2NRazZmTXB0Qm16NkJHb045VXBsbmVmVFktVVF2dFhkYzRkQUpZeVpBdVBueldweVZybXdpRXNBN1dzYnc3eXBsOWVyTGphRUJjaDFNZEdoM2pQbUZrbmJXZ3hIVGQ3dE9yb2t6MW41RF90VGNSUGRkZkFMT2NCNDYxQ1RZVkRWYzN1OXJJX1RXUERJQUdERkFDX3JNQ29kd3NjX01FMHQ0Z2tNTHdrbWdLSGtvMlZBdWZaX1dJOV9nVFFVeGlXTHR6dGF6dl9PR0lNbzdPSEV1WXduWUk2UmwwNE8ySXdTQnU3REQ2UXhkTzZOb1Vnb0syN2hRN2FVM2xsaU9nd3NVeUltYkYwS0VRS2pmQWljMTBTbk1OMFZkU3hLOUV1X0xjZ2NzQlZnaEk1bkxVUUlFcHkyV3hhZDh1NHMwN2hfNnNKVDJkQ0IzcHNIN25SaVlzVElmZGpmcGQzdmlwQjVHSUhrdmRMWmN0cmE3YUNfTDlzR1Flc2NfWlpRS19zOHRQcVZFd0hlV3h5REpJYUluckFLVlFod3YtVllXSjlzS0lMdVluREZ3bkgxQkQ5UnZEVGQxekhXanl1OGpxQ2g0R2NSek1GTkFOcHdVSTlTTFlmUFo4enlPYk90WG1kN29teHBDcHFHZ1hqQkpZRXJRLVBVUUxKM202TU1DSXJpOE5XWnpKQjJyRThQQ1VuZHBNNUdjR0tFLUFsd1F4UzB3SGxxaVV1V2FFZnhVLWVkOVZNaDFsdmV0blVlWi14YktmTU9YY0Y2OVJlakk5U3JvZzFhN2VRc18xTXRKdmFjSTQ2NUFFRnlTcjRkU180Tm5HSzJfQkxvY3FFNDJGbmhyWk1IVFkwdHRYbkc2VzZiZGE3ZVZiUWlrc3h3JnNhaT1BTWZsLVlUd0hfa1p3T1FWSFNPQkViUWpJdnJyVUt5T29iNnNpNDlGQWhBNnVuZlptNVZXcWQzdWNhdUlSNWdYVEhGcUVnX18xcUdJdjdVSzBpTGdfR1BEZGdoRUxVcWZ1M0FUdUtzV3JlNzk0SmJfLUxEMlRkazRoX056bV9JdDg5UlV3c1I2b3FDVEw3UlFLMGFBdE1ldmpkblRldGRLRkxsWkdXRHViYXBaMlZHQk42cnlGT2dVYVk3ckhGbUpuSFp1MFBoeWlfOEcwOXdJVUJoaXY1TW50bmlkckV4V1ZQTnl5NnNFdk05ZjBOcnVwSkxxZWV6WmxjZTEzQUZfTGJsd01LeHNjc3pyVktDcWZmbFR6Yk40aVlZaVhlR3k3SzE5MGVvbk1hZFFaYV9VdU9SVzlUT0lScU5KZW5ZX2pNT0JkSVJoaWFjSURPZk5oSTVGYVpNN09TNXImc2lnPUNnMEFyS0pTekl6VWhjbE9kbHg0RUFFJmNpZD1DQVFTMEFFQUJhdWdmVnZWRVI0S0NVTExndzgzQ0ZpVld3RkZoS00zaG83MUVGcHJxM1N5dmxLRFpHLVdKVXdQbktBWnljOFQ5Y0NpYUF0czhyckxWaTBUMWJzWEJaOUZGX0lzZVZDUjdVYXRvaURUV0pFWlRyYTRjWnFOMHhibGx4S3lreG00QkgtdUVKbFpUbmRsM09OVzVTMkZDb3hYY1I0WUxSQng2UWxfMXFNYUZUMXBSVl91OFZ3Sl92NFluNkJIdEtrNDVzMzhKQnYyTm8yVmkta1ZQNzNsdUZUenRnb0RzRDZUc3o1aXZyQldhV1NYV3p4VnhDUXlYeThGQlFhcHZCRVdJbmlQYmluUlN6aDA1NWluSjJsOEdBRRIAGgAgASgAMAQ4ABoeChpDTWJCeTluTXRaUURGWHdIUkFnZHNPZ1BqQRAF" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRLR0HRUEaoa_JPyOkPIPsNG_4Aie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTeAU_Qo8jWSlcy_-LlJWAdj2sslqLiHXsLxbHrPK0cUw97cxFqq64QFGvUaegZeGV_FHW8j5ro0p5K2S2_FBk6XHlGYD7UUaGCHyvYxP5MMq6Sra_zUjGmPhv_UlyUODrCKYWvueiME4uhshcX9qpoH2IYVa9FFaA9Mb_jh0uA1pMu4bC41vYQaJfg6hTVexOOp0hJ_EpNDfFfRIGpyuJmSZ8NqXaHUVKbv2X05x9X1pYVU7XNhupXmZfnIoSVmmdp3cGS4_5_92Ac7aF-KB29ZKkAzEnJAaAjWO3ozmLaAcAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLqiy9nMtZQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCL_Hy9nMtZQDFXwHRAgdsOgPjPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE&num=1&cid=CAQS0AEABaugfVvVER4KCULLgw83CFiVWwFFhKM3ho71EFprq3SyvlKDZG-WJUwPnKAZyc8T9cCiaAts8rrLVi0T1bsXBZ9FF_IseVCR7UatoiDTWJEZTra4cZqN0xbllxKykxm4BH-uEJlZTndl3ONW5S2FCoxXcR4YLRBx6Ql_1qMaFT1pRV_u8VwJ_v4Yn6BHtKk45s38JBv2No2Vi-kVP73luFTztgoDsD6Tsz5ivrBWaWSXWzxVxCQyXy8FBQapvBEWIniPbinRSzh055inJ2l8GAE&sig=AOD64_2rqrX3ZQUOIBbsno8SuPlEOTaP9w&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRLR0HRUEaoa_JPyOkPIPsNG_4Aie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTeAU_Qo8jWSlcy_-LlJWAdj2sslqLiHXsLxbHrPK0cUw97cxFqq64QFGvUaegZeGV_FHW8j5ro0p5K2S2_FBk6XHlGYD7UUaGCHyvYxP5MMq6Sra_zUjGmPhv_UlyUODrCKYWvueiME4uhshcX9qpoH2IYVa9FFaA9Mb_jh0uA1pMu4bC41vYQaJfg6hTVexOOp0hJ_EpNDfFfRIGpyuJmSZ8NqXaHUVKbv2X05x9X1pYVU7XNhupXmZfnIoSVmmdp3cGS4_5_92Ac7aF-KB29ZKkAzEnJAaAjWO3ozmLaAcAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLqiy9nMtZQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCL_Hy9nMtZQDFXwHRAgdsOgPjPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE&num=1&cid=CAQS0AEABaugfVvVER4KCULLgw83CFiVWwFFhKM3ho71EFprq3SyvlKDZG-WJUwPnKAZyc8T9cCiaAts8rrLVi0T1bsXBZ9FF_IseVCR7UatoiDTWJEZTra4cZqN0xbllxKykxm4BH-uEJlZTndl3ONW5S2FCoxXcR4YLRBx6Ql_1qMaFT1pRV_u8VwJ_v4Yn6BHtKk45s38JBv2No2Vi-kVP73luFTztgoDsD6Tsz5ivrBWaWSXWzxVxCQyXy8FBQapvBEWIniPbinRSzh055inJ2l8GAE&sig=AOD64_2rqrX3ZQUOIBbsno8SuPlEOTaP9w&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRLR0HRUEaoa_JPyOkPIPsNG_4Aie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTeAU_Qo8jWSlcy_-LlJWAdj2sslqLiHXsLxbHrPK0cUw97cxFqq64QFGvUaegZeGV_FHW8j5ro0p5K2S2_FBk6XHlGYD7UUaGCHyvYxP5MMq6Sra_zUjGmPhv_UlyUODrCKYWvueiME4uhshcX9qpoH2IYVa9FFaA9Mb_jh0uA1pMu4bC41vYQaJfg6hTVexOOp0hJ_EpNDfFfRIGpyuJmSZ8NqXaHUVKbv2X05x9X1pYVU7XNhupXmZfnIoSVmmdp3cGS4_5_92Ac7aF-KB29ZKkAzEnJAaAjWO3ozmLaAcAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLqiy9nMtZQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCL_Hy9nMtZQDFXwHRAgdsOgPjPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE&num=1&cid=CAQS0AEABaugfVvVER4KCULLgw83CFiVWwFFhKM3ho71EFprq3SyvlKDZG-WJUwPnKAZyc8T9cCiaAts8rrLVi0T1bsXBZ9FF_IseVCR7UatoiDTWJEZTra4cZqN0xbllxKykxm4BH-uEJlZTndl3ONW5S2FCoxXcR4YLRBx6Ql_1qMaFT1pRV_u8VwJ_v4Yn6BHtKk45s38JBv2No2Vi-kVP73luFTztgoDsD6Tsz5ivrBWaWSXWzxVxCQyXy8FBQapvBEWIniPbinRSzh055inJ2l8GAE&sig=AOD64_2rqrX3ZQUOIBbsno8SuPlEOTaP9w&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRLR0HRUEaoa_JPyOkPIPsNG_4Aie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTeAU_Qo8jWSlcy_-LlJWAdj2sslqLiHXsLxbHrPK0cUw97cxFqq64QFGvUaegZeGV_FHW8j5ro0p5K2S2_FBk6XHlGYD7UUaGCHyvYxP5MMq6Sra_zUjGmPhv_UlyUODrCKYWvueiME4uhshcX9qpoH2IYVa9FFaA9Mb_jh0uA1pMu4bC41vYQaJfg6hTVexOOp0hJ_EpNDfFfRIGpyuJmSZ8NqXaHUVKbv2X05x9X1pYVU7XNhupXmZfnIoSVmmdp3cGS4_5_92Ac7aF-KB29ZKkAzEnJAaAjWO3ozmLaAcAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLqiy9nMtZQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCL_Hy9nMtZQDFXwHRAgdsOgPjPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE&num=1&cid=CAQS0AEABaugfVvVER4KCULLgw83CFiVWwFFhKM3ho71EFprq3SyvlKDZG-WJUwPnKAZyc8T9cCiaAts8rrLVi0T1bsXBZ9FF_IseVCR7UatoiDTWJEZTra4cZqN0xbllxKykxm4BH-uEJlZTndl3ONW5S2FCoxXcR4YLRBx6Ql_1qMaFT1pRV_u8VwJ_v4Yn6BHtKk45s38JBv2No2Vi-kVP73luFTztgoDsD6Tsz5ivrBWaWSXWzxVxCQyXy8FBQapvBEWIniPbinRSzh055inJ2l8GAE&sig=AOD64_2rqrX3ZQUOIBbsno8SuPlEOTaP9w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRLR0HRUEaoa_JPyOkPIPsNG_4Aie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTeAU_Qo8jWSlcy_-LlJWAdj2sslqLiHXsLxbHrPK0cUw97cxFqq64QFGvUaegZeGV_FHW8j5ro0p5K2S2_FBk6XHlGYD7UUaGCHyvYxP5MMq6Sra_zUjGmPhv_UlyUODrCKYWvueiME4uhshcX9qpoH2IYVa9FFaA9Mb_jh0uA1pMu4bC41vYQaJfg6hTVexOOp0hJ_EpNDfFfRIGpyuJmSZ8NqXaHUVKbv2X05x9X1pYVU7XNhupXmZfnIoSVmmdp3cGS4_5_92Ac7aF-KB29ZKkAzEnJAaAjWO3ozmLaAcAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLqiy9nMtZQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCL_Hy9nMtZQDFXwHRAgdsOgPjPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE&num=1&cid=CAQS0AEABaugfVvVER4KCULLgw83CFiVWwFFhKM3ho71EFprq3SyvlKDZG-WJUwPnKAZyc8T9cCiaAts8rrLVi0T1bsXBZ9FF_IseVCR7UatoiDTWJEZTra4cZqN0xbllxKykxm4BH-uEJlZTndl3ONW5S2FCoxXcR4YLRBx6Ql_1qMaFT1pRV_u8VwJ_v4Yn6BHtKk45s38JBv2No2Vi-kVP73luFTztgoDsD6Tsz5ivrBWaWSXWzxVxCQyXy8FBQapvBEWIniPbinRSzh055inJ2l8GAE&sig=AOD64_2rqrX3ZQUOIBbsno8SuPlEOTaP9w&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRLR0HRUEaoa_JPyOkPIPsNG_4Aie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTeAU_Qo8jWSlcy_-LlJWAdj2sslqLiHXsLxbHrPK0cUw97cxFqq64QFGvUaegZeGV_FHW8j5ro0p5K2S2_FBk6XHlGYD7UUaGCHyvYxP5MMq6Sra_zUjGmPhv_UlyUODrCKYWvueiME4uhshcX9qpoH2IYVa9FFaA9Mb_jh0uA1pMu4bC41vYQaJfg6hTVexOOp0hJ_EpNDfFfRIGpyuJmSZ8NqXaHUVKbv2X05x9X1pYVU7XNhupXmZfnIoSVmmdp3cGS4_5_92Ac7aF-KB29ZKkAzEnJAaAjWO3ozmLaAcAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLqiy9nMtZQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCL_Hy9nMtZQDFXwHRAgdsOgPjPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE&num=1&cid=CAQS0AEABaugfVvVER4KCULLgw83CFiVWwFFhKM3ho71EFprq3SyvlKDZG-WJUwPnKAZyc8T9cCiaAts8rrLVi0T1bsXBZ9FF_IseVCR7UatoiDTWJEZTra4cZqN0xbllxKykxm4BH-uEJlZTndl3ONW5S2FCoxXcR4YLRBx6Ql_1qMaFT1pRV_u8VwJ_v4Yn6BHtKk45s38JBv2No2Vi-kVP73luFTztgoDsD6Tsz5ivrBWaWSXWzxVxCQyXy8FBQapvBEWIniPbinRSzh055inJ2l8GAE&sig=AOD64_2rqrX3ZQUOIBbsno8SuPlEOTaP9w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRLR0HRUEaoa_JPyOkPIPsNG_4Aie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTeAU_Qo8jWSlcy_-LlJWAdj2sslqLiHXsLxbHrPK0cUw97cxFqq64QFGvUaegZeGV_FHW8j5ro0p5K2S2_FBk6XHlGYD7UUaGCHyvYxP5MMq6Sra_zUjGmPhv_UlyUODrCKYWvueiME4uhshcX9qpoH2IYVa9FFaA9Mb_jh0uA1pMu4bC41vYQaJfg6hTVexOOp0hJ_EpNDfFfRIGpyuJmSZ8NqXaHUVKbv2X05x9X1pYVU7XNhupXmZfnIoSVmmdp3cGS4_5_92Ac7aF-KB29ZKkAzEnJAaAjWO3ozmLaAcAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLqiy9nMtZQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCL_Hy9nMtZQDFXwHRAgdsOgPjPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE&num=1&cid=CAQS0AEABaugfVvVER4KCULLgw83CFiVWwFFhKM3ho71EFprq3SyvlKDZG-WJUwPnKAZyc8T9cCiaAts8rrLVi0T1bsXBZ9FF_IseVCR7UatoiDTWJEZTra4cZqN0xbllxKykxm4BH-uEJlZTndl3ONW5S2FCoxXcR4YLRBx6Ql_1qMaFT1pRV_u8VwJ_v4Yn6BHtKk45s38JBv2No2Vi-kVP73luFTztgoDsD6Tsz5ivrBWaWSXWzxVxCQyXy8FBQapvBEWIniPbinRSzh055inJ2l8GAE&sig=AOD64_2rqrX3ZQUOIBbsno8SuPlEOTaP9w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxsHL2cy1lAMVfAdECB2w6A-MEAEYASAAEgLp-fD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVQZtg_BY9ZlULk9e0C9leQJElvzmLgD479hMruwops-TmTkq_D2ZXo8NjWpuZqSVVimLII9fA7eeooNSxawepXytUZgow5YrDue-XQ7Gf3GOKwtXcdhzQwR7IUqa1KRm1seH6oChbroA4HGcwCGU5hWnT_7W8pUSuyB1aoGRwxJK3GWIJTJj7HSPLcK9QzymQCjnBMEHSGg41FOW4jZzNmdF_Hps_GxqeZYehTYnA94aiAxd4CauA4y7vJ2YMLUIP-UVOJQRyK7yq41h3OKyI13PqU2tLZCjT4ZYUBt6r04ihd6uViKNpx7_f7wlf8hf8A8K8iYBkoU3XERnDY7QYf5nK5iKDsBAKPYDs64YUlrSPM2j3u8Qukmr4VCAUKbqELv1hikxfGsaGVmmV4ops1XreyB9FRcwtG4t-coxaCcdKR4HvCaecT5ImyIGXI0rIq0ZzGiOU8nmgGTHcg5N8j13Mv4LkiQh3XMmpbosb51tHtNiaOmFKcU2HEazaJYLSbvRVCwPVpbyAPfbPXmqrb8XVh5i4HsEWfLGJAaDU7dRN7uIOk8Bdxnrxcbg0rUQXCldHe_YoGHBhgbIzPzHD0H60k_idQJgka3gbsHWSZQDow9OqGsBjfB1nVjyD7MrAGxw86SuL2Fo-aZk80l9TGRXQl7wFi5szEnckIZBY9JYiBoRgkpVZdwhp83o_C__a6L9ZBJku7wVGcy7idvzc4fLJ_Z-oHx2RIObHG8YduyjeT_AgUvPVywTS7KSz9yL7k3iSYkBXSFwCjeBTwSwEFfRXZM9Uh83ieu6etPdX4Biv5wPd_VL1iDiC30NLMDoS06sI8pzvG6OJR8csYXNwqM9q97kBXOKDVvMFVVmy-ZoLaEML_h42Xb1wWcWL2JuYA53RZ_3VuSOflnOWb2UyOD6Nk0B9_iEWkVUTySpdXtajSTRAXBFwcewEs9y3R9tMqyX8yos9yNV_HwEUkgS2ilZ6KUEL-yrXGQJf168l9HTP7gI4wPqmL4kCPUoHC98h8_lHceb05WuwFSr3imOz-aelDBgw61ycuV1UoTr1elhedbYWY0clcXWb8N04SVBf7dODNoge6h5PvcdCvni6O1v-E1aQqCx_sh4Jhdp7fRdmmZcSqOUO9RlF0tISHnkLc7y9YaIjKM23YdE5V7H3RWWUFEXHy9zlRXH_4seDsUxXW9gvuPK7DbsfWu9cIl2R7mX2pDNlQmlQlinX_tzBR1TC4YzlVyRL4AcoUibeOMHNHsmFa0l_L1AVKWIk_9YmNPtsEhKOSBWwozuSjYhL22e78qtmlah90i2GSN5IsLXYILygR-bMxB17f_sqbrFurkO_KXEDrphPL7ft4Jsp0_av9eDthNY_iMG5ZhdUoncYk2WJLhDfI_1LKgb3caw_NK4a-Ab8hCXg7ysoWuhirgHA0DWC2qSWB-cdFUbTjDwtRdEFpy6ef_KDrujHKw-zXsGEncJQNOsG-9Ch7y9MKumYOpfkk_ynOo8NIHqDaMbzOYJnXwvMGWJ8hrHktnpym605priJsBtlLdonK6tchr0FZzwCxCU5QDNXUNwqVDof5XpgEQhD2Do-O8nsu-wFpmcz9pju93KE_P6wkSjLOMahUMZuXGUVymNykktgitlMOse5YFdX1vDAhah2zxz5H6tGWqRFtQm6GsAw9v8e2z95ttrFBNWs3f1opVv8U1XgoN2YrhjLNNb_yRZJEQCNuFQ_lcvjOv4HKrxAIWUsR4G7k7ILohxWapw7XT1MEN15O7I4Knm5QuVGvdNlnPr_yrpnRzp5CGd64W9srZdYt9Sgj0r7x0v9vw4kUOLe-tGhcwcdCK66fPwgih27GSLXx5WUzbF6nb9pPRsRTZChyyaa3Nk-qegCE3Pv_7XU9Xx2gj5IpwVoTMMGuf8XZ2eUnkPSrHZ5lBGaNERi8zJV9IYqEPYEPOK6bPTHjhexBI3Bxv0VSH1EiUdk3u495bKeGnY7TBVgxotd-HimIzdq4ZwNRSSD1C_aGU8hgSNJJjZqIj_lRWPttKqExknpfgq9IWo_VTM2bA7bb2ozYoOC8HkWepzsQx0x0YUrawgk4t2rqWp7pgBHgNEOC1LFI3Hag17fXYgnaQVAWKTIYa4e7qQzYkdcfK-AWEZA0KpUkrNI2VwKGJQkTH9kv4zqn0xMR-qf1PtCGvqGwwmxiRbVGdlhWBiJjBHdihUFng1R3nJxvKe8gsbnBPODauQAHcvqCbmhjCQHL_hpVe6Eqo6FIuA9FQ-brg3lrB-XNsEaUjto-twg52xmBXy69yPIcva3ifp3KLgqoNlYaMJfVdD7pN3NhWV3se8vI6TsoXpfTN3ahOwf69OzzQ243aFl-PNh_hi1PNoMyf4_sa0_m0RnO1eJvOvsr6Tw3krcnmRuqTRG_pFSvQhWW&opi=122715837)

The virtd_t SELinux type can be entered via the "mtrr_device_t,unlabeled_t,proc_type,sysctl_type,filesystem_type,file_type,virtd_exec_t" file types. The default entrypoint paths for the virtd_t domain are the following:"

/dev/cpu/mtrr, all files on the system, /usr/sbin/libvirtd, /usr/bin/imgfac.py, /usr/share/vdsm/vdsm, /usr/bin/imagefactory, /usr/bin/nova-compute, /usr/sbin/condor_vm-gahp, /usr/bin/vios-proxy-host, /usr/bin/vios-proxy-guest

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux virtd policy is very flexible allowing users to setup their virtd processes in as secure a method as possible.

The following process types are defined for virtd:

**virt_qmf_t, virt_qemu_ga_t, virt_bridgehelper_t, virtd_t**

Note: **semanage permissive -a virtd_t**

can be used to make the process type virtd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. virtd policy is extremely flexible and has several booleans that allow you to manipulate the policy and run virtd with the tightest access possible.

If you want to allow virt to manage device configuration, (pci), you must turn on the virt_use_sysfs boolean.

**setsebool -P virt_use_sysfs 1**

If you want to allow virt to manage nfs files, you must turn on the virt_use_nfs boolean.

**setsebool -P virt_use_nfs 1**

If you want to allow virt to manage cifs files, you must turn on the virt_use_samba boolean.

**setsebool -P virt_use_samba 1**

If you want to allow virt to use usb devices, you must turn on the virt_use_usb boolean.

**setsebool -P virt_use_usb 1**

If you want to allow virt to use serial/parallell communication ports, you must turn on the virt_use_comm boolean.

**setsebool -P virt_use_comm 1**

If you want to allow virtual machine to interact with the xserver, you must turn on the virt_use_xserver boolean.

**setsebool -P virt_use_xserver 1**

If you want to allow virt to read fuse files, you must turn on the virt_use_fusefs boolean.

**setsebool -P virt_use_fusefs 1**

If you want to allow confined virtual guests to use executable memory and executable stack, you must turn on the virt_use_execmem boolean.

**setsebool -P virt_use_execmem 1**

If you want to allow confined virtual guests to interact with the sanlock, you must turn on the virt_use_sanlock boolean.

**setsebool -P virt_use_sanlock 1**

If you want to allow virt to manage device configuration, (pci), you must turn on the virt_use_sysfs boolean.

**setsebool -P virt_use_sysfs 1**

If you want to allow virt to manage nfs files, you must turn on the virt_use_nfs boolean.

**setsebool -P virt_use_nfs 1**

If you want to allow virt to manage cifs files, you must turn on the virt_use_samba boolean.

**setsebool -P virt_use_samba 1**

If you want to allow virt to use usb devices, you must turn on the virt_use_usb boolean.

**setsebool -P virt_use_usb 1**

If you want to allow virt to use serial/parallell communication ports, you must turn on the virt_use_comm boolean.

**setsebool -P virt_use_comm 1**

If you want to allow virtual machine to interact with the xserver, you must turn on the virt_use_xserver boolean.

**setsebool -P virt_use_xserver 1**

If you want to allow virt to read fuse files, you must turn on the virt_use_fusefs boolean.

**setsebool -P virt_use_fusefs 1**

If you want to allow confined virtual guests to use executable memory and executable stack, you must turn on the virt_use_execmem boolean.

**setsebool -P virt_use_execmem 1**

If you want to allow confined virtual guests to interact with the sanlock, you must turn on the virt_use_sanlock boolean.

**setsebool -P virt_use_sanlock 1**

If you want to allow virt to manage device configuration, (pci), you must turn on the virt_use_sysfs boolean.

**setsebool -P virt_use_sysfs 1**

If you want to allow virt to manage nfs files, you must turn on the virt_use_nfs boolean.

**setsebool -P virt_use_nfs 1**

If you want to allow virt to manage cifs files, you must turn on the virt_use_samba boolean.

**setsebool -P virt_use_samba 1**

If you want to allow virt to use usb devices, you must turn on the virt_use_usb boolean.

**setsebool -P virt_use_usb 1**

If you want to allow virt to use serial/parallell communication ports, you must turn on the virt_use_comm boolean.

**setsebool -P virt_use_comm 1**

If you want to allow virtual machine to interact with the xserver, you must turn on the virt_use_xserver boolean.

**setsebool -P virt_use_xserver 1**

If you want to allow virt to read fuse files, you must turn on the virt_use_fusefs boolean.

**setsebool -P virt_use_fusefs 1**

If you want to allow confined virtual guests to use executable memory and executable stack, you must turn on the virt_use_execmem boolean.

**setsebool -P virt_use_execmem 1**

If you want to allow confined virtual guests to interact with the sanlock, you must turn on the virt_use_sanlock boolean.

**setsebool -P virt_use_sanlock 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux virtd policy is very flexible allowing users to setup their virtd processes in as secure a method as possible.

The following file types are defined for virtd:

**virtd_exec_t**

- Set files with the virtd_exec_t type, if you want to transition an executable to the virtd_t domain.

**virtd_initrc_exec_t**

- Set files with the virtd_initrc_exec_t type, if you want to transition an executable to the virtd_initrc_t domain.

**virtd_keytab_t**

- Set files with the virtd_keytab_t type, if you want to treat the files as kerberos keytab files.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux virtd policy is very flexible allowing users to setup their virtd processes in as secure a method as possible.

The following port types are defined for virtd:

**virt_migration_port_t**
Default Defined Ports:
: tcp 49152-49216

**virt_port_t**
Default Defined Ports:
: tcp 16509,16514 udp 16509,16514

## Managed Files

The SELinux process type virtd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**file_type**

all files on the system

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **virtd** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[virt_bridgehelper_selinux](https://linux.die.net/man/8/virt_bridgehelper_selinux)** (8), **[virt_qemu_ga_selinux](https://linux.die.net/man/8/virt_qemu_ga_selinux)** (8), **[virt_qmf_selinux](https://linux.die.net/man/8/virt_qmf_selinux)** (8)
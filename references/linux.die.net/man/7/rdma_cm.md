---
title: "rdma_cm(7): RDMA communication manager - Linux man page"
source: "https://linux.die.net/man/7/rdma_cm"
---

# rdma_cm(7) - Linux man page

## Name

rdma_cm - RDMA communication manager.

## Synopsis

**#include <rdma/rdma_cma.h>**

## Description

Used to establish communication over RDMA transports.

## Notes

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNKbkE5dE9SczVRREZXb2pOQWdkQVI0SWt3GAEiKgjYEhCcoQEYgM09IIDNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSiu1ZPi-_____8BMK7Vk-IDOAFAAUgAUAESlQgKhghodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1NUl2UTdnQ00yOWwwYlVFa0JidG5ZZWZ1bHF3XzJad19lc1BNcXhMMmNNMGhpX3EzeWdxUkUwNllWbVBrMV95cERKeklCYnFIRlRWaWxmYkFqOHZGVUVVU3NxQm10Mnc1akRaRWhVdmxLWFRjdFYzLUVmUXJlNFZsZ1RUVjlnWm1lSURBWFJBVURWUnFuSVBsQlIxNXFLc2xYeFp0TUh5UW8yNjlqRDVRWjNtZFE4TExLLTQ2bE44WEdRbFFNdXo5ZjFObVpOX2thUEltcWtCZnRXZ0Umc2FpPUFNZmwtWVEyc2tNdmNVVGIxUFVhUWxfOXlIN1hXNndCOEJZd2FKQmlmanlxUzhrTXd3Y2ViRDBHMVBTQVR3azlya29RSGJ1dmZPZnljUm02UHlXQ1JqMkJXb1FWc1VzQ0RKb0dkT3JxRzlieFNZZ2dzUTF2TE1nbVo5ZDZxeHJzWmNtakpSb2xRMDBETE5xUnkyT0FIWjJVanhYYzY0dm9UcE9YeEp6djBJQXJWODB3S1BpVHB0dHNyNlo3TmswLXo5cmhva1UzckhQTkJtTFhsSXA4QWg0MG15UVZGeEM3ZUlSdmY3SFVpOGpKZ0xTTmx0R2RvWlBJRTh5bm12d091TjVDcGdtODN2QWsxY1JpSGlWUVMydnhQcVlUZndTVlJSVUhkUVVxdkRfMktIcVRJZUhNZmdNcW85c2ZqNkYwQThXVWZ6MUQxaXl4UEhxVzBRTnNKVkhEQzhCcGRPeEJCdWhOMzUzQkpRV21fTW5SWERIMkxtSUs2Vy1SJnNpZz1DZzBBcktKU3pHS25VejVPMEFVaEVBRSZjaWQ9Q0FRUzlRRUFCYXVnZlpiakQzOXI3RjQ2cGZNSFNFSGYzNHI0Ul9ONGhCTHpIQXBJRXg5M05NYjNNd3lzUTd3SWxvZ00zZTY3UTM5WWpwMHVTWkdPTktmMTI4UTJ5c0YxSVZxT29vUFEtZjVMZ2h2Y3dCbGZ1YWp5X1o4OU0yZUYxaThQQUpIS3dxRGpUTWlyX21CNFVNMkNocmoyX1RtQmxrdG1ELU1pTjNqbTlFOUxfUTA5YWY5Uk16VjkyTDIwZ2lNcXRvcTFnbXFoM2ctYlQ3OTM3bkkwdDhfa2NmbWc5aWJ3VXBqSDNiaGJHSEhnTXVjYlBIQWpESXRZcHJQQmpFdWt6Z0pSeXplQ2NoQzJyNEdaSU5abG9HX2UzRUR1YmtDQ0d0Ul8zcmtxbFd2OXRkbUFRcVpTdWpzSVFKQzNqNTlVUi1wZ3Mzci1EUmdCEgAaACABKAAwBDgAGh4KGkNKbkE5dE9SczVRREZXb2pOQWdkQVI0SWt3EAU" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square" lang="en" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUHYAxMoCapnOIerG0PEPgbygmAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNgBT9ADg4bpmvqkaoJFIl0Ez-pzBUAS5wIpJt05r50aCVbk_shDR3LRKpMHzDw7a2hQ7Xfk8j8HxqpUTvkOlDtx0sB5NEj91AoSu85p_I3D-5Ti-eSJvXZDfss2onl-0yazWyDJwBk85nxo7nIUzKdX6xt5pLt3UDsdsiiG5l_eACZ3hOBL_LpaXXpnKEcjbhGp1OS1yYyIQmAGqdcwT5cuplUT8K27BIPZmviTkRigezcpo02TD8LiD4lDCA4TbGe13PgTSFW33hjfCJ0PdMvSiwL3CUij35h-wATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYxsDy05GzlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkpQyA0B6g0TCPXG9tORs5QDFWojNAgdAR4Ik_ANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADwovNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE&num=1&cid=CAQS9QEABaugfZbjD39r7F46pfMHSEHf34r4R_N4hBLzHApIEx93NMb3MwysQ7wIlogM3e67Q39Yjp0uSZGONKf128Q2ysF1IVqOooPQ-f5LghvcwBlfuajy_Z89M2eF1i8PAJHKwqDjTMir_mB4UM2Chrj2_TmBlktmD-MiN3jm9E9L_Q09af9RMzV92L20giMqtoq1gmqh3g-bT7937nI0t8_kcfmg9ibwUpjH3bhbGHHgMucbPHAjDItYprPBjEukzgJRyzeCchC2r4GZINZloG_e3EDubkCCGtR_3rkqlWv9tdmAQqZSujsIQJC3j59UR-pgs3r-DRgB&sig=AOD64_3hbIK2k8RqZ9DfnmjmC7AuzLeVGw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE)[Best hosting panel 2024](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUHYAxMoCapnOIerG0PEPgbygmAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNgBT9ADg4bpmvqkaoJFIl0Ez-pzBUAS5wIpJt05r50aCVbk_shDR3LRKpMHzDw7a2hQ7Xfk8j8HxqpUTvkOlDtx0sB5NEj91AoSu85p_I3D-5Ti-eSJvXZDfss2onl-0yazWyDJwBk85nxo7nIUzKdX6xt5pLt3UDsdsiiG5l_eACZ3hOBL_LpaXXpnKEcjbhGp1OS1yYyIQmAGqdcwT5cuplUT8K27BIPZmviTkRigezcpo02TD8LiD4lDCA4TbGe13PgTSFW33hjfCJ0PdMvSiwL3CUij35h-wATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYxsDy05GzlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkpQyA0B6g0TCPXG9tORs5QDFWojNAgdAR4Ik_ANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADwovNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE&num=1&cid=CAQS9QEABaugfZbjD39r7F46pfMHSEHf34r4R_N4hBLzHApIEx93NMb3MwysQ7wIlogM3e67Q39Yjp0uSZGONKf128Q2ysF1IVqOooPQ-f5LghvcwBlfuajy_Z89M2eF1i8PAJHKwqDjTMir_mB4UM2Chrj2_TmBlktmD-MiN3jm9E9L_Q09af9RMzV92L20giMqtoq1gmqh3g-bT7937nI0t8_kcfmg9ibwUpjH3bhbGHHgMucbPHAjDItYprPBjEukzgJRyzeCchC2r4GZINZloG_e3EDubkCCGtR_3rkqlWv9tdmAQqZSujsIQJC3j59UR-pgs3r-DRgB&sig=AOD64_3hbIK2k8RqZ9DfnmjmC7AuzLeVGw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE)[aaPanel](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUHYAxMoCapnOIerG0PEPgbygmAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNgBT9ADg4bpmvqkaoJFIl0Ez-pzBUAS5wIpJt05r50aCVbk_shDR3LRKpMHzDw7a2hQ7Xfk8j8HxqpUTvkOlDtx0sB5NEj91AoSu85p_I3D-5Ti-eSJvXZDfss2onl-0yazWyDJwBk85nxo7nIUzKdX6xt5pLt3UDsdsiiG5l_eACZ3hOBL_LpaXXpnKEcjbhGp1OS1yYyIQmAGqdcwT5cuplUT8K27BIPZmviTkRigezcpo02TD8LiD4lDCA4TbGe13PgTSFW33hjfCJ0PdMvSiwL3CUij35h-wATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYxsDy05GzlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkpQyA0B6g0TCPXG9tORs5QDFWojNAgdAR4Ik_ANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADwovNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE&num=1&cid=CAQS9QEABaugfZbjD39r7F46pfMHSEHf34r4R_N4hBLzHApIEx93NMb3MwysQ7wIlogM3e67Q39Yjp0uSZGONKf128Q2ysF1IVqOooPQ-f5LghvcwBlfuajy_Z89M2eF1i8PAJHKwqDjTMir_mB4UM2Chrj2_TmBlktmD-MiN3jm9E9L_Q09af9RMzV92L20giMqtoq1gmqh3g-bT7937nI0t8_kcfmg9ibwUpjH3bhbGHHgMucbPHAjDItYprPBjEukzgJRyzeCchC2r4GZINZloG_e3EDubkCCGtR_3rkqlWv9tdmAQqZSujsIQJC3j59UR-pgs3r-DRgB&sig=AOD64_3hbIK2k8RqZ9DfnmjmC7AuzLeVGw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE)[Install](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUHYAxMoCapnOIerG0PEPgbygmAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNgBT9ADg4bpmvqkaoJFIl0Ez-pzBUAS5wIpJt05r50aCVbk_shDR3LRKpMHzDw7a2hQ7Xfk8j8HxqpUTvkOlDtx0sB5NEj91AoSu85p_I3D-5Ti-eSJvXZDfss2onl-0yazWyDJwBk85nxo7nIUzKdX6xt5pLt3UDsdsiiG5l_eACZ3hOBL_LpaXXpnKEcjbhGp1OS1yYyIQmAGqdcwT5cuplUT8K27BIPZmviTkRigezcpo02TD8LiD4lDCA4TbGe13PgTSFW33hjfCJ0PdMvSiwL3CUij35h-wATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYxsDy05GzlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkpQyA0B6g0TCPXG9tORs5QDFWojNAgdAR4Ik_ANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADwovNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE&num=1&cid=CAQS9QEABaugfZbjD39r7F46pfMHSEHf34r4R_N4hBLzHApIEx93NMb3MwysQ7wIlogM3e67Q39Yjp0uSZGONKf128Q2ysF1IVqOooPQ-f5LghvcwBlfuajy_Z89M2eF1i8PAJHKwqDjTMir_mB4UM2Chrj2_TmBlktmD-MiN3jm9E9L_Q09af9RMzV92L20giMqtoq1gmqh3g-bT7937nI0t8_kcfmg9ibwUpjH3bhbGHHgMucbPHAjDItYprPBjEukzgJRyzeCchC2r4GZINZloG_e3EDubkCCGtR_3rkqlWv9tdmAQqZSujsIQJC3j59UR-pgs3r-DRgB&sig=AOD64_3hbIK2k8RqZ9DfnmjmC7AuzLeVGw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUHYAxMoCapnOIerG0PEPgbygmAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQJ1RnZQp7-DPqgDAcgDywSqBNgBT9ADg4bpmvqkaoJFIl0Ez-pzBUAS5wIpJt05r50aCVbk_shDR3LRKpMHzDw7a2hQ7Xfk8j8HxqpUTvkOlDtx0sB5NEj91AoSu85p_I3D-5Ti-eSJvXZDfss2onl-0yazWyDJwBk85nxo7nIUzKdX6xt5pLt3UDsdsiiG5l_eACZ3hOBL_LpaXXpnKEcjbhGp1OS1yYyIQmAGqdcwT5cuplUT8K27BIPZmviTkRigezcpo02TD8LiD4lDCA4TbGe13PgTSFW33hjfCJ0PdMvSiwL3CUij35h-wATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYxsDy05GzlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkpQyA0B6g0TCPXG9tORs5QDFWojNAgdAR4Ik_ANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADwovNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE&num=1&cid=CAQS9QEABaugfZbjD39r7F46pfMHSEHf34r4R_N4hBLzHApIEx93NMb3MwysQ7wIlogM3e67Q39Yjp0uSZGONKf128Q2ysF1IVqOooPQ-f5LghvcwBlfuajy_Z89M2eF1i8PAJHKwqDjTMir_mB4UM2Chrj2_TmBlktmD-MiN3jm9E9L_Q09af9RMzV92L20giMqtoq1gmqh3g-bT7937nI0t8_kcfmg9ibwUpjH3bhbGHHgMucbPHAjDItYprPBjEukzgJRyzeCchC2r4GZINZloG_e3EDubkCCGtR_3rkqlWv9tdmAQqZSujsIQJC3j59UR-pgs3r-DRgB&sig=AOD64_3hbIK2k8RqZ9DfnmjmC7AuzLeVGw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMImcD205GzlAMVaiM0CB0BHgiTEAEYASAAEgJs0_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVYdoOy8uh9nT6gDYbM_Dl4W0ffDQjRLQvANEcRONTHd1zfd6RkVwrJBmHHcdE-PU29JH4pWMWgRPB6kxSW6DIlJp0BYPZM5GiPiP_Lmw7nwAgXpqGHe6LfBy31jYsVCoRddqnblStqisA89zZl1cDn0RYTzQR68aaGgL3ES6hHF7A-W8hEIzvVHPaY7KTWy83Ae5nVrSCKmfKWYmPa3_fS99Y4Gpy2MxoiC7k56n_4jUdjiqkePkkd3wg0gwjUfRWdGva3jCGgFYs_vDdv5FVItsyRXT0q0dDZRCfha7sRSXC_HKQWIsa-hCPN0jSwI9ZP60HpRip8k0dgaICAYJIRNXvLm2kDZTf7j1JVhzGJa7cpbggZnhxlQyQe9AxEjcQf_1PjFlXh9QpF0vYatg7knT9-2zPhzsTaZcXOZeXXSR8GkxaZAGW77lB5PKZy4wLx9WCVnhqL25fdOrWHTPOkpoB33lFQMs9Hlsgrmrj4BUqCdWPtfLJV6IbPG3r_fVly9a5hEWCRhlPagagTJg8Eu-tNsN-tQUaI25f1DDRFzudalMmTS9i060kTYLRQGf_zOIiyCUQC4E5hECZxbkXvgzenZfD95uXGvgu5pNwtNiG-4-62itJSQH9RtdwF-dRDpnURYeAlzR7s-muiTX_4Ub7hxDm18Aj9FLdrgcM3dC7PyLXVImatX3JZEcQoRTk-coKDFD05kxCBDtRke_GX5kuXmZIjAYRkYpXZ4HjbCdoN2veeAcJSP8uRxMCFmO0FoUDqDFfLiyriw0h2xgiumk7UAHZhageJke8W5akPgJv7CHo3PGqYskftT0e3wGvKzAwBedqo3tXa3pP2n1DnzpkirgpINQV_s67LULpkDN7ey-YIHuIwo2NaKdtp_Qs3p7Sen_U3j4nGHTzvGoImidcRFcDibIhuUJV6aXKRp-yxXgIFu0876qOT_fUnpm500J9pAM_9a6Wne1vaKbKos6OiD38rtF0cFp6G8HgBgRar6KcdvL9qEpa-3XDvWIaFxue0VPyJiEVcuvDb2CGMLNIHDx1LUSP0qQURyGTKW6LYTCUdqinvO_xjcGMrepJVgdxSeMHdtz1swZnHmFSN92X-GHByXSkj38343b4_7degzfW9ZAK5NiZBZYjvi4J3CVUmW04Uzp4Aq7o10fup1OCpIFa2jb3VNOHrn6SAPsZHulffICmt3PBnr_brFvScTosXl5poF_o-BzW656nfGHqH7nsSQwPTu-t_oH3f9Q-CVlYvzraMm7jHcHet0KTcbmGJMWYgLr-3HMGUaVx5-fbPhBYqi4Rvo2s-aAuEbqRYSNlj-BBC6z21XYNa2cxOn_Pko5ioym6skuak6ovGOXZVZ59tYCKnXUJrktgv-3spZOzVPfUzyPsh4XDP0cx_C5Ma2T3B6fpQg53l8MvL8WeK6UQFlZsW7lSmgiuRfIqmV6rXmAxDW9ck_26bg_DW3Tse3DU-JmlpgS-gtvJP2f-9u6WPeiJ7rcr-VXxMiFrihijLFyePbRxBsx7JiEYojqiFSt6CUiFLGSpQHVJtLVR0KUPZGYsbaP-ufBq5rcPANRAtO55yPVPOybrRHcglTglh_hr8GUbmZ_pBnCQArc7YNKWXV6w2ALzxTg2ntLzgzeFOkZun8hqmtMxcApUuMB9yDJx_7NOqbwU89V9rgj8q8k-hzBtrBvdF8zQ4K__nVfJ7JqteUbR-0xH-TBPcmnx3OYFxHtRv8nYSgiLmwJvLIznXJ1__fuU_zCgifzgsFiZSYkJezWKBTtcpv0bK52sX0wEW7uC7MCUIIUg2doUV5DI03f6SiZne7oWi8Zohnno-kqttJUElxCxUB8-kSrIVAEV92Ep7ktS5CoJno0gLWjhF2pnRVMZHCnl_QTF5OQuhrX9xhI-wTb4U04CMEJNS5biovw4ZA6f6kc0SZ8LJUFF7as0zYmlBRZd0IyDHzYValgLXkzwg4eg-UBLok027_DMHa4DFGjQ3nfuFewxAH0vsx3-LFlCSEWExOwvzgIUQDI2m0ht15DRBVvtw1qT6_ZdaBrpNzGMjg0XB62-ItIUdaSbT8PWWXmHw6PSTdsPZ2DzYGRknCzZmXgRRw_QaOxTE86hUhGxKP-OlndwHpq7001IKalyQv0XxTBSC43CVNImsy4588rkaPp3lUm-CY7It0aXJ26wqonq17F6fE53GThWdukRhykKv2890EBdc_haNWpMQVbIhgGKNWjXoIHa7JnWVrBlv8py1pX6IvVCIJT8LmLF3UxddOOhnh2yfY7wW82zrpGqjqkYVML006llhOUKLLwCFMPBk6BNjJG7wBWgu1zNF-iR2UvbBtMYnzWMS-kMbTCiw4U0Nie1ma3Bjj-P6jrkjgYc7d-ZWdKejoxXydKxJgxjziqfgCHCcwgKmJcNc67MukkxutqrgjFl4SFbxdYcVnQSmCWT_SMz4ryt9Y5icSQz7SUz4yZUFExiGa6yl4bj5gcKARe3wMqDdH42WxXtQft3sCkZFrWuswrL7qjMZF4T49LpAnVEBWVhkOhqRZcwWp0s7e9t1lz6sWn6xu8bYIUPhkMgySJDmgPzl4XLQ-Vg4bEjQfZ8fvDln0xgv0022VXP2nNzKsT5r67WHBISBLTu-_953fRW-prI7yIsljWYR4mIuapwm4M1PlGJthZJEBGIXOUQ-&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT2MQvA8CowH5NGjltm3zObLz05FS-oN6UCQnhFS5f6zbwg4Aep3xfd87fHXZ3Mm3FrIpyguraVi5Qq15cGGNWp5pyAMQ) The RDMA CM is a communication manager used to setup reliable, connected and unreliable datagram data transfers. It provides an RDMA transport neutral interface for establishing connections. The API concepts are based on sockets, but adapted for queue pair (QP) based semantics: communication must be over a specific RDMA device, and data transfers are message based.

The RDMA CM can control both the QP and communication management (connection setup / teardown) portions of an RDMA API, or only the communication management piece. It works in conjunction with the verbs API defined by the libibverbs library. The libibverbs library provides the underlying interfaces needed to send and receive data.

The RDMA CM can operate asynchronously or synchronously. The mode of operation is controlled by the user through the use of the rdma_cm event channel parameter in specific calls. If an event channel is provided, an rdma_cm identifier will report its event data (results of connecting, for example), on that channel. If a channel is not provided, then all rdma_cm operations for the selected rdma_cm identifier will block until they complete.

## Rdma Verbs

The rdma_cm supports the full range of verbs available through the libibverbs library and interfaces. However, it also provides wrapper functions for some of the more commonly used verbs funcationality. The full set of abstracted verb calls are:

rdma_reg_msgs - register an array of buffers for sending and receiving

rdma_reg_read - registers a buffer for RDMA read operations

rdma_reg_write - registers a buffer for RDMA write operations

rdma_dereg_mr - deregisters a memory region

rdma_post_recv - post a buffer to receive a message

rdma_post_send - post a buffer to send a message

rdma_post_read - post an RDMA to read data into a buffer

rdma_post_write - post an RDMA to send data from a buffer

rdma_post_recvv - post a vector of buffers to receive a message

rdma_post_sendv - post a vector of buffers to send a message

rdma_post_readv - post a vector of buffers to receive an RDMA read

rdma_post_writev - post a vector of buffers to send an RDMA write

rdma_post_ud_send - post a buffer to send a message on a UD QP

rdma_get_send_comp - get completion status for a send or RDMA operation

rdma_get_recv_comp - get information about a completed receive

## Client Operation

This section provides a general overview of the basic operation for the active, or client, side of communication. This flow assume asynchronous operation with low level call details shown. For synchronous operation, calls to rdma_create_event_channel, rdma_get_cm_event, rdma_ack_cm_event, and rdma_destroy_event_channel would be eliminated. Abstracted calls, such as rdma_create_ep encapsulate serveral of these calls under a single API. Users may also refer to the example applications for code samples. A general connection flow would be:

rdma_getaddrinfo
: retrieve address information of the destination

rdma_create_event_channel
: create channel to receive events

rdma_create_id
: allocate an rdma_cm_id, this is conceptually similar to a socket

rdma_resolve_addr
: obtain a local RDMA device to reach the remote address

rdma_get_cm_event
: wait for RDMA_CM_EVENT_ADDR_RESOLVED event

rdma_ack_cm_event
: ack event

rdma_create_qp
: allocate a QP for the communication

rdma_resolve_route
: determine the route to the remote address

rdma_get_cm_event
: wait for RDMA_CM_EVENT_ROUTE_RESOLVED event

rdma_ack_cm_event
: ack event

rdma_connect
: connect to the remote server

rdma_get_cm_event
: wait for RDMA_CM_EVENT_ESTABLISHED event

rdma_ack_cm_event
: ack event

Perform data transfers over connection

rdma_disconnect
: tear-down connection

rdma_get_cm_event
: wait for RDMA_CM_EVENT_DISCONNECTED event

rdma_ack_cm_event
: ack event

rdma_destroy_qp
: destroy the QP

rdma_destroy_id
: release the rdma_cm_id

rdma_destroy_event_channel
: release the event channel

An almost identical process is used to setup unreliable datagram (UD) communication between nodes. No actual connection is formed between QPs however, so disconnection is not needed.

Although this example shows the client initiating the disconnect, either side of a connection may initiate the disconnect.

## Server Operation

This section provides a general overview of the basic operation for the passive, or server, side of communication. A general connection flow would be:

rdma_create_event_channel
: create channel to receive events

rdma_create_id
: allocate an rdma_cm_id, this is conceptually similar to a socket

rdma_bind_addr
: set the local port number to listen on

rdma_listen
: begin listening for connection requests

rdma_get_cm_event
: wait for RDMA_CM_EVENT_CONNECT_REQUEST event with a new rdma_cm_id

rdma_create_qp
: allocate a QP for the communication on the new rdma_cm_id

rdma_accept
: accept the connection request

rdma_ack_cm_event
: ack event

rdma_get_cm_event
: wait for RDMA_CM_EVENT_ESTABLISHED event

rdma_ack_cm_event
: ack event

Perform data transfers over connection

rdma_get_cm_event
: wait for RDMA_CM_EVENT_DISCONNECTED event

rdma_ack_cm_event
: ack event

rdma_disconnect
: tear-down connection

rdma_destroy_qp
: destroy the QP

rdma_destroy_id
: release the connected rdma_cm_id

rdma_destroy_id
: release the listening rdma_cm_id

rdma_destroy_event_channel
: release the event channel

## Return Codes

= 0
: success

= -1
: error - see errno for more details

Most librdmacm functions return 0 to indicate success, and a -1 return value to indicate failure. If a function operates asynchronously, a return value of 0 means that the operation was successfully started. The operation could still complete in error; users should check the status of the related event. If the return value is -1, then errno will contain additional information regarding the reason for the failure.

Prior versions of the library would return -errno and not set errno for some cases related to ENOMEM, ENODEV, ENODATA, EINVAL, and EADDRNOTAVAIL codes. Applications that want to check these codes and have compatability with prior library versions must manually set errno to the negative of the return code if it is < -1.

## See Also

***[rdma_accept](https://linux.die.net/man/3/rdma_accept)** (3)* , ***[rdma_ack_cm_event](https://linux.die.net/man/3/rdma_ack_cm_event)** (3)* , ***[rdma_bind_addr](https://linux.die.net/man/3/rdma_bind_addr)** (3)* , ***[rdma_connect](https://linux.die.net/man/3/rdma_connect)** (3)* , ***[rdma_create_ep](https://linux.die.net/man/3/rdma_create_ep)** (3)* , ***[rdma_create_event_channel](https://linux.die.net/man/3/rdma_create_event_channel)** (3)* , ***[rdma_create_id](https://linux.die.net/man/3/rdma_create_id)** (3)* , ***[rdma_create_qp](https://linux.die.net/man/3/rdma_create_qp)** (3)* , ***[rdma_dereg_mr](https://linux.die.net/man/3/rdma_dereg_mr)** (3)* , ***[rdma_destroy_ep](https://linux.die.net/man/3/rdma_destroy_ep)** (3)* , ***[rdma_destroy_event_channel](https://linux.die.net/man/3/rdma_destroy_event_channel)** (3)* , ***[rdma_destroy_id](https://linux.die.net/man/3/rdma_destroy_id)** (3)* , ***[rdma_destroy_qp](https://linux.die.net/man/3/rdma_destroy_qp)** (3)* , ***[rdma_disconnect](https://linux.die.net/man/3/rdma_disconnect)** (3)* , ***[rdma_event_str](https://linux.die.net/man/3/rdma_event_str)** (3)* , ***[rdma_free_devices](https://linux.die.net/man/3/rdma_free_devices)** (3)* , ***[rdma_getaddrinfo](https://linux.die.net/man/3/rdma_getaddrinfo)** (3)* , ***[rdma_get_cm_event](https://linux.die.net/man/3/rdma_get_cm_event)** (3)* , ***[rdma_get_devices](https://linux.die.net/man/3/rdma_get_devices)** (3)* , ***[rdma_get_dst_port](https://linux.die.net/man/3/rdma_get_dst_port)** (3)* , ***[rdma_get_local_addr](https://linux.die.net/man/3/rdma_get_local_addr)** (3)* , ***[rdma_get_peer_addr](https://linux.die.net/man/3/rdma_get_peer_addr)** (3)* , ***[rdma_get_recv_comp](https://linux.die.net/man/3/rdma_get_recv_comp)** (3)* , ***[rdma_get_request](https://linux.die.net/man/3/rdma_get_request)** (3)* , ***[rdma_get_send_comp](https://linux.die.net/man/3/rdma_get_send_comp)** (3)* , ***[rdma_get_src_port](https://linux.die.net/man/3/rdma_get_src_port)** (3)* , ***[rdma_join_multicast](https://linux.die.net/man/3/rdma_join_multicast)** (3)* , ***[rdma_leave_multicast](https://linux.die.net/man/3/rdma_leave_multicast)** (3)* , ***[rdma_listen](https://linux.die.net/man/3/rdma_listen)** (3)* , ***[rdma_migrate_id](https://linux.die.net/man/3/rdma_migrate_id)** (3)* , ***[rdma_notify](https://linux.die.net/man/3/rdma_notify)** (3)* , ***[rdma_post_read](https://linux.die.net/man/3/rdma_post_read)** (3) **[rdma_post_readv](https://linux.die.net/man/3/rdma_post_readv)** (3)* , ***[rdma_post_recv](https://linux.die.net/man/3/rdma_post_recv)** (3)* , ***[rdma_post_recvv](https://linux.die.net/man/3/rdma_post_recvv)** (3)* , ***[rdma_post_send](https://linux.die.net/man/3/rdma_post_send)** (3)* , ***[rdma_post_sendv](https://linux.die.net/man/3/rdma_post_sendv)** (3)* , ***[rdma_post_ud_send](https://linux.die.net/man/3/rdma_post_ud_send)** (3)* , ***[rdma_post_write](https://linux.die.net/man/3/rdma_post_write)** (3)* , ***[rdma_post_writev](https://linux.die.net/man/3/rdma_post_writev)** (3)* , ***[rdma_reg_msgs](https://linux.die.net/man/3/rdma_reg_msgs)** (3)* , ***[rdma_reg_read](https://linux.die.net/man/3/rdma_reg_read)** (3)* , ***[rdma_reg_write](https://linux.die.net/man/3/rdma_reg_write)** (3)* , ***[rdma_reject](https://linux.die.net/man/3/rdma_reject)** (3)* , ***[rdma_resolve_addr](https://linux.die.net/man/3/rdma_resolve_addr)** (3)* , ***[rdma_resolve_route](https://linux.die.net/man/3/rdma_resolve_route)** (3)* , ***[rdma_set_option](https://linux.die.net/man/3/rdma_set_option)** (3) **[mckey](https://linux.die.net/man/1/mckey)** (1)* , ***[rdma_client](https://linux.die.net/man/1/rdma_client)** (1)* , ***[rdma_server](https://linux.die.net/man/1/rdma_server)** (1)* , ***[rping](https://linux.die.net/man/1/rping)** (1)* , ***[ucmatose](https://linux.die.net/man/1/ucmatose)** (1)* , ***[udaddy](https://linux.die.net/man/1/udaddy)** (1)*

## Referenced By

**[ibacm](https://linux.die.net/man/1/ibacm)** (1), **[rcopy](https://linux.die.net/man/1/rcopy)** (1), **[rdma_xclient](https://linux.die.net/man/1/rdma_xclient)** (1), **[rdma_xserver](https://linux.die.net/man/1/rdma_xserver)** (1), **[rsocket](https://linux.die.net/man/7/rsocket)** (7), **[rstream](https://linux.die.net/man/1/rstream)** (1), **[torus-2qos](https://linux.die.net/man/8/torus-2qos)** (8)
---
title: pmdaeventaddparam(3) - Linux man page
source: "https://linux.die.net/man/3/pmdaeventaddparam"
---

# pmdaeventaddparam(3) - Linux man page

## Name

**pmdaEventNewArray** , **pmdaEventResetArray** , **pmdaEventReleaseArray** , **pmdaEventAddRecord** , **pmdaEventAddMissedRecord** , **pmdaEventAddParam** , **pmdaEventGetAddr** - utilities for PMDAs to build packed arrays of event records

## C Synopsis

```
#include <pcp/pmapi.h>
#include <pcp/impl.h>
#include <pcp/pmda.h>
```

**int pmdaEventNewArray(void);**
**int pmdaEventResetArray(int** *idx* **);**
**int pmdaEventReleaseArray(int** *idx* **);**
**int pmdaEventAddRecord(int** *idx* **, struct timeval *** *tp* **, int** *flags* **);**
**int pmdaEventAddMissedRecord(int** *idx* **, struct timeval *** *tp* **, int** *nmissed* **);**
**int pmdaEventAddParam(int** *idx* **, pmID** *pmid* **, int** *type* **, pmAtomValue *** *avp* **);**
**pmEventArray *pmdaEventGetAddr(int** *idx* **);**

**cc ... -lpcp**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJZnRsYXFLdHBRREZTb0k3d0lkSnBvZDRBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES8BAK4RBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2eVE0LXRxSjBacUtrck1ELVNQMUYyZGVjcFVTMzB0V2ZoTTRSTnBKendpdnp2czlOZlZMQmxxbmtDbHp5eU1GTm1oSlowZDNYU2tSMVpwSFdYX0VrRUItY1NHdGVWOUhRbHA1VGtTN2hqTXM1UjhYZGItQ3FBWlI5WTF6T0lseFRLNy1GOVhUQk1RLTNUdk1GbEk1STJSb2s2Wjd1MkRLS1BwVHI0bTJEWUJDeUtCZHczcnhpaXlsa1loYzkyaEZQdkVLcGZ5S1RydVFYWWpJdEgxRUNFTVV4cWI4YXIwamtyc3pzZnJIbFQzZWdCQjJuZWhlQjNYdkhiTWlKazdJdkVySzJock5iN3ZIRFYyQ1VweDhXWnVvNjRvQkhrOXJfVzVuLWlfRTlBUU5VVE9aREMzX3A5MEljU3Fjd1FfTFYtTDJjYVVNMlRiX1hRR1Bkamh1VU51NjZjanlFSEQ3ZUFadWtlT0RYLVlHUU5HTDBQX1Q1bG9ELTFBZTkwVERYUm1uOWZpVUhmb3Z3bWJuQnBMUWlyRm9RNGlQQXhJcEphd1lVLUlDNWRxVkVJNTJ3bkFqSi1QS1VkdlRkZ19VS2otcUVlS2hoQi1JWmtYcjdYN01vMm5HZmZheTVYWVlyek5lemNHYkE0TzZVdk9NWlo5dGVhVVBWcHpYajZVTmttdFhpTW1LVjAzUlBCZHI4SXhQRXMyRDJqekVINGpyYUttNW55eDZZTDE0X1BRc2lQX3g5WEQtb2Rkd3NtekdlLUh0MmtCNGhEUFZFcHJjUXBrZnRDdkl1eWR0LTQxYV9BaVptQUdqWjlFejNoUXRLU25JRXpIVEQ4N0g3VkpkNG1NbVNYNXY1a1d2TzNhSDFtSEJLMWtDOHphQ0I3eFhEZVBEYlVwVUVHRnMtaGtxa3JrMXNVMDFpU0tWaDFaMHlfaW92YlRXaVlSTHczR1E3UWVFNHhNTjVpZkNxZzFjcXFGeGxjQWJVU1pzSUh3aUlnMVJTMUJ6MlhLLW40eFQtekN6T3NMZ3NaYlgtMFpaWUZtR1ZsOU5RUGJTcmQtM3Npa3hsdUVnaFBnT3ZOWVlHM1NyajV3UVRkZDFidEpaRXZfMzYzVmlOWURpSWswQWJ3V2pvN2RTY2NYSU5KMlRtLV9uVVdYVmQ4dDV5SjByMWJTQzZTVXR0ZGRmaTBVdmlQb0Z6dFNIZU9tbXNrTTFxMUwxWk1hd3JCR0dmb2JfNS1GQVNRUk1LSXdhTFc2Z1FwenlnY3FweUk5QXE5Vk1ZZEtjSHMzMnFNWkl1Q0Q3Mkg3SV9oTVNrdWRhUDl4TWJsVGtWSTg4b1kyRTVhbDVnY2V0X2d4TzdaSkJVRUR1M25SMmVTclpqN3N4R1RreVFKajZHZjJ4Vmt0OW1YYXplY1ZsbTZqbkYwdHFDZmpqRzgycFUzdUJ5c3FDX2JxdTZwc0NyalBWRUNyZEJQQWpMM2dZeWZfM0N0dTZ5WEtmTDhlRW56RkJ2c1BuYy1Oa29TbEZ1UG9ESHY0c2Q1TUJoU0M4T2kyU0ZsV0dxcjlGOTY2ZkZDUkx3LV9XeXhSTDNDT1pJbDgtRHUzc2lRdWNrUHYxMlllYVYzWHdmel9IRDV1eEQzRG5xT3J5TVVaeVV2bEo5WE9LODVKMmdUaDEtc1k3X2hsd3BJVm13YzlrS2VCdENhTkdOdEhFQW9DcDZ0SkJHVVNqZWswcmh6NVdPWlJhYW9SMkdFOGFsc19sLWNpTXJELUxuTjQ0SUp0N2IyMkxEMzZTdVluc3NFSEEwRDJsaTB6aEZiVlFzc3ZhNF9WelU5M0t3c1cxZmJucUR4UlZYejhVdHVoZW5Xa21NT1lST0tUdlBPRWZGOSZzYWk9QU1mbC1ZUjRiVzdQVFFBQTlnYUxuc1ZoWEhHUFdndjliMmhzbDBCWTd4TlFHTExIOEdtczV1eElsbnZ1MGlRdHlUN19rTUVkSUtWMHA1MnBPZ3Q4Q2pEU3BROUE1MmhQNGtKOTlSTFFqdVpRakRwSGJBWUhwTlRoR3ltQnBJUV9iR1k0N2VRdXdBd0ppQ1hZUlpPYkxiVllRSnFidTRNTkNLWG1YNUE3ekd3bDJqS05QNlRiLWFLRzREdlVrenV2SUVKMGtxSU5EUnNMaTJGNWVmRXZPbGxMZ0FhVjdiWVF2Z1BOcVBSTENNN3B1MDdrTHpXdUkyaGRUemNnaUN0cHNIendxMmo0OU8xbzRhblE1VnhuZ19aeFhOWVczMmIydGRyb1d3dDRSUUI3UWZFZjREZ1AwQzJVcGtpdGViQ0QtbGViSC05M3dZQUpBSlhnbWVTZDBfOHh2emdPM1Emc2lnPUNnMEFyS0pTeklmQmtxWWFsVGd4RUFFJmNpZD1DQVFTMFFFQUJhdWdmZTY0NUNZUTZPcTZzem51MFFMVGtlLTNnSkJoV0FYLWZRbjI4X283ck5QcVNkOU1GeTBiRWplZGNyR2cxM2JrbjV0RGxmYlFsRTZON2R3VUdIMG11aGhZalhOdnBELVJpSGNLdTFteXdLZE9IZS1CZDc1MGtLM1Z3aXRYcEhzbGRlc2lpbEliQVh1RkRyWXdJY3lXclBCUWt2V1ZBazBFMmkzSWcyczFlRzlxbllkSUJuRkd2QVZENThNQ0J4X2N4TmlwSWlUUGlMdEhQdjhCa3RpQnpJZ1BzNEQ2YkUwT05FWEdTOUR6SElOdFZwV0c2OVlKVVB6amF5RkVZYXFXWEhuYllMd2dpYmRicFpwaVFoZ0ISABoAIAEoADAEOAAaHgoaQ0lmdGxhcUt0cFFERlNvSTd3SWRKcG9kNEEQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrvSAvVUEaseaCaqQvMcPprT2gA6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE6QFP0CYcl3RP8men8crzwApgYGpjRvRBl_tXSsXVy8omsJTxIGmvce2Uj1Ub5C4nemVwGdL7m4kH0ljkp9gEKDaah1KVuRtqKatPWRDsEHMi6Hc0PUG_vGQX6ZmFhQ3-uDMiJGMMv0CFCLlHWWMosjbcBpTXJCkrh-pBaoNbJicKUUD6YaxYbSco2ABrvwcDzeqsipfhkf-nrdSH7bdt6acgFB_sF0B_GfOsHEzqvZLUfPVgxiBproj_AKnezxIznxk2EasQ66XAH30MWCM5w_1a-drB1KPiBC8hSB19Us5FBRyxNva4--DbDMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJLRlaqKtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIX0laqKtpQDFSoI7wIdJpod4PANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-2Vqoq2lAMVKgjvAh0mmh3gEAEYASAAEgLrpfD_BwE&num=1&cid=CAQS0QEABaugfe645CYQ6Oq6sznu0QLTke-3gJBhWAX-fQn28_o7rNPqSd9MFy0bEjedcrGg13bkn5tDlfbQlE6N7dwUGH0muhhYjXNvpD-RiHcKu1mywKdOHe-Bd750kK3VwitXpHsldesiilIbAXuFDrYwIcyWrPBQkvWVAk0E2i3Ig2s1eG9qnYdIBnFGvAVD58MCBx_cxNipIiTPiLtHPv8BktiBzIgPs4D6bE0ONEXGS9DzHINtVpWG69YJUPzjayFEYaqWXHnbYLwgibdbpZpiQhgB&sig=AOD64_3t6Nu5qtrATUoQqh1PloQ7vqc2hA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-2Vqoq2lAMVKgjvAh0mmh3gEAEYASAAEgLrpfD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrvSAvVUEaseaCaqQvMcPprT2gA6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE6QFP0CYcl3RP8men8crzwApgYGpjRvRBl_tXSsXVy8omsJTxIGmvce2Uj1Ub5C4nemVwGdL7m4kH0ljkp9gEKDaah1KVuRtqKatPWRDsEHMi6Hc0PUG_vGQX6ZmFhQ3-uDMiJGMMv0CFCLlHWWMosjbcBpTXJCkrh-pBaoNbJicKUUD6YaxYbSco2ABrvwcDzeqsipfhkf-nrdSH7bdt6acgFB_sF0B_GfOsHEzqvZLUfPVgxiBproj_AKnezxIznxk2EasQ66XAH30MWCM5w_1a-drB1KPiBC8hSB19Us5FBRyxNva4--DbDMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJLRlaqKtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIX0laqKtpQDFSoI7wIdJpod4PANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-2Vqoq2lAMVKgjvAh0mmh3gEAEYASAAEgLrpfD_BwE&num=1&cid=CAQS0QEABaugfe645CYQ6Oq6sznu0QLTke-3gJBhWAX-fQn28_o7rNPqSd9MFy0bEjedcrGg13bkn5tDlfbQlE6N7dwUGH0muhhYjXNvpD-RiHcKu1mywKdOHe-Bd750kK3VwitXpHsldesiilIbAXuFDrYwIcyWrPBQkvWVAk0E2i3Ig2s1eG9qnYdIBnFGvAVD58MCBx_cxNipIiTPiLtHPv8BktiBzIgPs4D6bE0ONEXGS9DzHINtVpWG69YJUPzjayFEYaqWXHnbYLwgibdbpZpiQhgB&sig=AOD64_3t6Nu5qtrATUoQqh1PloQ7vqc2hA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-2Vqoq2lAMVKgjvAh0mmh3gEAEYASAAEgLrpfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrvSAvVUEaseaCaqQvMcPprT2gA6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE6QFP0CYcl3RP8men8crzwApgYGpjRvRBl_tXSsXVy8omsJTxIGmvce2Uj1Ub5C4nemVwGdL7m4kH0ljkp9gEKDaah1KVuRtqKatPWRDsEHMi6Hc0PUG_vGQX6ZmFhQ3-uDMiJGMMv0CFCLlHWWMosjbcBpTXJCkrh-pBaoNbJicKUUD6YaxYbSco2ABrvwcDzeqsipfhkf-nrdSH7bdt6acgFB_sF0B_GfOsHEzqvZLUfPVgxiBproj_AKnezxIznxk2EasQ66XAH30MWCM5w_1a-drB1KPiBC8hSB19Us5FBRyxNva4--DbDMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJLRlaqKtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIX0laqKtpQDFSoI7wIdJpod4PANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-2Vqoq2lAMVKgjvAh0mmh3gEAEYASAAEgLrpfD_BwE&num=1&cid=CAQS0QEABaugfe645CYQ6Oq6sznu0QLTke-3gJBhWAX-fQn28_o7rNPqSd9MFy0bEjedcrGg13bkn5tDlfbQlE6N7dwUGH0muhhYjXNvpD-RiHcKu1mywKdOHe-Bd750kK3VwitXpHsldesiilIbAXuFDrYwIcyWrPBQkvWVAk0E2i3Ig2s1eG9qnYdIBnFGvAVD58MCBx_cxNipIiTPiLtHPv8BktiBzIgPs4D6bE0ONEXGS9DzHINtVpWG69YJUPzjayFEYaqWXHnbYLwgibdbpZpiQhgB&sig=AOD64_3t6Nu5qtrATUoQqh1PloQ7vqc2hA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-2Vqoq2lAMVKgjvAh0mmh3gEAEYASAAEgLrpfD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CrvSAvVUEaseaCaqQvMcPprT2gA6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE6QFP0CYcl3RP8men8crzwApgYGpjRvRBl_tXSsXVy8omsJTxIGmvce2Uj1Ub5C4nemVwGdL7m4kH0ljkp9gEKDaah1KVuRtqKatPWRDsEHMi6Hc0PUG_vGQX6ZmFhQ3-uDMiJGMMv0CFCLlHWWMosjbcBpTXJCkrh-pBaoNbJicKUUD6YaxYbSco2ABrvwcDzeqsipfhkf-nrdSH7bdt6acgFB_sF0B_GfOsHEzqvZLUfPVgxiBproj_AKnezxIznxk2EasQ66XAH30MWCM5w_1a-drB1KPiBC8hSB19Us5FBRyxNva4--DbDMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJLRlaqKtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIX0laqKtpQDFSoI7wIdJpod4PANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-2Vqoq2lAMVKgjvAh0mmh3gEAEYASAAEgLrpfD_BwE&num=1&cid=CAQS0QEABaugfe645CYQ6Oq6sznu0QLTke-3gJBhWAX-fQn28_o7rNPqSd9MFy0bEjedcrGg13bkn5tDlfbQlE6N7dwUGH0muhhYjXNvpD-RiHcKu1mywKdOHe-Bd750kK3VwitXpHsldesiilIbAXuFDrYwIcyWrPBQkvWVAk0E2i3Ig2s1eG9qnYdIBnFGvAVD58MCBx_cxNipIiTPiLtHPv8BktiBzIgPs4D6bE0ONEXGS9DzHINtVpWG69YJUPzjayFEYaqWXHnbYLwgibdbpZpiQhgB&sig=AOD64_3t6Nu5qtrATUoQqh1PloQ7vqc2hA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-2Vqoq2lAMVKgjvAh0mmh3gEAEYASAAEgLrpfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXrrfCF0pwomPMOVnpz7xSMniJsBtZVJ1uhE-nyGUe1nSthkeFqG2nrFDU5xupFV2eM-3GYtdnSBkxuEOmgqTybRdQGm_u42JUIFAreb-76znV90P9jSCLQf1DdiseoAXhjCt74pk5QHECds4GrebcNyWv4WyK5ZIJWqH8L_oFg6Sa2RKeHAYLj2vWJegZCqxp8BPC7pDFZu09cQ4D-2jvePId8Rf5qUliXLyDwLu1XGp_t9Li0bAp72Iic6QMHy1vOGhOQWzS7j6iWtgnY505GEnCBBROKg5yp2mXRigmwlkhrZlEvhSRc6UyHfdLezzTdh_x-iJM_9Mh4VsTu15bJ-XumkWOpZ0pJ2QA4DIPLIl5A-XtTowrudq7p7Xcy0Qq0_2nvOYvutyDzI7zPVy_92d7tVt43bYpfT2WFPFlJ8k-esy3Ks-ylkbCxGC-UhxBo1v_qnStrnCTVcmhfN-a00WKLWIQCE5oqkl4QpwOw7qX5HqF6ZU_AHIOu4hY8SGh4kR6FdDfdkP-nuRcIOWNJNf9l40PAmEfhIo15ijFdojN0clx5VUzJDyh67kN1Psr8P4hVwP9a8aRKxnbWzp4-v4yGOb16BhEuM_SSxL1iaPfkKQC-7EzZqUO3k8TmxtGP2483CRjDTnzElz1XA5LplOy2-8YELQD_r3WTyBPcDrS5I501NtcnqUZIVmS6riYhYU4HRFHjrfY50pgfxPHIKUbuQ6AEIV11es6TiqBbUXnKbXVwvDWW3iEeFdbgNpLRESEcGQpF4bOMuTezYFDJqPhyJjPyXnuCMocanVjwtnQxHmhZSPqfZ-lmkLFqQHbRk_HKVYgoR8I6QDF2isv8WzGuKp1wmLRxPxzCiaN8n8TUIMXVQXzY30U3Qmjx9AO0JaqratxRfsoTvDNXvFEH-85H-JewspoFu6TVfQ-TO3jbzwz-portG1HjeIYQppYE9E53ohy2xurYnPRdAM1iWX2XBT9q1bSkee3dWiNstGXHY-6BfT2Rt3wAl2AlAIyQ42KYaBlJAGECT5AQBNCT-kkZn2EnjV82U8sdSnLvowUBbfaOFes4ArlqDk-ceRzYiJj2aVvOOU0xsgS9JIHnLRMUYP_tu_3xjAS_muhw0oXXaSplOoJp8WHWKfPQ8ZAA-FQkd6EEO3lFiLCuK9U3p2I1VOv34GC0cG5Cq6s8OU2qQ0UJxbTJKX-Q_9HqIRFEm2bTMd8dttToJapb5JNIY6uME6m4bcojZ-HYREQHlw54yaYGhn8GrE7IuaMEKSMvAGfrtpdKEHCAQEJthegIg4cP5XJsTMXsnSTgvGCgt61RbWmFu0aU2VnBAKrycIaN-IvQbO6sr_YP0Vhl6q2d7o9wNxPDg8owfU1zaWll67pSxdPdWEWcTs30w5mrZ5xZ6t2jlYzrQvtOnpQATDIYbb6NVnON3jEzQIg-wJgxEe21KSMKjjOvXUyhDNGa19ynpn-wfonENveHgZ-1aFzBd2bDoDtoprGAFUfp9Y2iO8JuqIlFxWH_fQeFwGkhwCNTXGHCBaZAnqXixNF07JoWfs64VN_R1kCdJ-6_VaFdYOBPh6JCqqK4Vlow8nSUPGNG8VRcp2GnZNblEyyWJz4bSXpA8prMeG6L7-Op56DkTVOKkI7s2tVIQjg1hjxE2dex8ZxQ5TVqKY6pVzYhmH0Gi1Neld9MPAuC8_cyUUkDyT0Z-v7hJozGFeEOLax5CnJcrlX05bHyQVxAsmNGtP5yckxe-ZeU8P71kvQCW7ZVEFZTALDZsvXghbwNNKmLNFTviUD__6dM1FDTh9BAduCIQt34k_Cn1HoW_cIrE3EhoHgWJpA-fImxHsJa5AIz69D3zVL_GFa2uz6vE-tx-hETYDPenHDKv3EhFPRz9gfIGE2bdyQmBKOCE0spTHnWmBIQfM0mKPUwYhvQgnu1LGKGHzbzHI9vZbiuign-RdqiFDYNbWrky342agF0tzMGNVhOHkIkuN6LiYMKasuCM02cwjKuD_KXKv7gwUW78lCjNiSq9qBayuC9-KTrndSoUrZyTxxh_7oIF1vvaB00oTm2OJ3PDDZf2eq8Bs_SHhcloHqTAj_pl_4SieqBFIZjNkD3PTeBCtNnpLndruI0f-iJ_iyiEH7gex6jLhCVEUpJezWgo5mibVuBTTG70SJaxOrQnXyQWghtVYoLxOLKallH58mTSt2QH4Dlw-J8KHggGrpgvp2Cuq82mQZ-Ju8QFDuuREHwW0xwIf9zbvpKgzpSBt2TxYZrdG9ay7HCCKeWSkVwPmq-AuYEy1HJQv8iUW8nRYrQmJJwt5wmut6E43ftfgSIR2tIS6g3618w_PTvHqTtJLeZoWklSfsu_ujnVNmFKbLn35Fd85SEEoxRYgY5GE4ebfgqulC8orhB7m8Nx9RicG2P9mxvvvuzGIGB&opi=122715837)

A Performance Metrics Domain Agent (PMDA) that wishes to export event records (or trace records) is encouraged to use a metric of type **PM_TYPE_EVENT** to encode a group of event records into a single packed array.

The packed array of event records format is defined in *<pcp/pmapi.h>* and consists of a **pmEventArray** structure, containing a variable number of **pmEventRecord** structures, each of which contains a variable number of **pmEventParameter** structures, which in turn may contain a variable length value for each parameter of each event record.

The routines described here are designed to assist the PMDA developer in building a packed array of event records, and managing all of the memory allocations required to hold each instance of an array of event records in a contiguous buffer. Normal use would be as part of PMDA's **pmdaFetchCallBack** method.

**pmdaEventNewArray** is used to create a new event array. The return value is a small integer that is used as the *idx* parameter to the other routines to identify a specific event array. If needed, a PMDA can create and use multiple event arrays.

To start a new cycle and refill an event array from the beginning, call **pmdaEventResetArray** .

If the PMDA has finished with an event array, **pmdaEventReleaseArray** may be used to release the underlying storage and ''close'' the event array so that subsequent attempts to use *idx* will return **PM_ERR_NOCONTEXT** .

To start a new event record, use **pmdaEventAddRecord** . The timestamp for the event record is given via *tp* and the *flags* parameter may be used to set the control field that determines the type of the event record - *flags* may be the bit-wise ''or'' of one or more of the **PM_EVENT_FLAG_*** values defined in *<pcp/pmapi.h>* (but note that **PM_EVENT_FLAG_MISSED** should not be used in this context).

If event records have been missed, either because the PMDA cannot keep up or because the PMAPI client cannot keep up, then **pmdaEventAddMissedRecord** may be used. *idx* and *tp* have the same meaning as for **pmdaEventAddRecord** and *nmissed* is the number of event records that have been missed at this point in the time-series of event records. **pmdaEventAddMissedRecord** may be called multiple times for a single batch of event records if there are more than one ''missed event record'' episode.

Once an event record has been started by calling **pmdaEventAddRecord** , one or more event parameters may be added using **pmdaEventAddParam** . The *pmid* and *type* parameters decribe the PMID of the parameter and the data type (one of the **PM_TYPE_*** values from *<pcp/pmapi.h>* ) of the value that is passed via *avp* . *type* should one where the size of the value is implied by the *type* or by the length of a string value (for **PM_TYPE_STRING** ) or encoded within *avp->vbp* (for **PM_TYPE_AGGREGATE** ).

Once the packed array has been constructed, **pmdaEventGetAddr** should be used to initialize the **ea_type** and **ea_len** fields at the start of the **pmEventArray** and return the base address of the event array that is assigned to the **vp** field of the **pmAtomValue** structure that the **pmdaFetchCallBack** method should return.

## Example

The following skeletal code shows how these routines might be used.

```
int             sts;
int             myarray;
int             first = 1;
pmEventArray    eap;

if (first) {
   first = 0;
   if ((myarray = pmdaEventNewArray()) < 0) {
      // report error and fail
   }
}

pmdaEventResetArray(myarray);

// loop over all event records to be exported
... {
   struct timeval   stamp;
   int              flags;

  // establish timestamp and set flags to 0 or some combination
   // of PM_EVENT_FLAG_POINT, PM_EVENT_FLAG_START, PM_EVENT_FLAG_ID,
   // etc
   if ((sts = pmdaEventAddRecord(myarray, &stamp, flags)) < 0) {
      // report error and fail
   }

  // loop over all parameters for this event record
   ... {
      pmID          pmid;
      int           type;
      pmAtomValue   atom;

     // construct pmid, type and atom for the parameter and
      // its value
      if ((sts = pmdaEventAddParam(myarray, pmid, type, &atom)) < 0) {
      // report error and fail
      }
   }

  // if some event records were missed (could be at the start
   // of the exported set, or at the end, or in the middle, or
   // a combination of multiple missed record episodes)
   ... {
      int              nmiss;
      struct timeval   stamp;

     if ((sts = pmdaEventAddMissedRecord(myarray, &stamp, nmiss)) < 0) {
      // report error and fail
      }
   }
}

// finish up
eap = pmdaEventGetAddr(myarray);
```

## See Also

**[pmdaeventnewqueue](https://linux.die.net/man/3/pmdaeventnewqueue)** (3), **[pmdaeventnewclient](https://linux.die.net/man/3/pmdaeventnewclient)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3) and **[pmeventflagsstr](https://linux.die.net/man/3/pmeventflagsstr)** (3).
---
title: slapo-unique(5) - Linux man page
source: "https://linux.die.net/man/5/slapo-unique"
---

# slapo-unique(5) - Linux man page

## Name

slapo-unique - Attribute Uniqueness overlay to slapd

## Synopsis

/etc/openldap/slapd.conf

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CokBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNOREluZERVdFpRREZZbFpMUVFkbm9BZWx3GAEiFgjsECDsECgCMAI4AV09Chc_6gECCBko_bqbyvj_____ATD9uptKOAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0MElXa2NQQXQ1SHYyaHdzZDJBdGl3Q0JsbkNyRjZkZkViQ0JRR1VnOENWY2hKN3dwUk1SdVlxeUYtZUpQcml5dlN5MTdWSk1qSTlmWUZfUWpkaGNUS1piWVhjV3phZC1ta0doeW1Hb0VXT3dVU2pmOFdpc3E5VUZyX1g5eE0zc3FiSGR4SUxOY1l3cllOVlFIUU45SnpKZG9BZVdIY2pNTG5nRVBWaFN0bW51RWgzdHBCejhYR2JRVTBLOS1Za0hRMGt1MUNVTmJmWXdKQVlfMDhvMzAmc2FpPUFNZmwtWVR3Y3NCS2d2Q2xleG1YWVNtN0diY3pBRElIaklMams5dHdtZkFHRjlvNmV5OENaQ1JoeFdDaC1xM0YtM0hWclJLUzV4V1VFZHB4cVFYUUhrUWlwbUhCazg4VGVWWVJxZEJ4RC1weG5OY0pyLUFSOWtoY1d4S0pmNlNtcGlhV0gwLUdmeGd0NXctTWlINHRBN0RMQkh5NnNZUGdLTEVvUzZjSF9adVlQNFYwck5VS3hYTVRrZHh6SHhRRU1mNkM1c25EbWtJZk01NXpOanpXQVVWYUdWdVRrVHNrU3JHbkMxZWw2M0dOZGJuOFRILUhIN1NNUFdYMEZqeV9KNHRQbEY3TVFBS0JNUVN2RktsZTFLUkd0Q1BpZEtpc3Y1UFZmSm9wNzl6b0R5a1pUV1pxNTNrOE5UZ1lUM2lEQWp0QzJXVEQyWEtSJnNpZz1DZzBBcktKU3pIR3ZyTEdZaEVnMUVBRSZjaWQ9Q0FRUzBRRUFCYXVnZlZ6dW5NbUFqVnZuS2RCeFptQ2ZPamFCakZDYzhoY2JpMzlENWFLUlpITHpmZGxKUnJVWGswc3pTblI4b0V4NkExczFDMXp2XzRyY3c2RVdxWXJLam1jbnlFdHdNS0NJYk9QQmdoc2lXcVBLYjIyMXV0eFdPSzlPRzkyLUQtTmhJcjQtMUpJWlM2MjFTSVNzNzNFeGFLcWZoVC1XZEJTSS1FdHFCM202cjJEUHpVQi1nNUVwSmVIQUFGOTBuNmVBYzRVd0JJMFlneERhaHBRSHJTd2VzRVhYMUdzMGQxR0FkT290dW1fWXh1aGI4Q1Nwb1pHOXdBZlFPR1Z2d0dNVWxicHlZdHJLMXNtcEgzX1NYQmdCEgAaACABKAAwBDgAGh4KGkNOREluZERVdFpRREZZbFpMUVFkbm9BZWx3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[日本独享5M  
带宽，仅需25元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cd1mtbR0EapDeG4mztdEPnoH6uAmepKr8hgGYu4eh8xP16NW_kQ4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTlAU_QyY3Q4aOD_6FQ4Pgxyig5UNH7xc6RfjbWXzirPgZTtw5vNxJPTfBFDkuj1GrsnumtZfFGlOyYZZCEbJ2DN_v8xvmdeCoOwkV4LRpH8wQ8woc2VLG2ptx6xlU6YZ_F1VMNBc9NVG1UfinOUh2pjJU2e3AnfUFWQBuKsQDX1dmf42eTmyoZNLBeKZB3Hzxtwq2CiJwSKOqu-SKiSupY0ZlkU6-W6m5LHLREj4AdMYR4Foh2DYhlzIwnduRgPHdTfGEaFGQ3iFb-ByN8UeIs14OLHQIkfLNsFBhYl90di2dTRYuULSvABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM_OmdDUtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCKrPndDUtZQDFYlZLQQdnoAel_ANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAl-lAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0Mid0NS1lAMViVktBB2egB6XEAEYASAAEgINwvD_BwE&num=1&cid=CAQS0QEABaugfVzunMmAjVvnKdBxZmCfOjaBjFCc8hcbi39D5aKRZHLzfdlJRrUXk0szSnR8oEx6A1s1C1zv_4rcw6EWqYrKjmcnyEtwMKCIbOPBghsiWqPKb221utxWOK9OG92-D-NhIr4-1JIZS621SISs73ExaKqfhT-WdBSI-EtqB3m6r2DPzUB-g5EpJeHAAF90n6eAc4UwBI0YgxDahpQHrSwesEXX1Gs0d1GAdOotum_Yxuhb8CSpoZG9wAfQOGVvwGMUlbpyYtrK1smpH3_SXBgB&sig=AOD64_1nC5oZRZTxl9twcKgNSqlpACaTOg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI0Mid0NS1lAMViVktBB2egB6XEAEYASAAEgINwvD_BwE)[香港云服务器，仅需19元起，同时还  
有国内，日本多地可选，丰富您的  
业务，拓展您的渠道。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cd1mtbR0EapDeG4mztdEPnoH6uAmepKr8hgGYu4eh8xP16NW_kQ4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTlAU_QyY3Q4aOD_6FQ4Pgxyig5UNH7xc6RfjbWXzirPgZTtw5vNxJPTfBFDkuj1GrsnumtZfFGlOyYZZCEbJ2DN_v8xvmdeCoOwkV4LRpH8wQ8woc2VLG2ptx6xlU6YZ_F1VMNBc9NVG1UfinOUh2pjJU2e3AnfUFWQBuKsQDX1dmf42eTmyoZNLBeKZB3Hzxtwq2CiJwSKOqu-SKiSupY0ZlkU6-W6m5LHLREj4AdMYR4Foh2DYhlzIwnduRgPHdTfGEaFGQ3iFb-ByN8UeIs14OLHQIkfLNsFBhYl90di2dTRYuULSvABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM_OmdDUtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCKrPndDUtZQDFYlZLQQdnoAel_ANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAl-lAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0Mid0NS1lAMViVktBB2egB6XEAEYASAAEgINwvD_BwE&num=1&cid=CAQS0QEABaugfVzunMmAjVvnKdBxZmCfOjaBjFCc8hcbi39D5aKRZHLzfdlJRrUXk0szSnR8oEx6A1s1C1zv_4rcw6EWqYrKjmcnyEtwMKCIbOPBghsiWqPKb221utxWOK9OG92-D-NhIr4-1JIZS621SISs73ExaKqfhT-WdBSI-EtqB3m6r2DPzUB-g5EpJeHAAF90n6eAc4UwBI0YgxDahpQHrSwesEXX1Gs0d1GAdOotum_Yxuhb8CSpoZG9wAfQOGVvwGMUlbpyYtrK1smpH3_SXBgB&sig=AOD64_1nC5oZRZTxl9twcKgNSqlpACaTOg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI0Mid0NS1lAMViVktBB2egB6XEAEYASAAEgINwvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cd1mtbR0EapDeG4mztdEPnoH6uAmepKr8hgGYu4eh8xP16NW_kQ4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTlAU_QyY3Q4aOD_6FQ4Pgxyig5UNH7xc6RfjbWXzirPgZTtw5vNxJPTfBFDkuj1GrsnumtZfFGlOyYZZCEbJ2DN_v8xvmdeCoOwkV4LRpH8wQ8woc2VLG2ptx6xlU6YZ_F1VMNBc9NVG1UfinOUh2pjJU2e3AnfUFWQBuKsQDX1dmf42eTmyoZNLBeKZB3Hzxtwq2CiJwSKOqu-SKiSupY0ZlkU6-W6m5LHLREj4AdMYR4Foh2DYhlzIwnduRgPHdTfGEaFGQ3iFb-ByN8UeIs14OLHQIkfLNsFBhYl90di2dTRYuULSvABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM_OmdDUtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCKrPndDUtZQDFYlZLQQdnoAel_ANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAl-lAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0Mid0NS1lAMViVktBB2egB6XEAEYASAAEgINwvD_BwE&num=1&cid=CAQS0QEABaugfVzunMmAjVvnKdBxZmCfOjaBjFCc8hcbi39D5aKRZHLzfdlJRrUXk0szSnR8oEx6A1s1C1zv_4rcw6EWqYrKjmcnyEtwMKCIbOPBghsiWqPKb221utxWOK9OG92-D-NhIr4-1JIZS621SISs73ExaKqfhT-WdBSI-EtqB3m6r2DPzUB-g5EpJeHAAF90n6eAc4UwBI0YgxDahpQHrSwesEXX1Gs0d1GAdOotum_Yxuhb8CSpoZG9wAfQOGVvwGMUlbpyYtrK1smpH3_SXBgB&sig=AOD64_1nC5oZRZTxl9twcKgNSqlpACaTOg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI0Mid0NS1lAMViVktBB2egB6XEAEYASAAEgINwvD_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cd1mtbR0EapDeG4mztdEPnoH6uAmepKr8hgGYu4eh8xP16NW_kQ4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTlAU_QyY3Q4aOD_6FQ4Pgxyig5UNH7xc6RfjbWXzirPgZTtw5vNxJPTfBFDkuj1GrsnumtZfFGlOyYZZCEbJ2DN_v8xvmdeCoOwkV4LRpH8wQ8woc2VLG2ptx6xlU6YZ_F1VMNBc9NVG1UfinOUh2pjJU2e3AnfUFWQBuKsQDX1dmf42eTmyoZNLBeKZB3Hzxtwq2CiJwSKOqu-SKiSupY0ZlkU6-W6m5LHLREj4AdMYR4Foh2DYhlzIwnduRgPHdTfGEaFGQ3iFb-ByN8UeIs14OLHQIkfLNsFBhYl90di2dTRYuULSvABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM_OmdDUtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCKrPndDUtZQDFYlZLQQdnoAel_ANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAl-lAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0Mid0NS1lAMViVktBB2egB6XEAEYASAAEgINwvD_BwE&num=1&cid=CAQS0QEABaugfVzunMmAjVvnKdBxZmCfOjaBjFCc8hcbi39D5aKRZHLzfdlJRrUXk0szSnR8oEx6A1s1C1zv_4rcw6EWqYrKjmcnyEtwMKCIbOPBghsiWqPKb221utxWOK9OG92-D-NhIr4-1JIZS621SISs73ExaKqfhT-WdBSI-EtqB3m6r2DPzUB-g5EpJeHAAF90n6eAc4UwBI0YgxDahpQHrSwesEXX1Gs0d1GAdOotum_Yxuhb8CSpoZG9wAfQOGVvwGMUlbpyYtrK1smpH3_SXBgB&sig=AOD64_1nC5oZRZTxl9twcKgNSqlpACaTOg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI0Mid0NS1lAMViVktBB2egB6XEAEYASAAEgINwvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWni33QRR6XdoNpYhSTB77mByLAkLeOHjQ-YSqi_DLklTMOuB-3Sw2oNWm-_Vm0XeZdWoqxq71w_bWBEkp2eqbObYn5Y5mZ9xxPjS0OykDA8yHZx-vmlSr2tpK3W6v4kJHywY-tBT414WTG7Sd2II2jniayx0_fxz55dU2mNXcMONquBzcfMbSg79mah9yR-fg13FdOlDL4NEsGYF9pElFgpNoKUMTAycjt-knh1bCylZd1N0gzy1XzTAl7B9QDhsZZTSZUtybJ0yav3RgiY5WFEKsgyjed7dTPU2lZD5ZjNK36sBSTJ9egImkbEy1F6koPorxTd0iWQW-J8Yr0DMgcbdjSwxZ-genmkt-MtqIt0L-vsVjmtpm6c_TqKN9pCFd15F7rfemcCelfixnY0oaTpfcAuGWLDeQtEC122BoZHkwk4S4TXx_8W-i1WLGlQQpFLoTi1V9mq8MY5c2Fw9BrNRMN0UIDwQicmFp9cT3FLJae61zk_CuZFAvazCj50GL2AwX5cJ8TLxnpBXNXsxItaleRAuBGMGAk4GQRcg3sxj7QbyEgLXcoZtmP9UXei_7giQPdJWQrC6XPdRPdsrr-VFCUY_R1mVA4qKItix4prEADTKWg8vaUXqV51fCagIY1P3GgbNUGBAPBHkd_aSqcQf8qzjwlRPa0Dy2Yrm-3tDhnx-mYsAOnNtiLFSOS96z-YkomtVw0MzyuBi6HpKPxeC_1Kq_xaRMSArsAfyWuwRMW16aRltrA7cNeru-fz_qlxmU0rRqNMF_bsWIuSbsgl57nDIit_37mZXW1VW57iSoVSU8KxxO4HLYoSZq3HR_3_ByNwumEtBDuFtTbo3ckiarNK9VGm0QHXHNRzyLuU3n_2cdWiBP9T4Fxuc1qC3pfjm3Q-p74cB8i0qEP7PfA6q1VJzzm1uw8hvvNuBGN3puSs_EkIUAcZY5G315MfWkSbpgDxkpj3tr0WD2Xz9bcqJIIu-BDIcTWLLgOwtBFjqApxzzKnnEVahXGFXpSLOfwmpYjz_RGs1KGClFZWJvD_n98k1TVdrVjRKMjsfGKcMFkDQeZHi_dwl53FEfxm30PlSjYqxou3D3tdj2LzTZMK7ws747k7ciJdmsR5v2OZ9jR-ltiaUx0A4gx9Q-B91pzzLmXeAuHortLgRH7FNAZhxMPLdQWOhH-ynNi0KJjv5FyDO3fHaSQUW0ViNPxUkobKkubN0RDqFAxD5SEN4s2gtmCsaOk-PyXGKgXU0A5AMYzGL2VNcrQtLC10NXQ_VEAucqroZ0qBpmVk_o2o-AIlngeiGqLqjl0OOl0YWEBsV61idSxRFIiiCTvhy6xGHa3DOXJCwVrGwweF55dkgrVnzTPyQxnLRfVCGqoUKfT77ssNTuKOoj3_rS30-tzVbjvHj8WgAiWz3RsSubmvBEO0BQL_lelQUdC7uDTU-eLnHGNTWtNS5SEb3mfRqteWzWRr0XMV02UewJwoWEgU0VN2kcRA1HJCTgHsiKG2ZB6mWKx4RXNyqo1u14bkf7jhYp6wrvR4B-93wy1KViaS2P13rQe0w9qmfbwTvVQAF3bjASkqiuUBnqjgnw0SfczEX0Af-4nDFz1VPT8fuPc7inVJF_evS6O4i4KK0yFE5t7JagWeMFD1gQIIBD5UAwsBdsfq58AM1RFbFDmZC371s4ggAnqCZzcROflO7jt0eiDGMw5jgBWbHWjVBgpLyCU1e8s8V44HW7DcV86e2oZAgLH5uWXAVSuHrl9l8dvdoZCGjQgAGJLRoXdFBqNVGuxQUDSmrda8mYjQMDJ2MeaXzqyAdlkC8FusfjDBucnc1Q0lOY9_hdlS5Z4-hHTh92zTbbdkJBqK5_G6xwdsvOFRIEH0xEM1_V4Zmpi005PwD_oyafkMrUsfGo66IacpluNIR6gnh31hI3Wxmo-_K_McULWrjT8rwV5fjIyPdeyBwXebk_DqMzUH2pP6H2VitPsdjr7k5q2tPm0x8PX_pqNKgxjgL7yxlc7tY74HDZdAjCbH-K4w7yqxIspRUdxBfcI-Nq2nKmRnL2TEde82JtzH6Y0EZ6gLiEBTIJQznXlX4K9wNUEMeTQwCm6CzqBSlw-n2v7-7oRpWb7g0mlPghScGJ0VK5V1OcNFpGp8H5A9n642znFMh0M0iAZ4FMtKNhmeTBqKKJ7pKaJg64zHpuJjWj4nza79bx7suXn7rHV4faKWC1vig4c57EF-cV8w-SM5CIGxNssIw3dHCnlETRkfrZ1CnOyJUCg1GfuAlZjZiDE7D7hHLRRHfJx4sFalV4-5nxmcX_V8hnryUcWSVCF3vTvaWom0rpqMIagf-2fNW7LRLGLfu--DpdqVsJhbuWU3t8uJIK5O6LUTTXRRTnnd2jcWInfkgzwWI1hh3lnICR7rbj9atAdYVpb9WU&opi=122715837)

The Attribute Uniqueness overlay can be used with a backend database such as **[slapd-bdb](https://linux.die.net/man/5/slapd-bdb)** (5) to enforce the uniqueness of some or all attributes within a scope. This subtree defaults to all objects within the subtree of the database for which the Uniqueness overlay is configured.

Uniqueness is enforced by searching the subtree to ensure that the values of all attributes presented with an **add** , **modify** or **modrdn** operation are unique within the scope. For example, if uniqueness were enforced for the **uid** attribute, the subtree would be searched for any other records which also have a **uid** attribute containing the same value. If any are found, the request is rejected.

The search is performed using the rootdn of the database, to avoid issues with ACLs preventing the overlay from seeing all of the relevant data. As such, the database must have a rootdn configured.

## Configuration

These **slapd.conf** options apply to the Attribute Uniqueness overlay. They should appear after the **overlay** directive.

**unique_uri <[strict ][ignore ]URI[URI...]...>**
: 
  Configure the base, attributes, scope, and filter for uniqueness checking. Multiple URIs may be specified within a domain, allowing complex selections of objects. Multiple **unique_uri** statements or **olcUniqueURI** attributes will create independent domains, each with their own independent lists of URIs and ignore/strict settings.
  
  Keywords **strict** and **ignore** have to be enclosed in quotes (") together with the URI.
  
  The LDAP URI syntax is a subset of **RFC-4516,** and takes the form:
  
  ldap:///[base dn]?[attributes...]?scope[?filter]
  
  The **base dn** defaults to that of the back-end database. Specified base dns must be within the subtree of the back-end database.
  
  If no **attributes** are specified, the URI applies to all non-operational attributes.
  
  The **scope** component is effectively mandatory, because LDAP URIs default to **base** scope, which is not valid for uniqueness, because groups of one object are always unique. Scopes of **sub** (for subtree) and **one** for one-level are valid.
  
  The **filter** component causes the domain to apply uniqueness constraints only to matching objects. e.g. **ldap:///?cn?sub?(sn=e*)** would require unique **cn** attributes for all objects in the subtree of the back-end database whose **sn** starts with an e.
  
  It is possible to assert uniqueness upon all non-operational attributes except those listed by prepending the keyword **ignore** If not configured, all non-operational (e.g., system) attributes must be unique. Note that the **attributes** list of an **ignore** URI should generally contain the **objectClass** , **dc** , **ou** and **o** attributes, as these will generally not be unique, nor are they operational attributes.
  
  It is possible to set strict checking for the uniqueness domain by prepending the keyword **strict.** By default, uniqueness is not enforced for null values. Enabling **strict** mode extends the concept of uniqueness to include null values, such that only one attribute within a subtree will be allowed to have a null value. Strictness applies to all URIs within a uniqueness domain, but some domains may be strict while others are not.

It is not possible to set both URIs and legacy slapo-unique configuration parameters simultaneously. In general, the legacy configuration options control pieces of a single unfiltered subtree domain.
**unique_base <basedn>**
: This legacy configuration parameter should be converted to the **base dn** component of the above **unique_uri** style of parameter.

**unique_ignore <attribute...>**
: This legacy configuration parameter should be converted to a **unique_uri** parameter with **ignore** keyword as described above.

**unique_attributes <attribute...>**
: This legacy configuration parameter should be converted to a **unique_uri** parameter, as described above.

**unique_strict <attribute...>**
: This legacy configuration parameter should be converted to a **strict** keyword prepended to a **unique_uri** parameter, as described above.

## Caveats

**unique_uri** cannot be used with the old-style of configuration, and vice versa. **unique_uri** can implement everything the older system can do, however.

Typical attributes for the **ignore ldap:///...** URIs are intentionally not hardcoded into the overlay to allow for maximum flexibility in meeting site-specific requirements.

Replication and operations with **manageDsaIt** control are allowed to bypass this enforcement. It is therefore important that all servers accepting writes have this overlay configured in order to maintain uniqueness in a replicated DIT.

## Files

/etc/openldap/slapd.conf

: default slapd configuration file

## See Also

**[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5), **[slapd-config](https://linux.die.net/man/5/slapd-config)** (5).

## Referenced By

**[slapd.overlays](https://linux.die.net/man/5/slapd.overlays)** (5)
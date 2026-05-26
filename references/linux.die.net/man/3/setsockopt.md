---
title: "setsockopt(3): set socket options - Linux man page"
source: "https://linux.die.net/man/3/setsockopt"
---

# setsockopt(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

setsockopt - set the socket options

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLNnU5c19NdFpRREZiRTBSQWdkQ3R3Ukt3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiimYy5-f____8BMKKZjLkBOAFAAUgAUAES5QcK1gdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1V2NJSjhIZDlJTkp6MTVyTHlLRnZzU3dhZTUwaXpkQ3RyRlpNenl1RUhjOHkzTS1GTXEtTndrM3dlZW9rYzkzM2h1Z2tZQkVyTUVQTUFNNXNGWFhNMFhDaTFFVGwzd2JiQVVXakdKTDlDaF9ZbnhQaUUwNTNlb3M5bl96dGM2TnFsWmxBZnFXYVRiYk8ySFFwb0RCYWoyMHFIcWVuQjIzcm9LS0tUVXc5Q2E2SFdaS19ISUNXaWFMYW5GODAwNi1IeW8zRzJvZFo1ZHlDdVFHbmhGbkkmc2FpPUFNZmwtWVM4VWg5ZzFKYXRkdkRXUTBZdGxtbkYzc3NObFhLXzl1ZlM3R3NBcHFKREN6d2wyTnFpcUJKSU0wdDBmTzZ4bzUyb1M5Q1F6VEVOYV9XT0FPMTRQQl96T0dWUEI5TzIzYVV1M2FLanRMMkdnekxZcFkxM0RKSHZseERFbEYwUWJ3UWxHbEJSZVpDSlRLOFlpT3hhWkRRUkVRQ0kxc2ZUN3hOeHhPLUJnYmNGSloyY2lhemI0SlhHZDVobzZXaDJVU3RkcHNkZTNRUmxPd3BRWkRRU1V1Y0cwRUVNX0ZlVjRPaDRyOTRfQmRibkZlYTZ5NkhQSEhvNFJ3NGtTNmtYT3NxTzZPODZnNE5fMGxyQWQ5RW1fNVhGek84WFh6Rk5nOW4zaWUxcnR4T1pPbGUyaUVMWXl6dTZlTU5ocl9oaDBhZzFrZWhhV2dta0llcmlRSzc3VXVSUmdMM0RaQXJBJnNpZz1DZzBBcktKU3pDQTVoRXhURncyd0VBRSZjaWQ9Q0FRUzR3RUFCYXVnZlhxTjYwbFcxQzZGVDFxZnJwaVB2Rmo5Y3RtYkxwVC1tX0hhRExJWGM5elphSF8tNUUtQ2VFcW1XS1g0clBFRFNST1RSUkt0dnBOMTdsR2pzTG9PLW1BMjJYV3JTTnpIUWxCQ3BNSVRDcFJsY0t5eVRxZmVnXzRmbjUxaFlNeTlnbDNmcmRFaHo1RllRS0ZJck00V0FWaHVYYU00bUFySVJlTl9IaDdxcHhxWnpSZU9vSWFHTVdCRDVGNi1LYVBKM2FQRnhtLUw2dUFFODJRSVpGRDQ4RXFQdDFNRVVlR0RmbEh5Y2NjUFJkZ2ppLXl6NzRhbEtPYno0ZlFOMFRZdF80Uy0wU2R6VVB4Q1hVY1BHLXh4MVRqM1JkdzJlOC1CS0lKYTRwWE1zaGdCEgAaACABKAAwBDgAGh4KGkNLNnU5c19NdFpRREZiRTBSQWdkQ3R3Ukt3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="en" data-creative-load-listener="">[Contact Us  
For A Quote](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C4cadCRUEau6FFLHpkPIPirjH2AKUgqjheMDV36vMFZro0uCyARABIIeJ9QFgncHegdgFoAH8z_68A8gBAagDAcgDywSqBOwBT9B3xztMw8Ka2CSzSZGKVZbIG7sowrbkiyi50njHDD_sk9ZptNFWDvmRINb7tkFRnhSl38Zn_xyUfpmZX6TJG0y8OYlwPSOp-AdMFdc52DxAqcOtlQce7IgoHf1aWVWi9kDXIYheH4Zejtsh3j_JDtzRKcwvv7v7frzYHuOBTZ60Gt__eVjjsgL6-cncp8sIx5-U8nWEWQqy3OOtg1rqzV5Je3PGAMI0oeLbHaReAltPQ3V-UTmxXgJfbrISwVzt0olk38MXY9D0DxuNDatJQqh3nNMJCYirK6SrUEoPzauUsNFoaMQvZ8q_Ij3ABO35k6v2AogFvOGZngGAB-yvgUOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WK2S9s_MtZQDsQnYJr45uTVpt4AKAZgLAcgLAaoNAkNOyA0B6g0TCOez9s_MtZQDFbE0RAgdCtwRK_ANAogOCdgTDNAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAC8bBBBEgoxODYyNzc5NjQyGAGyGAkSAr5QGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrq72z8y1lAMVsTRECB0K3BErEAEYASAAEgItnPD_BwE&num=1&cid=CAQS4wEABaugfXqN60lW1C6FT1qfrpiPvFj9ctmbLpT-m_HaDLIXc9zZaH_-5E-CeEqmWKX4rPEDSROTRRKtvpN17lGjsLoO-mA22XWrSNzHQlBCpMITCpRlcKyyTqfeg_4fn51hYMy9gl3frdEhz5FYQKFIrM4WAVhuXaM4mArIReN_Hh7qpxqZzReOoIaGMWBD5F6-KaPJ3aPFxm-L6uAE82QIZFD48EqPt1MEUeGDflHycccPRdgji-yz74alKObz4fQN0TYt_4S-0SdzUPxCXUcPG-xx1Tj3Rdw2e8-BKIJa4pXMshgB&sig=AOD64_1GNQZzSbqw-wu7YtdISzmb58dDZA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.spellmanhv.com/en/high-voltage-power-supplies%3Fgad_source%3D5%26gad_campaignid%3D331772092%26gclid%3DEAIaIQobChMIrq72z8y1lAMVsTRECB0K3BErEAEYASAAEgItnPD_BwE)[Spellman High Voltage Powering  
Progress in Health, Safety, and  
Quality of Life](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C4cadCRUEau6FFLHpkPIPirjH2AKUgqjheMDV36vMFZro0uCyARABIIeJ9QFgncHegdgFoAH8z_68A8gBAagDAcgDywSqBOwBT9B3xztMw8Ka2CSzSZGKVZbIG7sowrbkiyi50njHDD_sk9ZptNFWDvmRINb7tkFRnhSl38Zn_xyUfpmZX6TJG0y8OYlwPSOp-AdMFdc52DxAqcOtlQce7IgoHf1aWVWi9kDXIYheH4Zejtsh3j_JDtzRKcwvv7v7frzYHuOBTZ60Gt__eVjjsgL6-cncp8sIx5-U8nWEWQqy3OOtg1rqzV5Je3PGAMI0oeLbHaReAltPQ3V-UTmxXgJfbrISwVzt0olk38MXY9D0DxuNDatJQqh3nNMJCYirK6SrUEoPzauUsNFoaMQvZ8q_Ij3ABO35k6v2AogFvOGZngGAB-yvgUOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WK2S9s_MtZQDsQnYJr45uTVpt4AKAZgLAcgLAaoNAkNOyA0B6g0TCOez9s_MtZQDFbE0RAgdCtwRK_ANAogOCdgTDNAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAC8bBBBEgoxODYyNzc5NjQyGAGyGAkSAr5QGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrq72z8y1lAMVsTRECB0K3BErEAEYASAAEgItnPD_BwE&num=1&cid=CAQS4wEABaugfXqN60lW1C6FT1qfrpiPvFj9ctmbLpT-m_HaDLIXc9zZaH_-5E-CeEqmWKX4rPEDSROTRRKtvpN17lGjsLoO-mA22XWrSNzHQlBCpMITCpRlcKyyTqfeg_4fn51hYMy9gl3frdEhz5FYQKFIrM4WAVhuXaM4mArIReN_Hh7qpxqZzReOoIaGMWBD5F6-KaPJ3aPFxm-L6uAE82QIZFD48EqPt1MEUeGDflHycccPRdgji-yz74alKObz4fQN0TYt_4S-0SdzUPxCXUcPG-xx1Tj3Rdw2e8-BKIJa4pXMshgB&sig=AOD64_1GNQZzSbqw-wu7YtdISzmb58dDZA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.spellmanhv.com/en/high-voltage-power-supplies%3Fgad_source%3D5%26gad_campaignid%3D331772092%26gclid%3DEAIaIQobChMIrq72z8y1lAMVsTRECB0K3BErEAEYASAAEgItnPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C4cadCRUEau6FFLHpkPIPirjH2AKUgqjheMDV36vMFZro0uCyARABIIeJ9QFgncHegdgFoAH8z_68A8gBAagDAcgDywSqBOwBT9B3xztMw8Ka2CSzSZGKVZbIG7sowrbkiyi50njHDD_sk9ZptNFWDvmRINb7tkFRnhSl38Zn_xyUfpmZX6TJG0y8OYlwPSOp-AdMFdc52DxAqcOtlQce7IgoHf1aWVWi9kDXIYheH4Zejtsh3j_JDtzRKcwvv7v7frzYHuOBTZ60Gt__eVjjsgL6-cncp8sIx5-U8nWEWQqy3OOtg1rqzV5Je3PGAMI0oeLbHaReAltPQ3V-UTmxXgJfbrISwVzt0olk38MXY9D0DxuNDatJQqh3nNMJCYirK6SrUEoPzauUsNFoaMQvZ8q_Ij3ABO35k6v2AogFvOGZngGAB-yvgUOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WK2S9s_MtZQDsQnYJr45uTVpt4AKAZgLAcgLAaoNAkNOyA0B6g0TCOez9s_MtZQDFbE0RAgdCtwRK_ANAogOCdgTDNAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAC8bBBBEgoxODYyNzc5NjQyGAGyGAkSAr5QGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrq72z8y1lAMVsTRECB0K3BErEAEYASAAEgItnPD_BwE&num=1&cid=CAQS4wEABaugfXqN60lW1C6FT1qfrpiPvFj9ctmbLpT-m_HaDLIXc9zZaH_-5E-CeEqmWKX4rPEDSROTRRKtvpN17lGjsLoO-mA22XWrSNzHQlBCpMITCpRlcKyyTqfeg_4fn51hYMy9gl3frdEhz5FYQKFIrM4WAVhuXaM4mArIReN_Hh7qpxqZzReOoIaGMWBD5F6-KaPJ3aPFxm-L6uAE82QIZFD48EqPt1MEUeGDflHycccPRdgji-yz74alKObz4fQN0TYt_4S-0SdzUPxCXUcPG-xx1Tj3Rdw2e8-BKIJa4pXMshgB&sig=AOD64_1GNQZzSbqw-wu7YtdISzmb58dDZA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.spellmanhv.com/en/high-voltage-power-supplies%3Fgad_source%3D5%26gad_campaignid%3D331772092%26gclid%3DEAIaIQobChMIrq72z8y1lAMVsTRECB0K3BErEAEYASAAEgItnPD_BwE)[spellmanhv.com](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C4cadCRUEau6FFLHpkPIPirjH2AKUgqjheMDV36vMFZro0uCyARABIIeJ9QFgncHegdgFoAH8z_68A8gBAagDAcgDywSqBOwBT9B3xztMw8Ka2CSzSZGKVZbIG7sowrbkiyi50njHDD_sk9ZptNFWDvmRINb7tkFRnhSl38Zn_xyUfpmZX6TJG0y8OYlwPSOp-AdMFdc52DxAqcOtlQce7IgoHf1aWVWi9kDXIYheH4Zejtsh3j_JDtzRKcwvv7v7frzYHuOBTZ60Gt__eVjjsgL6-cncp8sIx5-U8nWEWQqy3OOtg1rqzV5Je3PGAMI0oeLbHaReAltPQ3V-UTmxXgJfbrISwVzt0olk38MXY9D0DxuNDatJQqh3nNMJCYirK6SrUEoPzauUsNFoaMQvZ8q_Ij3ABO35k6v2AogFvOGZngGAB-yvgUOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WK2S9s_MtZQDsQnYJr45uTVpt4AKAZgLAcgLAaoNAkNOyA0B6g0TCOez9s_MtZQDFbE0RAgdCtwRK_ANAogOCdgTDNAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAC8bBBBEgoxODYyNzc5NjQyGAGyGAkSAr5QGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrq72z8y1lAMVsTRECB0K3BErEAEYASAAEgItnPD_BwE&num=1&cid=CAQS4wEABaugfXqN60lW1C6FT1qfrpiPvFj9ctmbLpT-m_HaDLIXc9zZaH_-5E-CeEqmWKX4rPEDSROTRRKtvpN17lGjsLoO-mA22XWrSNzHQlBCpMITCpRlcKyyTqfeg_4fn51hYMy9gl3frdEhz5FYQKFIrM4WAVhuXaM4mArIReN_Hh7qpxqZzReOoIaGMWBD5F6-KaPJ3aPFxm-L6uAE82QIZFD48EqPt1MEUeGDflHycccPRdgji-yz74alKObz4fQN0TYt_4S-0SdzUPxCXUcPG-xx1Tj3Rdw2e8-BKIJa4pXMshgB&sig=AOD64_1GNQZzSbqw-wu7YtdISzmb58dDZA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.spellmanhv.com/en/high-voltage-power-supplies%3Fgad_source%3D5%26gad_campaignid%3D331772092%26gclid%3DEAIaIQobChMIrq72z8y1lAMVsTRECB0K3BErEAEYASAAEgItnPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUqpdvZhrN6XE1XkqOFS6_xwJusabQ91115JijSntBQpGGroy5u44R2NkK3K2Vxwcqb0HJrzBEo025rnE2Eht_gdbYiWMR1jKxg5UZ7E26B6AVw9tSmhkDwrWtSnyCvNxN383lGAHg6MIColHU_vv055WhcvGgSFxRshhbBQwE9NUCl_kxTeuXWWClotfahqzN_Yp4g4suCTF_xXWZ7dqN-dsWe9yva7bl126eFqDQVBEBLZ6m_Mw6LbkRAavnMzorIQlc3V2Y25Mx2VU2IuGFLHtb6Co_fSLG_v9jT-nZFDMZDIPmwkWhB0NaMrHCYidKrIqP0bDhQHTas28xpx7NrfS9Ag3LeidL05UcqENX5ADiBZKqT1mJAmB6QJJ5STwNHhPa73KYFZ-Lfxh9SWgJEEDEK-QEqetnYFFa5-A8fqe-2yD2FsP1LYGiJ7UfbattOL_JO_WLYcgypJrDrpmcOBJgGSwddBqzXqysWVdFQ5aLKecpsnlkoABnFBe7OZ0JAP4xu2UZDdXDY1wVJfsxf-gmqqWfPCtehkag1a4YKh-fGF8_6JnejeKtj0jc4Q-DqPQ47Icp18hVTtveJAguYPd-9XiSsaKecTKpwyTAONSl4CaIbCc-Q50L4NYhLO-4NX-FewXeSVl3Lvl_EQW4kD48XQB2JaDeSoFhqYHwjW--_G4bJOQOr7nH7FTwX1zMjCehBetFc6GtVKYWF0SnKqKrxvCGRYoFY3NR2F27FnggSAD5bw4n6X6VrxBtxVVDcMZPk0evh1gSgu6GyyBmrY8HX3IK9dIfHfXlwZdLeg-s0a6LJICABPWuIl0vWB7fNmgane3R3tUrUQJMDnUFMUT6J63GaIkjXiyGlPegT8Dzjc9mu52jAgml_tfVJ7j71z2FmAKRZLPWNgYj1OLQs4ZNPatm0VrHbDlWtTwxuCOhwlAV8N7fql9I2A-gq09DUcEEBzWAmBNjAilWadnJS2vo1OvJ7jGjMtuMxgDZc4fAVwCzthTFF_dHjd21nS7EikkxpCMKVakWM25GNu2FU3J6mCVL_rn42VMeyNLEUCfhGiudMDTB3bPaR8_ThWAaccz3Mu1tg_zkvgd2OjtjgW33UtTC6z2CLS57ckNPwklv8_8CRD3HUzk1jnT9BDLkzfPcaKMpIUFtDA73wpsLTaCmjoitwDbilr1rabs4UkPyEgmQZsB1uCZ0IiMI2wBLD5K-FPcHf2GxK06PjZXukwKOso8HI_yLdc18DpRT2HDTXrZj8tX9i7J1p1GPMQvqj5MD2fw31H84bqxWSeBwSv8NSQrZy4vYeHqJEQ7Nu0yI1UWTStAKIbx9RtoYGjaCkK8ZQmZgUiDRs9blApaHtOayygEpFlSxehR98R1_NAV66ShlQErQ8Zw4kGJR5mcVmZw8qqFYemwY9zJshwuBLzrqWhX8KaQgyR4qURpBHWGj_7tlianqjMeQgyWgDQUJMnW91tyQAur5hFrYvhgcpVyGhEeaxX3_ftL0NXyKi5-CUpK7A6E0zxKorTusZPfGe8XmSajryGbGzC2sAriZ6IVWuEsQh7iRDiCVvqhNhBuomLsveoHjMuktYuItEMLGlBRv_BJFKFsmJf4CkvJ09Rla3ZFSO_-OdhBI49rpyNr3S2-yFzVjGWyXAU3UXmPe2qP499kpffb6-ctuLDoi2LTC-fXR9t3GjWGE1pJt7ICiMFbHfw4CaMItAvMZ_sTYb61SqmV5ePzZqsy66TvQySuud-qfFVzgUBOZJxsjW-WknvMThdpnequVcavAnzDYfJNw775FuomSvXRietOUiMOCZaAEwzCVcJe39YObdca9SBkToWiQpgf6neKuwIyx4D3tf87E6qJgBMqViVFflbs8JcpyqnhYPrXLbsVvoSqikK9C13j-uDa9FjPbjNmxNHvLy41pbjnQvqa5sEa6tsGuyVcdKIygCkhnZMNfqd5L2Ey7MP_ytuVOrPrktdU7gINnu9qiP86aaqUo0sUVYekSseU4Bar8Dky1u4GKmQkBSvOmgwt94fJrlNcvPumisxr0bpcKdlMF44Y6Ix4HevKyhXNDNBzq4j3YCFOrS5gJ-5CHbpOPTxlNE0x-8D1EhrnCt0gbbGfhWeeIrRgr_ybsvac8sRCUQpdDeJl_sK4KwICzcD5wGpekl_fS89xyl0poIheKmb7znZHghIbXnNOLxl3hcghmNIPOcTGYhMJ95XWjTB_hc2siym60c_Y2cF2F7MA4oP_pWkNhm1_405A8qMqp1eTPRn2APtlDTCTAid26uDKk7t_Z3nv3dko_UIkwY3YffsE64wj-r_cpp8f8xt_m8OKqoPeJui6_X6izMjpIDGoV0-Y2H8Mn7zCscgwN8OiJ8zG0AD0Foh4KznlR40jHFQIYHm248xDIbKwz78GYDo9QnvB2inGIqb0RdYomRbdLDCYve_d5Cogshe6GmABSWpKz3GtdTKkskTNkhVavwlKGsH0J25z9AVWWhTuJS1DScAraIm2A2cEF7luWta489Qdn5ayt_mW5oPldr513g9nGoQKdpGGloT2nLRPi9K6vV7qrR_NwYA_DNxjC19XHoFbFA-y-q28hUlBJw4Atk8z_2uQyKfolBxUVZPI2QDXDppO6oD4z2nMANBENOBMK_6Udcd3GUuSjHxpqNVrvp5240UGxdsojIcrd2pZC7dSQBO0RzySNmHTnWlM_iZeMI0dw_e14bd0nxT9tq7Q0xgKIymAaYkN5aHperrnHIbdhXVq1vvSDWzCrUQ6y3TVrW5vdj9kCSshgcfNg&opi=122715837)

**#include <[sys/socket.h](https://linux.die.net/include/sys/socket.h)>  
**

int setsockopt(int *socket* **, int** *level* **, int** *option_name* **,  
** const void * *option_value* **, socklen_t** *option_len* **);  
**

## Description

The *setsockopt* () function shall set the option specified by the *option_name* argument, at the protocol level specified by the *level* argument, to the value pointed to by the *option_value* argument for the socket associated with the file descriptor specified by the *socket* argument.

The *level* argument specifies the protocol level at which the option resides. To set options at the socket level, specify the *level* argument as SOL_SOCKET. To set options at other levels, supply the appropriate *level* identifier for the protocol controlling the option. For example, to indicate that an option is interpreted by the TCP (Transport Control Protocol), set *level* to IPPROTO_TCP as defined in the *<[netinet/in.h](https://linux.die.net/include/netinet/in.h)>* header.

The *option_name* argument specifies a single option to set. The *option_name* argument and any specified options are passed uninterpreted to the appropriate protocol module for interpretations. The *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>* header defines the socket-level options. The options are as follows:

SO_DEBUG
: Turns on recording of debugging information. This option enables or disables debugging in the underlying protocol modules. This option takes an **int** value. This is a Boolean option.

SO_BROADCAST
: Permits sending of broadcast messages, if this is supported by the protocol. This option takes an **int** value. This is a Boolean option.

SO_REUSEADDR
: Specifies that the rules used in validating addresses supplied to *bind* () should allow reuse of local addresses, if this is supported by the protocol. This option takes an **int** value. This is a Boolean option.

SO_KEEPALIVE
: Keeps connections active by enabling the periodic transmission of messages, if this is supported by the protocol. This option takes an **int** value.

If the connected socket fails to respond to these messages, the connection is broken and threads writing to that socket are notified with a SIGPIPE signal. This is a Boolean option.

SO_LINGER
: Lingers on a *close* () if data is present. This option controls the action taken when unsent messages queue on a socket and *close* () is performed. If SO_LINGER is set, the system shall block the process during *close* () until it can transmit the data or until the time expires. If SO_LINGER is not specified, and *close* () is issued, the system handles the call in a way that allows the process to continue as quickly as possible. This option takes a **linger** structure, as defined in the *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>* header, to specify the state of the option and linger interval.

SO_OOBINLINE
: Leaves received out-of-band data (data marked urgent) inline. This option takes an **int** value. This is a Boolean option.

SO_SNDBUF
: Sets send buffer size. This option takes an **int** value.

SO_RCVBUF
: Sets receive buffer size. This option takes an **int** value.

SO_DONTROUTE
: Requests that outgoing messages bypass the standard routing facilities. The destination shall be on a directly-connected network, and messages are directed to the appropriate network interface according to the destination address. The effect, if any, of this option depends on what protocol is in use. This option takes an **int** value. This is a Boolean option.

SO_RCVLOWAT
: Sets the minimum number of bytes to process for socket input operations. The default value for SO_RCVLOWAT is 1. If SO_RCVLOWAT is set to a larger value, blocking receive calls normally wait until they have received the smaller of the low water mark value or the requested amount. (They may return less than the low water mark if an error occurs, a signal is caught, or the type of data next in the receive queue is different from that returned; for example, out-of-band data.) This option takes an **int** value. Note that not all implementations allow this option to be set.

SO_RCVTIMEO
: Sets the timeout value that specifies the maximum amount of time an input function waits until it completes. It accepts a **timeval** structure with the number of seconds and microseconds specifying the limit on how long to wait for an input operation to complete. If a receive operation has blocked for this much time without receiving additional data, it shall return with a partial count or *errno* set to [EAGAIN] or [EWOULDBLOCK] if no data is received. The default for this option is zero, which indicates that a receive operation shall not time out. This option takes a **timeval** structure. Note that not all implementations allow this option to be set.

SO_SNDLOWAT
: Sets the minimum number of bytes to process for socket output operations. Non-blocking output operations shall process no data if flow control does not allow the smaller of the send low water mark value or the entire request to be processed. This option takes an **int** value. Note that not all implementations allow this option to be set.

SO_SNDTIMEO
: Sets the timeout value specifying the amount of time that an output function blocks because flow control prevents data from being sent. If a send operation has blocked for this time, it shall return with a partial count or with *errno* set to [EAGAIN] or [EWOULDBLOCK] if no data is sent. The default for this option is zero, which indicates that a send operation shall not time out. This option stores a **timeval** structure. Note that not all implementations allow this option to be set.

For Boolean options, 0 indicates that the option is disabled and 1 indicates that the option is enabled.

Options at other protocol levels vary in format and name.

## Return Value

Upon successful completion, *setsockopt* () shall return 0. Otherwise, -1 shall be returned and *errno* set to indicate the error.

## Errors

The *setsockopt* () function shall fail if:

**EBADF**
: The *socket* argument is not a valid file descriptor.

**EDOM**
: The send and receive timeout values are too big to fit into the timeout fields in the socket structure.

**EINVAL**
: The specified option is invalid at the specified socket level or the socket has been shut down.

**EISCONN**
: The socket is already connected, and a specified option cannot be set while the socket is connected.

**ENOPROTOOPT**
: 
  The option is not supported by the protocol.

**ENOTSOCK**
: The *socket* argument does not refer to a socket.

The *setsockopt* () function may fail if:

**ENOMEM**
: There was insufficient memory available for the operation to complete.

**ENOBUFS**
: Insufficient resources are available in the system to complete the call.

*The following sections are informative.*

## Examples

None.

## Application Usage

The *setsockopt* () function provides an application program with the means to control socket behavior. An application program can use *setsockopt* () to allocate buffer space, control timeouts, or permit socket data broadcasts. The *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>* header defines the socket-level options available to *setsockopt* ().

Options may exist at multiple protocol levels. The SO_ options are always present at the uppermost socket level.

## Rationale

None.

## Future Directions

None.

## See Also

*Sockets* , *bind* (), *endprotoent* (), *getsockopt* (), *socket* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[netinet/in.h](https://linux.die.net/include/netinet/in.h)>* , *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .
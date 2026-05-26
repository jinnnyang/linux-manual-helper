---
title: cryptsetup(8) - Linux man page
source: "https://linux.die.net/man/8/cryptsetup"
---

# cryptsetup(8) - Linux man page

## Name

cryptsetup - setup cryptographic volumes for dm-crypt (including LUKS extension)

## Synopsis

**cryptsetup <options> <action> <action args>**

## Description

cryptsetup is used to conveniently setup dm-crypt managed device-mapper mappings. For basic (plain) dm-crypt mappings, there are four operations.

## Actions

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNOemk5djYxdHBRREZVbFBDQVFkZlJZd3hBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES4xAK1BBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2XzUyME9fVFFaRUsxdk0zTGpVUTBtVTF1aGlJU2s4VkQ3RUhaZXdYNnVfT2pfcEF2ZUxESVRoUzBUT1NFc1dsNXBOZDdibWxPRDBpY2RReHlTODQ5UVN6U2QtQ2ZTREJSYmlENy16LU9tMGwtNUgzTWNwVGt6LXJwQklHUDEyZW5DaVN1Y2o3RUFwZnhuWUNFQUpmZERCZ19hVU4yMFZxbHJONDFXdlpGOExJN0FqWDlYWWpOT05xZkNNLUJrUW1oR3NsVVlGT01BMThBb2ZRX3VzSlRrTmI2UFNWWlB4N0pxb1VTeVVNYlpTdV91TWZXdVJRM19TYWRseTVSdGJieEVSVWZkeEhZNGRxRDVMZS1xUEFWZHdnNUhoV3ZOWXZ4ZjRZS251S0tzei0ycUw0Y29aNW80QWtLNU5XZzVzM3dUR19ITlRrNzl5bE5lSUQzOGVBcmRCZ2EtRWZSZGoxRS1kSzlXOHJwOXFDQTNCTFZySnhYUFY2TXdyUy1tTlNQVDNEVDJOaVFqdW9nWkpZYlB4cVhRWHZWLW9nVHFBai1OOW1jZ2NtR2tyVUpvcHNkeVJWdGc3UVZBUU5Vbk9HZzY2d2JJWDdNeVJIa1QxbHZ0cTlvVGJyaFh2MzJzWkZSRVVFNTBYZXdkYmFHc254Y0VNdmRKd0UyXzloUDA5Rzg1VHRqVDc5bm83c05wV2lSOFFuV2hCcGpFUkNRcEZxQUVzSVJBamtRaFZNQkNYQTVYc2RMU3hoZWhDc0ItR1lULTVrOVUyaldMZWgtdTNKOThfTlAyQ2gtVHE3NGJkdkNfQkExaC1ZWTJQVFZaRVpLalVuZkduVWE0NzdOaHFkX1hSakEwdWlsS2FtajlqbEsxYTloUjFEZFBPelBzWWFGMlNFMXZSVldaTWJNZGhGUm52YlV6dld1OGdrYmY0di0zNTRRZDNJRkloVllhcHZEZTRQazVFbTJwc2czTzNSakJ6bzdfMGlUOWhrSm01U012ZVJRdnlnTWVRQkxIbFk0WWU4QjdqN0Z3WHJESXVIdjB1VmNuS0IxV1JBM0IyS1JaMjJIdTg4TTBwcktjSlFFYVU5TnRIUEpuTnp0bGhJdGcxaFVObTlMVS1wTUJFS19FNHo2LXVZV25ockVSNDdZUUlyWnE0NkptdWpMWWlnN3lIVzZseGQxRXB5MGI1MWtWN1RVUmtmVTgyRU9fMFNsZnBKV0NBU29VbjY3TFh1MTFkQjg5SkU0czE4WlNvZ1Rlb2k2blZwZXlvZ3BwX1hHbWk1Zmpkb3ZZUjc0eEVFOGRXOUxrSVhHWkQxcUh2eUtvMnRVZXdMbWhEaUhHRVZVQWpqSkFaRUZTT1BudjBkOXIxTG5xTlM4QXpBZWYwcGowOTc4WFY1MXhwRDRNNlNrcU5fUXhQRklTWEdJM0xhSzV6THhyUFhoVTNnOGJwLTBNLXVQNFZUWDRnT0FmYUVnVG5MSk9ETXdDNi1rR0hyMVlVQkFMaTYzbmNIS3JDeUdzVENhU1lKbVN5UUllVnJ1bGtHX2tJQ1pGMFFNZ3RlWms1NU9haDViTlJzenB0V2ZPb3RfZ2R3RzI1NDN0eHdyRndWRnQ4RnVMS2liWUpwVjFsYl9kb0pxTl9UOUZQRWF1cFN0UkwydGt3YnR6VHNfR3NpMzA1aHU4eHJiLTZHNHNfSm5XVkNqZWo2QlBNYy1INl93Q1FFa1VDZnVTUnQ4ZGk2Tm9UenRRSklrZXdja2pVc1BNaVR2R1BzWGdiZ3NrclUzY291Q05YX28ycE40TFI0Z0RHRHlfNGpjLVRqdmR5MFhyTzZaNk5kREg4ZUZlWTlkajE1cy1Gbk5LJnNhaT1BTWZsLVlRdlpmT0tJd0tfS0tja3h3TVVHUDZIVmJqUWVYUGNaNFUzTFpSaEZpR2JKZl9JWVJLT2ZhVU1uZnhtU1pLc1h3UjNjUXRUajNNSkMyZE9rYUhZT2xoN1hSLVhfaU5qallLOHlISGRtbWx2blhUVlNqaEdQNEkwS2czVUxSZVB0VVVoU0FEeVR2TlNJcVk5eFRDMUpoRXd2TFdhcjlpN0JaVUlzM29RcFNDVlhzempGVFAycDRLVEFHdXh4U1Vtd25pUW9NN2t0dHRIVnp2cGk4UlptNWd2d3NrZkVsUjl5SlMtNlhHZV9yV3BYamF3SDdwcndzWlgtQ1RfZjhfZEdJQ3NiNDFCb2NpajBac0RRaHJnRnF0NHNWUDJWclhPbVBZSjloX0t2NTRXcndOX0xfMHN4LVR4S2c0LVdTQ2RGaDJxWXV0V1JFWW0yV3d1NFRRYkUzYXowbW8mc2lnPUNnMEFyS0pTekx2Y3M4Z0w3cEx3RUFFJmNpZD1DQVFTMGdFQUJhdWdmWFNMV1ByMTktYVlRSEVRUUY2YldnUXZSMUpSVGxBTjZhbzVtVC14MEV4Z2JvRGdLZEl4V3daQUozTGxDcVctQ0tsNVFPM1lnUEdPLVpPRUZvdC1rLWtwa2gxOXZsU1kzaFlFRDJrY1I2WFk1Ulo1ME85VmhWZGNsRW8zUUVQVXNubTZiTmsxNHlTNFY1Z19kdThCc0s1STFRbHI0TzJMNnRaRnM2Ry11TU50TWtzb0VkcG94WDZEYlNYaWgxZ21NREVSdW9KeEp1ZERZWjNFa1A0UkVWdUVuSGNPNHVIWjl0Q0JYZXpBVjlqY0FaMFpEM3hjOVNQTldyU2MzYWZ1MDc0dXZDSUFQTFRXT3JSLV9WZ1lBURIAGgAgASgAMAQ4ABoeChpDTnppOXY2MXRwUURGVWxQQ0FRZGZSWXd4QRAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cbl3ehYMEapyMJsmeodAP_azAoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE4AFP0DqrB3bft5AVO-97hvNMaOpahkJK7ZAbNfIVdGlxZ4-sA68MIDUDKn8aUmN0PhPSBaxn4SYja0sqVSmRwuN6BQWxejH6AO9toITQYTNLh4YJl1MXKdsU9EjTmRCl5Dw2eSlobEaWuTrpMqYU9tpstWai2XpINfnyns2kFQEVEAeiWYd17d7K4rrl-quXdIqgkDPqSk0Zhjhwes3N1Lr8y7rdL4rRYqbx4sKfgBbEy5b1BUBTGd2npsggswSeMFoXZ20run9KNbABrgb5UhMQQBVhCQ-IEvyUJST9CTCntcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLjG9v61tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCP_n9v61tpQDFUlPCAQdfRYwxPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE&num=1&cid=CAQS0gEABaugfXSLWPr19-aYQHEQQF6bWgQvR1JRTlAN6ao5mT-x0ExgboDgKdIxWwZAJ3LlCqW-CKl5QO3YgPGO-ZOEFot-k-kpkh19vlSY3hYED2kcR6XY5RZ50O9VhVdclEo3QEPUsnm6bNk14yS4V5g_du8BsK5I1Qlr4O2L6tZFs6G-uMNtMksoEdpoxX6DbSXih1gmMDERuoJxJudDYZ3EkP4REVuEnHcO4uHZ9tCBXezAV9jcAZ0ZD3xc9SPNWrSc3afu074uvCIAPLTWOrR-_VgYAQ&sig=AOD64_1fRWhsPMlD8dAu7x-6yfEeQJGHUA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cbl3ehYMEapyMJsmeodAP_azAoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE4AFP0DqrB3bft5AVO-97hvNMaOpahkJK7ZAbNfIVdGlxZ4-sA68MIDUDKn8aUmN0PhPSBaxn4SYja0sqVSmRwuN6BQWxejH6AO9toITQYTNLh4YJl1MXKdsU9EjTmRCl5Dw2eSlobEaWuTrpMqYU9tpstWai2XpINfnyns2kFQEVEAeiWYd17d7K4rrl-quXdIqgkDPqSk0Zhjhwes3N1Lr8y7rdL4rRYqbx4sKfgBbEy5b1BUBTGd2npsggswSeMFoXZ20run9KNbABrgb5UhMQQBVhCQ-IEvyUJST9CTCntcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLjG9v61tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCP_n9v61tpQDFUlPCAQdfRYwxPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE&num=1&cid=CAQS0gEABaugfXSLWPr19-aYQHEQQF6bWgQvR1JRTlAN6ao5mT-x0ExgboDgKdIxWwZAJ3LlCqW-CKl5QO3YgPGO-ZOEFot-k-kpkh19vlSY3hYED2kcR6XY5RZ50O9VhVdclEo3QEPUsnm6bNk14yS4V5g_du8BsK5I1Qlr4O2L6tZFs6G-uMNtMksoEdpoxX6DbSXih1gmMDERuoJxJudDYZ3EkP4REVuEnHcO4uHZ9tCBXezAV9jcAZ0ZD3xc9SPNWrSc3afu074uvCIAPLTWOrR-_VgYAQ&sig=AOD64_1fRWhsPMlD8dAu7x-6yfEeQJGHUA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cbl3ehYMEapyMJsmeodAP_azAoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE4AFP0DqrB3bft5AVO-97hvNMaOpahkJK7ZAbNfIVdGlxZ4-sA68MIDUDKn8aUmN0PhPSBaxn4SYja0sqVSmRwuN6BQWxejH6AO9toITQYTNLh4YJl1MXKdsU9EjTmRCl5Dw2eSlobEaWuTrpMqYU9tpstWai2XpINfnyns2kFQEVEAeiWYd17d7K4rrl-quXdIqgkDPqSk0Zhjhwes3N1Lr8y7rdL4rRYqbx4sKfgBbEy5b1BUBTGd2npsggswSeMFoXZ20run9KNbABrgb5UhMQQBVhCQ-IEvyUJST9CTCntcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLjG9v61tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCP_n9v61tpQDFUlPCAQdfRYwxPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE&num=1&cid=CAQS0gEABaugfXSLWPr19-aYQHEQQF6bWgQvR1JRTlAN6ao5mT-x0ExgboDgKdIxWwZAJ3LlCqW-CKl5QO3YgPGO-ZOEFot-k-kpkh19vlSY3hYED2kcR6XY5RZ50O9VhVdclEo3QEPUsnm6bNk14yS4V5g_du8BsK5I1Qlr4O2L6tZFs6G-uMNtMksoEdpoxX6DbSXih1gmMDERuoJxJudDYZ3EkP4REVuEnHcO4uHZ9tCBXezAV9jcAZ0ZD3xc9SPNWrSc3afu074uvCIAPLTWOrR-_VgYAQ&sig=AOD64_1fRWhsPMlD8dAu7x-6yfEeQJGHUA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cbl3ehYMEapyMJsmeodAP_azAoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE4AFP0DqrB3bft5AVO-97hvNMaOpahkJK7ZAbNfIVdGlxZ4-sA68MIDUDKn8aUmN0PhPSBaxn4SYja0sqVSmRwuN6BQWxejH6AO9toITQYTNLh4YJl1MXKdsU9EjTmRCl5Dw2eSlobEaWuTrpMqYU9tpstWai2XpINfnyns2kFQEVEAeiWYd17d7K4rrl-quXdIqgkDPqSk0Zhjhwes3N1Lr8y7rdL4rRYqbx4sKfgBbEy5b1BUBTGd2npsggswSeMFoXZ20run9KNbABrgb5UhMQQBVhCQ-IEvyUJST9CTCntcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLjG9v61tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCP_n9v61tpQDFUlPCAQdfRYwxPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE&num=1&cid=CAQS0gEABaugfXSLWPr19-aYQHEQQF6bWgQvR1JRTlAN6ao5mT-x0ExgboDgKdIxWwZAJ3LlCqW-CKl5QO3YgPGO-ZOEFot-k-kpkh19vlSY3hYED2kcR6XY5RZ50O9VhVdclEo3QEPUsnm6bNk14yS4V5g_du8BsK5I1Qlr4O2L6tZFs6G-uMNtMksoEdpoxX6DbSXih1gmMDERuoJxJudDYZ3EkP4REVuEnHcO4uHZ9tCBXezAV9jcAZ0ZD3xc9SPNWrSc3afu074uvCIAPLTWOrR-_VgYAQ&sig=AOD64_1fRWhsPMlD8dAu7x-6yfEeQJGHUA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cbl3ehYMEapyMJsmeodAP_azAoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE4AFP0DqrB3bft5AVO-97hvNMaOpahkJK7ZAbNfIVdGlxZ4-sA68MIDUDKn8aUmN0PhPSBaxn4SYja0sqVSmRwuN6BQWxejH6AO9toITQYTNLh4YJl1MXKdsU9EjTmRCl5Dw2eSlobEaWuTrpMqYU9tpstWai2XpINfnyns2kFQEVEAeiWYd17d7K4rrl-quXdIqgkDPqSk0Zhjhwes3N1Lr8y7rdL4rRYqbx4sKfgBbEy5b1BUBTGd2npsggswSeMFoXZ20run9KNbABrgb5UhMQQBVhCQ-IEvyUJST9CTCntcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLjG9v61tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCP_n9v61tpQDFUlPCAQdfRYwxPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE&num=1&cid=CAQS0gEABaugfXSLWPr19-aYQHEQQF6bWgQvR1JRTlAN6ao5mT-x0ExgboDgKdIxWwZAJ3LlCqW-CKl5QO3YgPGO-ZOEFot-k-kpkh19vlSY3hYED2kcR6XY5RZ50O9VhVdclEo3QEPUsnm6bNk14yS4V5g_du8BsK5I1Qlr4O2L6tZFs6G-uMNtMksoEdpoxX6DbSXih1gmMDERuoJxJudDYZ3EkP4REVuEnHcO4uHZ9tCBXezAV9jcAZ0ZD3xc9SPNWrSc3afu074uvCIAPLTWOrR-_VgYAQ&sig=AOD64_1fRWhsPMlD8dAu7x-6yfEeQJGHUA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cbl3ehYMEapyMJsmeodAP_azAoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE4AFP0DqrB3bft5AVO-97hvNMaOpahkJK7ZAbNfIVdGlxZ4-sA68MIDUDKn8aUmN0PhPSBaxn4SYja0sqVSmRwuN6BQWxejH6AO9toITQYTNLh4YJl1MXKdsU9EjTmRCl5Dw2eSlobEaWuTrpMqYU9tpstWai2XpINfnyns2kFQEVEAeiWYd17d7K4rrl-quXdIqgkDPqSk0Zhjhwes3N1Lr8y7rdL4rRYqbx4sKfgBbEy5b1BUBTGd2npsggswSeMFoXZ20run9KNbABrgb5UhMQQBVhCQ-IEvyUJST9CTCntcAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLjG9v61tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCP_n9v61tpQDFUlPCAQdfRYwxPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE&num=1&cid=CAQS0gEABaugfXSLWPr19-aYQHEQQF6bWgQvR1JRTlAN6ao5mT-x0ExgboDgKdIxWwZAJ3LlCqW-CKl5QO3YgPGO-ZOEFot-k-kpkh19vlSY3hYED2kcR6XY5RZ50O9VhVdclEo3QEPUsnm6bNk14yS4V5g_du8BsK5I1Qlr4O2L6tZFs6G-uMNtMksoEdpoxX6DbSXih1gmMDERuoJxJudDYZ3EkP4REVuEnHcO4uHZ9tCBXezAV9jcAZ0ZD3xc9SPNWrSc3afu074uvCIAPLTWOrR-_VgYAQ&sig=AOD64_1fRWhsPMlD8dAu7x-6yfEeQJGHUA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI3OL2_rW2lAMVSU8IBB19FjDEEAEYASAAEgKMI_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXfaMOUwRgFVjjJvLndBcApC6EORB9O1-fxMpUVW-bJPL0rxz6sUL2H3lDD_wIrjoI_pDOIvS83btiLyi-danMoX8LqPRZshdDRIaAsUdNKNrfeIjlhP3jcr3f4KUtUDPLrax7OY8iLtf91_L2sORDaY6AVwHUzwEvWOygV62CX2ePHDXZASuAlzOWrNQIlCi65VsuAk_UTn8BXwuSbZnOYfUvXVV0uykaOU8oEGGGBeBDUYtzphfZBiBWCCLbekF4BggLkI4pnRJ1v2ZHmR3B3d-0kOBVgrUF6-dVZKpXKr-GQSbHJ5Txnw4t2p0ogztZ6vGG_1Oj7p-thUTB2AIy-aNCAVa47_VWoFhex5prfh5f8JeSTN9Whe7Ez4zDA2tpiLtiU2WoWHtRAqq1XoAvv8NLnbM1V4i0TXr92m-ah6Qf5Xl3h9w2cG8VVYufP1q4kXeRR9K8SLeOzIEnn37Wr4bmOaXL7fPcMucz6O7VmCNxNS_OTTEM7yF48DfBsvcC5Ij9XxgIHAa-aWV_6DfBEGl2rsQm1yqH0i0hVrG1a7BRwUxdRMeiuzqgMofn_hLkGwVsutcv1jwvQNbryyq4wPOljJGz8eWwL6KGMNgmaMtW7xmwnehOOW8FWITMSggWFhPHgCNziHjhC2n-aED3aUuSl337YeyY2y9h1z5eJsIYkIgyO0i-Q7NNWwtxsLz0Wtw41lrqRDLDTUFGpFbZQYcUAcORNEg76fuuJgZk07rzeCZmo8ikar4_VCpdd2z7_SScJNYOM4IfCsRjteK6akzpcWVcw2HKKV_SkBxGSUbdvC_rN2NpXjQUFuiCY0YxtrM_Pd5Bd-TQroIsBO_xyq6lFBwFyMFBAdCY8ebrU4XvfCFBmHn24XiPPJuS5Vag5yJ18E_XN1RRk5P2qY1vBVSlFSdsosiyuj8tYxiTAiP7ucnj_no0kmSfbBzxajcg5MdkpBq1270OK2hRRJ2Xyy9POvprRN_yhlJMH4ugUi850MmJ7_nMFticpYA6F7_-SJ_d2BcCLDZS42B16Ljjm6c83mkICmOh-4SV1-8MUXp3oHKa0fVHGSc5y4p3psMYwUsm8AOMumcPiSOvS2EKxwWIQBPcWgXZobAxdbsp13GgfGacUelJA5ZfCD7ZefDiTFlWaBajc0ZsTdi9xo3tBLoaios_DaBlDbaCbVlt9T3kFyhL8RCTNd7t5mhuqiv80jFf5Sz0Qvr5C4kkX8pbdD2LIrnW_qe6c6KsBrez_pR3-RSV72tFjmvjuwZ1hPsWeKcrVA1KfYo51nxdj-w9qvTQ_Ntz7vhuSQxwflodg6GwPUKnKwUld6GslnPOM6ScDPKqzoeagJ8ShB8WW68JbZAXkbPH5eAF_y8kbgVndKfL4z8Mm8MOHmAzLUPYLr-FAuaS4ou0R7KAI80kXTYl3lzl3rGGeFKVheupySsO69BBCK3ogAdmZAYWtJXVudWkRvdW7JiBPKnROLkLQJwbNDmMU_4PaQHgNluqnjoT65AEF1rQxuMmJ_PDXDPcoGbepsHnX3MCoDvhCPpD6GMyo04i--98ThPjeLn6zEOZv9GNAg3rM9bVB306G8q7HdPvHgY7YIxz_jf9-hUmcXkjlUV_u42lPYia-Xkq6AjytwRmEyzHkAYZc01uia5ZLqcZmUY23QSYzC2fmXqGhUWggSO1BinwvEoLIV2H_VzHYDk6_3BtQtjgVdyNshvqmFYfqB8hG0AoIOfI-UfC3Ap_jxHZ4Lz-aZLUm8l0-MOL6nwXCG1Lmo1c-bM5srZ41iTvJyDK48d3d3P-u6fVoqTddpdJTSVfZ3zGtf5f6zxMnpNSZSEH5oXBm-9avZhjW232RZ0tmGrI3dVp0GflusQakgA5TtsSpQOfk16jEfQov4dWodewZzSiMK3iwnfckfbfCfBfytTU1dZyPbC3xWTKPDfn4ADurRSRtwZPGLP9LMLjGzVNZfQ4yid6pCJ-9PGONoLq2cCSelBFtsstjabPLJ0-fCpf0eu9mSiuH7uRbQHjINM75in9tMP_oTzRNMSTZESrpfQjbH2jCLJNQwfKSiWl5op6ltpm98B5-__RCGSryDogTSXIN8liwiobftJgtHPB0I20FnSZg4FU-we1wHAWqe4hBfoII3-BNO0IfYjy9LGv5AG-uMf6JJE2fdGDmr6lMEvB5t5oLGnOGXAPk8OyCC5nVqFIOLWHbep1Q3bLVah0XtcwSMrTDPQwa_v0i6Gpc0b6E1athJWNXRQgWuS4TPv9Ymx8YbC8QNGV6oAhYZMMtFZSgj39M89ewn8u4i5TOXOMzs2nPr9gSAo66FFciQCWuoRPk-o0ZEdD_HkH7FLX3G1E-0U5BpnwE49FLqZw6Xj_8n0FMSoV0Y-2f74wfnwQxW_oNCWYrH6SMwy99xQ&opi=122715837) These strings are valid for **<action>** , followed by their **<action args>** :

*create* <name> <device>

creates a mapping with <name> backed by device <device>.
: 
  **<options>** can be [--hash, --cipher, --verify-passphrase, --key-file, --key-size, --offset, --skip, --readonly]

*remove* <name>

removes an existing mapping <name>.

*status* <name>

reports the status for the mapping <name>.

*resize* <name>

resizes an active mapping <name>.
: 
  If --size (in sectors) is not specified, the size of the underlying block device is used.

## Luks Extension

LUKS, Linux Unified Key Setup, is a standard for hard disk encryption. It standardizes a partition header, as well as the format of the bulk data. LUKS can manage multiple passwords, that can be revoked effectively and that are protected against dictionary attacks with PBKDF2.

These are valid LUKS actions:

*luksFormat* <device> [<key file>]

initializes a LUKS partition and sets the initial key, either via prompting or via <key file>.
: 
  **<options>** can be [--cipher, --verify-passphrase, --key-size, --key-slot, --key-file (takes precedence over optional second argument), --keyfile-size, --use-random | --use-urandom, --uuid].

*luksOpen* <device> <name>

opens the LUKS partition <device> and sets up a mapping <name> after successful verification of the supplied key material (either via key file by --key-file, or via prompting).
: 
  **<options>** can be [--key-file, --keyfile-size, --readonly].

*luksClose* <name>

identical to *remove* .

*luksSuspend* <name>

suspends active device (all IO operations are frozen) and wipes encryption key from kernel. Kernel version 2.6.19 or later is required.
: 
  After that operation you have to use *luksResume* to reinstate encryption key (and resume device) or *luksClose* to remove mapped device.
  
  **WARNING:** never try to suspend device where is the cryptsetup binary itself.

*luksResume* <name>

Resumes suspended device and reinstates encryption key. You will need provide passphrase
: 
  identical to *luksOpen* command (using prompting or key file).
  
  **<options>** can be [--key-file, --keyfile-size]

*luksAddKey* <device> [<new key file>]

add a new key file/passphrase. An existing passphrase or key file (via --key-file) must be supplied.
: 
  The key file with the new material is supplied as a positional argument.
  
  **<options>** can be [--key-file, --keyfile-size, --new-keyfile-size, --key-slot].

*luksRemoveKey* <device> [<key file>]

remove supplied key or key file from LUKS device

*luksKillSlot* <device> <key slot number>

wipe key with number <key slot> from LUKS device. A remaining passphrase or
: 
  key file (via --key-file) must be supplied.
  
  **<options>** can be [--key-file, --keyfile-size].

*luksUUID* <device>

print UUID, if <device> has a LUKS header.
: 
  set new UUID if *--uuid* option is specified.

*isLuks* <device>

returns true, if <device> is a LUKS partition. Otherwise, false.

*luksDump* <device>

dumps the header information of a LUKS partition.
: 
  If --dump-master-key option is used, the volume (master) key is dumped instead of keyslot info. Because this information can be used to access encrypted device without passphrase knowledge (even without LUKS header) use this option very carefully.
  
  Dump with volume key (either printed or stored to file) should be always stored encrypted and on safe place.
  
  LUKS passphrase or key file is required for volume key dump.
  
  **<options>** can be [--dump-master-key, --key-file, --keyfile-size].

*luksHeaderBackup* <device> --header-backup-file <file>

Stores binary backup of LUKS header and keyslot areas.
: 
  **WARNING:** Please note that with this backup file (and old passphrase knowledge) you can decrypt data even if old passphrase was wiped from real device.
  
  Also note that anti-forensic splitter is not used during manipulation with backup file.

*luksHeaderRestore* <device> --header-backup-file <file>

Restores binary backup of LUKS header and keyslot areas from specified file.
: 
  **WARNING:** All the keyslot areas are overwritten, only active keyslots form backup file are available after issuing this command.
  
  This command allows restoring header if device do not contain LUKS header or if the master key size and data offset in LUKS header on device match the backup file.

For more information about LUKS, see ***[http://code.google.com/p/cryptsetup/wiki/Specification](http://code.google.com/p/cryptsetup/wiki/Specification)***

## Options

**--verbose, -v**
: Print more verbose messages.

**--debug**
: Run in debug mode with full diagnostic logs.

**--hash, -h**
: 
  For *create* action specifies hash to use for password hashing.
  
  For *luksFormat* action specifies hash used in LUKS key setup scheme and volume key digest.
  
  **WARNING:** setting hash other than **sha1** causes LUKS device incompatible with older version of cryptsetup.
  
  The hash string is passed to libgcrypt, so all hash algorithms are supported (for *luksFormat* algorithm must provide at least 20 byte long hash). Default is set during compilation, compatible values with old version of cryptsetup are **"ripemd160"** for *create* action and **"sha1"** for *luksFormat* .
  
  Use *cryptsetup --help* to show defaults.

**--cipher, -c**
: 
  set cipher specification string.
  
  Default mode is configurable during compilation, you can see compiled-in default using *cryptsetup --help* . If not changed, the default is for plain dm-crypt and LUKS mappings "aes-cbc-essiv:sha256".
  
  For pre-2.6.10 kernels, use "aes-plain" as they don't understand the new cipher spec strings. To use ESSIV, use "aes-cbc-essiv:sha256".
  
  For XTS mode, kernel version 2.6.24 or more recent is required. Use "aes-xts-plain" cipher specification and set key size to 256 (or 512) bits (see -s option).

**--verify-passphrase, -y**
: query for passwords twice. Useful when creating a (regular) mapping for the first time, or when running *luksFormat* .

**--key-file, -d**
: 
  use file as key material.
  
  With LUKS, key material supplied in key files via -d are always used for existing passphrases, except in *luksFormat* action where -d is equivalent to positional key file argument. If you want to set a new key via a key file, you have to use a positional arg to *luksAddKey* .
  
  If the key file is "-", stdin will be used. With the "-" key file reading will not stop when new line character is detected. See section **NOTES ON PASSWORD PROCESSING** for more information.

**--keyfile-size, -d *value***
: Limits read from keyfile to *value* bytes. Usable together with all comands using key file.

**--new-keyfile-size *value***
: Limits read from new keyfile to *value* bytes in *luksAddKey* when adding new key file. Default is exhaustive read from key file.

**--master-key-file**
: 
  Use pre-generated master key stored in file. For *luksFormat* it allows LUKS header reformatting with the same master key (if all other parameters are the same existing encrypted data remains intact).
  
  For *luksAddKey* it allows adding new passphrase with only master key knowledge.

**--dump-master-key**
: 
  For *luksDump* it allows LUKS header dump including volume (master) key. Use with care (this information allows access to device without passphrase knowledge).
  
  See *luksDump* for more info.

**--use-random**
**--use-urandom**
: 
  For *luksFormat* it defines which kernel random number generator will be used for long-term key (volume key).
  
  See **NOTES ON RNG** for more information. Use *cryptsetup --help* to show default RNG.

**--key-slot, -S**
: For LUKS operations that add key material, this options allows to you specify which key slot is selected for the new key. This option can be used for *luksFormat* and *luksAddKey* .

**--key-size, -s**
: 
  set key size in bits.
  
  Has to be a multiple of 8 bits. The key size is limited by the used cipher. See output of /proc/crypto for more information. Can be used for *create* or *luksFormat* , all other LUKS actions will use key-size specified by the LUKS header. Default is set during compilation, if not changed it is 256 bits.
  
  Use *cryptsetup --help* to show defaults.

**--size, -b**
: force the size of the underlying device in sectors. This option is only relevant for *create* and *resize* action.

**--offset, -o**
: start offset in the backend device (in 512-byte sectors). This option is only relevant for *create* action.

**--skip, -p**
: how many sectors of the encrypted data to skip at the beginning. This is different from the --offset options with respect to IV calculations. Using --offset will shift the IV calculation by the same negative amount. Hence, if --offset *n* , sector *n* will be the first sector on the mapping with IV *0* . Using --skip would have resulted in sector *n* being the first sector also, but with IV *n* . This option is only relevant for *create* action.

**--readonly**
: set up a read-only mapping.

**--iter-time, -i**
: The number of milliseconds to spend with PBKDF2 password processing. This option is only relevant to the LUKS operations as *luksFormat* or *luksAddKey* .

**--batch-mode, -q**
: Do not ask for confirmation. Use with care! This option is only relevant for *luksFormat* , *luksAddKey* , *luksRemoveKey* or *luksKillSlot* .

**--timeout, -t**
: The number of seconds to wait before timeout. This option is relevant every time a password is asked, like *create* , *luksOpen* , *luksFormat* or *luksAddKey* . It has no effect if used in conjunction with --key-file.

**--tries, -T**
: How often the input of the passphrase shall be retried. This option is relevant every time a password is asked, like *create* , *luksOpen* , *luksFormat* or *luksAddKey* . The default is 3 tries.

**--align-payload= *value***
: Align payload at a boundary of *value* 512-byte sectors. This option is relevant for *luksFormat* . If not specified, cryptsetup tries to use topology info provided by kernel for underlying device to get optimal alignment. If not available (or calculated value is multiple of default) data is by default aligned to 1 MiB boundary (2048 512-byte sectors).

**--uuid= *UUID***
: 
  Use provided *UUID* in *luksFormat* command instead of generating new one or change existing UUID in *luksUUID* command.
  
  The UUID must be provided in standard UUID format (e.g. 12345678-1234-1234-1234-123456789abc).

**--version**
: Show the version.

## Notes on Password Processing

*From a terminal* : Password processing is new-line sensitive, meaning the reading will stop after encountering \n. It will process the read material (without newline) with the default hash or the hash given by --hash. After hashing, it will be cropped to the key size given by -s.

*From stdin* : Reading will continue until EOF (so using e.g. /dev/random as stdin will not work), with the trailing newline stripped. After that the read data will be hashed with the default hash or the hash given by --hash and the result will be cropped to the keysize given by -s. If "plain" is used as an argument to the hash option, the input data will not be hashed. Instead, it will be zero padded (if shorter than the keysize) or truncated (if longer than the keysize) and used directly as the key. No warning will be given if the amount of data read from stdin is less than the keysize.

*From a key file* : It will be cropped to the size given by -s. If there is insufficient key material in the key file, cryptsetup will quit with an error.

If --key-file=- is used for reading the key from stdin, no trailing newline is stripped from the input. Without that option, cryptsetup strips trailing newlines from stdin input.

## Notes on Password Processing for Luks

LUKS uses PBKDF2 to protect against dictionary attacks (see RFC 2898).

LUKS will always do an exhaustive password reading. Hence, password can not be read from /dev/random, /dev/zero or any other stream that does not terminate.

For any password creation action (luksAddKey, or luksFormat), the user may specify how much the time the password processing should consume. Increasing the time will lead to a more secure password, but also will take luksOpen longer to complete. The default setting of one second is sufficient for good security.

## Incoherent Behaviour for Invalid Passwords/Keys

LUKS checks for a valid password or key when an encrypted partition is unlocked. Thus the luksOpen action fails with invalid password or key, contrary to the plain dm-crypt create action.

Please also be sure that you are using the same keyboard and language setting as during device format.

## Notes on Supported Ciphers, Modes, Hashes and Key Sizes

The available combinations of ciphers, modes, hashes and key sizes depend on kernel support. See /proc/crypto for a list of available options. You might need to load additional kernel crypto modules in order to get more options.

For --hash option all algorithms supported by gcrypt library are available.

## Notes on Passwords

Mathematics can't be bribed. Make sure you keep your passwords safe. There are a few nice tricks for constructing a fallback, when suddenly out of (or after being) blue, your brain refuses to cooperate. These fallbacks are possible with LUKS, as it's only possible with LUKS to have multiple passwords.

## Notes on Rng

Random Number Generator (RNG) used in cryptsetup always uses kernel RNG without any modifications or additions to data stream procudes by kernel (like internal random pool operations or mixing with the other random sources).

There are two types of randomness cryptsetup/LUKS needs. One type (which always uses /dev/urandom) is used for salt, AF splitter and for wiping removed keyslot.

Second type is used for volume (master) key. You can switch between using /dev/random and /dev/urandom here, see --use-random and --use-urandom options. Using /dev/random on system without enough entropy sources can cause luksFormat to block until the requested amount of random data is gathered. See ***[urandom](https://linux.die.net/man/4/urandom)** (4)* for more information.

## Authors

cryptsetup is written by Christophe Saout <[christophe@saout.de](mailto:christophe@saout.de)>  
LUKS extensions, and man page by Clemens Fruhwirth <[clemens@endorphin.org](mailto:clemens@endorphin.org)>

## Deprecated Actions

The *reload* action is no longer supported. Please use ***[dmsetup](https://linux.die.net/man/8/dmsetup)** (8)* if you need to directly manipulate with the device mapping table.

The *luksDelKey* was replaced with *luksKillSlot* .

## Reporting Bugs

Report bugs to <[dm-crypt@saout.de](mailto:dm-crypt@saout.de)> or Issues section on LUKS website. Please attach output of failed command with added --debug option.

## Copyright

Copyright © 2004 Christophe Saout  
Copyright © 2004-2006 Clemens Fruhwirth  
Copyright © 2009-2010 Red Hat, Inc.

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

LUKS website, ***[http://code.google.com/p/cryptsetup/](http://code.google.com/p/cryptsetup/)***

## Referenced By

**[cmtab](https://linux.die.net/man/5/cmtab)** (5), **[cryptmount](https://linux.die.net/man/8/cryptmount)** (8), **[crypttab](https://linux.die.net/man/5/crypttab)** (5), **[ecryptfs-setup-swap](https://linux.die.net/man/1/ecryptfs-setup-swap)** (1), **[gnome-mount](https://linux.die.net/man/1/gnome-mount)** (1), **[haveged](https://linux.die.net/man/8/haveged)** (8), **[losetup](https://linux.die.net/man/8/losetup)** (8), **[tcplay](https://linux.die.net/man/8/tcplay)** (8)
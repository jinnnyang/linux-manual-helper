---
title: "slapcat(8): SLAPD database to LDIF utility - Linux man page"
source: "https://linux.die.net/man/8/slapcat"
---

# slapcat(8) - Linux man page

## Name

slapcat - SLAPD database to LDIF utility

## Synopsis

**/usr/sbin/slapcat** [ **-a** *filter* ] [ **-b** *suffix* ] [ **-c** ] [ **-d** *debug-level* ] [ **-f** *slapd.conf* ] [ **-F** *confdir* ] [ **-g** ] [ **-H** *URI* ] [ **-l** *ldif-file* ] [ **-n** *dbnum* ] [ **-o** *option* [ **=** *value* ]] [ **-s** *subtree-dn* ] [ **-v** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMM01uWV83c3BRREZYMHFSQWdkZm80WndBGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKLfy8fX7_____wEwt_Lx9QM4AUABSABQARKzEQqkEWh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3NvZm40ZzJUUGQ0eldEODd6ZF9PNjhKbmlJanE4cmJ6Qm9aYlRIWXZvdHNKWWZpTDhIR3dHQmN1U2REc3lVWERUM2g5RVFBaW04U0VTSXpnbHVtbW5aYUxobVlaWXg5QjdnUVpNTVEzam50STYyT1RiRTE1UWEyMW9SbUs1WjRXa2p4Rjk3NXNGSVhjNU5YMnA0SXJOclNMNGJYeW5vcmxuMjRiZDgzRXlmNHNDb2ZRVENsNkRtS1dDWkx6TjdCd3FWNUFmbjN0TVd6QjJvaWtKV2JUS2xnNVhjZFRQWkg0amNxalE4Qnh1ZHBqTm5QM2VObzBVQ0FaLS1DVnlwYXJaY3V3TFI1cDFYS1B6NXBMbHhoOV9aNDN6ZmVCZ1B1MS1CM3V1YkpuTXg3SDNESjlPVzUtYjR5bzMtZkM0b3E2WDN6T0k5dGtaa1I1VW5aVXl0RzFPSGVXeHpiMzNhOWRpUnh1M3JQb2F1V2xsRnR5SnpyT0NXWlZvTm92YWhmYzVuN3pfWjZIMmhDVTlvNXkwdUFhaDFJODFhMktKSFhOSER4QlBHdzgyZ2xBaUlrRWpaZm1QakNjNzcyRFdZc2pRekJKVmozb1FYaUpYMkIwdzhRTG0zcFNQeFJIMHlEYmZvTFdPVWNWdGkwY3Q5dTltS1BZZmswVnAzR1FZRU9DVGFFM0dhbVdMNV9SQjJGb0huRm9EWkQ1UWdZblRvakR3OE9aTEI5V2dTa1FmSWZrZTlYN0g4bjF5YTY5d2p3b0JXZDJKZ1l5WUE1MXd0d05KYjJueDRHWkUxYmQ1dFNoeWszbmZ4YnVvcEhFTmx3c1JhVjdrNmFFaG82VXBDeVBMOUxtWFFHazNNVzNqNEhwNnFnWUwzSHVvOHdSX0lrbktuNTFkSGhKRGRZbW04MEJYazQ5M19GaUlsaHJZdjU0dUlPUkVJWXJLUmIyN3VMN0lrcFMwX19SeUsyZk1yQmIyUC1lc3ZGOS1KQk4yeXFtc0RyamdBRVBUNTVTWEY4eGljRjhWbG5BLUhlTHlHNmJJZm9qWTRyeE9VNXRKQnFldUlJRFZNeWJzSVM2Z3k2Z19HT29OQ3JvbzBYaHA2T21BQ0JKNjdSd3NpdlYteVBscVJlbnd5cWJFQVlIWFEtdXAzUGJvMml2aGRvQjNaMEpfcWFMZkdpVFk5QnBFWmdNd0VqV1dYellXN3UtVDNnaTQ2eXlhU3o1VHFSWlZzUkpXREx1M09YaldZeU9zanFvQ0o3NWtvY0VTUk4zYTBsZWxfVDJnRkhKUmJuRmhpUmRSN1hUdWl5ZDFjT1ZqcU50Sk5ESTQydnBmQXJGZzVuRWRLajNLdm0xbjJNZUt0a1RsLU5KdkZXdHdXYVI2aGhoS1ZBRlFSQk1XQVVrTk9CZmJyQzV5SUpaenk5cExyVEpRa0hmM01HbldUZkxoOG8zTkptdHdqbFZFcEVYVk9NLWl6UGNwYnNLSUxxdTNSS2R2WGdZcXBmb1lGWHY5aXhHbmZJMk9oNU5pMktGYWF3Ym5tdmxDNkRJSGJPRFVJMnlNc1Q4NTdudmFkWnFTbjRDOEozQUxzc3lQc3RKSmRoSDRFcXIxSUpIRVFHbUVuV2pDTmk2VWZKX2Rranc4SmdBaXJYX2hJU3lTTVZVOWEtelZXNkdFeVI0bFhkYzNNN0tlUjNaR1k3WTh6cFZZNmJIdjhEdkI0NTVhWFVIcjA4aDhQazk1ZXZOTFd2ZHBSajNBMy1TaEhpdFFlcnUxZWZYaHR3UTFXeTVFZnBuUnA3Q0dlcGhtMXdiOEx3R1dfODg1aS1TYkw5bE5YSzA2UnJPYS1aSGdORUZoQkNVQ0ZzTnpZc0JPVkcyc2ZiNkZ2bjAzenBvaXV1aHJaanFFayZzYWk9QU1mbC1ZU1ZtTkwtWjlCeWNXUHltMkxnbU9rMDlQd1hhR2VGNlpoSHo3dV9hekE1QlFQcFc3SFByQmN6a2t5UVRmZlpScEhrMFdmSUpqV2xxYkMwbVpwMnkzWFpLUGFMd0JpM0xFdUt5dElXMGpmNGFDMElROUNOTTNPVng5SXRPWEFCOGZVN05vY0xjT1E1UjR4M3JGTGlWNkJCeWNBMmtNTVAxNE1TTVpDbExOSEpDUEZGa01Xalk0aV82VHFnWUQ3WUtSc0VpRi1jQ1hXMVg0dXFlMnVtSHNWQzd1U19HWFd4S0Jwa19tb1hSSjVPaEdQaHlQU3JrZUhsOS1nTWUyVmdkYnBQXzFLb3FlYV9JblQ4MXlndmlTQ1B3dXllZUswV3JfS0xpZXFDcXBiQXVrWnVxSThxVVBvRS01aXRnLTAyTk83bWZ5M3dKMmdDZVI5UFFHQzd2VXplRDNJZGU1Z3h1VFIydXU4djdMTlduNlc4aHhrJnNpZz1DZzBBcktKU3pEdWVRWE5BUHN6MEVBRSZjaWQ9Q0FRUzVBRUFCYXVnZmZZRmtyZzNLQklhUWtKd3Z2WktRVF9valh0LXd1MFY3N2tfLXFtQmNQVVV3cE4xc0lFOXd6cGg3WkV2MTZwQnFMcENSQXg5NG16ODFrM0hlclVTX1FETDg1VWp3a2IyT2hZUkhvdlVyNVpyVzF0V1Yybm85aFBYYWVwTFg3WDVLb09uNUQzWnRvbnB2dnVLVVQ1bmJPM2V2c1VfQ3RpbXFOX1FLR1ExemNQb00xa2VtMkZUSk9hdHlPR3FraTJlZWZoLXV1cUlIbTVGRzk4WXNUdHdOS0JtZk5UUW83YXVyRUtmYU4tX1VraVEwY1dCMlpBNm42U3RkZHNBLTBibzVjZGlXNktSb2tRT0FrZXF6SFZibDYtOGZnZW1jZ3pZSzNvalJCQUk4Z1VZQVESABoAIAEoADAEOAAaHgoaQ0wzTW5ZXzdzcFFERlgwcVJBZ2RmbzRad0EQBQ" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CJYGzIrMCar2zN_3UkPIP_pzmgAyf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0LD-caq17b1XkzpXv6e1UgG0kSze5-ynb1j_coFDng_2LoyKMWSgPu6itJMWV3RyPz1c3lKEsuWRUiiJxkb6j_8yhmMCgFcJ07BAfOm_stRhsydUmOUS5zmuJXG9fXMDYHgNR_mbRcyM5Z1pCei5Png1lAQQ1cQ0R7GXpudCGztmvBzrmzvlRxzLfEZtJor0oLcqB2OGKhI3sSuIeu8fiRW1MGOHEd6Lo12-zRo8DB6rR7cr-OPe5OgfPXxQlbj95ar-iBfvfEW0u6_cFVGWWrTvHVRgQaqB3pTL4qGSN7gs5sAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIKynY_7spQDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCIfRnY_7spQDFX0qRAgdfo4ZwPANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE&num=1&cid=CAQS5AEABaugffYFkrg3KBIaQkJwvvZKQT_ojXt-wu0V77k_-qmBcPUUwpN1sIE9wzph7ZEv16pBqLpCRAx94mz81k3HerUS_QDL85Ujwkb2OhYRHovUr5ZrW1tWV2no9hPXaepLX7X5KoOn5D3ZtonpvvuKUT5nbO3evsU_CtimqN_QKGQ1zcPoM1kem2FTJOatyOGqki2eefh-uuqIHm5FG98YsTtwNKBmfNTQo7aurEKfaN-_UkiQ0cWB2ZA6n6StddsA-0bo5cdiW6KRokQOAkeqzHVbl6-8fgemcgzYK3ojRBAI8gUYAQ&sig=AOD64_3gGgdCJgyl6h_MIi36ZJq9J0CEpw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE)[9.9元囤算力，Token一站式调用](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CJYGzIrMCar2zN_3UkPIP_pzmgAyf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0LD-caq17b1XkzpXv6e1UgG0kSze5-ynb1j_coFDng_2LoyKMWSgPu6itJMWV3RyPz1c3lKEsuWRUiiJxkb6j_8yhmMCgFcJ07BAfOm_stRhsydUmOUS5zmuJXG9fXMDYHgNR_mbRcyM5Z1pCei5Png1lAQQ1cQ0R7GXpudCGztmvBzrmzvlRxzLfEZtJor0oLcqB2OGKhI3sSuIeu8fiRW1MGOHEd6Lo12-zRo8DB6rR7cr-OPe5OgfPXxQlbj95ar-iBfvfEW0u6_cFVGWWrTvHVRgQaqB3pTL4qGSN7gs5sAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIKynY_7spQDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCIfRnY_7spQDFX0qRAgdfo4ZwPANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE&num=1&cid=CAQS5AEABaugffYFkrg3KBIaQkJwvvZKQT_ojXt-wu0V77k_-qmBcPUUwpN1sIE9wzph7ZEv16pBqLpCRAx94mz81k3HerUS_QDL85Ujwkb2OhYRHovUr5ZrW1tWV2no9hPXaepLX7X5KoOn5D3ZtonpvvuKUT5nbO3evsU_CtimqN_QKGQ1zcPoM1kem2FTJOatyOGqki2eefh-uuqIHm5FG98YsTtwNKBmfNTQo7aurEKfaN-_UkiQ0cWB2ZA6n6StddsA-0bo5cdiW6KRokQOAkeqzHVbl6-8fgemcgzYK3ojRBAI8gUYAQ&sig=AOD64_3gGgdCJgyl6h_MIi36ZJq9J0CEpw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE)[天翼云](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CJYGzIrMCar2zN_3UkPIP_pzmgAyf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0LD-caq17b1XkzpXv6e1UgG0kSze5-ynb1j_coFDng_2LoyKMWSgPu6itJMWV3RyPz1c3lKEsuWRUiiJxkb6j_8yhmMCgFcJ07BAfOm_stRhsydUmOUS5zmuJXG9fXMDYHgNR_mbRcyM5Z1pCei5Png1lAQQ1cQ0R7GXpudCGztmvBzrmzvlRxzLfEZtJor0oLcqB2OGKhI3sSuIeu8fiRW1MGOHEd6Lo12-zRo8DB6rR7cr-OPe5OgfPXxQlbj95ar-iBfvfEW0u6_cFVGWWrTvHVRgQaqB3pTL4qGSN7gs5sAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIKynY_7spQDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCIfRnY_7spQDFX0qRAgdfo4ZwPANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE&num=1&cid=CAQS5AEABaugffYFkrg3KBIaQkJwvvZKQT_ojXt-wu0V77k_-qmBcPUUwpN1sIE9wzph7ZEv16pBqLpCRAx94mz81k3HerUS_QDL85Ujwkb2OhYRHovUr5ZrW1tWV2no9hPXaepLX7X5KoOn5D3ZtonpvvuKUT5nbO3evsU_CtimqN_QKGQ1zcPoM1kem2FTJOatyOGqki2eefh-uuqIHm5FG98YsTtwNKBmfNTQo7aurEKfaN-_UkiQ0cWB2ZA6n6StddsA-0bo5cdiW6KRokQOAkeqzHVbl6-8fgemcgzYK3ojRBAI8gUYAQ&sig=AOD64_3gGgdCJgyl6h_MIi36ZJq9J0CEpw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE)[打开](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CJYGzIrMCar2zN_3UkPIP_pzmgAyf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0LD-caq17b1XkzpXv6e1UgG0kSze5-ynb1j_coFDng_2LoyKMWSgPu6itJMWV3RyPz1c3lKEsuWRUiiJxkb6j_8yhmMCgFcJ07BAfOm_stRhsydUmOUS5zmuJXG9fXMDYHgNR_mbRcyM5Z1pCei5Png1lAQQ1cQ0R7GXpudCGztmvBzrmzvlRxzLfEZtJor0oLcqB2OGKhI3sSuIeu8fiRW1MGOHEd6Lo12-zRo8DB6rR7cr-OPe5OgfPXxQlbj95ar-iBfvfEW0u6_cFVGWWrTvHVRgQaqB3pTL4qGSN7gs5sAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIKynY_7spQDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCIfRnY_7spQDFX0qRAgdfo4ZwPANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE&num=1&cid=CAQS5AEABaugffYFkrg3KBIaQkJwvvZKQT_ojXt-wu0V77k_-qmBcPUUwpN1sIE9wzph7ZEv16pBqLpCRAx94mz81k3HerUS_QDL85Ujwkb2OhYRHovUr5ZrW1tWV2no9hPXaepLX7X5KoOn5D3ZtonpvvuKUT5nbO3evsU_CtimqN_QKGQ1zcPoM1kem2FTJOatyOGqki2eefh-uuqIHm5FG98YsTtwNKBmfNTQo7aurEKfaN-_UkiQ0cWB2ZA6n6StddsA-0bo5cdiW6KRokQOAkeqzHVbl6-8fgemcgzYK3ojRBAI8gUYAQ&sig=AOD64_3gGgdCJgyl6h_MIi36ZJq9J0CEpw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CJYGzIrMCar2zN_3UkPIP_pzmgAyf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0LD-caq17b1XkzpXv6e1UgG0kSze5-ynb1j_coFDng_2LoyKMWSgPu6itJMWV3RyPz1c3lKEsuWRUiiJxkb6j_8yhmMCgFcJ07BAfOm_stRhsydUmOUS5zmuJXG9fXMDYHgNR_mbRcyM5Z1pCei5Png1lAQQ1cQ0R7GXpudCGztmvBzrmzvlRxzLfEZtJor0oLcqB2OGKhI3sSuIeu8fiRW1MGOHEd6Lo12-zRo8DB6rR7cr-OPe5OgfPXxQlbj95ar-iBfvfEW0u6_cFVGWWrTvHVRgQaqB3pTL4qGSN7gs5sAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIKynY_7spQDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCIfRnY_7spQDFX0qRAgdfo4ZwPANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE&num=1&cid=CAQS5AEABaugffYFkrg3KBIaQkJwvvZKQT_ojXt-wu0V77k_-qmBcPUUwpN1sIE9wzph7ZEv16pBqLpCRAx94mz81k3HerUS_QDL85Ujwkb2OhYRHovUr5ZrW1tWV2no9hPXaepLX7X5KoOn5D3ZtonpvvuKUT5nbO3evsU_CtimqN_QKGQ1zcPoM1kem2FTJOatyOGqki2eefh-uuqIHm5FG98YsTtwNKBmfNTQo7aurEKfaN-_UkiQ0cWB2ZA6n6StddsA-0bo5cdiW6KRokQOAkeqzHVbl6-8fgemcgzYK3ojRBAI8gUYAQ&sig=AOD64_3gGgdCJgyl6h_MIi36ZJq9J0CEpw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIvcydj_uylAMVfSpECB1-jhnAEAEYASAAEgLwCPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVCDqR7uTgPvOgeJMaKYothJjcoLrqnmR-rnpXUFu-ra7rcwMRN1H5bnPRuNLwh_J8WK0RFcz9KhhFNILrqefqTR7X69EAAt8rhEqPro1sI_L-uRAdYXFgJvSDrcDiGKdtgpVdFYqwUzUwCiMgfGqGqJc2p1BHYnpcSV0w7DJCA7WZy_EpOwInYHWKhwoCeFz0f7XSNthS1cQV1fjdQzJ5fSXL4H_KrsYYNxk3COY41ae-utMAc5fdiHFnOFqJpk6CepLvbml_e6iWjCBMfjT48F3ONsg4ebcBJUBxRZ9k4rfw1iy-Ffv-a8F59eM943WDFNMtvqnRCKRZjP5yHQT8Jhe2d4G8mYT7--al3eTGYMw3dm9Mfe5xXcC0NOgsMdos1Jbb2EZBouHasD6FOzcra3j4-o_BrW43zrd21nroM3f6l21soGFT-QnpP_f8k6f3ZLVmfX2qQLIJoMgf6uHrdndmyrX1ZmaBkEY8oGBnsdCE6KXs3Ia_njEpJVL4EtgTuxz_6K6maJM6DQyJDHpDjqMHELXW9klS9wWHZuScMmExej088BacGRHLmJqNqJ46P7x-zhAaqp7H8w5BkC287zOKtcK7sdWSsLAFZzvUEAqfnVRBHqdzu6rwsDH0kw88tffK8k3xaMEWd7qqWGWZ3dhCiE7CqDeulABAp00OUgQlHxUIMIgJ66jhzmCPB8rczQTAMA1pZnxiUeYbV8xvqy0z7kmg-b7z2jZIih3oJEa1Lf2xsI2Dc5SLep5MXZ3SkdP1p1NMxGAmv1mqlf7sjTIfPmq4F2pB0ItMb62sK5pjSht-w2IlSY58O5lgewCYT7FLkYu8UXtYdUyh-dk_qUiRvI53nfOeUVNclycS6-6FimOKvgMXztAp6CwuXMQxvWWWyuRHqcBYZ314z0R5NJEz2DQgL1SJrqRz9WCn_zVOICn_XlBw9VxAbKIK1Sp9LjYOOVSybURzlA-XXDlLztvwrINl7p-cqcuyK89fYmBCXa3fwJDwVEJqFeUFJQHq9EKVp4XMIoE8dMd-6HfJDRDjfE8MbPOVjmLMlu9VkqfrCkIIBFMco7LE7MQdeolbxRXBAX8yj-Ly9KqE3TIMDNVfcarfbyvkhh0MO5dRYDTTygdQYgZFydzav2fO7wEPCfLgc3BUs2-O9Fm6lozg3hMZlqlAxgGalDMhCg1VvRWJ_nGyU6lLFhAkS2Oxa2j-oBGSsHfynKbht_Je5lsBsP65YX5S04Bp8sEtCwhpHUHB5Bg-ntT7HK9bJu-fZeF_3pGs4FtwtURdYqYkYeXSeR470zwEyBKZvuLgvS30gs5-fRFLCdf7HsUhhUaDcbfMfipWOJ7KdeKx5WpWiFZ0njDvLqYs08414lfNc1kaj67effwxfFhXcc9lJGNKw___XrN-X1iTnscdAAJyRPMbg4r-Sg1LdQa-5W_B1RVJ5e5Gpgso5xv9xiNoUiJAH2Wi2K99u_DqgaYuMExL80wET2h0UJXkAz-6KEv-oRQchpLQ4pMyiSI8R9xRNTWX3drJt5QWVdqVdNt56AFr8GUsc_z30OynOG7dMxgRV8FonogOyxBG-oXJF4yNDFMssMOQqHWx0Q3sZ4bOTSdJK-ih0CEnLc8URvUFXt_5fzYdbSPP6npW2h25BLUiPrqdHY6lIn7-fho1v7EJ1vu5yoQjnnG_uvnhTIi5db99vsTfHLu3GNZJEXDaZcp8c3CRYhqKD_C3EFVMKeFW2Udnn9AWUrlEW8YbBxuZjidw8jqQe_iaWhmG3SiTmrarCP6pD7tf0Ac5vPmyrA2swVCAyThWthkdknHyLxvkFoGkawfQYi6wrctKutz0PL0mMcJkQ-c1vnF1awymCZVckqEa9mZ198JchMhviKi8mDZ_jw5vqLO3ZR-wdLDeOuER6220DoVu60KqfyAvgmhW8C0ilqHcflb-yX5rR_74MaejHUVJQxjbaoSNn7pBZ0f9UFXd4MvR4jggM5ImqHMObY8ohUkOKxIXaacEqVwBgtTP10myhZQSCcI85kSSCgdwxcPrmTJc-KaMNxC0JP94HshGnlyH_TbBa7f6AVPQ8InbPk0nDEIw0Aoet6oU0yiSHgGCO-djYG0XMLzK8uF5dXwb8VaGWi_iZyQ6P4YSyeCIFzdyDw6S2fjPm79W2-N6WhNOm2xokl9wobDTySiXQ92YcA2SIjuG1yGwlPgGjMiIUc5PxrL6UqO_n_erGjujXQV8iLHzrvVNYQDQmNOpzXRY5pc7l4kp9elUZg-cruV9coZk9bTWSjMBKrr6w7-vBH-eXIbL7EMPWSzkh0DNLPMdbPQTPJlfuOynR8_30HzNDRtI8L62lnWPje5LtRcJQf-W9zlg8tOOpMr4WdGyFH5lH4MvA5006MJ9rvjLCHdJWtnnOhGlXeIUXjkZR2ZnkOs4iUYyarVhbsb_YUyw4q_lPsEr7oOnOurAZDCXeX45JhmwMUd__hSQVwZESO4SpFlvLydeoT_n9HLiDfmfJ8szcgf1Ae9244loD8JFP8_eaacXVtr8Edl2GPnug5BEZwwWxn4M7nsG0OWHZ6Ke8sEvTu7t-f2rIQV2YOkE2QAbvvuZXJTtCeim7CE2a7XkUsiea27aGYwWxjxxYrS2-CaCoHYYT4AEBk3A5nigJT3pro6rNIg6Lzvvp2gG-O3dt41mk8KQ3QboSUleR9v41VqCiPcaHp3xHZ3heGzsY6ic9IANY-GspdW5QHIvtYoAFqWEA9Q5oz5Ndl1KZuFeunwaL7BomN4OYH1De4Lvw5C2Csnr2LawEsE96Rzs&opi=122715837)

**Slapcat** is used to generate an LDAP Directory Interchange Format (LDIF) output based upon the contents of a **[slapd](https://linux.die.net/man/8/slapd)** (8) database. It opens the given database determined by the database number or suffix and writes the corresponding LDIF to standard output or the specified file. Databases configured as **subordinate** of this one are also output, unless **-g** is specified.

The entry records are presented in database order, not superior first order. The entry records will include all (user and operational) attributes stored in the database. The entry records will not include dynamically generated attributes (such as subschemaSubentry).

The output of slapcat is intended to be used as input to **[slapadd](https://linux.die.net/man/8/slapadd)** (8). The output of slapcat cannot generally be used as input to **[ldapadd](https://linux.die.net/man/1/ldapadd)** (1) or other LDAP clients without first editing the output. This editing would normally include reordering the records into superior first order and removing no-user-modification operational attributes.

## Options

**-a** *filter*

: 
  Only dump entries matching the asserted filter. For example
  
  slapcat -a \ "(!(entryDN:dnSubtreeMatch:=ou=People,dc=example,dc=com))"
  
  will dump all but the "ou=People,dc=example,dc=com" subtree of the "dc=example,dc=com" database. Deprecated; use **-H** *ldap:///???(filter)* instead.

**-b** *suffix*
: Use the specified *suffix* to determine which database to generate output for. The **-b** cannot be used in conjunction with the **-n** option.

**-c**

Enable continue (ignore errors) mode.
**-d** *debug-level*
: Enable debugging messages as defined by the specified *debug-level* ; see **[slapd](https://linux.die.net/man/8/slapd)** (8) for details.

**-f** *slapd.conf*
: Specify an alternative **[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5) file.

**-F** *confdir*
: specify a config directory. If both **-f** and **-F** are specified, the config file will be read and converted to config directory format and written to the specified directory. If neither option is specified, an attempt to read the default config directory will be made before trying to use the default config file. If a valid config directory exists then the default config file is ignored.

**-g**

disable subordinate gluing. Only the specified database will be processed, and not its glued subordinates (if any).
**-H URI**
: use dn, scope and filter from URI to only handle matching entries.

**-l** *ldif-file*
: Write LDIF to specified file instead of standard output.

**-n** *dbnum*
: 
  Generate output for the *dbnum* -th database listed in the configuration file. The config database **[slapd-config](https://linux.die.net/man/5/slapd-config)** (5), is always the first database, so use **-n 0** to select it.
  
  The **-n** cannot be used in conjunction with the **-b** option.

**-o** *option* [ **=** *value* ]
: Specify an *option* with a(n optional) *value* . Possible generic options/values are:

```
syslog=<subsystems>  (see '-s' in  slapd (8))
syslog-level=<level> (see '-S' in  slapd (8))
syslog-user=<user>   (see '-l' in  slapd (8))
```
**-s** *subtree-dn*
: Only dump entries in the subtree specified by this DN. Implies **-b** *subtree-dn* if no **-b** or **-n** option is given. Deprecated; use **-H** *ldap:///subtree-dn* instead.

**-v**

Enable verbose mode.

## Limitations

For some backend types, your **[slapd](https://linux.die.net/man/8/slapd)** (8) should not be running (at least, not in read-write mode) when you do this to ensure consistency of the database. It is always safe to run **slapcat** with the **[slapd-bdb](https://linux.die.net/man/5/slapd-bdb)** (5), **[slapd-hdb](https://linux.die.net/man/5/slapd-hdb)** (5), and **[slapd-null](https://linux.die.net/man/5/slapd-null)** (5) backends.

## Examples

To make a text backup of your SLAPD database and put it in a file called **ldif** , give the command:

```
/usr/sbin/slapcat -l ldif
```

## See Also

**[ldap](https://linux.die.net/man/3/ldap)** (3), **[ldif](https://linux.die.net/man/5/ldif)** (5), **[slapadd](https://linux.die.net/man/8/slapadd)** (8), **[ldapadd](https://linux.die.net/man/1/ldapadd)** (1), **[slapd](https://linux.die.net/man/8/slapd)** (8)

"OpenLDAP Administrator's Guide" ([http://www.OpenLDAP.org/doc/admin/](http://www.openldap.org/doc/admin/))

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

## Referenced By

**[slapd-ndb](https://linux.die.net/man/5/slapd-ndb)** (5), **[slapd.access](https://linux.die.net/man/5/slapd.access)** (5), **[slapd.plugin](https://linux.die.net/man/5/slapd.plugin)** (5)
---
title: "ocf_heartbeat_ctdb(7): CTDB Resource Agent - Linux man page"
source: "https://linux.die.net/man/7/ocf_heartbeat_ctdb"
---

# ocf_heartbeat_ctdb(7) - Linux man page

## Name

ocf_heartbeat_CTDB - CTDB Resource Agent

## Synopsis

**CTDB** [start | stop | monitor | meta-data | validate-all]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CokBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNKS3l6cTNadFpRREZRYUhmd1FkbHNVWWZBGAEiFgjsECDsECgCMAI4AV09Chc_6gECCBko_bqbyvj_____ATD9uptKOAFAAUgAUAESuQcKqgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzUzdLeVBUZE0xamNEQlVmMW12TU9WaVNtcVhMdE1NcG9WeXhyWmJWNWlYaFJ6cjRyUkpBYS1QVTZiY1o4Tk5ILWJQdG9YSlJyWkl1THJFb0U0blNBSmtLaU4zajI0TzJUZWt5aS1aNHdzUWFLbm4wRU8xeHZQVzk0aFhTZ2NGWl9IdU1hOEZFcHdYcmp5YUdkMjNTYzNaRVRHZWFhYjg1WWNPcy1TX2ZfeDhFOXozbTFldVItUlJiWkp3WWNYQWxaM0JuNGs1S0MzLVM5NEFtZHhNSFkmc2FpPUFNZmwtWVNacTkyc2FXNWdVVy1JbHZqQ2JfLWJ1bzdONmQxNkNVMnJDLWNzVWxQWWJMRkIxZXphdHlxU1lINjdPWldQUmZNYmc5bERBdXRhTUVKSzhCaDdOejJBMHdZclR0UmFRTUtBWVdpa0ZMTkNBY3Z5Q3dFLXhYVXFpQkhIUTNkaEZxaXl6SHVueWt6LTc0VUxJTzVyRFVrNDB0VG96TDlMZjRBWjFGN2x0VkdLUnN0anRkME1WMHpxWDczYWVEbDRzV04ycXh5UVl6ZWFxOXBMSDJPMWNZM0kzWFZaR3Faam9yb05EMmQtZlhDVmtCOGhhbWY4QU9ScGVKSDVfTm5hS1IwWHlRSm44RENEbFBiS1pWbWcxcFVHVS1zQTRJeXR4dmtPWnFnd0dyQXFfcEpJYTcxTUZmcDI5MVdHUGJtYUxQMzVVWnIwOGcmc2lnPUNnMEFyS0pTelB0dkdaNVV3QmlERUFFJmNpZD1DQVFTMGdFQUJhdWdmUTlLWTlWVElrV2dEM2FuNXRsQ0xUeHA3RHduRlY0NEQxdTVqLWk5Y0poWFpYeXduUWZrVkNUQUozMWVXeHpsUEJJRlhlaUxwQ2J1NzVfZThUbVpNbHl3Z1NRX2JMYThoNk5IV3ctcDJ3bTJwbC1Ja2s3MTRsMktNelZfa1NmSURyZFRrbWhSbG5ldERiNEY4Y2xMUHZwck1UOXJjb2VSMHJrTDJWOWcwaG9KM0JOMFNEMS1RUm1zRWVOT2FtTXhwd0c2NEpqZzJnSFJVRUtfeVhEVzlxYzI2YUZScU0wSmpiRFo0YTB6bzR6TThYVzZEUkluRjZnc3VIOFhRX2J5dVQ4RkNRTU50b1EwV3ZTbjEtd1lBURIAGgAgASgAMAQ4ABoeChpDSkt5enEzWnRaUURGUWFIZndRZGxzVVlmQRAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[日本独享5M  
带宽，仅需25元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ChdJ9YyIEatL0AYaO_tMPlovj4AeepKr8hgGYu4eh8xP15eW7jw4QASCHifUBYJ0BoAHjp8fSA8gBAakCnZiR_QjCgz6oAwHIA8sEqgTlAU_Q7eSE2OzvY7UHJslltymog9mjyUbVnwsmEUC-5E3e0Kmum3socT8j2We5aejAcc3n4YcCAwE4fe9Lf06xLbUBT5gP0F6FDyXhc3UTri1If5zm6nmb4ZdfdCxQG86omWxUZ6SOQbEVJ4UEwj1A7YV6yqb9STDtJ_hmFeApNnIQO58Jcn7JGSA0sH3v9MXyQbQuvAL6gsw2XS4JYXMJ3GhAjHGTvrt__c9NFEl9ljljy4zaNdaykTaZUSi72MdskhhH8ZXSwYewBA5PUSzWaDVdtHysq_cUOf1mY8pxpPJAXK6dMu3ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOi9yq3ZtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCNC5zq3ZtZQDFQaHfwQdlsUYfPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABQjPBAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIkrLOrdm1lAMVBod_BB2WxRh8EAEYASAAEgLcZPD_BwE&num=1&cid=CAQS0gEABaugfQ9KY9VTIkWgD3an5tlCLTxp7DwnFV44D1u5j-i9cJhXZXywnQfkVCTAJ31eWxzlPBIFXeiLpCbu75_e8TmZMlywgSQ_bLa8h6NHWw-p2wm2pl-Ikk714l2KMzV_kSfIDrdTkmhRlnetDb4F8clLPvprMT9rcoeR0rkL2V9g0hoJ3BN0SD1-QRmsEeNOamMxpwG64Jjg2gHRUEK_yXDW9qc26aFRqM0JjbDZ4a0zo4zM8XW6DRInF6gsuH8XQ_byuT8FCQMNtoQ0WvSn1-wYAQ&sig=AOD64_3nYTGjgXH11oVmXJvoQcIdEXO8KQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIkrLOrdm1lAMVBod_BB2WxRh8EAEYASAAEgLcZPD_BwE)[香港云服务器，仅需19元起，同时还  
有国内，日本多地可选，丰富您的  
业务，拓展您的渠道。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ChdJ9YyIEatL0AYaO_tMPlovj4AeepKr8hgGYu4eh8xP15eW7jw4QASCHifUBYJ0BoAHjp8fSA8gBAakCnZiR_QjCgz6oAwHIA8sEqgTlAU_Q7eSE2OzvY7UHJslltymog9mjyUbVnwsmEUC-5E3e0Kmum3socT8j2We5aejAcc3n4YcCAwE4fe9Lf06xLbUBT5gP0F6FDyXhc3UTri1If5zm6nmb4ZdfdCxQG86omWxUZ6SOQbEVJ4UEwj1A7YV6yqb9STDtJ_hmFeApNnIQO58Jcn7JGSA0sH3v9MXyQbQuvAL6gsw2XS4JYXMJ3GhAjHGTvrt__c9NFEl9ljljy4zaNdaykTaZUSi72MdskhhH8ZXSwYewBA5PUSzWaDVdtHysq_cUOf1mY8pxpPJAXK6dMu3ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOi9yq3ZtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCNC5zq3ZtZQDFQaHfwQdlsUYfPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABQjPBAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIkrLOrdm1lAMVBod_BB2WxRh8EAEYASAAEgLcZPD_BwE&num=1&cid=CAQS0gEABaugfQ9KY9VTIkWgD3an5tlCLTxp7DwnFV44D1u5j-i9cJhXZXywnQfkVCTAJ31eWxzlPBIFXeiLpCbu75_e8TmZMlywgSQ_bLa8h6NHWw-p2wm2pl-Ikk714l2KMzV_kSfIDrdTkmhRlnetDb4F8clLPvprMT9rcoeR0rkL2V9g0hoJ3BN0SD1-QRmsEeNOamMxpwG64Jjg2gHRUEK_yXDW9qc26aFRqM0JjbDZ4a0zo4zM8XW6DRInF6gsuH8XQ_byuT8FCQMNtoQ0WvSn1-wYAQ&sig=AOD64_3nYTGjgXH11oVmXJvoQcIdEXO8KQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIkrLOrdm1lAMVBod_BB2WxRh8EAEYASAAEgLcZPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ChdJ9YyIEatL0AYaO_tMPlovj4AeepKr8hgGYu4eh8xP15eW7jw4QASCHifUBYJ0BoAHjp8fSA8gBAakCnZiR_QjCgz6oAwHIA8sEqgTlAU_Q7eSE2OzvY7UHJslltymog9mjyUbVnwsmEUC-5E3e0Kmum3socT8j2We5aejAcc3n4YcCAwE4fe9Lf06xLbUBT5gP0F6FDyXhc3UTri1If5zm6nmb4ZdfdCxQG86omWxUZ6SOQbEVJ4UEwj1A7YV6yqb9STDtJ_hmFeApNnIQO58Jcn7JGSA0sH3v9MXyQbQuvAL6gsw2XS4JYXMJ3GhAjHGTvrt__c9NFEl9ljljy4zaNdaykTaZUSi72MdskhhH8ZXSwYewBA5PUSzWaDVdtHysq_cUOf1mY8pxpPJAXK6dMu3ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOi9yq3ZtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCNC5zq3ZtZQDFQaHfwQdlsUYfPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABQjPBAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIkrLOrdm1lAMVBod_BB2WxRh8EAEYASAAEgLcZPD_BwE&num=1&cid=CAQS0gEABaugfQ9KY9VTIkWgD3an5tlCLTxp7DwnFV44D1u5j-i9cJhXZXywnQfkVCTAJ31eWxzlPBIFXeiLpCbu75_e8TmZMlywgSQ_bLa8h6NHWw-p2wm2pl-Ikk714l2KMzV_kSfIDrdTkmhRlnetDb4F8clLPvprMT9rcoeR0rkL2V9g0hoJ3BN0SD1-QRmsEeNOamMxpwG64Jjg2gHRUEK_yXDW9qc26aFRqM0JjbDZ4a0zo4zM8XW6DRInF6gsuH8XQ_byuT8FCQMNtoQ0WvSn1-wYAQ&sig=AOD64_3nYTGjgXH11oVmXJvoQcIdEXO8KQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIkrLOrdm1lAMVBod_BB2WxRh8EAEYASAAEgLcZPD_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=ChdJ9YyIEatL0AYaO_tMPlovj4AeepKr8hgGYu4eh8xP15eW7jw4QASCHifUBYJ0BoAHjp8fSA8gBAakCnZiR_QjCgz6oAwHIA8sEqgTlAU_Q7eSE2OzvY7UHJslltymog9mjyUbVnwsmEUC-5E3e0Kmum3socT8j2We5aejAcc3n4YcCAwE4fe9Lf06xLbUBT5gP0F6FDyXhc3UTri1If5zm6nmb4ZdfdCxQG86omWxUZ6SOQbEVJ4UEwj1A7YV6yqb9STDtJ_hmFeApNnIQO58Jcn7JGSA0sH3v9MXyQbQuvAL6gsw2XS4JYXMJ3GhAjHGTvrt__c9NFEl9ljljy4zaNdaykTaZUSi72MdskhhH8ZXSwYewBA5PUSzWaDVdtHysq_cUOf1mY8pxpPJAXK6dMu3ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOi9yq3ZtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCNC5zq3ZtZQDFQaHfwQdlsUYfPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABQjPBAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIkrLOrdm1lAMVBod_BB2WxRh8EAEYASAAEgLcZPD_BwE&num=1&cid=CAQS0gEABaugfQ9KY9VTIkWgD3an5tlCLTxp7DwnFV44D1u5j-i9cJhXZXywnQfkVCTAJ31eWxzlPBIFXeiLpCbu75_e8TmZMlywgSQ_bLa8h6NHWw-p2wm2pl-Ikk714l2KMzV_kSfIDrdTkmhRlnetDb4F8clLPvprMT9rcoeR0rkL2V9g0hoJ3BN0SD1-QRmsEeNOamMxpwG64Jjg2gHRUEK_yXDW9qc26aFRqM0JjbDZ4a0zo4zM8XW6DRInF6gsuH8XQ_byuT8FCQMNtoQ0WvSn1-wYAQ&sig=AOD64_3nYTGjgXH11oVmXJvoQcIdEXO8KQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIkrLOrdm1lAMVBod_BB2WxRh8EAEYASAAEgLcZPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXyMnjr4T7Lo2kMK_Y_1fBBxZUohanSZFvLxz-D_rYYp-00WkTdkJp5GRDsAtFB3l5EojvCerXAZMZwa92CWRd9iJnIQZsY3yF_UezsMosSHhZNTW9e2dTVsTecwO_PJrey7isoEuWUQRBvOkjALTk-VjkwwuszpAM2yOq5XkaHpoUVB8rKwJUy62iuflqY-nRgSWuv8O4ijXyxJi7QWBqNXoQah04zbY0PQc6QvKKTLXZYctYChcuk8cmEoHKvpaosOprZthvauaLGzJwFRr7wGZxClMNYWmkAo_EyWK5V-paQvaRLb4lYJ_ggVf-tkaYkMMiJwrJ4d78zyt2ODU_Sd01WtDQQLhx6Mr4biMstHsq34Bb4FIN9-s7y6Y50_B9Kkdacj0GxVU392dmR86f6edxUNNqll-lh0UupBNo0F-qQTCi4nRUSbp33FxRElprBRJhZnZZkH5BrOdB_NyLdYbtpabu1eYs-fYW9RsxZns-f7f3AZEMPQ69eDTUWq-VLT3ViWnrGbMGF65ackvmU6Yxx49v8CxEsuIlzgjf1Hk9skQj3JGKF8Pzxpxj2i11_1QcChcjW1B-_ir1hlUHr-qAJNGThTtraEBTtY7eq6ouN8-ofDXt4fokywkQOao3UCkEe5h4a-XDpiz-WLY2CDQdjDRgCas9lGO1hCoB0olv8RuBtEdAlr90PEuJhHJvnzTmJorwgmXEANPGKKIxCvDUFaVknO1tAUNOnuMHDWqQpNPRSNJZBh5JoWhfOELthtm3WLwnUcfhIa7GH0p9yGKrfWMprh_akAqbisEx8akyh5be5B-jRCg65SFfFk1Q1IZw9os5SsXNVIV9e3FwtavfGCMbAC6-7VUJRNMLHDD9547NSHfirj1Nxhpm6E-roCF6AqWhWs8OXUdy3iGoCB4eIzjcE8xZm2DikGmevRmnDyoFI_Qvv-egUfeIGYgNNrQR2L7It8U0KoGSpsBs7CXlyDCrXkN5b5q0GitjFZ20ilSx-WmRj2N-bYy0anoE1XaknxwdLXzpwK8alsZfODxGQW8auNJOwEx6296Tx5BSUREqWZtcLTHitZ6EABhXJrBIPMmAF8tCq0vZVx6qrXAFstg7x8YSbyht5XYf-U6CMxmYHqNqGtxjuqy8bDAOmS5BPiy8ym4S8DW38EySsWBRmghsu_v1pGEFZPIDb6wCHkxpPYl4DbRXYH0LZ2G4_JPDVPERhyS7CnlcKvNrFqjn1nh-yY10eRdgz8rGQZzBHnxzyUIdRSKUESWP57OATwptYGpcSE5xuFJwBwv9Ccbyz4wanUP-Hp_EseY4GvgJztujhJQjoOOXZehbjZbySh3koJ6HECyx3Hjy43kxppEymak5a9rUhWoYMwmODCujxlbP8-fhkIOM9_XeaurFyyDebSuRiwVbwIAg21huYrIIO6RDoRBCEnrx2qS92RAcTKdOtjspnIgDujZ5FTnxzqz54R_YZfAa4k3DH5h3fgzLmSPHJBrS2n2PbbKhayEI2q0IUj7pTwfSNLMZvbOtMBhDBaI10hQYUulHth0O8bTqMNBIJlFbuKwuDvbZsOBNArvqasWO2W0nhQPvSka19EK_lV1o3y857Z5uYjYwcLsfiqu4-VhgnBRakXM6TLJsXRII7MAMA29o3WQJt3pKIVC7mhbqoftCfYonmgeUDESaCoF9tXFfludRmRXuARIuNRX5wQkcgfKC0SxdIHeSAgGmSppe9StqnFFTDOt-aznfvjxkrRBoadq_5o-DJF-PXfeInvw2fSnMfrwRkPIR2O1saPz2ySwKjEaKe0CtR2xhq_jDuU1KkpsU57qB4KZb1F49QvnXAx4SvaOzVpapX8Mfd6rm98qTNdn8r-hT2SMgo6cAzytF1J6ZLBHp5nmwUntFZIyf-6-GhG-M4p-OjNoN_0SZbCXlw85XglU4MSUZrhwAvxMZ_ANHgTlel-bgKHh2W2nGZkLxRJPMRuIl-6mGAhTqkoyNlyxJSwxw_monUToQWzxisZL5PPT-Ye1BI0mhCD240pQ2QmpO7yRuizFKlTtd0Cx_TX3nkabZzcAXI30MxtL4WzZiFR_XjZ2U8jtbz2i4sx9yue-1CVOJWC9oqcxvqGXxR3KhOyNOXQ8DHrILJVAtGEALS8XQm9vbz-OzkLsEcKhB5OzbyPL9hnyk5AbW0rxdlChbRLq5fAjY8WnEKwc3jlQpRx6rH1EgVEIeP_HKIKGTapp886GvmL5ruTrt5K22FGAehLA0YsbWNYZilOgMYyg-ucDRZTSJYNnHxE0IpvqWpzbv03Kpa8aNp5CTIC9W_sQxQVk-YjdgCoKxXZo3TO-v4juj4ZhzZfCgLdyIyvZWN11pn8jVpNS9lFesV3lrpbWNINxIvof28pAx_OMu0nCWtelDA4S-8VXcndHZja19SHOEI9Q&opi=122715837)

This resource agent manages CTDB, allowing one to use Clustered Samba in a Linux-HA/Pacemaker cluster. You need a shared filesystem (e.g. OCFS2) on which the CTDB lock will be stored. Create /etc/ctdb/nodes containing a list of private IP addresses of each node in the cluster, then configure this RA as a clone. To have CTDB manage Samba, set ctdb_manages_samba="yes". Note that this option will be deprecated in future, in favour of configuring a separate Samba resource.

For more information see [http://linux-ha.org/wiki/CTDB](http://linux-ha.org/wiki/CTDB)_(resource_agent)

## Supported Parameters

**ctdb_recovery_lock**

: The location of a shared lock file, common across all nodes. This must be on shared storage, e.g.: /shared-fs/samba/ctdb.lock (unique, required, string, no default)

**ctdb_manages_samba**
: Should CTDB manage starting/stopping the Samba service for you? This will be deprecated in future, in favor of configuring a separate Samba resource. (optional, boolean, default no)

**ctdb_manages_winbind**
: Should CTDB manage starting/stopping the Winbind service for you? This will be deprecated in future, in favor of configuring a separate Winbind resource. (optional, boolean, default no)

**ctdb_service_smb**
: Name of smb init script. Only necessary if CTDB is managing Samba directly. Will usually be auto-detected. (optional, string, no default)

**ctdb_service_nmb**
: Name of nmb init script. Only necessary if CTDB is managing Samba directly. Will usually be auto-detected. (optional, string, no default)

**ctdb_service_winbind**
: Name of winbind init script. Only necessary if CTDB is managing Winbind directly. Will usually be auto-detected. (optional, string, no default)

**ctdb_samba_skip_share_check**
: If there are very many shares it may not be feasible to check that all of them are available during each monitoring interval. In that case this check can be disabled. (optional, boolean, default yes)

**ctdb_monitor_free_memory**
: If the amount of free memory drops below this value the node will become unhealthy and ctdb and all managed services will be shutdown. Once this occurs, the administrator needs to find the reason for the OOM situation, rectify it and restart ctdb with "service ctdb start". (optional, integer, default 100)

**ctdb_start_as_disabled**
: When set to yes, the CTDB node will start in DISABLED mode and not host any public ip addresses. (optional, boolean, default yes)

**ctdb_config_dir**
: The directory containing various CTDB configuration files. The "nodes" and "notify.sh" scripts are expected to be in this directory, as is the "events.d" subdirectory. (optional, string, default /etc/ctdb)

**ctdb_binary**
: Full path to the CTDB binary. (optional, string, default /usr/bin/ctdb)

**ctdbd_binary**
: Full path to the CTDB cluster daemon binary. (optional, string, default /usr/sbin/ctdbd)

**ctdb_socket**
: Full path to the domain socket that ctdbd will create, used for local clients to attach and communicate with the ctdb daemon. (unique, optional, string, default /var/lib/ctdb/ctdb.socket)

**ctdb_dbdir**
: The directory to put the local CTDB database files in. Persistent database files will be put in ctdb_dbdir/persistent. (unique, optional, string, default /var/lib/ctdb)

**ctdb_logfile**
: Full path to log file. To log to syslog instead, use the value "syslog". (optional, string, default /var/log/ctdb/log.ctdb)

**ctdb_debuglevel**
: What debug level to run at (0-10). Higher means more verbose. (optional, integer, default 2)

**smb_conf**
: Path to default samba config file. Only necessary if CTDB is managing Samba. (optional, string, default /etc/samba/smb.conf)

**smb_private_dir**
: The directory for smbd to use for storing such files as smbpasswd and secrets.tdb. Old versions of CTBD (prior to 1.0.50) required this to be on shared storage. This parameter should not be set for current versions of CTDB, and only remains in the RA for backwards compatibility. (unique, optional, string, no default)

**smb_passdb_backend**
: Which backend to use for storing user and possibly group information. Only necessary if CTDB is managing Samba. (optional, string, default tdbsam)

**smb_idmap_backend**
: Which backend to use for SID/uid/gid mapping. Only necessary if CTDB is managing Samba. (optional, string, default tdb2)

## Supported Actions

This resource agent supports the following actions (operations):

**start**

: Starts the resource. Suggested minimum timeout: 90.

**stop**
: Stops the resource. Suggested minimum timeout: 100.

**monitor**
: Performs a detailed status check. Suggested minimum timeout: 20. Suggested interval: 10.

**meta-data**
: Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5.

**validate-all**
: Performs a validation of the resource configuration. Suggested minimum timeout: 30.

## Example

The following is an example configuration for a CTDB resource using the **crm** (8) shell:

: 
  ```
  primitive p_CTDB ocf:heartbeat:CTDB \
    params \
      ctdb_recovery_lock= string  \
    op monitor timeout="20" interval="10" depth="0"
  ```

## See Also

**[http://www.linux-ha.org/wiki/CTDB](http://www.linux-ha.org/wiki/CTDB)_(resource_agent)**

## Author

**Linux-HA contributors (see the resource agent source for information about individual authors)**
---
title: "vprintf(3): formatted output conversion - Linux man page"
source: "https://linux.die.net/man/3/vprintf"
---

# vprintf(3) - Linux man page

## Name

printf, fprintf, sprintf, snprintf, vprintf, vfprintf, vsprintf, vsnprintf - formatted output conversion

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJZnMycktOczVRREZWNEh2QUVkY1VzYm93GAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARKWEQqHEWh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3RMM19fclhCS2gxc2t2Si1Qd3NXTE55LXNhR2hqOVJwT21sb3J0LV95SE1rQVRTc200TWhXQ1FPY3R4QkhlRzc1bXNwLS0zR3FlMzVyUTFMc2g3UkVYN1FWSll4cVRBYV93cjBOa1BZSXIyNHV4d2lpMnRrallrYXdKWGNDdGl2Yi1SSjBUdnBndTdmNFVEeTlic1NOajM5cTRfcDlxRHpDclNndGY4dVozS09DMm9wZkN4Z3BlcGZpeFQ1LWJuM2ozeDdjckpfRmJZQ0FxY04yamJ6bE15REd6dXMwTUgxbDFrbVFKTGhZejJCVXAzQXl3OE1hUXBNc0VVUzhsVThiWkhibkI3cnNraDZSWlNwaGx6X3RBLTNwaWVZakpNTHhZVk5fWW51RUVVMnMxdDMwamdYOHVONUw5WUJJMUZxU1pYdUE5ZGRBREtCdlotekVQS3NDVFY5a0tSNDVOcmdlUEdkOU1sekhMYTJERnNsUDVLVWYwLTlCZTYtNGZqNDBsT3FCcWV3N2FybHF0VVlHSE8yanhFNFlzbmZYdF8tdEFRNHBGaU9BUU9PTmxURTBYUFlmVVczbXRzY1dvSElsYS1WUjVYR09aTFRFcVJtbUF3V05YamVZUG54eGJlTkF4R0FobWZhQnhPMEg1UGt5Uzk4U3MwdTMxc2hqaUgyOGV3c3dkMWFDLVFNbW1tX0RCYTBoQXF3Q1JrMDhpNzQxR3NNNGwwcnpCeVZQdG81R05lbFBoNEtvQU1UUDIySE11eC1jazlIWDBCeTQ5MGF3ckt5ODNUcmtBLUEwOEhmNk53MVFpS3BVanFvNUxONHlsVVVOcFVVRVY3eDVqNFNMdXpaUEpBblNKSS1sdmlrbjVXdjR5Y1hSdE5WSUw1TnQ1c3NEZXhWMk14N3RlTFN5SlBrRUdyUVdNSS12TDJtQzlGc01wMHdiX28tRFcyV2VKbnNmREx2M3ZqdkliYXdySnlkNjEwbHZ4WEdTdTY4TW1UQ2RLNk5FMjBZQVdxeUItVVQ0bWk1WnJyeGpZYkNoMUp2S1Ztc3ZtUnp2eEljMmxBOUR4M2w2S1ZNbXJCcmJoWHlWSnRqdzNZa3YxTmd6ZU0wYVc0UnZ2aTAwUUJsdng0N1dTMExyZnVhX2k0RGtQZ2hkZVBjREQtSUM3N0JTYzNjaWg2dWp6ejQyQm1JX0tpZEUxSUJnanJET0tMTWJ1U3B0X1MycnpnUDVjTGd3OVRsSXd2V2JrclRFY3Rha1FPTDAySThQQ3J1VkhPbWtxWi1VRTF6dzFvMWJ4NzJrSklrOVV2bFNwa09pLUU1SkFCeWI5WDZGT3BrVTE5NE85Yml5Nk5tNF9xZVFIMVgyS0NqM2JfRU5PeWhmVzlIdjRJYVI4VzRkTl9xMlRRcEpWWmRES042am5uMTZjWjF0bDI4bk1tdXZBUF80em1OUzBYMWFDbDBDMXdKQ2tBdk5PSFJ4aDdlSGF5amd3SzMxc25HYUJodzhzZk9VNHIyeEZybmxUeGlYcUVoRDJ2cUFsWXR5eUlyNDBDYnk2VTI2Um9UemVnSDdHeHF0TFBQMlhMeVk4UTlHQTlEZVBpOVViYjQybGxMUjhjYzFYNl90VUdDeGJSRWFJNm1DV2VBdWdnbzRJY1FSQUZGMy1DcGd3enFTcmFkMlh3cVNOVmcwLVV0ajB0TWdBSWJ0UUdTY1FoZE14YnhRSWdZOTVsSndCS0JTLVNOLUhQOEZBMXVWajJxLVRYRE96M0dzOVRGVHdyZFVrNDRIQndocTlyZlAwdjNQaE1LMGZHMEVaYjE4eEQ2a2t0bldEZFhyRUlTTUtGRlgxczFaZWplM1VCNlAybE1UaExWTndhTzJDYzJHQnNiZHZwelZaclk0QjA2SEFhNFJvbExjSE9nUmxiWDhtSXcmc2FpPUFNZmwtWVMwdnVLeHhDcERlUVF3N2JhVDMyNEtVaERSVGJURnJUOWtEY0FPWFhqaWRFbkI0eVpqd2RQOEhyR1pfX1k0ZzdZNjVNeU95LVpTZkM3WW1NUHh3eUJ3bnpUa0ptaHVHUzJJLXBCQUxmMUNYWGw4NlJkMGNjVndqTENpc2J4UG95UjZVUmhNbndiM0tFVkJhQS1qb3B6N0l1ZVAzSkJaWDRRdjZSOF96bldpaXZpYi1hRHQ2MFp4aUs3TkNPVmFWQk1pSWsybFQxR1VWWjdwM2tyamFGMUJuQXlKU2N0emZtd1ZrU3J2SzJWM2VEb3A2U3VfdUZaSXkyNGlzWEpJQmpFT2hPWGJwNHExWTdDcU9hYlJqZVgxTkFBMFA1eTdNSDA2UFlTNkpSeHJ6Q0h1cDB2YW81OEhzTG1ZTkZXSVFwcjI5T0R0Z2FFdkNsdVFHaWptWDVSdHpBJnNpZz1DZzBBcktKU3pQWkVyUE1QNVJpSkVBRSZjaWQ9Q0FRUzBRRUFCYXVnZll1MDduZ1psYTIxSVhJdVVEdy1CMDBpZVZ3LWVYNk50LU8wZmJVT29aSmNDMjYwaS1nWHIwSzBpRUR4VkJBYkJFZ0g0eTYxbWlscDc3OHowYlJLLThic3FrYktkTElFcTUyQW1TUzJtNUlBSzBLM3N2Zllkbmt5eFc3ZWprN2tVSnRwejVDV1BPeHdCMVZBOExBM2VWVkt1OGxCbWdIVi0yQjZ5MkV3MlpQRW9aMDF5OFlFMHVtQTE1YklnYUk3YTBLUjBmcTlnRzFtWHFScHlzTmJDS2x4dEljeVhxVVpGeHRoYzJMTVo0dGxnSGUwUEZYYlh3WDdoTDFSOWJtSnpQVTNFZkFVRGtETEpIWm5CQmdCEgAaACABKAAwBDgAGh4KGkNJZnMycktOczVRREZWNEh2QUVkY1VzYm93EAU" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeAGNTcYCaseRCd6O8L0P8ZbtmAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnOSP_1mwYM-qAMByAPLBKoE-wFP0KltdO3D72LwcCIwLfsVmOx-_n7ob2qqXMof5QhLA3v-7iycC0qmw-icqeHZeZlVv9pN8Wf5bYj4TAgEUKYhI0U1pcHMQdmvAFMufchvlUWrD8z6AqG3PSWgelLJ6o6DVlDVBdokapdXtXgZPfKzcvpEbEXDduLGYSAkKxGwL-XX-8_PyFQrFhQfXQiqaM8VnmT4Ay2vLyqbrtqcwE472k7-wJeHzQn-YSS97tD44OwZfkwxGzl24gDoFXCZlAruF-wNqDQkw9qz484KmwUxqkEv6sfjZi36GlIXBcGqBfsE2zA2P6hs7jrfcBkzSZ6PmxX9UXOtQ0uqPsAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOPO2rKNs5QDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCJnx2rKNs5QDFV4HvAEdcUsbo_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE&num=1&cid=CAQS0QEABaugfYu07ngZla21IXIuUDw-B00ieVw-eX6Nt-O0fbUOoZJcC260i-gXr0K0iEDxVBAbBEgH4y61milp778z0bRK-8bsqkbKdLIEq52AmSS2m5IAK0K3svfYdnkyxW7ejk7kUJtpz5CWPOxwB1VA8LA3eVVKu8lBmgHV-2B6y2Ew2ZPEoZ01y8YE0umA15bIgaI7a0KR0fq9gG1mXqRpysNbCKlxtIcyXqUZFxthc2LMZ4tlgHe0PFXbXwX7hL1R9bmJzPU3EfAUDkDLJHZnBBgB&sig=AOD64_320wcRBY9mGkxfxQTJ5fodvnFwTA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeAGNTcYCaseRCd6O8L0P8ZbtmAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnOSP_1mwYM-qAMByAPLBKoE-wFP0KltdO3D72LwcCIwLfsVmOx-_n7ob2qqXMof5QhLA3v-7iycC0qmw-icqeHZeZlVv9pN8Wf5bYj4TAgEUKYhI0U1pcHMQdmvAFMufchvlUWrD8z6AqG3PSWgelLJ6o6DVlDVBdokapdXtXgZPfKzcvpEbEXDduLGYSAkKxGwL-XX-8_PyFQrFhQfXQiqaM8VnmT4Ay2vLyqbrtqcwE472k7-wJeHzQn-YSS97tD44OwZfkwxGzl24gDoFXCZlAruF-wNqDQkw9qz484KmwUxqkEv6sfjZi36GlIXBcGqBfsE2zA2P6hs7jrfcBkzSZ6PmxX9UXOtQ0uqPsAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOPO2rKNs5QDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCJnx2rKNs5QDFV4HvAEdcUsbo_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE&num=1&cid=CAQS0QEABaugfYu07ngZla21IXIuUDw-B00ieVw-eX6Nt-O0fbUOoZJcC260i-gXr0K0iEDxVBAbBEgH4y61milp778z0bRK-8bsqkbKdLIEq52AmSS2m5IAK0K3svfYdnkyxW7ejk7kUJtpz5CWPOxwB1VA8LA3eVVKu8lBmgHV-2B6y2Ew2ZPEoZ01y8YE0umA15bIgaI7a0KR0fq9gG1mXqRpysNbCKlxtIcyXqUZFxthc2LMZ4tlgHe0PFXbXwX7hL1R9bmJzPU3EfAUDkDLJHZnBBgB&sig=AOD64_320wcRBY9mGkxfxQTJ5fodvnFwTA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeAGNTcYCaseRCd6O8L0P8ZbtmAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnOSP_1mwYM-qAMByAPLBKoE-wFP0KltdO3D72LwcCIwLfsVmOx-_n7ob2qqXMof5QhLA3v-7iycC0qmw-icqeHZeZlVv9pN8Wf5bYj4TAgEUKYhI0U1pcHMQdmvAFMufchvlUWrD8z6AqG3PSWgelLJ6o6DVlDVBdokapdXtXgZPfKzcvpEbEXDduLGYSAkKxGwL-XX-8_PyFQrFhQfXQiqaM8VnmT4Ay2vLyqbrtqcwE472k7-wJeHzQn-YSS97tD44OwZfkwxGzl24gDoFXCZlAruF-wNqDQkw9qz484KmwUxqkEv6sfjZi36GlIXBcGqBfsE2zA2P6hs7jrfcBkzSZ6PmxX9UXOtQ0uqPsAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOPO2rKNs5QDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCJnx2rKNs5QDFV4HvAEdcUsbo_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE&num=1&cid=CAQS0QEABaugfYu07ngZla21IXIuUDw-B00ieVw-eX6Nt-O0fbUOoZJcC260i-gXr0K0iEDxVBAbBEgH4y61milp778z0bRK-8bsqkbKdLIEq52AmSS2m5IAK0K3svfYdnkyxW7ejk7kUJtpz5CWPOxwB1VA8LA3eVVKu8lBmgHV-2B6y2Ew2ZPEoZ01y8YE0umA15bIgaI7a0KR0fq9gG1mXqRpysNbCKlxtIcyXqUZFxthc2LMZ4tlgHe0PFXbXwX7hL1R9bmJzPU3EfAUDkDLJHZnBBgB&sig=AOD64_320wcRBY9mGkxfxQTJ5fodvnFwTA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeAGNTcYCaseRCd6O8L0P8ZbtmAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnOSP_1mwYM-qAMByAPLBKoE-wFP0KltdO3D72LwcCIwLfsVmOx-_n7ob2qqXMof5QhLA3v-7iycC0qmw-icqeHZeZlVv9pN8Wf5bYj4TAgEUKYhI0U1pcHMQdmvAFMufchvlUWrD8z6AqG3PSWgelLJ6o6DVlDVBdokapdXtXgZPfKzcvpEbEXDduLGYSAkKxGwL-XX-8_PyFQrFhQfXQiqaM8VnmT4Ay2vLyqbrtqcwE472k7-wJeHzQn-YSS97tD44OwZfkwxGzl24gDoFXCZlAruF-wNqDQkw9qz484KmwUxqkEv6sfjZi36GlIXBcGqBfsE2zA2P6hs7jrfcBkzSZ6PmxX9UXOtQ0uqPsAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOPO2rKNs5QDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCJnx2rKNs5QDFV4HvAEdcUsbo_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE&num=1&cid=CAQS0QEABaugfYu07ngZla21IXIuUDw-B00ieVw-eX6Nt-O0fbUOoZJcC260i-gXr0K0iEDxVBAbBEgH4y61milp778z0bRK-8bsqkbKdLIEq52AmSS2m5IAK0K3svfYdnkyxW7ejk7kUJtpz5CWPOxwB1VA8LA3eVVKu8lBmgHV-2B6y2Ew2ZPEoZ01y8YE0umA15bIgaI7a0KR0fq9gG1mXqRpysNbCKlxtIcyXqUZFxthc2LMZ4tlgHe0PFXbXwX7hL1R9bmJzPU3EfAUDkDLJHZnBBgB&sig=AOD64_320wcRBY9mGkxfxQTJ5fodvnFwTA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeAGNTcYCaseRCd6O8L0P8ZbtmAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnOSP_1mwYM-qAMByAPLBKoE-wFP0KltdO3D72LwcCIwLfsVmOx-_n7ob2qqXMof5QhLA3v-7iycC0qmw-icqeHZeZlVv9pN8Wf5bYj4TAgEUKYhI0U1pcHMQdmvAFMufchvlUWrD8z6AqG3PSWgelLJ6o6DVlDVBdokapdXtXgZPfKzcvpEbEXDduLGYSAkKxGwL-XX-8_PyFQrFhQfXQiqaM8VnmT4Ay2vLyqbrtqcwE472k7-wJeHzQn-YSS97tD44OwZfkwxGzl24gDoFXCZlAruF-wNqDQkw9qz484KmwUxqkEv6sfjZi36GlIXBcGqBfsE2zA2P6hs7jrfcBkzSZ6PmxX9UXOtQ0uqPsAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOPO2rKNs5QDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCJnx2rKNs5QDFV4HvAEdcUsbo_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE&num=1&cid=CAQS0QEABaugfYu07ngZla21IXIuUDw-B00ieVw-eX6Nt-O0fbUOoZJcC260i-gXr0K0iEDxVBAbBEgH4y61milp778z0bRK-8bsqkbKdLIEq52AmSS2m5IAK0K3svfYdnkyxW7ejk7kUJtpz5CWPOxwB1VA8LA3eVVKu8lBmgHV-2B6y2Ew2ZPEoZ01y8YE0umA15bIgaI7a0KR0fq9gG1mXqRpysNbCKlxtIcyXqUZFxthc2LMZ4tlgHe0PFXbXwX7hL1R9bmJzPU3EfAUDkDLJHZnBBgB&sig=AOD64_320wcRBY9mGkxfxQTJ5fodvnFwTA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeAGNTcYCaseRCd6O8L0P8ZbtmAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnOSP_1mwYM-qAMByAPLBKoE-wFP0KltdO3D72LwcCIwLfsVmOx-_n7ob2qqXMof5QhLA3v-7iycC0qmw-icqeHZeZlVv9pN8Wf5bYj4TAgEUKYhI0U1pcHMQdmvAFMufchvlUWrD8z6AqG3PSWgelLJ6o6DVlDVBdokapdXtXgZPfKzcvpEbEXDduLGYSAkKxGwL-XX-8_PyFQrFhQfXQiqaM8VnmT4Ay2vLyqbrtqcwE472k7-wJeHzQn-YSS97tD44OwZfkwxGzl24gDoFXCZlAruF-wNqDQkw9qz484KmwUxqkEv6sfjZi36GlIXBcGqBfsE2zA2P6hs7jrfcBkzSZ6PmxX9UXOtQ0uqPsAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOPO2rKNs5QDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCJnx2rKNs5QDFV4HvAEdcUsbo_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE&num=1&cid=CAQS0QEABaugfYu07ngZla21IXIuUDw-B00ieVw-eX6Nt-O0fbUOoZJcC260i-gXr0K0iEDxVBAbBEgH4y61milp778z0bRK-8bsqkbKdLIEq52AmSS2m5IAK0K3svfYdnkyxW7ejk7kUJtpz5CWPOxwB1VA8LA3eVVKu8lBmgHV-2B6y2Ew2ZPEoZ01y8YE0umA15bIgaI7a0KR0fq9gG1mXqRpysNbCKlxtIcyXqUZFxthc2LMZ4tlgHe0PFXbXwX7hL1R9bmJzPU3EfAUDkDLJHZnBBgB&sig=AOD64_320wcRBY9mGkxfxQTJ5fodvnFwTA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeAGNTcYCaseRCd6O8L0P8ZbtmAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnOSP_1mwYM-qAMByAPLBKoE-wFP0KltdO3D72LwcCIwLfsVmOx-_n7ob2qqXMof5QhLA3v-7iycC0qmw-icqeHZeZlVv9pN8Wf5bYj4TAgEUKYhI0U1pcHMQdmvAFMufchvlUWrD8z6AqG3PSWgelLJ6o6DVlDVBdokapdXtXgZPfKzcvpEbEXDduLGYSAkKxGwL-XX-8_PyFQrFhQfXQiqaM8VnmT4Ay2vLyqbrtqcwE472k7-wJeHzQn-YSS97tD44OwZfkwxGzl24gDoFXCZlAruF-wNqDQkw9qz484KmwUxqkEv6sfjZi36GlIXBcGqBfsE2zA2P6hs7jrfcBkzSZ6PmxX9UXOtQ0uqPsAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOPO2rKNs5QDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCJnx2rKNs5QDFV4HvAEdcUsbo_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE&num=1&cid=CAQS0QEABaugfYu07ngZla21IXIuUDw-B00ieVw-eX6Nt-O0fbUOoZJcC260i-gXr0K0iEDxVBAbBEgH4y61milp778z0bRK-8bsqkbKdLIEq52AmSS2m5IAK0K3svfYdnkyxW7ejk7kUJtpz5CWPOxwB1VA8LA3eVVKu8lBmgHV-2B6y2Ew2ZPEoZ01y8YE0umA15bIgaI7a0KR0fq9gG1mXqRpysNbCKlxtIcyXqUZFxthc2LMZ4tlgHe0PFXbXwX7hL1R9bmJzPU3EfAUDkDLJHZnBBgB&sig=AOD64_320wcRBY9mGkxfxQTJ5fodvnFwTA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIh-zaso2zlAMVXge8AR1xSxujEAEYASAAEgKDKvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWiX1SztW2ditKu7t5mqAxVgoZC8wtUjZnAF7XV0YVNz3lypwxapjWsCwZT7no1lLrwEuc-L7uRnUYJlvqK__gAwNAlXa2HjgkBXTiLx-t0Y5iTKqHxSg91Hu1OwyrFXd6igzjP4WV6G3cAs5QL_simgzycj_SbMhcNpXEFBU8QbNLaLbsO3kCbpOiJ3s1ygE3w-qR8uzzaVh1RzX19V1YPiXujSZa_QfR0pcgDxD78HVQHqids14Zt_14mcqTgFlY1l4jdvnpb2Hw6ibe3bWqgt-FzJZW9Ixisk-rCcTan0GNeaSPSjkqWAPKLjDUF6ogisSg9-62Ap38_jiZ51Xi5mHJvE91vx5SGYxwUtskJ0rKEB0BetpyUPfPBtmqwtu1HjUarRntPKm4jglzr-baPmSgdvq9aVgpobsgIevtdZqfYhxfTShUUKjewN__YeV9eDfS4nvfjuULTmlW30wRHfCcQ12lUex86g2VvSCUUA8Oaw46afU1Cvpa8-lKrofsJMDe-xc0UtbwhCSHw0IB3ZAacs7tAjI3XtpiFbk5b_yLlHVnV2_V5oWd9AaC9r6N-c6g7ctkUFr4TpLklMEhVKN5gQi_fkEUgXtISL41dDgZv1WxqWxBmmKj5Eow09c238D1MjbI5g45Id378NVGxWU0FovCDtqAmk0WtX7aI6F4WTjYmJg6U0BO_H5GaA8_OgWA5ZWX3Oj6W8KExa8i1-L-ZZdUcOLmyS2VFYQE5JRqgSlaBtz7049zMDCcf_YViQeA-hayH4GloyD7a6SZfawsh_76Oijs9Y4a4wdwCSqc-WNoQ8pas45-BabOAKpRY_mWwTi9n8CawYMH-eZoNxdexUErg6N2X6SoPn_UO2Qegiwq8B43xAHD0wPx6Hvr6S6-GYl1UvcjHTIbxabwqsNFle8GdM-un2nqzofnhGzYW2lH-Z_i_kSz5EPL-WWaqf_KCoAI2fLG66Q_Nz07akIjsfKNefxYJQj6dtBcPmzFxgU0cPbSFa8Xs_-YR03gumWGE2b_7u-t0BsrOTzE10UKlKWELorypf62Bf4EV8zlfgL3MmOzvpRJwFrNy-8Zl8w-3pwbvp674hhtLQBRX7PhxT1VujqXVDS9MGqn4BiZwFFbesyYf-L3ZjZNK8_fFdz8vGhGohYYuDRxOCaHXVYGsF6JALjsGsn505H1bQ2IYNyR5S7KG8sBZJWF1gd3B-1ScJ8OUivFGiRnF_LveSXp7ghSIbE1h5sXSlkmHLjWmKDPxe4oQU6gZVNZYjKvthDZydAFNeJ7iG3tQTY8IGHPgawF8zB51tlna0ABDROURNykpdLIzWbeuEBtfUJpxTH8LsNOziAs5qU7wFEnxsE5xhbo28JpqmCpNpci8SUAxDiTa-tDiuWRUS3wgLwWQk2pWM3o0spJ852GVyemES5FA8jxMcNb2RzHu1AcTOXVc-4uK83vGgeuhCLGzDilZC2jPrnC6TcqnSi1nG1k5KpWKYAjfOLTX7QlU1EIzCBH1ZpwHTJ_H-ES3LWAGaaQ7VEt-hEnd-UJXrqHFmG9zh_oHI1yPimt16512XFKDiAi3-p4hqs5dDvQK4BgCa1j1bDdBKL5WJeLwkY2sCqas9VlAmE9naLzFvukGIdtaXRuAOr6XyuYDJicAIAIolMIisbA1hnsFLJJMlz-2ZOZZfwDmEf31giSubBjyXoI_rFABPx2Bd9aD0o40-PquZvWlVp2lMLV0bYLZfxagilyHRyH9mhvXWnvM42QYZgT9y2M1eFcdFPUuEGTRn8zyE4cEAmuga0WfCMFoIMzfAts4G4yQzKasPuSaxjqXslgT0yy-eatPI0dtrw5vwfOC-x8aIukDeFc_4iVkBkm82NHQJxNZGo0WmtsOeX22d7OGjKW950PfMnk83GmAlyCqttZQYvJf4-TOSHRpMw_kxPrBzSNEclTUDUukIHhYUpRacKEhQg4baUDG9qVuIK2zGsEIo3PLsYj514SBAB6POKcput0la8d1z_fnWx69EapMrwf8M4qIe71fBMjEaJUEEeCoG36BtJGhaxpdpY07T3hHe8wyxuV2Ee1Vzc_-ZosrY1IY_hItMwp7owcql8pSBvasqZJb-0wOkqBfXDgPHJX9Sq_5L3tdKO8418xsPrCcZtxkwsgl_2RLKWUPTd7Dbr_pKx7cW0cYrDV7D34AClWyinLKbtQx0U1Se3hDhyBbz3PFyMOKe_PC7Jz7fHL2JSud9AxLT_Pz5PJY5KA1uwdkk-SoU-s7U9SMkL_tRGZAWKTqsPuZeEs6m_7BSz42YnEEx6A-Cf3AvtQK6I1W_0Ftev45G_589eGAkTwmHmCvmlRvQs6Di_XJbfJSKMwCQbnVnAJfS1v2u5obwRXzJcsfJGqyFUACuq6NFN6n2n9IyOO22-Y1iocegdjot8tGt1V_Hm1JAhRjzYJujnXLy-wyqvY6wMkqHgUAPBBYXd4&opi=122715837)

**#include <[stdio.h](https://linux.die.net/include/stdio.h)>**

**int printf(const char *** *format* **, ...);  
int fprintf(FILE *** *stream* **, const char *** *format* **, ...);  
int sprintf(char *** *str* **, const char *** *format* **, ...);  
int snprintf(char *** *str* **, size_t** *size* **, const char *** *format* **, ...);**

**#include <stdarg.h>**

**int vprintf(const char *** *format* **, va_list** *ap* **);  
int vfprintf(FILE *** *stream* **, const char *** *format* **, va_list** *ap* **);  
int vsprintf(char *** *str* **, const char *** *format* **, va_list** *ap* **);  
int vsnprintf(char *** *str* **, size_t** *size* **, const char *** *format* **, va_list** *ap* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**snprintf** (), **vsnprintf** ():
: _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The functions in the **printf** () family produce output according to a *format* as described below. The functions **printf** () and **vprintf** () write output to *stdout* , the standard output stream; **fprintf** () and **vfprintf** () write output to the given output *stream* ; **sprintf** (), **snprintf** (), **vsprintf** () and **vsnprintf** () write to the character string *str* .

The functions **snprintf** () and **vsnprintf** () write at most *size* bytes (including the terminating null byte ('\0')) to *str* .

The functions **vprintf** (), **vfprintf** (), **vsprintf** (), **vsnprintf** () are equivalent to the functions **printf** (), **fprintf** (), **sprintf** (), **snprintf** (), respectively, except that they are called with a *va_list* instead of a variable number of arguments. These functions do not call the *va_end* macro. Because they invoke the *va_arg* macro, the value of *ap* is undefined after the call. See **[stdarg](https://linux.die.net/man/3/stdarg)** (3).

These eight functions write the output under the control of a *format* string that specifies how subsequent arguments (or arguments accessed via the variable-length argument facilities of **[stdarg](https://linux.die.net/man/3/stdarg)** (3)) are converted for output.

C99 and POSIX.1-2001 specify that the results are undefined if a call to **sprintf** (), **snprintf** (), **vsprintf** (), or **vsnprintf** () would cause copying to take place between objects that overlap (e.g., if the target string array and one of the supplied input arguments refer to the same buffer). See NOTES.

**Return value**

Upon successful return, these functions return the number of characters printed (excluding the null byte used to end output to strings).

The functions **snprintf** () and **vsnprintf** () do not write more than *size* bytes (including the terminating null byte ('\0')). If the output was truncated due to this limit then the return value is the number of characters (excluding the terminating null byte) which would have been written to the final string if enough space had been available. Thus, a return value of *size* or more means that the output was truncated. (See also below under NOTES.)

If an output error is encountered, a negative value is returned.

**Format of the format string**

The format string is a character string, beginning and ending in its initial shift state, if any. The format string is composed of zero or more directives: ordinary characters (not **%** ), which are copied unchanged to the output stream; and conversion specifications, each of which results in fetching zero or more subsequent arguments. Each conversion specification is introduced by the character **%** , and ends with a *conversion specifier* . In between there may be (in this order) zero or more *flags* , an optional minimum *field width* , an optional *precision* and an optional *length modifier* .

The arguments must correspond properly (after type promotion) with the conversion specifier. By default, the arguments are used in the order given, where each '*' and each conversion specifier asks for the next argument (and it is an error if insufficiently many arguments are given). One can also specify explicitly which argument is taken, at each place where an argument is required, by writing "%m$" instead of '%' and "*m$" instead of '*', where the decimal integer m denotes the position in the argument list of the desired argument, indexed starting from 1. Thus,
: 
  ```
  printf("%*d", width, num);
  ```

and
: 
  ```
  printf("%2$*1$d", width, num);
  ```

are equivalent. The second style allows repeated references to the same argument. The C99 standard does not include the style using '$', which comes from the Single UNIX Specification. If the style using '$' is used, it must be used throughout for all conversions taking an argument and all width and precision arguments, but it may be mixed with "%%" formats which do not consume an argument. There may be no gaps in the numbers of arguments specified using '$'; for example, if arguments 1 and 3 are specified, argument 2 must also be specified somewhere in the format string.

For some numeric conversions a radix character ("decimal point") or thousands' grouping character is used. The actual character used depends on the **LC_NUMERIC** part of the locale. The POSIX locale uses '.' as radix character, and does not have a grouping character. Thus,
: 
  ```
  printf("%'.2f", 1234567.89);
  ```

results in "1234567.89" in the POSIX locale, in "1234567,89" in the nl_NL locale, and in "1.234.567,89" in the da_DK locale.

**The flag characters**

The character % is followed by zero or more of the following flags:
**#**

The value should be converted to an "alternate form". For **o** conversions, the first character of the output string is made zero (by prefixing a 0 if it was not zero already). For **x** and **X** conversions, a nonzero result has the string "0x" (or "0X" for **X** conversions) prepended to it. For **a** , **A** , **e** , **E** , **f** , **F** , **g** , and **G** conversions, the result will always contain a decimal point, even if no digits follow it (normally, a decimal point appears in the results of those conversions only if a digit follows). For **g** and **G** conversions, trailing zeros are not removed from the result as they would otherwise be. For other conversions, the result is undefined.

**0**

The value should be zero padded. For **d** , **i** , **o** , **u** , **x** , **X** , **a** , **A** , **e** , **E** , **f** , **F** , **g** , and **G** conversions, the converted value is padded on the left with zeros rather than blanks. If the **0** and **-** flags both appear, the **0** flag is ignored. If a precision is given with a numeric conversion ( **d** , **i** , **o** , **u** , **x** , and **X** ), the **0** flag is ignored. For other conversions, the behavior is undefined.

**-**

The converted value is to be left adjusted on the field boundary. (The default is right justification.) Except for **n** conversions, the converted value is padded on the right with blanks, rather than on the left with blanks or zeros. A **-** overrides a **0** if both are given.

**' '**

(a space) A blank should be left before a positive number (or empty string) produced by a signed conversion.

**+**

A sign (+ or -) should always be placed before a number produced by a signed conversion. By default a sign is used only for negative numbers. A **+** overrides a space if both are used.
The five flag characters above are defined in the C standard. The SUSv2 specifies one further flag character.
**'**

For decimal conversion ( **i** , **d** , **u** , **f** , **F** , **g** , **G** ) the output is to be grouped with thousands' grouping characters if the locale information indicates any. Note that many versions of **[gcc](https://linux.die.net/man/1/gcc)** (1) cannot parse this option and will issue a warning. SUSv2 does not include *%'F* .
glibc 2.2 adds one further flag character.
**I**

For decimal integer conversion ( **i** , **d** , **u** ) the output uses the locale's alternative output digits, if any. For example, since glibc 2.2.3 this will give Arabic-Indic digits in the Persian ("fa_IR") locale.

**The field width**

An optional decimal digit string (with nonzero first digit) specifying a minimum field width. If the converted value has fewer characters than the field width, it will be padded with spaces on the left (or right, if the left-adjustment flag has been given). Instead of a decimal digit string one may write "*" or "*m$" (for some decimal integer *m* ) to specify that the field width is given in the next argument, or in the *m* -th argument, respectively, which must be of type *int* . A negative field width is taken as a '-' flag followed by a positive field width. In no case does a nonexistent or small field width cause truncation of a field; if the result of a conversion is wider than the field width, the field is expanded to contain the conversion result.

**The precision**

An optional precision, in the form of a period ('.') followed by an optional decimal digit string. Instead of a decimal digit string one may write "*" or "*m$" (for some decimal integer m) to specify that the precision is given in the next argument, or in the m-th argument, respectively, which must be of type *int* . If the precision is given as just '.', or the precision is negative, the precision is taken to be zero. This gives the minimum number of digits to appear for **d** , **i** , **o** , **u** , **x** , and **X** conversions, the number of digits to appear after the radix character for **a** , **A** , **e** , **E** , **f** , and **F** conversions, the maximum number of significant digits for **g** and **G** conversions, or the maximum number of characters to be printed from a string for **s** and **S** conversions.

**The length modifier**

Here, "integer conversion" stands for **d** , **i** , **o** , **u** , **x** , or **X** conversion.
**hh**

A following integer conversion corresponds to a *signed char* or *unsigned char* argument, or a following **n** conversion corresponds to a pointer to a *signed char* argument.

**h**

A following integer conversion corresponds to a *short int* or *unsigned short int* argument, or a following **n** conversion corresponds to a pointer to a *short int* argument.

**l**

(ell) A following integer conversion corresponds to a *long int* or *unsigned long int* argument, or a following **n** conversion corresponds to a pointer to a *long int* argument, or a following **c** conversion corresponds to a *wint_t* argument, or a following **s** conversion corresponds to a pointer to *wchar_t* argument.

**ll**

(ell-ell). A following integer conversion corresponds to a *long long int* or *unsigned long long int* argument, or a following **n** conversion corresponds to a pointer to a *long long int* argument.

**L**

A following **a** , **A** , **e** , **E** , **f** , **F** , **g** , or **G** conversion corresponds to a *long double* argument. (C99 allows %LF, but SUSv2 does not.)

**q**

("quad". 4.4BSD and Linux libc5 only. Don't use.) This is a synonym for **ll** .

**j**

A following integer conversion corresponds to an *intmax_t* or *uintmax_t* argument.

**z**

A following integer conversion corresponds to a *size_t* or *ssize_t* argument. (Linux libc5 has **Z** with this meaning. Don't use it.)

**t**

A following integer conversion corresponds to a *ptrdiff_t* argument.
The SUSv2 only knows about the length modifiers **h** (in **hd** , **hi** , **ho** , **hx** , **hX** , **hn** ) and **l** (in **ld** , **li** , **lo** , **lx** , **lX** , **ln** , **lc** , **ls** ) and **L** (in **Le** , **LE** , **Lf** , **Lg** , **LG** ).

**The conversion specifier**

A character that specifies the type of conversion to be applied. The conversion specifiers and their meanings are:
**d** , **i**

The *int* argument is converted to signed decimal notation. The precision, if any, gives the minimum number of digits that must appear; if the converted value requires fewer digits, it is padded on the left with zeros. The default precision is 1. When 0 is printed with an explicit precision 0, the output is empty.
**o** , **u** , **x** , **X**
: The *unsigned int* argument is converted to unsigned octal ( **o** ), unsigned decimal ( **u** ), or unsigned hexadecimal ( **x** and **X** ) notation. The letters **abcdef** are used for **x** conversions; the letters **ABCDEF** are used for **X** conversions. The precision, if any, gives the minimum number of digits that must appear; if the converted value requires fewer digits, it is padded on the left with zeros. The default precision is 1. When 0 is printed with an explicit precision 0, the output is empty.

**e** , **E**

The *double* argument is rounded and converted in the style [-]d **.** ddd **e** ±dd where there is one digit before the decimal-point character and the number of digits after it is equal to the precision; if the precision is missing, it is taken as 6; if the precision is zero, no decimal-point character appears. An **E** conversion uses the letter **E** (rather than **e** ) to introduce the exponent. The exponent always contains at least two digits; if the value is zero, the exponent is 00.

**f** , **F**

The *double* argument is rounded and converted to decimal notation in the style [-]ddd **.** ddd, where the number of digits after the decimal-point character is equal to the precision specification. If the precision is missing, it is taken as 6; if the precision is explicitly zero, no decimal-point character appears. If a decimal point appears, at least one digit appears before it.
(The SUSv2 does not know about **F** and says that character string representations for infinity and NaN may be made available. The C99 standard specifies "[-]inf" or "[-]infinity" for infinity, and a string starting with "nan" for NaN, in the case of **f** conversion, and "[-]INF" or "[-]INFINITY" or "NAN*" in the case of **F** conversion.)
**g** , **G**

The *double* argument is converted in style **f** or **e** (or **F** or **E** for **G** conversions). The precision specifies the number of significant digits. If the precision is missing, 6 digits are given; if the precision is zero, it is treated as 1. Style **e** is used if the exponent from its conversion is less than -4 or greater than or equal to the precision. Trailing zeros are removed from the fractional part of the result; a decimal point appears only if it is followed by at least one digit.

**a** , **A**

(C99; not in SUSv2) For **a** conversion, the *double* argument is converted to hexadecimal notation (using the letters abcdef) in the style [-] **0x** h **.** hhhh **p** ±; for **A** conversion the prefix **0X** , the letters ABCDEF, and the exponent separator **P** is used. There is one hexadecimal digit before the decimal point, and the number of digits after it is equal to the precision. The default precision suffices for an exact representation of the value if an exact representation in base 2 exists and otherwise is sufficiently large to distinguish values of type *double* . The digit before the decimal point is unspecified for nonnormalized numbers, and nonzero but otherwise unspecified for normalized numbers.

**c**

If no **l** modifier is present, the *int* argument is converted to an *unsigned char* , and the resulting character is written. If an **l** modifier is present, the *wint_t* (wide character) argument is converted to a multibyte sequence by a call to the **[wcrtomb](https://linux.die.net/man/3/wcrtomb)** (3) function, with a conversion state starting in the initial state, and the resulting multibyte string is written.

**s**

If no **l** modifier is present: The *const char ** argument is expected to be a pointer to an array of character type (pointer to a string). Characters from the array are written up to (but not including) a terminating null byte ('\0'); if a precision is specified, no more than the number specified are written. If a precision is given, no null byte need be present; if the precision is not specified, or is greater than the size of the array, the array must contain a terminating null byte.
If an **l** modifier is present: The *const wchar_t ** argument is expected to be a pointer to an array of wide characters. Wide characters from the array are converted to multibyte characters (each by a call to the **[wcrtomb](https://linux.die.net/man/3/wcrtomb)** (3) function, with a conversion state starting in the initial state before the first wide character), up to and including a terminating null wide character. The resulting multibyte characters are written up to (but not including) the terminating null byte. If a precision is specified, no more bytes than the number specified are written, but no partial multibyte characters are written. Note that the precision determines the number of *bytes* written, not the number of *wide characters* or *screen positions* . The array must contain a terminating null wide character, unless a precision is given and it is so small that the number of bytes written exceeds it before the end of the array is reached.
**C**

(Not in C99, but in SUSv2.) Synonym for **lc** . Don't use.

**S**

(Not in C99, but in SUSv2.) Synonym for **ls** . Don't use.

**p**

The *void ** pointer argument is printed in hexadecimal (as if by **%#x** or **%#lx** ).

**n**

The number of characters written so far is stored into the integer indicated by the *int ** (or variant) pointer argument. No argument is converted.

**m**

(Glibc extension.) Print output of *strerror(errno)* . No argument is required.

**%**

A '%' is written. No argument is converted. The complete conversion specification is '%%'.

## Conforming To

The **fprintf** (), **printf** (), **sprintf** (), **vprintf** (), **vfprintf** (), and **vsprintf** () functions conform to C89 and C99. The **snprintf** () and **vsnprintf** () functions conform to C99.

Concerning the return value of **snprintf** (), SUSv2 and C99 contradict each other: when **snprintf** () is called with *size* =0 then SUSv2 stipulates an unspecified return value less than 1, while C99 allows *str* to be NULL in this case, and gives the return value (as always) as the number of characters that would have been written in case the output string has been large enough.

Linux libc4 knows about the five C standard flags. It knows about the length modifiers **h** , **l** , **L** , and the conversions **c** , **d** , **e** , **E** , **f** , **F** , **g** , **G** , **i** , **n** , **o** , **p** , **s** , **u** , **x** , and **X** , where **F** is a synonym for **f** . Additionally, it accepts **D** , **O** , and **U** as synonyms for **ld** , **lo** , and **lu** . (This is bad, and caused serious bugs later, when support for **%D** disappeared.) No locale-dependent radix character, no thousands' separator, no NaN or infinity, no "%m$" and "*m$".

Linux libc5 knows about the five C standard flags and the ' flag, locale, "%m$" and "*m$". It knows about the length modifiers **h** , **l** , **L** , **Z** , and **q** , but accepts **L** and **q** both for *long double* and for *long long int* (this is a bug). It no longer recognizes **F** , **D** , **O** , and **U** , but adds the conversion character **m** , which outputs *strerror(errno)* .

glibc 2.0 adds conversion characters **C** and **S** .

glibc 2.1 adds length modifiers **hh** , **j** , **t** , and **z** and conversion characters **a** and **A** .

glibc 2.2 adds the conversion character **F** with C99 semantics, and the flag character **I** .

## Notes

Some programs imprudently rely on code such as the following

sprintf(buf, "%s some further text", buf);

to append text to *buf* . However, the standards explicitly note that the results are undefined if source and destination buffers overlap when calling **sprintf** (), **snprintf** (), **vsprintf** (), and **vsnprintf** (). Depending on the version of **[gcc](https://linux.die.net/man/1/gcc)** (1) used, and the compiler options employed, calls such as the above will **not** produce the expected results.

The glibc implementation of the functions **snprintf** () and **vsnprintf** () conforms to the C99 standard, that is, behaves as described above, since glibc version 2.1. Until glibc 2.0.6 they would return -1 when the output was truncated.

## Bugs

Because **sprintf** () and **vsprintf** () assume an arbitrarily long string, callers must be careful not to overflow the actual space; this is often impossible to assure. Note that the length of the strings produced is locale-dependent and difficult to predict. Use **snprintf** () and **vsnprintf** () instead (or **[asprintf](https://linux.die.net/man/3/asprintf)** (3) and **[vasprintf](https://linux.die.net/man/3/vasprintf)** (3)).

Linux libc4.[45] does not have a **snprintf** (), but provides a libbsd that contains an **snprintf** () equivalent to **sprintf** (), that is, one that ignores the *size* argument. Thus, the use of **snprintf** () with early libc4 leads to serious security problems.

Code such as **printf(** *foo* **);** often indicates a bug, since *foo* may contain a % character. If *foo* comes from untrusted user input, it may contain **%n** , causing the **printf** () call to write to memory and creating a security hole.

## Example

To print *Pi* to five decimal places:

: 
  ```
  #include <math.h>
  #include <stdio.h>
  fprintf(stdout, "pi = %.5f\n", 4 * atan(1.0));
  ```

To print a date and time in the form "Sunday, July 3, 10:02", where *weekday* and *month* are pointers to strings:
: 
  ```
  #include <stdio.h>
  fprintf(stdout, "%s, %s %d, %.2d:%.2d\n",
          weekday, month, day, hour, min);
  ```

Many countries use the day-month-year order. Hence, an internationalized version must be able to print the arguments in an order specified by the format:
: 
  ```
  #include <stdio.h>
  fprintf(stdout, format,
          weekday, month, day, hour, min);
  ```

where *format* depends on locale, and may permute the arguments. With the value:
: 
  ```
  "%1$s, %3$d. %2$s, %4$d:%5$.2d\n"
  ```

one might obtain "Sonntag, 3. Juli, 10:02".

To allocate a sufficiently large string and print into it (code correct for both glibc 2.0 and glibc 2.1):

If truncation occurs in glibc versions prior to 2.0.6, this is treated as an error instead of being handled gracefully.

```
#include <stdio.h>
#include <stdlib.h>
#include <stdarg.h>

char *
make_message(const char *fmt, ...)
{
    int n;
    int size = 100;     /* Guess we need no more than 100 bytes */
    char *p, *np;
    va_list ap;

   if ((p = malloc(size)) == NULL)
        return NULL;

   while (1) {

       /* Try to print in the allocated space */

       va_start(ap, fmt);
        n = vsnprintf(p, size, fmt, ap);
        va_end(ap);

       /* Check error code */

       if (n < 0)
            return NULL;

       /* If that worked, return the string */

       if (n < size)
            return p;

       /* Else try again with more space */

       size = n + 1;       /* Precisely what is needed */

       if ((np = realloc (p, size)) == NULL) {
             free (p);
            return NULL;
        } else {
            p = np;
        }
    }
}
```

## See Also

**[printf](https://linux.die.net/man/1/printf)** (1), **[asprintf](https://linux.die.net/man/3/asprintf)** (3), **[dprintf](https://linux.die.net/man/3/dprintf)** (3), **[scanf](https://linux.die.net/man/3/scanf)** (3), **[setlocale](https://linux.die.net/man/3/setlocale)** (3), **[wcrtomb](https://linux.die.net/man/3/wcrtomb)** (3), **[wprintf](https://linux.die.net/man/3/wprintf)** (3), **[locale](https://linux.die.net/man/5/locale)** (5)

## Referenced By

**[curl_mprintf](https://linux.die.net/man/3/curl_mprintf)** (3), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_vprintf](https://linux.die.net/man/3/explain_vprintf)** (3), **[explain_vprintf_or_die](https://linux.die.net/man/3/explain_vprintf_or_die)** (3), **[fwprintf](https://linux.die.net/man/3/fwprintf)** (3), **[wprintw](https://linux.die.net/man/3/wprintw)** (3)
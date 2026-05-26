---
title: "mkswap(8): set up swap area - Linux man page"
source: "https://linux.die.net/man/8/mkswap"
---

# mkswap(8) - Linux man page

## Name

mkswap - set up a Linux swap area

## Synopsis

**mkswap** [ **-c** ] [ **-f** ] [ **-p** *PSZ* ] [ **-L** *label* ] [ **-U** *uuid* ] *device* [ *size* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNOekFvUC1KczVRREZZeFdDQVFkUXJVN3Z3GAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKLfy8fX7_____wEwt_Lx9QM4AUABSABQARLLEQq8EWh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3NmdW5lUi1Fd2xSTWUyNnlfRE1JVjlfVGwtUEFSZTZSSzF6bkhVd0dQQ0VnYUY1VHNpcUpHV0Z1Unl1MkVrMVFTT0x6RHMxOVk0ZGk5UTFtLVlITEVTVDlxZG9PRk92U0o4UUd3SXVidTRvMExaS1JINGpZTDVzWXBhamhPLUVoQy0tbnFMc1RkVHkycFp1TTVPZ3NCcHhsU0pZaVR5ZUhyS2lvMnktaXRVMUdtQmE0U3JuZ0gzUFlScEZMRU5xSGx6OW5IQ2hRMzFvVnVzQ3pmdnFTTWE5YUwwTHFZM25reTNIV1FEYmNZUkJyTl9XSC1vUkF5cFBxQzNGc0V3cVNpQVVpZnJqNHJwSE1SR1AzMDhZQlc3SDR2M3J3eFRxUU9EckFuRXl3TmhEamNZcDB6a0o1bURaUjZTZWg1UEllMlM4azNrSEpSNC1iRXFhNnBaQi1WNGtOUkt5cHZQUk1yQXBsM192WU5OdDdoaXdQWDFvUzN3R0hvQlEwdFMyckpMWVZSYnlYU3YtWVhUSmJOS1g0NmhrUHNOWDRZTkZJNUJKbms0TnpoWTU3S3ZYMGxEckpmX0tLUFBOMkVDM2RiTXdsZFFIeWU3ZzExM1VFN21YeWNYaUdWRExGSXNVOUJsZlZsdG9ZMkFuOTBEMEl0Rzg3Sm5mdWxUdDFQclZiZzlZVWtsRzJTUUlyd2pMeFlxZ2c2V2pEZ3EtTTRTbG9Fa3AxUzZoZHBQSUNIYmxGRWFjWHh2V1RXb2MzWVZ3dnJZWHpLYy1RV2hMbDZuZFhEZFk3UUoyVFhUeml2SV9fOWx2VUljNzRQcXJGdGF5X3psSEF3MGY0RVNiblloV2xsUzdLU1VWZzBlMjJRVjl3cFdrTTVMWDBCVVNxSEFrWjk1S0Q1Y0ltRl9WT3AxSENKQXd2UXRTQi0tVGxwcVg3XzI1Q29HLTlxRjhLcjc0a1Zkcm5yU1AtQzd4bkdDVlloOWZsTXZaYUNnNURycEVKbEZFajcxdzhUcWQtNVZXR3VhX2U2ODl4dl9qak9FUG92QkZfYjhjc3FsdFdEVzhVS2pxVmllR21nX2ZYMGgzbmsydGs4ZUZUNUlMRFk0WVdLejR0cmFFOWZ1VEFjZG1XVFBZQ092am9Lc3BZekZYQW5jWThOS3FuT1JPaUV5dlpJSHZtSmFmbzRscXphU2NQdmZ6eXFpTU1Pa3Z5anhsRklDeUthNkxMS1p6UDdyUHp3QVRhNGZHWFEtQ1BXangtcXBhRjE2S3UtRWhHdU10aFJoNmdFemd1NTFieFRLRlFOWWdvaXpMSEk1dlZGT2haVjFZa01iVl9KNE9KdU5vNG5HYnNFVHJSWXlPYUZiOENQWDV2M3BHNmptSWNQM05OX3JrTmEwNVJOR0RLWkhuM0F0RU52R3V3cTZsbG1jNEJEcDFPZlJ1aThzdWcyb0JhQnNHOWFnU0FwdllKNDZxTHR3b3ZoNFZMNVc5bHB1Z3Y1ZVREeUhIU20yNnFydG8zN2dxVDNEdGFsdk5qbHpoSDU4cVFkTjRuWmtNRjgzYWhCOF9kMDBQclZ1c1BYTXF6dUoxc2FoYVZjdFVBb01vVDRIX1B0ckJwZ0xJcEs2MmR4MjV0dTRMcUxfLVB3RUpobTFKOHZJM2FNWHUxQXBnbFFud1Nodjlxb3dQWkFsUXdiMUpnUlBZa0tXcks2bnpHOHdwekxadnZ6eFNOY0FZdms5eXRDTWp3dUlKX09uV25CSVBOY1c2TG5XOHFUMVU0LXEteFQyWTl6d3RSekxhSXhOVGJlNHVUeGRxdjlKVXh2cGdvN3lrZkw5V2lhQXUxWkJTM2tFLWNqTTJtcjJsa2lXb2Z6WFJMN0RBUSZzYWk9QU1mbC1ZUVFGZ1dvaEIxS0VtMW1ObW0zYWVsdlN4R0FQNjd0TVYtTTJJbUUwSXgzcEJnc3JMbjE0XzE2UXZHMTFXejM2OVd5cjFYQXpIUnRadFp2eUg5Z044cUh3TkN5MURKQk1Zcng5QTdTSXJwZ08zUExPaVRHU0N2S1Zwd1lvTFQzaGxtbTU4ZVBhTDd3a2ViNXo5QUgxbWpWZ2x1Um42RE1WMkFhZXJNcHdaam1vWEpSZE1Jb0N3Rnl6NkFQSFZjWktLb2U0NnZqa2JXbHJ4UGFKWkRocEJ1NnR0emRxVHpKckstbURKYWJHVGFMOWFzSzZ0WUhiYXlYbHZzbWlKeWZBZ2NGM1lqRUloek41eGs5Nm1hQ2tXQmRMVXZNOTdVMUxaS1A4cG1uQ2FPbHg4ZTZBRllZN3FyZ0ZRMHRSOVNtQlJ1ekpPSjkxRFZ1ZXpydEtkTjdMWFRGTUVPd3VNVTI5NnhaWXlJZXpsbnZ2QjA0S2xWMnh1OHd2bFFwWlVfcE1ycWdCbk9wJnNpZz1DZzBBcktKU3pPQmRndEhiaFVpZUVBRSZjaWQ9Q0FRUzlBRUFCYXVnZlU4QTRXMjRJZ1d1XzV2U2t1cnFFZ3VfOVBuV216WjdwWXBlRVdObWlJY0tBQlVlR2FZWmdYZ0pPejZIT1kxSGZXZmhoZjdHLUxsQ0dscUhZSHRKdlE1NmgxQjU1cTFNSWpzZmRlajlSN0QxX2Q5VzJYRnF3TkFIWG5DdXpfaHVWSk9rM3NZYkE5VzIwNzJGT0FzMmpfS1dmMmxrZ0oxTGdSRTBHcDFSNU1Rb0tUMFFTWGtYb2ZmZXlZc0llUWJ4Z3dWaHhFb1BTeEhIdEVJVDNFY2VqeW00LTJxVGRvVTBjODAxSVhTc2NKRGNRbzJHakRuYnRXb1NxUFNaTThMRVlZYWhMNlZ0YW9YTkRFb3ZMRGE1MXNJaU1vbUIwRFdneDdQUE1JaTJ3UnkwSUFuT1ZzcEFjWHFhaUhJMHRLVm1HQUUSABoAIAEoADAEOAAaHgoaQ056QW9QLUpzNVFERll4V0NBUWRRclU3dncQBQ" data-ifc="[[["10,10,10,10",null,null,2]]]" id="squareAWithoutBody" lang="zh-cn" data-creative-load-listener="">[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CAZLDu8ICapz3OIytodAPwuru-Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0OkjH8SPTTCcxM3UACQOgjJ2Xggx23Ydwz-wA7rd5D6CKwdeCngIumiBz6KkPGBxo1n2GjvIF8ZYbwWNDo6W6ZCzjesPJMGy9QRL_TbLnleHMLQ_22CFUvBJ3cd80egwBWvQhxwc6jYzZekRhRJwE3FQdzJIQxjwsY-okLzHjIMorrQajgWxiDNpsz2wZps1S87eBA2G5s1yujJCH_2cp1_Dy7Ho36B1tsROwE50W9lamg1rvEiJfNKv0duFGam_lgcUlYgjgM64kADK-xqPZYSofiUSQkhz6EU5MxkIDmj84cAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMumoP-Js5QDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCKfHoP-Js5QDFYxWCAQdQrU7v_ANAogOCbgT5APYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI3MCg_4mzlAMVjFYIBB1CtTu_EAEYASAAEgLbjfD_BwE&num=1&cid=CAQS9AEABaugfU8A4W24IgWu_5vSkurqEgu_9PnWmzZ7pYpeEWNmiIcKABUeGaYZgXgJOz6HOY1HfWfhhf7G-LlCGlqHYHtJvQ56h1B55q1MIjsfdej9R7D1_d9W2XFqwNAHXnCuz_huVJOk3sYbA9W2072FOAs2j_KWf2lkgJ1LgRE0Gp1R5MQoKT0QSXkXoffeyYsIeQbxgwVhxEoPSxHHtEIT3Ecejym4-2qTdoU0c801IXSscJDcQo2GjDnbtWoSqPSZM8LEYYahL6VtaoXNDEovLDa51sIiMomB0DWgx7PPMIi2wRy0IAnOVspAcXqaiHI0tKVmGAE&sig=AOD64_1xM1KrufJZcGkFcNLBse2uzwyTdA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3MCg_4mzlAMVjFYIBB1CtTu_EAEYASAAEgLbjfD_BwE)[9.9元囤算力，Token一  
站式调用](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CAZLDu8ICapz3OIytodAPwuru-Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0OkjH8SPTTCcxM3UACQOgjJ2Xggx23Ydwz-wA7rd5D6CKwdeCngIumiBz6KkPGBxo1n2GjvIF8ZYbwWNDo6W6ZCzjesPJMGy9QRL_TbLnleHMLQ_22CFUvBJ3cd80egwBWvQhxwc6jYzZekRhRJwE3FQdzJIQxjwsY-okLzHjIMorrQajgWxiDNpsz2wZps1S87eBA2G5s1yujJCH_2cp1_Dy7Ho36B1tsROwE50W9lamg1rvEiJfNKv0duFGam_lgcUlYgjgM64kADK-xqPZYSofiUSQkhz6EU5MxkIDmj84cAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMumoP-Js5QDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCKfHoP-Js5QDFYxWCAQdQrU7v_ANAogOCbgT5APYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI3MCg_4mzlAMVjFYIBB1CtTu_EAEYASAAEgLbjfD_BwE&num=1&cid=CAQS9AEABaugfU8A4W24IgWu_5vSkurqEgu_9PnWmzZ7pYpeEWNmiIcKABUeGaYZgXgJOz6HOY1HfWfhhf7G-LlCGlqHYHtJvQ56h1B55q1MIjsfdej9R7D1_d9W2XFqwNAHXnCuz_huVJOk3sYbA9W2072FOAs2j_KWf2lkgJ1LgRE0Gp1R5MQoKT0QSXkXoffeyYsIeQbxgwVhxEoPSxHHtEIT3Ecejym4-2qTdoU0c801IXSscJDcQo2GjDnbtWoSqPSZM8LEYYahL6VtaoXNDEovLDa51sIiMomB0DWgx7PPMIi2wRy0IAnOVspAcXqaiHI0tKVmGAE&sig=AOD64_1xM1KrufJZcGkFcNLBse2uzwyTdA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3MCg_4mzlAMVjFYIBB1CtTu_EAEYASAAEgLbjfD_BwE)[天翼云](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CAZLDu8ICapz3OIytodAPwuru-Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0OkjH8SPTTCcxM3UACQOgjJ2Xggx23Ydwz-wA7rd5D6CKwdeCngIumiBz6KkPGBxo1n2GjvIF8ZYbwWNDo6W6ZCzjesPJMGy9QRL_TbLnleHMLQ_22CFUvBJ3cd80egwBWvQhxwc6jYzZekRhRJwE3FQdzJIQxjwsY-okLzHjIMorrQajgWxiDNpsz2wZps1S87eBA2G5s1yujJCH_2cp1_Dy7Ho36B1tsROwE50W9lamg1rvEiJfNKv0duFGam_lgcUlYgjgM64kADK-xqPZYSofiUSQkhz6EU5MxkIDmj84cAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMumoP-Js5QDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCKfHoP-Js5QDFYxWCAQdQrU7v_ANAogOCbgT5APYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI3MCg_4mzlAMVjFYIBB1CtTu_EAEYASAAEgLbjfD_BwE&num=1&cid=CAQS9AEABaugfU8A4W24IgWu_5vSkurqEgu_9PnWmzZ7pYpeEWNmiIcKABUeGaYZgXgJOz6HOY1HfWfhhf7G-LlCGlqHYHtJvQ56h1B55q1MIjsfdej9R7D1_d9W2XFqwNAHXnCuz_huVJOk3sYbA9W2072FOAs2j_KWf2lkgJ1LgRE0Gp1R5MQoKT0QSXkXoffeyYsIeQbxgwVhxEoPSxHHtEIT3Ecejym4-2qTdoU0c801IXSscJDcQo2GjDnbtWoSqPSZM8LEYYahL6VtaoXNDEovLDa51sIiMomB0DWgx7PPMIi2wRy0IAnOVspAcXqaiHI0tKVmGAE&sig=AOD64_1xM1KrufJZcGkFcNLBse2uzwyTdA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3MCg_4mzlAMVjFYIBB1CtTu_EAEYASAAEgLbjfD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CAZLDu8ICapz3OIytodAPwuru-Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAjR4PPjpv4M-qAMByAPLBKoE4wFP0OkjH8SPTTCcxM3UACQOgjJ2Xggx23Ydwz-wA7rd5D6CKwdeCngIumiBz6KkPGBxo1n2GjvIF8ZYbwWNDo6W6ZCzjesPJMGy9QRL_TbLnleHMLQ_22CFUvBJ3cd80egwBWvQhxwc6jYzZekRhRJwE3FQdzJIQxjwsY-okLzHjIMorrQajgWxiDNpsz2wZps1S87eBA2G5s1yujJCH_2cp1_Dy7Ho36B1tsROwE50W9lamg1rvEiJfNKv0duFGam_lgcUlYgjgM64kADK-xqPZYSofiUSQkhz6EU5MxkIDmj84cAEwfSlx-UFiAW6zMvhWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMumoP-Js5QDsQkLBSAkFXOj_4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCKfHoP-Js5QDFYxWCAQdQrU7v_ANAogOCbgT5APYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI3MCg_4mzlAMVjFYIBB1CtTu_EAEYASAAEgLbjfD_BwE&num=1&cid=CAQS9AEABaugfU8A4W24IgWu_5vSkurqEgu_9PnWmzZ7pYpeEWNmiIcKABUeGaYZgXgJOz6HOY1HfWfhhf7G-LlCGlqHYHtJvQ56h1B55q1MIjsfdej9R7D1_d9W2XFqwNAHXnCuz_huVJOk3sYbA9W2072FOAs2j_KWf2lkgJ1LgRE0Gp1R5MQoKT0QSXkXoffeyYsIeQbxgwVhxEoPSxHHtEIT3Ecejym4-2qTdoU0c801IXSscJDcQo2GjDnbtWoSqPSZM8LEYYahL6VtaoXNDEovLDa51sIiMomB0DWgx7PPMIi2wRy0IAnOVspAcXqaiHI0tKVmGAE&sig=AOD64_1xM1KrufJZcGkFcNLBse2uzwyTdA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3MCg_4mzlAMVjFYIBB1CtTu_EAEYASAAEgLbjfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV2U9YTDSukhVkCnoP-YR0g-BgqwN3yT5jsh_ccmnMoJZtHMIzQodXGexEGawvSm6s-RGqVBGHslCeQGiatyKoW3LsJoHqJORGRm1_nxSUu_WmbrTHmfm-nItU3MNbwotDDusWyP_pYIDhiHAVUG7-WpGNn7K3MBSTcmtdk2Y5ZPiw4nXmaf-zTBGMchXBntdReEhKDWuLtVpI5cSI2ksoeNLNDmrZRqqErL5CwskvzmoD20S9q-q43l5186IWX6UiAyy04SMYKV7jfnar-e2ls-AiHU9AI6hd4EQeJewZs8OrpdBTiX491iibx-RS-Hter63VPtGduFWEW3501G7W_K5dCRr3TcRuiFJEi7oxGSg_ISbyTWYjgmpvRNCa-OrdhI5erTfd2Fne2lpMPqyUNoZnbb4yC8yh-szXryenfYynHi3wkiS2mRd-iAwxOZIuU24jWxOvQw9Cw12e6gZ_IIVYpaD5TZV5aHvlxKFWaihlpp6g58bgoGicKLPD-xhf-WrOschqxaafMsyis34AYh6sidOQYJ1DLxK731qYko1cIGYbb-IcaPafA3I3NH12Kf54QhT5K8RiugwcR73sDw2bJDW-s3aHo2Q50dwYrgFfVgvuwxwPu6TUvzbu7jHdtZG_ezSf9fVbJPlXgGr2TV0oRlWTBSnZnbjzPqPiBkSFc-iC5o-cr0jv8MSwJMe4uEddEhUi7TwKjLqa40czAheNJ1pP-Pv1QfqMt4ys9WSl9ngEgqzdjIJ2Kcwbh2Xz84xttPsVBh4aZub2NIUO4tPpKygKRnRl31UDlaIel0cljj_hdgv8VKJ4gE-VBccZSC8A3AWDbvYD7iNajXi3q9E7BK98WGWGm69jOqdcqBB5Vz3sAhcX3TgWyNDjzKzNEpeo21WvwkHI1d4b-iz7Q5RpGXUdr5tVH2aGx-7WtUlE00yUXWK2g2EI4iOMLgylADY48ZENsyo6S0Fvdetp6ZUAvb6w7lfa9H3etyqgukzI1O37Pk1nM1P_TnhyZ0t84w8coZ1bmjcJ227wlkXcNQVGFG9atJ0YzxUjEktcHGSBoyW718w2_62BnAVWczGTr2pyEG8TswbwP4bA9n9Rs7tDX8eVQExUPIJujWaGlCPEQZaUHqIqdSN5L3_JWIoinmfCol5gagInoKw4ZYandk0nl07n6QGcADgA_NnkqhOm9dj-wxOW7LyUAqGg_tAXTMqlnGHouue9KI_WGwu_dABzx37kWQAHUt9q-I1HJemsFoXhlhEKspq1WGPICx1gMl52rYs6KDInpqON3bqdv8de3UisVog5KkrbMVG0cvuJhga532arrvRUJPp5_FoIPvaINzQJ7PBNLnKsFT8iFQoQpGW3LROnrGD57a5b0OoRoX13SjBY73VOfRrJxVYG0S9McYHfLxnKkPSoNJUPo3cMGX_Lc2zC-5sGHw_mbg3H-fo-Rrz0TkT6SeDrBykXYvAccuLAJiIiSxzBhuI0bcclozEkgor6n_sj9ndhHSU79qxv_qepVVopMnQBDGy_Wep8Ajg5noB7CW_WL6zZD4XOCj9yP-AUfTB23FT9N2whhjBa5-n4GSJ-l2v2_PxplSbndaqME7jiXD_XKG1CfCsFi0wWkMfuuwwZrzXYJLPaU-iMNZkwL8JLxwQkh9IHXZ-Kaiu7mDLwGZLRfeRrMsB3CF4S7msH5H6BQL7xsBzEAIbt6tbpK6cQJYIgfDY_r9_D1O7r7n3Zim-mxmFnSZ3XuiwkT5DKwuysw6gasuZ1Fbq5qcW05E7_FSjH4wJKAZS0zRs6bgVG6qiNeOYOTkR2RGmeQcrimhcNIAfk2xBvGx9CPCbHVh-sdYQlVJJQDzFKJm5NKj-ux9FTPoELuCpbBr1sTZyyPxwEj0KOZMe9wLoXf1MMtrD3j2xBQTRbmboSjgX0K2g-0Cwkv4hgfL3aMrBasOqdQIV1ai4gSSQk7QMqzCvWCBLLqbIO6rl8IcmYnHrI9gVJ4eLFLxTfDjj469FNpi44sQlsDSXpb8rCFp-J4lBS_98ddVdKQ16OeE_47W3zkVAOSlXePwbXZawXoOia8r63hxbVq5Se8feYvsiTMMr43Seb0HEDeU-_V22TSRNCog1IB-82AnZZ8c9OlVhG-L5YKfmPkhhtVIWlRQT3pX5hB4zDS_gRAOn1FcgzHu2rmvT_G6x8pGoC0jtf-iTg35ftB99Mec-GkZKVNgcYZKynGyluWEQTem5Fog0UUDtiA8iJcI0TgnYxxABRTlA96VdW8hRohWV9P6Hg562RAaRwT7KMhyFv02cH0wke0AMY0u33cU2RE3h5obY_H0hluSi4bbDe1FEuimi-NLoCUHaBAqNBgJhgIYasCcBypzjRsJj3gat1MUyVmDWEFhol9Mdm20fqrov2G41HrCQyW014ea4WCsTJCF8_bm6Ld-ofdcsYFBIfAiZ8eX-4TpHxkIbrSvH9RiTJ29pqIxyiP_wx7j98mW_w&opi=122715837) **mkswap** sets up a Linux swap area on a device or in a file.

The *device* argument will usually be a disk partition (something like */dev/sdb7* ) but can also be a file. The Linux kernel does not look at partition Id's, but many installation scripts will assume that partitions of hex type 82 (LINUX_SWAP) are meant to be swap partitions. ( **Warning: Solaris also uses this type. Be careful not to kill your Solaris partitions.** )

The *size* parameter is superfluous but retained for backwards compatibility. (It specifies the desired size of the swap area in 1024-byte blocks. **mkswap** will use the entire partition or file if it is omitted. Specifying it is unwise - a typo may destroy your disk.)

The *PSZ* parameter specifies the page size to use. It is almost always unnecessary (even unwise) to specify it, but certain old libc versions lie about the page size, so it is possible that **mkswap** gets it wrong. The symptom is that a subsequent **swapon** fails because no swap signature is found. Typical values for *PSZ* are 4096 or 8192.

After creating the swap area, you need the **swapon** command to start using it. Usually swap areas are listed in */etc/fstab* so that they can be taken into use at boot time by a **swapon -a** command in some boot script.

## Warning

The swap header does not touch the first block. A boot loader or disk label can be there, but it is not recommended setup. The recommended setup is to use a separate partition for a Linux swap area.

**mkswap like many others mkfs-like utils erases the first block to remove old on-disk filesystems.**

**mkswap** refuses to erase the first block on a device with a disk label (SUN, BSD, ...) or on whole disk (e.g. /dev/sda).

## Options

**-c**
: Check the device (if it is a block device) for bad blocks before creating the swap area. If any are found, the count is printed.

**-f**
: 
  Force - go ahead even if the command is stupid. This allows the creation of a swap area larger than the file or partition it resides on.
  
  Without this option **mkswap** will refuse to erase the first block on a device with a partition table or on whole disk (e.g. /dec/sda).

**-p** *PSZ*
: Specify the page size to use.

**-L** *label*
: Specify a label, to allow swapon by label. (Only for new style swap areas.)

**-v0** , **-v1**
: 
  Specify the swap space version. This option is deprecated and -v1 is supported only.
  
  The kernel has not supported v0 swap space format since 2.5.22. The new version v1 is supported since 2.1.117.

**-U** *uuid*
: Specify the uuid to use. The default is to generate UUIDs.

## Notes

The maximum useful size of a swap area depends on the architecture and the kernel version. It is roughly 2GiB on i386, PPC, m68k, ARM, 1GiB on sparc, 512MiB on mips, 128GiB on alpha and 3TiB on sparc64. For kernels after 2.3.3 there is no such limitation.

Note that before 2.1.117 the kernel allocated one byte for each page, while it now allocates two bytes, so that taking a swap area of 2 GiB in use might require 2 MiB of kernel memory.

Presently, Linux allows 32 swap areas (this was 8 before Linux 2.4.10). The areas in use can be seen in the file */proc/swaps* (since 2.1.25).

**mkswap** refuses areas smaller than 10 pages.

If you don't know the page size that your machine uses, you may be able to look it up with "cat /proc/cpuinfo" (or you may not - the contents of this file depend on architecture and kernel version).

To setup a swap file, it is necessary to create that file before initializing it with **mkswap** , e.g. using a command

like

```
# dd if=/dev/zero of=swapfile bs=1024 count=65536
```

Note that a swap file must not contain any holes (so, using ***[cp](https://linux.die.net/man/1/cp)** (1)* to create the file is not acceptable).

## See Also

***[fdisk](https://linux.die.net/man/8/fdisk)** (8)* , ***[swapon](https://linux.die.net/man/8/swapon)** (8)*

## Availability

The mkswap command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[sfdisk](https://linux.die.net/man/8/sfdisk)** (8), **[swapoff](https://linux.die.net/man/2/swapoff)** (2)
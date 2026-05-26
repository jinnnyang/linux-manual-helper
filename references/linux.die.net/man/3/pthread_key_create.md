---
title: pthread_key_create(3) - Linux man page
source: "https://linux.die.net/man/3/pthread_key_create"
---

# pthread_key_create(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

pthread_key_create - thread-specific data key creation

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNQRHAtcEdEczVRREZlU0g3Z0Vkd1FZMmJRGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARLxEAriEGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3VBbWJiWjZBQm9uYU9BMkFQdzFURjZDMFBCUXVseE1jV285RDhxSUZqUmdublBWdE42UVg3VWFsSGNHMEdlbDhrRU14Snd2dURJdUZLR0ktdmxTVXBjR29lb29OQ2xCdTU4S1RlMVc2Vld1enpibUVabF9KaUt0Wjl2WTYtMDd0QUVBcV9Oc0t1Q0xMSlFBYVZfR3FDRVY0a3VBeXNQZnVIVG54S3BUTVRnYXZpaEFYekFDRE5hRnRjNUt1dWFNalByX3p4ek5jdWI3Q0swbU5KMEpJQkR4VmxxemFaX0tRNlN6eHJVTW9Fb2V1bzJ4bExLVXc5UEh6MlN4amRfZmR3NENZUVFEVnVybVlMSnh5LTdmaDV1TzV3SGdjNFBFeFRMMmZLSXNsak16SDlzcXlMTnUwS1poTWhKSldWa3hLZzVtS1RVcUlyNzVGRVAtQmlSbjFKYldwZTB3RGF2RjA4Wm4xV1BiLW1nYk14ekJSdFRyUUVTZUVLX1MyTEJLc2JJeHNhQWc1X2RyM0FZTWpoQUNJZFJnNWhhd0J4NlZkUXlzRTZfdjhCYldjV2RxLW5HRDJVYjl3cmxqLTJiWXZtbldPaVl5ckJCMzJKejUyWmx1emlPYV9wcUd2S3NWYk1jQ05pelR0d28zcmJnc1JQUmc4bEJ1c1dkOFBZRldrWW1EdFJSU0dvWElrdXJPVlQwS1FqN25xaDhwR2tFMGtvZF8yX1NOd3gxdUVnNDZMOEdKclpfUXFtTzFSbzRZS1dTOUwtR0E1NF9fdnJ1WWY5QWV5Ukc2V1BOQ09LRkh5bmY0Z0FhSVA1RkFscW5xTUxBa196VlRBZGZuRzNpQkNoY1JPV0dDSkhaN3NtMTRVcEh0Mk1pM1NzNkZGN3pXNEtfSnRCak92MlYwYlJGbG5DZk5tMlM2RWJ6M3JOZGQ0UE9hMkJTd0JGYzE4dVFMS3Q5RXpsUS1MOXRIV1hMOUpIOW5waFNUNmtmWDNCRkE0TXRCTzdRNUYyc2EzMWpJQlVzMFdBeDVsdjJlakhmczg3Y05ZZFhPc2UwT3hJcEVPYmRYa3BjNXBIVlVMemZnZGhMVjMtTlhtc3poZ1dlZnRCbXlSMUxPOWRMUVNHSGRfUkJPdzZ1X1B4bzgxZ3pCYzFmekFTY1dHZXdvR2tfaWVlNG9wZENoVHJOandrT1lBVWhVMm85dTFMUTJEdUVxU0xPaFljdmNURmlBUG5iWG91ZUpIdXFHYkNxWnZIcE05MWpKdXh0V1oxNG90c3ZuZHpzRGxlUFBmMlV1UlNUN0w3bTlZSFdFYmdLRXhWcXJRYW1WYlVmUWpvd2xKWWFZNldYN3FnTzdvdll5dUdXVWpmRHo2RXFGbFBlOGhJaE5hT3JZS1Z1MW1ZUlBtci0wRGc3aDc4ZlBtQ0FlRExWT3pJZzktWGcwRnlWM2JkUU5NUUlYVXFwSE9Qb0hFYVRFT1NrcUhLYmJNY2prRHYxOXI4N0NfaTJGYTY3SXN2Wk53TXZmVlUtaGNsZmEzSDQ4MnV2d3BVZFlEZTZsNjlrWThoRXRJRTMzRWd4ZklhaXZEMTA0RmNQdDlZOTFoVUZCN2huN2xXYlJTZDFmTGdaeHh0VXpORjdzQ044VmlDRjUyNHc1N0cyVEtZbEFxeXV0eXNoclZ3OXVjbTFkSm1ydFNDSEsxUG5BLUJvaWhyanBVdWVjUjI1MHhYVVZlUDZyMzM2VUFkTGFxS1laYTNvazZGemlBeDhfQWpvZFBSMDZucUdBaGZUSFFYM0lGUE45ZGhwV29mSUZLM0N5ZW8yMC02Z1pieTk0MmJkdDRiY19YUjItc3NxSi1KRWkyZDVWVFFtVTU0WDRTdWhTQSZzYWk9QU1mbC1ZVDROMzJZMXRxaG0wVWlQVENUZEQtYnA0NUtobDJrNUR0clp0NXVWdTNqT2FEYzcyaWw1T2kwa1hwNTJtcU81U2lDMVVGRHJmLU5mU2d1SzlnX1V1bk1hNnlQUk1XcXg0b0RteTV6RnFfUldpOWIxX0xlX0xFekxkS1FHRG9VSzNYTTVUQVV5bUVxbDRKbzZCWTY5NmZhMlQ1VDJycUwyNmxPbGVqWjRRcVV2Sks4ZkFmNkNIcnJmbnBFajFaNWdCWlJ3SExCZFlRMkNmNHVFV09yZmV2bDZOLUJVS1lZSDhVMjF4Nm9RSmY2SndXbzk2NFFiRS1JbERCTmpGekU3YTJEU0JpN3dxT0stYlF6bmNkVzdwQkZFWTUxQTJFVnhCeVRvdW1CYW1lM2FqVC10YVZjV0IyVnl3UkxtN1NaZWNpcUQ4UmUxbVRyWVM4TE9iakJnTDJaR0tZJnNpZz1DZzBBcktKU3pDNnZCU1ZQeUpFY0VBRSZjaWQ9Q0FRUzBnRUFCYXVnZmRlRTZOMkRlbF9WSVFFSTRmNldSRzczNXhhNXl5REpiRVhtbFpXQmIzQjEwTDhJdzJEXzQzUVlkWTljUjlBVWRXVlh3VzZ2bHZsNGtvbFB0THkwVFdMNFVpaFhfOG13bVJlcXFDeUhPYmlxcHdvd3dQbXBNUFAyZ3JCaFZrOUczbUtJSWZPa19MUnRxd1R0bXR0aWZsM3RWek9GMlhLM0FKNFNvc2VlZGlUZ3Q1dlFUbmI5YzFUMVJCekppalI1c29rc05hN2hzVmdkdGlmMlRLcF9tdi1yZjhkZUJSNzRxdmk4Uno5LUxhVU5pUUs1bGM3bDg0MDJNdHVyZzliWTlTYWIxbjg5TmdhUnlaMlZFNUlZQVESABoAIAEoADAEOAAaHgoaQ1BEcC1wR0RzNVFERmVTSDdnRWR3UVkyYlEQBQ" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBwf5jLsCavDzBuSPur8PwY3Y6Qae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE5AFP0N92OjzzuhLIiW2mBims3LeHizmfUNx4HbX1zII0NtlVOx_R72snb0ppgocYs7HlTcQ7XcGPH043Ax_jHG7sEXVnT0decSOJJARua0n-oE_WQCX8GIVj3DpUr6VU_9bDpHP9KnC037vbshkn0xXZVjFsB2iJcsoFrhmWhXZnRV3stiZVA8HD2msWCzEUh9-XUMzV4Dd9yI1mjztXOHsjYBZarg7XxAB9BSzthVj0wxfZyGDZ7BEM6-6NGDw2T02U_lthJi0J7tiuJ39vB-rRdtvebuZD5M_wQ6pNDr_HxqtdnWjABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli31PqRg7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwin7_qRg7OUAxXkh-4BHcEGNm3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE&num=1&cid=CAQS0gEABaugfdeE6N2Del_VIQEI4f6WRG735xa5yyDJbEXmlZWBb3B10L8Iw2D_43QYdY9cR9AUdWVXwW6vlvl4kolPtLy0TWL4UihX_8mwmReqqCyHObiqpwowwPmpMPP2grBhVk9G3mKIIfOk_LRtqwTtmttifl3tVzOF2XK3AJ4SoseediTgt5vQTnb9c1T1RBzJijR5soksNa7hsVgdtif2TKp_mv-rf8deBR74qvi8Rz9-LaUNiQK5lc7l8402Mturg9bY9Sab1n89NgaRyZ2VE5IYAQ&sig=AOD64_0_iGhtrIdR1ZSOlLpokc6aqvPA1A&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBwf5jLsCavDzBuSPur8PwY3Y6Qae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE5AFP0N92OjzzuhLIiW2mBims3LeHizmfUNx4HbX1zII0NtlVOx_R72snb0ppgocYs7HlTcQ7XcGPH043Ax_jHG7sEXVnT0decSOJJARua0n-oE_WQCX8GIVj3DpUr6VU_9bDpHP9KnC037vbshkn0xXZVjFsB2iJcsoFrhmWhXZnRV3stiZVA8HD2msWCzEUh9-XUMzV4Dd9yI1mjztXOHsjYBZarg7XxAB9BSzthVj0wxfZyGDZ7BEM6-6NGDw2T02U_lthJi0J7tiuJ39vB-rRdtvebuZD5M_wQ6pNDr_HxqtdnWjABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli31PqRg7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwin7_qRg7OUAxXkh-4BHcEGNm3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE&num=1&cid=CAQS0gEABaugfdeE6N2Del_VIQEI4f6WRG735xa5yyDJbEXmlZWBb3B10L8Iw2D_43QYdY9cR9AUdWVXwW6vlvl4kolPtLy0TWL4UihX_8mwmReqqCyHObiqpwowwPmpMPP2grBhVk9G3mKIIfOk_LRtqwTtmttifl3tVzOF2XK3AJ4SoseediTgt5vQTnb9c1T1RBzJijR5soksNa7hsVgdtif2TKp_mv-rf8deBR74qvi8Rz9-LaUNiQK5lc7l8402Mturg9bY9Sab1n89NgaRyZ2VE5IYAQ&sig=AOD64_0_iGhtrIdR1ZSOlLpokc6aqvPA1A&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBwf5jLsCavDzBuSPur8PwY3Y6Qae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE5AFP0N92OjzzuhLIiW2mBims3LeHizmfUNx4HbX1zII0NtlVOx_R72snb0ppgocYs7HlTcQ7XcGPH043Ax_jHG7sEXVnT0decSOJJARua0n-oE_WQCX8GIVj3DpUr6VU_9bDpHP9KnC037vbshkn0xXZVjFsB2iJcsoFrhmWhXZnRV3stiZVA8HD2msWCzEUh9-XUMzV4Dd9yI1mjztXOHsjYBZarg7XxAB9BSzthVj0wxfZyGDZ7BEM6-6NGDw2T02U_lthJi0J7tiuJ39vB-rRdtvebuZD5M_wQ6pNDr_HxqtdnWjABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli31PqRg7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwin7_qRg7OUAxXkh-4BHcEGNm3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE&num=1&cid=CAQS0gEABaugfdeE6N2Del_VIQEI4f6WRG735xa5yyDJbEXmlZWBb3B10L8Iw2D_43QYdY9cR9AUdWVXwW6vlvl4kolPtLy0TWL4UihX_8mwmReqqCyHObiqpwowwPmpMPP2grBhVk9G3mKIIfOk_LRtqwTtmttifl3tVzOF2XK3AJ4SoseediTgt5vQTnb9c1T1RBzJijR5soksNa7hsVgdtif2TKp_mv-rf8deBR74qvi8Rz9-LaUNiQK5lc7l8402Mturg9bY9Sab1n89NgaRyZ2VE5IYAQ&sig=AOD64_0_iGhtrIdR1ZSOlLpokc6aqvPA1A&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBwf5jLsCavDzBuSPur8PwY3Y6Qae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE5AFP0N92OjzzuhLIiW2mBims3LeHizmfUNx4HbX1zII0NtlVOx_R72snb0ppgocYs7HlTcQ7XcGPH043Ax_jHG7sEXVnT0decSOJJARua0n-oE_WQCX8GIVj3DpUr6VU_9bDpHP9KnC037vbshkn0xXZVjFsB2iJcsoFrhmWhXZnRV3stiZVA8HD2msWCzEUh9-XUMzV4Dd9yI1mjztXOHsjYBZarg7XxAB9BSzthVj0wxfZyGDZ7BEM6-6NGDw2T02U_lthJi0J7tiuJ39vB-rRdtvebuZD5M_wQ6pNDr_HxqtdnWjABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli31PqRg7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwin7_qRg7OUAxXkh-4BHcEGNm3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE&num=1&cid=CAQS0gEABaugfdeE6N2Del_VIQEI4f6WRG735xa5yyDJbEXmlZWBb3B10L8Iw2D_43QYdY9cR9AUdWVXwW6vlvl4kolPtLy0TWL4UihX_8mwmReqqCyHObiqpwowwPmpMPP2grBhVk9G3mKIIfOk_LRtqwTtmttifl3tVzOF2XK3AJ4SoseediTgt5vQTnb9c1T1RBzJijR5soksNa7hsVgdtif2TKp_mv-rf8deBR74qvi8Rz9-LaUNiQK5lc7l8402Mturg9bY9Sab1n89NgaRyZ2VE5IYAQ&sig=AOD64_0_iGhtrIdR1ZSOlLpokc6aqvPA1A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBwf5jLsCavDzBuSPur8PwY3Y6Qae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE5AFP0N92OjzzuhLIiW2mBims3LeHizmfUNx4HbX1zII0NtlVOx_R72snb0ppgocYs7HlTcQ7XcGPH043Ax_jHG7sEXVnT0decSOJJARua0n-oE_WQCX8GIVj3DpUr6VU_9bDpHP9KnC037vbshkn0xXZVjFsB2iJcsoFrhmWhXZnRV3stiZVA8HD2msWCzEUh9-XUMzV4Dd9yI1mjztXOHsjYBZarg7XxAB9BSzthVj0wxfZyGDZ7BEM6-6NGDw2T02U_lthJi0J7tiuJ39vB-rRdtvebuZD5M_wQ6pNDr_HxqtdnWjABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli31PqRg7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwin7_qRg7OUAxXkh-4BHcEGNm3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE&num=1&cid=CAQS0gEABaugfdeE6N2Del_VIQEI4f6WRG735xa5yyDJbEXmlZWBb3B10L8Iw2D_43QYdY9cR9AUdWVXwW6vlvl4kolPtLy0TWL4UihX_8mwmReqqCyHObiqpwowwPmpMPP2grBhVk9G3mKIIfOk_LRtqwTtmttifl3tVzOF2XK3AJ4SoseediTgt5vQTnb9c1T1RBzJijR5soksNa7hsVgdtif2TKp_mv-rf8deBR74qvi8Rz9-LaUNiQK5lc7l8402Mturg9bY9Sab1n89NgaRyZ2VE5IYAQ&sig=AOD64_0_iGhtrIdR1ZSOlLpokc6aqvPA1A&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBwf5jLsCavDzBuSPur8PwY3Y6Qae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE5AFP0N92OjzzuhLIiW2mBims3LeHizmfUNx4HbX1zII0NtlVOx_R72snb0ppgocYs7HlTcQ7XcGPH043Ax_jHG7sEXVnT0decSOJJARua0n-oE_WQCX8GIVj3DpUr6VU_9bDpHP9KnC037vbshkn0xXZVjFsB2iJcsoFrhmWhXZnRV3stiZVA8HD2msWCzEUh9-XUMzV4Dd9yI1mjztXOHsjYBZarg7XxAB9BSzthVj0wxfZyGDZ7BEM6-6NGDw2T02U_lthJi0J7tiuJ39vB-rRdtvebuZD5M_wQ6pNDr_HxqtdnWjABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli31PqRg7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwin7_qRg7OUAxXkh-4BHcEGNm3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE&num=1&cid=CAQS0gEABaugfdeE6N2Del_VIQEI4f6WRG735xa5yyDJbEXmlZWBb3B10L8Iw2D_43QYdY9cR9AUdWVXwW6vlvl4kolPtLy0TWL4UihX_8mwmReqqCyHObiqpwowwPmpMPP2grBhVk9G3mKIIfOk_LRtqwTtmttifl3tVzOF2XK3AJ4SoseediTgt5vQTnb9c1T1RBzJijR5soksNa7hsVgdtif2TKp_mv-rf8deBR74qvi8Rz9-LaUNiQK5lc7l8402Mturg9bY9Sab1n89NgaRyZ2VE5IYAQ&sig=AOD64_0_iGhtrIdR1ZSOlLpokc6aqvPA1A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CBwf5jLsCavDzBuSPur8PwY3Y6Qae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE5AFP0N92OjzzuhLIiW2mBims3LeHizmfUNx4HbX1zII0NtlVOx_R72snb0ppgocYs7HlTcQ7XcGPH043Ax_jHG7sEXVnT0decSOJJARua0n-oE_WQCX8GIVj3DpUr6VU_9bDpHP9KnC037vbshkn0xXZVjFsB2iJcsoFrhmWhXZnRV3stiZVA8HD2msWCzEUh9-XUMzV4Dd9yI1mjztXOHsjYBZarg7XxAB9BSzthVj0wxfZyGDZ7BEM6-6NGDw2T02U_lthJi0J7tiuJ39vB-rRdtvebuZD5M_wQ6pNDr_HxqtdnWjABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli31PqRg7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwin7_qRg7OUAxXkh-4BHcEGNm3wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE&num=1&cid=CAQS0gEABaugfdeE6N2Del_VIQEI4f6WRG735xa5yyDJbEXmlZWBb3B10L8Iw2D_43QYdY9cR9AUdWVXwW6vlvl4kolPtLy0TWL4UihX_8mwmReqqCyHObiqpwowwPmpMPP2grBhVk9G3mKIIfOk_LRtqwTtmttifl3tVzOF2XK3AJ4SoseediTgt5vQTnb9c1T1RBzJijR5soksNa7hsVgdtif2TKp_mv-rf8deBR74qvi8Rz9-LaUNiQK5lc7l8402Mturg9bY9Sab1n89NgaRyZ2VE5IYAQ&sig=AOD64_0_iGhtrIdR1ZSOlLpokc6aqvPA1A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI8On6kYOzlAMV5IfuAR3BBjZtEAEYASAAEgJ6mfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVHfJgqCDCwBDQaHX_t5dAKjsudTAbmU1Td4MG1mU5wHYbwpvQzpY-LRDgSqWBbJAuBdYHJQHlqnfjNzbHd2HeV8fD0U43GKJK_8gToy-TXWsp7FHUpbSUOoGT-CsoN3J6P-aTcj5PHj32nPpL4j5rP39nKl-hLXQi8T0o7CsDNW9kHRyeh-aF3niOU2QAxUHP4-DI80mgfbhmJmhv9PqnAQSSGlVeM0ukbAGr3wxtIeSMhCO_Nq8EaRSvs1iZTZ4smrPaF-2YZMZ4LrhNYhSJJBwuTP3V5rOI6CKbG-wzcl4b-aCdLOSjWqOD0RxYzpi8heYPM0Ne27r5k9TvveoZPOTgDMlZRmNWm3avo9fOARlORa03rt3sxorYfwmL4zhlNGfbGuxPPR0HeVnjEOJDFzB35LL7qMfcn5VsoyaNw60Iqkn3kEV3faGNM4rYfrLybuogVgRodQlXFGPcAV2V3DA2DrxpotH6Ix9tCXf5DpoIBKgDr_j99CXeccmhY-AxYxEDd9IrnPUa46x4jSE0WwYMsoJBjqu63EzEpUdpPXMYlb8L-wihD6EeNFKdnc_BWl6u4EhjNDgkI-Za5mpes4o2t1B_S95Ca_fN1J6Xl4kN1UkZpIk6sR_NTvKlpQUYjP00dwAlbga3zHhILlw-xq9xpKMw1bnHMvDVt15ESfuuFMhiJjkiXPYVavS00QRk8LbZ0dSxK1PguLNp6E15FRn32v0Nl2o1kQl59rxPehyM_il7J03a-8ZC8884TpQZi6pPaTGpBQ78CiCnlWSNT2iFMSzCsPvJ_Edo30pyc2ZXj44Ot0_enrmH8UExsYdCmzrffb00iAN2Xm4PDdssqhIUhbRAdRl946bVED06z5L8k7TRbU6C9H6TmBg87I8t7VlqDQUgoyr0Aa1jXMXDi9haUUoVf3wQ-PWG1JYmuSz-nAUnkEBQf8unWVn-a28I2VzfjyZGYX0hzx6ONHrUVSE9M3Bi8MvuEp8xDf73s7onm5FsyKTsHsgZBw5moGeY3O7oWbVJbsWLWLcgvE866l21kF3GRYN1mv6MTVzSVULHKuxXwQMY-Tw9FiDtvIp-Ua2U7Y3yIbhQtdcwQSCRIBl7SCUx0dt75ddw4WOhuBFrsCEWAwif8KvcbKsYEwWjwsN8noDqZzcOTdnn-8uazAFcTm_rrbwY6L3aeK5Q_X64kXVGTDDwOs_3sifehiaGlL3aWWOUh6QgIQlaa4yYmoa0knuQVrLQfVi2hWpa8QvMmZ2a0Ctk1RQHQ8Xvr5rc71sk4pBAJrdJveEaKYBxj27UTSKJgc2O_Fh5STN7lAZ9knfZGCWjaegsG2Vwy1RuVe-BCIk_kXIFJmi514pcyr6TJaI0j8_xErMgGjOs8sue_n0URtYb4gVNs7qWKWuOPW70NGpW3LLL-sQRKFneFzmpYoxSg8T8oXAwOt8C0LtXdMA9TJjIRNfYdhbpwkD6TCVcZhuiwhVD9o884sodmqwRdsL5WLrZF004S1IKNDeiR8u3xw9trYQZmoNwWwk8PDWvOG4qIUgTfJ_Mkp4B8Qe30f7DM1DH1H3oKcIj_cmBkDTBrWRAz4qSCbEEeqoBAQx0yLDKTmRZ4VXUx-Os_2PTLWKjWF-gtbrZv_Wq7hYPBEw-HIzgSTVnKdVo5ji9tvGOw3sBD6e-L8yXC43Y1qnQWc52B3iyojEu7xkNFlo_QyIzirGFlwLecqxoGLUKB7XWPSEfL1gGknO5EFAQOI3UXooYIUoHqzcz1QW8CkjHQ42OvzsydosaBiji89Sjwv9FZ3lcWRYAN64KIkBTyI49YY_ctSwVic1e17rVfE279_L3fnz3ow_Uzb2d8Jld948XwCWOio3pyyLAK8PKsy-3DozOeWpTAv93wb-SvECUqhGRhSJxeIa4gMZ4ZIiI1OjregCbGGSXxhd69kt95-v7X5fVJiQDTDi4WTLvMeSHjpjxfHJdHcuLknr4m_UlbkRhVA8rneSCETvJvL7H4qc57J0jEKGH6xF0x7zOLmOa2K3Rw8GhG3n2__oSTCuvBOttUFz77uP3S1raDLzALi_sG1KPbs1n8w-zTQOuDACg0jZevDV4MWWaLknmNdSObFEAK7FFsmz__lQtudBGyu7JnmYPnLNo1mrtEQO-tflHVcnakxO2f5gGDR3GXF3Eu_JH49AR8igV_4Xi4L-Tk6-Q8qC1KvsJBu7RAypbXKxQ-z6IxdhVB7lSXkX8JBCSmlQpUxJELjBFfkqHXgpdG5tDxnVg09TYNBtzGSGfZ1indFylgEeiGEf1jmpES-9_Bjrydl2_jkQdFqc9728DUBU6wWYXDZooa2VWmDWsXF7dG122sBQzqe4FpS0eZwLNyqpfgN1Yb6UO4BorFpRUEd2s1MLZWfpfErN9RKyfeQSj77lZzHmhxxKAZ7-SOe4o&opi=122715837)

**#include <[pthread.h](https://linux.die.net/include/pthread.h)>  
**

int pthread_key_create(pthread_key_t * *key* **, void (*** *destructor* **)(void*));  
**

## Description

The *pthread_key_create* () function shall create a thread-specific data key visible to all threads in the process. Key values provided by *pthread_key_create* () are opaque objects used to locate thread-specific data. Although the same key value may be used by different threads, the values bound to the key by *pthread_setspecific* () are maintained on a per-thread basis and persist for the life of the calling thread.

Upon key creation, the value NULL shall be associated with the new key in all active threads. Upon thread creation, the value NULL shall be associated with all defined keys in the new thread.

An optional destructor function may be associated with each key value. At thread exit, if a key value has a non-NULL destructor pointer, and the thread has a non-NULL value associated with that key, the value of the key is set to NULL, and then the function pointed to is called with the previously associated value as its sole argument. The order of destructor calls is unspecified if more than one destructor exists for a thread when it exits.

If, after all the destructors have been called for all non-NULL values with associated destructors, there are still some non-NULL values with associated destructors, then the process is repeated. If, after at least {PTHREAD_DESTRUCTOR_ITERATIONS} iterations of destructor calls for outstanding non-NULL values, there are still some non-NULL values with associated destructors, implementations may stop calling destructors, or they may continue calling destructors until no non-NULL values with associated destructors exist, even though this might result in an infinite loop.

## Return Value

If successful, the *pthread_key_create* () function shall store the newly created key value at * *key* and shall return zero. Otherwise, an error number shall be returned to indicate the error.

## Errors

The *pthread_key_create* () function shall fail if:

**EAGAIN**
: The system lacked the necessary resources to create another thread-specific data key, or the system-imposed limit on the total number of keys per process {PTHREAD_KEYS_MAX} has been exceeded.

**ENOMEM**
: Insufficient memory exists to create the key.

The *pthread_key_create* () function shall not return an error code of [EINTR].

*The following sections are informative.*

## Examples

The following example demonstrates a function that initializes a thread-specific data key when it is first called, and associates a thread-specific object with each calling thread, initializing this object when necessary.

> ```
> static pthread_key_t key;
> static pthread_once_t key_once = PTHREAD_ONCE_INIT;
> 
> static void
> make_key()
> {
>     (void) pthread_key_create(&key, NULL);
> }
> 
> func()
> {
>     void *ptr;
> 
>     (void) pthread_once(&key_once, make_key);
>     if ((ptr = pthread_getspecific(key)) == NULL) {
>         ptr = malloc(OBJECT_SIZE);
>         ...
>         (void) pthread_setspecific(key, ptr);
>     }
>     ...
> }
> ```

Note that the key has to be initialized before *pthread_getspecific* () or *pthread_setspecific* () can be used. The *pthread_key_create* () call could either be explicitly made in a module initialization routine, or it can be done implicitly by the first call to a module as in this example. Any attempt to use the key before it is initialized is a programming error, making the code below incorrect.

> ```
> static pthread_key_t key;
> 
> func()
> {
>     void *ptr;
> 
>    /* KEY NOT INITIALIZED!!!  THIS WON'T WORK!!! */
>     if ((ptr = pthread_getspecific(key)) == NULL &&
>         pthread_setspecific(key, NULL) != 0) {
>         pthread_key_create(&key, NULL);
>         ...
>     }
> }
> ```

## Application Usage

None.

## Rationale

### Destructor Functions

Normally, the value bound to a key on behalf of a particular thread is a pointer to storage allocated dynamically on behalf of the calling thread. The destructor functions specified with *pthread_key_create* () are intended to be used to free this storage when the thread exits. Thread cancellation cleanup handlers cannot be used for this purpose because thread-specific data may persist outside the lexical scope in which the cancellation cleanup handlers operate.

If the value associated with a key needs to be updated during the lifetime of the thread, it may be necessary to release the storage associated with the old value before the new value is bound. Although the *pthread_setspecific* () function could do this automatically, this feature is not needed often enough to justify the added complexity. Instead, the programmer is responsible for freeing the stale storage:

> ```
> pthread_getspecific(key, &old);
> new = allocate();
> destructor(old);
> pthread_setspecific(key, new);
> ```

**Note:**
: The above example could leak storage if run with asynchronous cancellation enabled. No such problems occur in the default cancellation state if no cancellation points occur between the get and set.

There is no notion of a destructor-safe function. If an application does not call *pthread_exit* () from a signal handler, or if it blocks any signal whose handler may call *pthread_exit* () while calling async-unsafe functions, all functions may be safely called from destructors.

### Non-Idempotent Data Key Creation

There were requests to make *pthread_key_create* () idempotent with respect to a given *key* address parameter. This would allow applications to call *pthread_key_create* () multiple times for a given *key* address and be guaranteed that only one key would be created. Doing so would require the key value to be previously initialized (possibly at compile time) to a known null value and would require that implicit mutual-exclusion be performed based on the address and contents of the *key* parameter in order to guarantee that exactly one key would be created.

Unfortunately, the implicit mutual-exclusion would not be limited to only *pthread_key_create* (). On many implementations, implicit mutual-exclusion would also have to be performed by *pthread_getspecific* () and *pthread_setspecific* () in order to guard against using incompletely stored or not-yet-visible key values. This could significantly increase the cost of important operations, particularly *pthread_getspecific* ().

Thus, this proposal was rejected. The *pthread_key_create* () function performs no implicit synchronization. It is the responsibility of the programmer to ensure that it is called exactly once per key before use of the key. Several straightforward mechanisms can already be used to accomplish this, including calling explicit module initialization functions, using mutexes, and using *pthread_once* (). This places no significant burden on the programmer, introduces no possibly confusing *ad hoc* implicit synchronization mechanism, and potentially allows commonly used thread-specific data operations to be more efficient.

## Future Directions

None.

## See Also

*pthread_getspecific* (), *pthread_key_delete* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[pthread.h](https://linux.die.net/include/pthread.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[pthread_cancel](https://linux.die.net/man/3/pthread_cancel)** (3), **[pthreads](https://linux.die.net/man/7/pthreads)** (7)
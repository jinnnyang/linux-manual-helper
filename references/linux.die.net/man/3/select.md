---
title: "select(3): synchronous I/O multiplexing - Linux man page"
source: "https://linux.die.net/man/3/select"
---

# select(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

pselect, select - synchronous I/O multiplexing

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMMzJ3Y1NNdHBRREZaY09SQWdkWFVJZVNnGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAESgxEK9BBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2SzFNSEllSmFHMG1JcVdweENoQm9DdXZycFU5akFrdU1YaklpTVpXMzRndW5vUl9oREUzSksyYjJMbm4zcVVKclpSWmtpTy1BWUlRZzAyQUd6TGc3YzdOS3ZCTTZ5SFR6dm1sSXB0aG9udnFQUm1FYkhWa3A4N3Y1bnFUTmx5YU52bWxVWXJjcUhuSGVSMEUwT2J2QmJWUTV5NUstWHVYam1uU1lMZFVOYzk2aVZhM1F1YVRXbnFVR1lXX0ZCaVl0ZUhuMGZmdkdxV3hnXzM3VlBBUWhXa0FLMEFxLU9nZWZsOWtFeW1TVm96bFNQRHpyQ3ZGaUxhcFc5X3pGeEpfNEhUQzRwMnNZLUZ6cTN3UHNVVW11bTl2emdPZnFLa05tcEs4RnVQSDh2MmR6SHpjelJmaGdxTXlhaTY3eHRkOFFXQUVjdDBlY0lsNEkwaVMyclMzNkw4eFdDWGFTb3ZqckJsdGNiVlROdEJlaXJSUHFSZlIwVFpxcUN3MWg4MC1iNUY3d3Z1V0gzX0picndKcy03clpIZ0RjYkl2TjRNYVVZUFFEM3NNZWlFOGNiYmFaZW8wQjVOVE9kM2pvdmhVVmoxWExFMkVWMDA0ckN6TDAzdU9vWF9rWGFNZDRCTHNRT2IwTTUzMEVtaUVzT1BxaEprd1Z1X3FjYm8tZGRfQ3ZkNFFPWW1oRkNkTUQ3eHB1VWN0cGwwU0d5MldHSGJKMGFfR3JHVnVud1hEU01qZGRKMi1jRHF4QWI1Y1VZM2VETWlCd1pJVFc1V21pVWYtLXNkbS1UZDFOSExraVJ5eWpjY2JIUF81QkItajVoUFJ1ZGM3eTgtN3BOSU4tdWsyREk3QUczalVyeDlqYW5EXy1QS0xVd3F3c0NyQW55QXd1OThRSVBoemRpTzAyd1FUMHctTVNhMFpONWVTckI5RzZWTkRydzYtZFRJd1IyR004cUtkWjA5Zm5xMHNjMldaendZelh5NFVLdnhLMnV5dFVFSEkxYkQwTzF2V1BRY2wzdDlyczFKcEtnMDdib0hPTVVmYzBTRWR3aDh0cUU2clFZTHFyck5mOTgxRmdTOThGT0huMFZwSHVuQkpyT1FiQnowYU5pSGhpWVdvdEU1VGFYTU9iMHY0eDBmcGhaUGxFLTNRbUZVbmVJNHJDSzg3U3J0TUx1RENUM3BoZEhITldGQ0tVR0VNM1FxS0VubW5ad052OHIteHNnMV9MMlVnVjJrWXJOQWxwaC1yNVhQb0dvRjVzNVFYVzFVS3VnTngxQmpySXJCalFpcEp5Z1BOZ2FqMHpma1JYN0s5ejhhYTdrV0NaTEhZOUJFQTNIQlFkLUVUa1FrWVJra0hXbEN0ZjI4OXJkUFVQbHAyZ3FuSW91cmNJWFpmVVJjcXVkZEFaLXVtNjYzanZnNDdBRHJuaEZOWDRDWWpDT19RT0RRX3hCN3FhRlNRVi16YkV4WXpXcjNoSlo4MzJlV3ZpMTY2Q0JXUlppTDB6WFVIYWRJQ3pab1k2eW5TbVFlck8wbGFJMWFnamJtcEZ0Y1JhNGNHcm5sRno4eVplYU5DNWQ1VWVuQ1VpVC1ERDBKVms3bWlwVVljeGFNbGJVSGpGcmtmc0VlTFlKTkFLR2JsVkpvZDNmR0FfVEw0SVJfXzBIMndreGJrS1RGSU0xc1pUSk5tUHJUanVkdExXVlMxalFFT0Y0eDJvQXc4aUN2VlZtSXE0Y1NOVjd2T0xFMXZKZ2hNSHVnVUhIdE9IMDlzcTJLT2pVdUVhd1J0NWxXUFFuZF9yMDdhOHcwc2tKWHl2VEtZYUJFZGtUajRLQVNEVXBaVmg3TXVoQnZJUWNaVWhxYmJxRDB2NEtGTEJ6czlkb2psZVZQaWtHem4zMUlrUkRXR2smc2FpPUFNZmwtWVF4T2xhbWdMc283MnhaUW1NbUpUazZ5dkhSRk9HSGNLUlk3ODg3MTVUNTJzanJuaGZCQlJ6ajRtTXMtUmJKc2Z5WVp4enN3S3VCWG9zOTNYeF9xUlJSZVh4YlpUUXEyRGc2M2U1d3RINzJWWV9wRFAycmstOE5HbDhlOGdoSXZlT2F4VHo1dVFEUTJkQ1ZYRUhmQVFTSzJOc1JaR29BVlNsTDhqcE11UF9tSjJ0UVdDSlVERjhVZEtUTF84bFRvU0YtSnY5SkhWLVpUNWw1ZFlPck9ydkVqS3M2aGN2S3hzWElkSl9wSDBjN3ppOEw2R0Y2QkVnMFk5WDhYUENESFJreHkxRjR2S2hYSmZNNGRqOHhmbkQ1MGVaeUJFRURKVHE0MS0tcW92SmVsZ1Y5X0ppYlpWZE5LdHdMamhXM1BBZ0l1OVg0T2hpVTlCSHNhZm1HelNJeWJnJnNpZz1DZzBBcktKU3pJRWxJOVVFUkR5bUVBRSZjaWQ9Q0FRUzBRRUFCYXVnZmNNc2w2eEhGVTJuOVFKM0ZpN1Y0Qm9KY0NpLXp1NV9fSXlzNUtmSWtzRzUxNWlZd1hXZzlLWU05cGs3TkotZWpSYzQ4czBKXzRoUnZRd3NDM3VkYW9WVGlRcXZRZVFoczd2em9vdl9mTXVmX2J6V2JOcERqTlV4RTczcnFUZTE2VFc3SWs0TmFzZ1FpTjAyV05QU1BSXzVfUk1paGh3aFdkVUpMOHZuTzBFX2FKd05PaE9WZWd2MkFnbVUzaHhaV083eTh2VWJyczZUclBLM0JPbnA1bElvblNzcy1rVFc4Q1BLbDJYVWVxOW83ZGtyNFVJRHp2V0xac29WTk51djM5aktFQ0RENFhGVEd4ZHIyUmdCEgAaACABKAAwBDgAGh4KGkNMMzJ3Y1NNdHBRREZaY09SQWdkWFVJZVNnEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7eIhDVgEav27EJedkPIP3YT50ASe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3gFP0B74Hi3lsPaFZ8ImH8rtnxEvvxYR6zGfhjm42uGClVVEZh5-qDRe_nDHpJa51uOE_hSq7hJmYtMViclxdgza3v5cB_OaK43eOCaizMtOrPJlhY4R4P7nXilHZfvyQtpw-j0w11LF2TXtEBCR-wyVYU23mgZ57Mz7FlMHU7YYQg6O2JY7a9OpoKPZ6hpQ8Rm0CfTI_BqXQiOMBc1NXhps1D1bXqLJGfPj2lnodYzz390S_cOxE2Iq_u-MGyVyO1Xvq8vD7eJ_zO9Bt-w2gK4Pf7XU2I4q-QMYYrVg6UPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeU5LECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliW28HEjLaUA7EJlcfTLMjJ80eACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwjd-sHEjLaUAxWXDkQIHV1CHkrwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIvfbBxIy2lAMVlw5ECB1dQh5KEAEYASAAEgJJMfD_BwE&num=1&cid=CAQS0QEABaugfcMsl6xHFU2n9QJ3Fi7V4BoJcCi-zu5__Iys5KfIksG515iYwXWg9KYM9pk7NJ-ejRc48s0J_4hRvQwsC3udaoVTiQqvQeQhs7vzoov_fMuf_bzWbNpDjNUxE73rqTe16TW7Ik4NasgQiN02WNPSPR_5_RMihhwhWdUJL8vnO0E_aJwNOhOVegv2AgmU3hxZWO7y8vUbrs6TrPK3BOnp5lIonSss-kTW8CPKl2XUeq9o7dkr4UIDzvWLZsoVNNuv39jKECDD4XFTGxdr2RgB&sig=AOD64_2FuEJK3_wSVdbZa3fN5vUEg2lwGQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIvfbBxIy2lAMVlw5ECB1dQh5KEAEYASAAEgJJMfD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7eIhDVgEav27EJedkPIP3YT50ASe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3gFP0B74Hi3lsPaFZ8ImH8rtnxEvvxYR6zGfhjm42uGClVVEZh5-qDRe_nDHpJa51uOE_hSq7hJmYtMViclxdgza3v5cB_OaK43eOCaizMtOrPJlhY4R4P7nXilHZfvyQtpw-j0w11LF2TXtEBCR-wyVYU23mgZ57Mz7FlMHU7YYQg6O2JY7a9OpoKPZ6hpQ8Rm0CfTI_BqXQiOMBc1NXhps1D1bXqLJGfPj2lnodYzz390S_cOxE2Iq_u-MGyVyO1Xvq8vD7eJ_zO9Bt-w2gK4Pf7XU2I4q-QMYYrVg6UPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeU5LECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliW28HEjLaUA7EJlcfTLMjJ80eACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwjd-sHEjLaUAxWXDkQIHV1CHkrwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIvfbBxIy2lAMVlw5ECB1dQh5KEAEYASAAEgJJMfD_BwE&num=1&cid=CAQS0QEABaugfcMsl6xHFU2n9QJ3Fi7V4BoJcCi-zu5__Iys5KfIksG515iYwXWg9KYM9pk7NJ-ejRc48s0J_4hRvQwsC3udaoVTiQqvQeQhs7vzoov_fMuf_bzWbNpDjNUxE73rqTe16TW7Ik4NasgQiN02WNPSPR_5_RMihhwhWdUJL8vnO0E_aJwNOhOVegv2AgmU3hxZWO7y8vUbrs6TrPK3BOnp5lIonSss-kTW8CPKl2XUeq9o7dkr4UIDzvWLZsoVNNuv39jKECDD4XFTGxdr2RgB&sig=AOD64_2FuEJK3_wSVdbZa3fN5vUEg2lwGQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIvfbBxIy2lAMVlw5ECB1dQh5KEAEYASAAEgJJMfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7eIhDVgEav27EJedkPIP3YT50ASe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3gFP0B74Hi3lsPaFZ8ImH8rtnxEvvxYR6zGfhjm42uGClVVEZh5-qDRe_nDHpJa51uOE_hSq7hJmYtMViclxdgza3v5cB_OaK43eOCaizMtOrPJlhY4R4P7nXilHZfvyQtpw-j0w11LF2TXtEBCR-wyVYU23mgZ57Mz7FlMHU7YYQg6O2JY7a9OpoKPZ6hpQ8Rm0CfTI_BqXQiOMBc1NXhps1D1bXqLJGfPj2lnodYzz390S_cOxE2Iq_u-MGyVyO1Xvq8vD7eJ_zO9Bt-w2gK4Pf7XU2I4q-QMYYrVg6UPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeU5LECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliW28HEjLaUA7EJlcfTLMjJ80eACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwjd-sHEjLaUAxWXDkQIHV1CHkrwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIvfbBxIy2lAMVlw5ECB1dQh5KEAEYASAAEgJJMfD_BwE&num=1&cid=CAQS0QEABaugfcMsl6xHFU2n9QJ3Fi7V4BoJcCi-zu5__Iys5KfIksG515iYwXWg9KYM9pk7NJ-ejRc48s0J_4hRvQwsC3udaoVTiQqvQeQhs7vzoov_fMuf_bzWbNpDjNUxE73rqTe16TW7Ik4NasgQiN02WNPSPR_5_RMihhwhWdUJL8vnO0E_aJwNOhOVegv2AgmU3hxZWO7y8vUbrs6TrPK3BOnp5lIonSss-kTW8CPKl2XUeq9o7dkr4UIDzvWLZsoVNNuv39jKECDD4XFTGxdr2RgB&sig=AOD64_2FuEJK3_wSVdbZa3fN5vUEg2lwGQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIvfbBxIy2lAMVlw5ECB1dQh5KEAEYASAAEgJJMfD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C7eIhDVgEav27EJedkPIP3YT50ASe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3gFP0B74Hi3lsPaFZ8ImH8rtnxEvvxYR6zGfhjm42uGClVVEZh5-qDRe_nDHpJa51uOE_hSq7hJmYtMViclxdgza3v5cB_OaK43eOCaizMtOrPJlhY4R4P7nXilHZfvyQtpw-j0w11LF2TXtEBCR-wyVYU23mgZ57Mz7FlMHU7YYQg6O2JY7a9OpoKPZ6hpQ8Rm0CfTI_BqXQiOMBc1NXhps1D1bXqLJGfPj2lnodYzz390S_cOxE2Iq_u-MGyVyO1Xvq8vD7eJ_zO9Bt-w2gK4Pf7XU2I4q-QMYYrVg6UPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeU5LECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliW28HEjLaUA7EJlcfTLMjJ80eACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwjd-sHEjLaUAxWXDkQIHV1CHkrwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIvfbBxIy2lAMVlw5ECB1dQh5KEAEYASAAEgJJMfD_BwE&num=1&cid=CAQS0QEABaugfcMsl6xHFU2n9QJ3Fi7V4BoJcCi-zu5__Iys5KfIksG515iYwXWg9KYM9pk7NJ-ejRc48s0J_4hRvQwsC3udaoVTiQqvQeQhs7vzoov_fMuf_bzWbNpDjNUxE73rqTe16TW7Ik4NasgQiN02WNPSPR_5_RMihhwhWdUJL8vnO0E_aJwNOhOVegv2AgmU3hxZWO7y8vUbrs6TrPK3BOnp5lIonSss-kTW8CPKl2XUeq9o7dkr4UIDzvWLZsoVNNuv39jKECDD4XFTGxdr2RgB&sig=AOD64_2FuEJK3_wSVdbZa3fN5vUEg2lwGQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIvfbBxIy2lAMVlw5ECB1dQh5KEAEYASAAEgJJMfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVQXZQahk5E4Rkqx3rKgwI9dKL4EjoZpQGAhMg0aAUwfcCPhlXYCWgyoknvb9QjFNBTD-rMCg5Kl-hpgLrLfU1LbJQBBpdc125ifxNNIqFVlh2bspENG7CCvLpGWiH_82U487lJmV7zYcQMR0lk2nrDfrX77L342AlT736Ij4qhiBv_fiNVQXNpVvbvR6fB2P2Rk8Hos5JSnGouP-AR8vg8iMrXnDJ0MeGpKpxRgNSfMV8LusezbWfeOF1EnzD-G_9kDhU19CM7xmVQqyDSkifp_1vXcrWE5xZNtH7unboFxrLN2GJiUvC1R9fAnJO_AvUzZMkxGK7xgBh_iledTscFruWVtYDBZC9k4tuvV552HkcNjg4CrjxDN3TgYE2Ib-ddG_VmutCWZQmwuxqdkavAs1vGbw4RX2R1dqg_uX16wceU64UG2RyLvo5PiEAJTDEhh1vISCsb1epk5XO6eBBTLoiyg7vVwZpuCKTw2P0o74r190ACDbQuSfMb4jByk1gLZGFWI8J4v5QB4GD415uzR7O_ujH3p9gtzxXY15CEFF14kWT1-MnfX1govPfYSE8wzOdTVN2cID22v0f5mAgtm4LR8FJRX3mpdaWJ6iXCjaLY1bvRvBqkmguw3rbWJvTsQSP_IOt0xnMOJ5B4R1wMkH_f_dJ8D3NTp7ES-DRL2dP8XjC29-APwbvOmu0_ehqaFE_oauI86IZ0BxUv9SRtXJRRqyiGfaqeIURAIVeFgBeV_hkc-XCXg-V9Q23qTVdaCBGMd7INP2AArpgegyiwG6zfG5bUERtc2j-Q7vcrSx35f8KVahGau83ngoa8IeHK6dOLOZaA-0T3ES8ZrC3EaDKxsk4iL9KCMyyc4liBGc31SsYMymO3Bv52jhsF9LTiVU0nZXe0JftDs6oyPOiwBbdQS1gw-228hUzPkzfE2Ys0C6G1wsIlWQCRtFQi1WgvawZEOgW5_Qr_he9Em-bkpvJMdaEFbvPfelCs3saoVVScYa7I8FOx2Yc31tjP68Dsbe1FSsHUctqXBEUOTiLLZ5xzZFo3CODnTxbgcma3KehSBfiUsdHAgzIaSYLrwDhwn2wNzK3u746MTwNIBCMETujO570H616sG56Bx0TC7rOjpOZ4xJOeqe687s_rRBJhETagChRu54rJezdj81hXfSKoaS20BAGGldyMcAyh6-iXh8JdCzwZcKzqH60q0fCRyy8rmtj7y5jtFyFo0KmEg7xx-MqbDJL9BmJ5QK0YTSN04peKAIAK1Q5yUsbUrzveOvqdj62_i5dKraPCeFXjnuOTN3cLTqDoFM1Hr8jJhGJhtdHiaPI9T_tYkGo8LArC_Ap009v7NB1_dYE2X2rQPphmo_aOZErXGPIQZuem7WQ43ZuhTs-AZnq27A5Rxduw0ulLmfO_dXPUmiGJG5yZIHHAOmjGYBennmcgPg2_O542glRmcMHUWDZShj-L71hqZK0c944UOqI0L_OKhQYsbPNmX5jHHvtBReZwbwQbQyCLgRP9YmeUKbCBPTzKI1m0Bhs1M290FbtblkM88MhfqrQV82LoIaZKsxGva0j4bgS_0oIrFTm7vt21LFfVSCUq99v_OwOELVkx3gsklOY_agBhaO80lSaURFK-NeUgh5tuRaLSrnKX9Xve5RhV8UM_twKKqknavoyEagNjJQocBWf6TRQ6mWxpJHcOVa3nrLgbTbnq7hP4fPcyIhels9I0p_4sp9DPmAbsYKv9lA8pTc0JZO-U40AaP7W15-ryQTRPOqJeu1JtpoTPg06x02dUXeDZtg5diyv5Qop_VPJO47rQJhCHOm4tQVCu9p8ROAjYfMNpAN3zFkx76qMf8O_lA7YrX8JISvqXvvzrLtWuf6Q-p6r3Su8fXEXVQOkFoROa0oGRJJqwL2aSj3Y-2qEfNtebsqhLWuuDjy3nB51HQp_kcooisrcS5mKwgqaZ5Zn84g6RDtck6Y9Q3UHw59B5neA9cWJD7EHthTf-r7scNLQWEmXziv0sUZ-8BdNt0ZH3Tu6eiIunu8HcxbaCt2Muu95HTZvCewrpA26-f8dPqd6CG8mYrpdqhu3v1JiQgYvfeB6q6XrUO_hhKxZekGZpHAmqF81a8qeSTnOL4v8R7w8HxI9HEyfwxeF-SGUYrjMRAhuc_8NOi-0gU3ng7Vw5ffKlyN3vQxnsOdV8aZh-FipPC1ODYPPsREVDyprPAsXGvUhU3EYEGA9xxSAkOLBnMoHftP7WjRtV0-D5yRxvCJfILJLxx4OuY3E60U9-edL0m8ANYK7dipm1J5kPOvE2JVXMykPImqvLJEEEePuamiqSuq77zQkteBkAR4xbOrrBBMUNqSJWw2FFjJm6MTX58_3_JqRZQWJMw7Kyi8EXjUhdY1_tuOfqlZ8XauXHM4PsnFsmu-f9z8u8YPbyrvxsfWj6w3T3iSS5tA&opi=122715837)

**#include <[sys/select.h](https://linux.die.net/include/sys/select.h)>  
**

int pselect(int *nfds* **, fd_set *restrict** *readfds* **,  
** fd_set *restrict *writefds* **, fd_set *restrict** *errorfds* **,  
** const struct timespec *restrict *timeout* **,  
** const sigset_t *restrict *sigmask* **);  
** int select(int *nfds* **, fd_set *restrict** *readfds* **,  
** fd_set *restrict *writefds* **, fd_set *restrict** *errorfds* **,  
** struct timeval *restrict *timeout* **);  
** void FD_CLR(int *fd* **, fd_set *** *fdset* **);  
** int FD_ISSET(int *fd* **, fd_set *** *fdset* **);  
** void FD_SET(int *fd* **, fd_set *** *fdset* **);  
** void FD_ZERO(fd_set * *fdset* **);  
**

## Description

The *pselect* () function shall examine the file descriptor sets whose addresses are passed in the *readfds* , *writefds* , and *errorfds* parameters to see whether some of their descriptors are ready for reading, are ready for writing, or have an exceptional condition pending, respectively.

The *select* () function shall be equivalent to the *pselect* () function, except as follows:

*
: For the *select* () function, the timeout period is given in seconds and microseconds in an argument of type **struct timeval** , whereas for the *pselect* () function the timeout period is given in seconds and nanoseconds in an argument of type **struct timespec** .

*
: The *select* () function has no *sigmask* argument; it shall behave as *pselect* () does when *sigmask* is a null pointer.

*
: Upon successful completion, the *select* () function may modify the object pointed to by the *timeout* argument.

The *pselect* () and *select* () functions shall support regular files, terminal and pseudo-terminal devices, STREAMS-based files, FIFOs, pipes, and sockets. The behavior of *pselect* () and *select* () on file descriptors that refer to other types of file is unspecified.

The *nfds* argument specifies the range of descriptors to be tested. The first *nfds* descriptors shall be checked in each set; that is, the descriptors from zero through *nfds* -1 in the descriptor sets shall be examined.

If the *readfds* argument is not a null pointer, it points to an object of type **fd_set** that on input specifies the file descriptors to be checked for being ready to read, and on output indicates which file descriptors are ready to read.

If the *writefds* argument is not a null pointer, it points to an object of type **fd_set** that on input specifies the file descriptors to be checked for being ready to write, and on output indicates which file descriptors are ready to write.

If the *errorfds* argument is not a null pointer, it points to an object of type **fd_set** that on input specifies the file descriptors to be checked for error conditions pending, and on output indicates which file descriptors have error conditions pending.

Upon successful completion, the *pselect* () or *select* () function shall modify the objects pointed to by the *readfds* , *writefds* , and *errorfds* arguments to indicate which file descriptors are ready for reading, ready for writing, or have an error condition pending, respectively, and shall return the total number of ready descriptors in all the output sets. For each file descriptor less than *nfds* , the corresponding bit shall be set on successful completion if it was set on input and the associated condition is true for that file descriptor.

If none of the selected descriptors are ready for the requested operation, the *pselect* () or *select* () function shall block until at least one of the requested operations becomes ready, until the *timeout* occurs, or until interrupted by a signal. The *timeout* parameter controls how long the *pselect* () or *select* () function shall take before timing out. If the *timeout* parameter is not a null pointer, it specifies a maximum interval to wait for the selection to complete. If the specified time interval expires without any requested operation becoming ready, the function shall return. If the *timeout* parameter is a null pointer, then the call to *pselect* () or *select* () shall block indefinitely until at least one descriptor meets the specified criteria. To effect a poll, the *timeout* parameter should not be a null pointer, and should point to a zero-valued **timespec** structure.

The use of a timeout does not affect any pending timers set up by *alarm* (), *ualarm* (), or *setitimer* ().

Implementations may place limitations on the maximum timeout interval supported. All implementations shall support a maximum timeout interval of at least 31 days. If the *timeout* argument specifies a timeout interval greater than the implementation-defined maximum value, the maximum value shall be used as the actual timeout value. Implementations may also place limitations on the granularity of timeout intervals. If the requested timeout interval requires a finer granularity than the implementation supports, the actual timeout interval shall be rounded up to the next supported value.

If *sigmask* is not a null pointer, then the *pselect* () function shall replace the signal mask of the process by the set of signals pointed to by *sigmask* before examining the descriptors, and shall restore the signal mask of the process before returning.

A descriptor shall be considered ready for reading when a call to an input function with O_NONBLOCK clear would not block, whether or not the function would transfer data successfully. (The function might return data, an end-of-file indication, or an error other than one indicating that it is blocked, and in each of these cases the descriptor shall be considered ready for reading.)

A descriptor shall be considered ready for writing when a call to an output function with O_NONBLOCK clear would not block, whether or not the function would transfer data successfully.

If a socket has a pending error, it shall be considered to have an exceptional condition pending. Otherwise, what constitutes an exceptional condition is file type-specific. For a file descriptor for use with a socket, it is protocol-specific except as noted below. For other file types it is implementation-defined. If the operation is meaningless for a particular file type, *pselect* () or *select* () shall indicate that the descriptor is ready for read or write operations, and shall indicate that the descriptor has no exceptional condition pending.

If a descriptor refers to a socket, the implied input function is the *recvmsg* () function with parameters requesting normal and ancillary data, such that the presence of either type shall cause the socket to be marked as readable. The presence of out-of-band data shall be checked if the socket option SO_OOBINLINE has been enabled, as out-of-band data is enqueued with normal data. If the socket is currently listening, then it shall be marked as readable if an incoming connection request has been received, and a call to the *accept* () function shall complete without blocking.

If a descriptor refers to a socket, the implied output function is the *sendmsg* () function supplying an amount of normal data equal to the current value of the SO_SNDLOWAT option for the socket. If a non-blocking call to the *connect* () function has been made for a socket, and the connection attempt has either succeeded or failed leaving a pending error, the socket shall be marked as writable.

A socket shall be considered to have an exceptional condition pending if a receive operation with O_NONBLOCK clear for the open file description and with the MSG_OOB flag set would return out-of-band data without blocking. (It is protocol-specific whether the MSG_OOB flag would be used to read out-of-band data.) A socket shall also be considered to have an exceptional condition pending if an out-of-band data mark is present in the receive queue. Other circumstances under which a socket may be considered to have an exceptional condition pending are protocol-specific and implementation-defined.

If the *readfds* , *writefds* , and *errorfds* arguments are all null pointers and the *timeout* argument is not a null pointer, the *pselect* () or *select* () function shall block for the time specified, or until interrupted by a signal. If the *readfds* , *writefds* , and *errorfds* arguments are all null pointers and the *timeout* argument is a null pointer, the *pselect* () or *select* () function shall block until interrupted by a signal.

File descriptors associated with regular files shall always select true for ready to read, ready to write, and error conditions.

On failure, the objects pointed to by the *readfds* , *writefds* , and *errorfds* arguments shall not be modified. If the timeout interval expires without the specified condition being true for any of the specified file descriptors, the objects pointed to by the *readfds* , *writefds* , and *errorfds* arguments shall have all bits set to 0.

File descriptor masks of type **fd_set** can be initialized and tested with *FD_CLR* (), *FD_ISSET* (), *FD_SET* (), and *FD_ZERO* (). It is unspecified whether each of these is a macro or a function. If a macro definition is suppressed in order to access an actual function, or a program defines an external identifier with any of these names, the behavior is undefined.

*FD_CLR* ( *fd* , *fdsetp* ) shall remove the file descriptor *fd* from the set pointed to by *fdsetp* . If *fd* is not a member of this set, there shall be no effect on the set, nor will an error be returned.

*FD_ISSET* ( *fd* , *fdsetp* ) shall evaluate to non-zero if the file descriptor *fd* is a member of the set pointed to by *fdsetp* , and shall evaluate to zero otherwise.

*FD_SET* ( *fd* , *fdsetp* ) shall add the file descriptor *fd* to the set pointed to by *fdsetp* . If the file descriptor *fd* is already in this set, there shall be no effect on the set, nor will an error be returned.

*FD_ZERO* ( *fdsetp* ) shall initialize the descriptor set pointed to by *fdsetp* to the null set. No error is returned if the set is not empty at the time *FD_ZERO* () is invoked.

The behavior of these macros is undefined if the *fd* argument is less than 0 or greater than or equal to FD_SETSIZE, or if *fd* is not a valid file descriptor, or if any of the arguments are expressions with side effects.

## Return Value

Upon successful completion, the *pselect* () and *select* () functions shall return the total number of bits set in the bit masks. Otherwise, -1 shall be returned, and *errno* shall be set to indicate the error.

*FD_CLR* (), *FD_SET* (), and *FD_ZERO* () do not return a value. *FD_ISSET* () shall return a non-zero value if the bit for the file descriptor *fd* is set in the file descriptor set pointed to by *fdset* , and 0 otherwise.

## Errors

Under the following conditions, *pselect* () and *select* () shall fail and set *errno* to:

**EBADF**
: One or more of the file descriptor sets specified a file descriptor that is not a valid open file descriptor.

**EINTR**
: The function was interrupted before any of the selected events occurred and before the timeout interval expired.

If SA_RESTART has been set for the interrupting signal, it is implementation-defined whether the function restarts or returns with [EINTR].

**EINVAL**
: An invalid timeout interval was specified.

**EINVAL**
: The *nfds* argument is less than 0 or greater than FD_SETSIZE.

**EINVAL**
: One of the specified file descriptors refers to a STREAM or multiplexer that is linked (directly or indirectly) downstream from a multiplexer.

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

In previous versions of the Single UNIX Specification, the *select* () function was defined in the *<[sys/time.h](https://linux.die.net/include/sys/time.h)>* header. This is now changed to *<[sys/select.h](https://linux.die.net/include/sys/select.h)>* . The rationale for this change was as follows: the introduction of the *pselect* () function included the *<[sys/select.h](https://linux.die.net/include/sys/select.h)>* header and the *<[sys/select.h](https://linux.die.net/include/sys/select.h)>* header defines all the related definitions for the *pselect* () and *select* () functions. Backwards-compatibility to existing XSI implementations is handled by allowing *<[sys/time.h](https://linux.die.net/include/sys/time.h)>* to include *<[sys/select.h](https://linux.die.net/include/sys/select.h)>* .

## Future Directions

None.

## See Also

*accept* (), *alarm* (), *connect* (), *fcntl* (), *poll* (), *read* (), *recvmsg* (), *sendmsg* (), *setitimer* (), *ualarm* (), *write* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[sys/select.h](https://linux.die.net/include/sys/select.h)>* , *<[sys/time.h](https://linux.die.net/include/sys/time.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[curl_multi_perform](https://linux.die.net/man/3/curl_multi_perform)** (3), **[libssh2_poll](https://linux.die.net/man/3/libssh2_poll)** (3), **[vga_waitevent](https://linux.die.net/man/3/vga_waitevent)** (3), **[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5), **[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)
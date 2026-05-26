---
title: "gtbl(1): format tables for troff - Linux man page"
source: "https://linux.die.net/man/1/gtbl"
---

# gtbl(1) - Linux man page

## Name

tbl - format tables for troff

## Synopsis

**tbl** [ **-Cv** ] [ *files* ... ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJcO6b68BaqzaK8OT_tMP-c7gqAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjXhxKEswIM-qAMByANIqgTWAU_QDLEPKQ7QEaznSm6AZo146Uojra7PzggG8aFrCbQIbVrK3Ryu5yTdsDPR6EY0F5gIMVziAyZtKt8Ua2lkAZ6bRkShRXAeHvYdZ3JjNCVIsZMJ1DwVlfMJ944sfFBHfVxeM3JLKblxRBiSfsBECWSVoliS-0sKVEoIBtQvvyGmD9dC3AqXRA3ryOCETVYH6S1TjWgLgTS5uQo_CHD7RhPRdotalSR9MBkDanA9Ss1rK1uXRICWC4XpUAT-uMXzVpuJANljiu-E6Q8rWcZEqFIxgbYrUtDABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliP18W5g7GUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjv1cm5g7GUAxXDiX8EHXknGKXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE&num=1&cid=CAQS6gEABaugfRrwdvNvJg1t3OverNw-PT0yWj8pksbgjss7OajiI27MnrAQsJDIcCy4R1Z3LcVA9gI0BachilOBPSMVJdZktn_QMDlbXuoICA8CwiOyMWLxs42Iu0HTB5YJjAUV6kKX7UvrpvTJiLxh7o8iAPU4XBZJSvrbnV7G1JLSNjtCEQlyrZbmOMRzxAPIcBVm7EqFsfUi1Z9OzZGVhJOez63zZBnPMt5KOm_XkNepPwW3mGpMMQ9H9ddfLjVy6u-YAkv7vqonbN259SwlKeFQAn3LVzHOFkS3ts6h48E-9M4XF1ZtaWbq-s0YAQ&sig=AOD64_2MZ35nhfesIxoVYKujW-j1EvA50g&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE)[OpenClaw  
一键部署，  
开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJcO6b68BaqzaK8OT_tMP-c7gqAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjXhxKEswIM-qAMByANIqgTWAU_QDLEPKQ7QEaznSm6AZo146Uojra7PzggG8aFrCbQIbVrK3Ryu5yTdsDPR6EY0F5gIMVziAyZtKt8Ua2lkAZ6bRkShRXAeHvYdZ3JjNCVIsZMJ1DwVlfMJ944sfFBHfVxeM3JLKblxRBiSfsBECWSVoliS-0sKVEoIBtQvvyGmD9dC3AqXRA3ryOCETVYH6S1TjWgLgTS5uQo_CHD7RhPRdotalSR9MBkDanA9Ss1rK1uXRICWC4XpUAT-uMXzVpuJANljiu-E6Q8rWcZEqFIxgbYrUtDABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliP18W5g7GUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjv1cm5g7GUAxXDiX8EHXknGKXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE&num=1&cid=CAQS6gEABaugfRrwdvNvJg1t3OverNw-PT0yWj8pksbgjss7OajiI27MnrAQsJDIcCy4R1Z3LcVA9gI0BachilOBPSMVJdZktn_QMDlbXuoICA8CwiOyMWLxs42Iu0HTB5YJjAUV6kKX7UvrpvTJiLxh7o8iAPU4XBZJSvrbnV7G1JLSNjtCEQlyrZbmOMRzxAPIcBVm7EqFsfUi1Z9OzZGVhJOez63zZBnPMt5KOm_XkNepPwW3mGpMMQ9H9ddfLjVy6u-YAkv7vqonbN259SwlKeFQAn3LVzHOFkS3ts6h48E-9M4XF1ZtaWbq-s0YAQ&sig=AOD64_2MZ35nhfesIxoVYKujW-j1EvA50g&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJcO6b68BaqzaK8OT_tMP-c7gqAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjXhxKEswIM-qAMByANIqgTWAU_QDLEPKQ7QEaznSm6AZo146Uojra7PzggG8aFrCbQIbVrK3Ryu5yTdsDPR6EY0F5gIMVziAyZtKt8Ua2lkAZ6bRkShRXAeHvYdZ3JjNCVIsZMJ1DwVlfMJ944sfFBHfVxeM3JLKblxRBiSfsBECWSVoliS-0sKVEoIBtQvvyGmD9dC3AqXRA3ryOCETVYH6S1TjWgLgTS5uQo_CHD7RhPRdotalSR9MBkDanA9Ss1rK1uXRICWC4XpUAT-uMXzVpuJANljiu-E6Q8rWcZEqFIxgbYrUtDABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliP18W5g7GUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjv1cm5g7GUAxXDiX8EHXknGKXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE&num=1&cid=CAQS6gEABaugfRrwdvNvJg1t3OverNw-PT0yWj8pksbgjss7OajiI27MnrAQsJDIcCy4R1Z3LcVA9gI0BachilOBPSMVJdZktn_QMDlbXuoICA8CwiOyMWLxs42Iu0HTB5YJjAUV6kKX7UvrpvTJiLxh7o8iAPU4XBZJSvrbnV7G1JLSNjtCEQlyrZbmOMRzxAPIcBVm7EqFsfUi1Z9OzZGVhJOez63zZBnPMt5KOm_XkNepPwW3mGpMMQ9H9ddfLjVy6u-YAkv7vqonbN259SwlKeFQAn3LVzHOFkS3ts6h48E-9M4XF1ZtaWbq-s0YAQ&sig=AOD64_2MZ35nhfesIxoVYKujW-j1EvA50g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJcO6b68BaqzaK8OT_tMP-c7gqAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjXhxKEswIM-qAMByANIqgTWAU_QDLEPKQ7QEaznSm6AZo146Uojra7PzggG8aFrCbQIbVrK3Ryu5yTdsDPR6EY0F5gIMVziAyZtKt8Ua2lkAZ6bRkShRXAeHvYdZ3JjNCVIsZMJ1DwVlfMJ944sfFBHfVxeM3JLKblxRBiSfsBECWSVoliS-0sKVEoIBtQvvyGmD9dC3AqXRA3ryOCETVYH6S1TjWgLgTS5uQo_CHD7RhPRdotalSR9MBkDanA9Ss1rK1uXRICWC4XpUAT-uMXzVpuJANljiu-E6Q8rWcZEqFIxgbYrUtDABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliP18W5g7GUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjv1cm5g7GUAxXDiX8EHXknGKXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE&num=1&cid=CAQS6gEABaugfRrwdvNvJg1t3OverNw-PT0yWj8pksbgjss7OajiI27MnrAQsJDIcCy4R1Z3LcVA9gI0BachilOBPSMVJdZktn_QMDlbXuoICA8CwiOyMWLxs42Iu0HTB5YJjAUV6kKX7UvrpvTJiLxh7o8iAPU4XBZJSvrbnV7G1JLSNjtCEQlyrZbmOMRzxAPIcBVm7EqFsfUi1Z9OzZGVhJOez63zZBnPMt5KOm_XkNepPwW3mGpMMQ9H9ddfLjVy6u-YAkv7vqonbN259SwlKeFQAn3LVzHOFkS3ts6h48E-9M4XF1ZtaWbq-s0YAQ&sig=AOD64_2MZ35nhfesIxoVYKujW-j1EvA50g&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE)[天翼云-安全隔离版  
OpenClaw部署服务,低至8.8  
元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJcO6b68BaqzaK8OT_tMP-c7gqAqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjXhxKEswIM-qAMByANIqgTWAU_QDLEPKQ7QEaznSm6AZo146Uojra7PzggG8aFrCbQIbVrK3Ryu5yTdsDPR6EY0F5gIMVziAyZtKt8Ua2lkAZ6bRkShRXAeHvYdZ3JjNCVIsZMJ1DwVlfMJ944sfFBHfVxeM3JLKblxRBiSfsBECWSVoliS-0sKVEoIBtQvvyGmD9dC3AqXRA3ryOCETVYH6S1TjWgLgTS5uQo_CHD7RhPRdotalSR9MBkDanA9Ss1rK1uXRICWC4XpUAT-uMXzVpuJANljiu-E6Q8rWcZEqFIxgbYrUtDABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliP18W5g7GUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjv1cm5g7GUAxXDiX8EHXknGKXwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE&num=1&cid=CAQS6gEABaugfRrwdvNvJg1t3OverNw-PT0yWj8pksbgjss7OajiI27MnrAQsJDIcCy4R1Z3LcVA9gI0BachilOBPSMVJdZktn_QMDlbXuoICA8CwiOyMWLxs42Iu0HTB5YJjAUV6kKX7UvrpvTJiLxh7o8iAPU4XBZJSvrbnV7G1JLSNjtCEQlyrZbmOMRzxAPIcBVm7EqFsfUi1Z9OzZGVhJOez63zZBnPMt5KOm_XkNepPwW3mGpMMQ9H9ddfLjVy6u-YAkv7vqonbN259SwlKeFQAn3LVzHOFkS3ts6h48E-9M4XF1ZtaWbq-s0YAQ&sig=AOD64_2MZ35nhfesIxoVYKujW-j1EvA50g&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7M3JuYOxlAMVw4l_BB15JxilEAEYASAAEgJga_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXs_M1-mcMoebzxOoe3cLhvhb17OgFGW9AxNgsBvtsX4-yn65DKfmIxL3eiAKI-gzKdNuLGSHErXQYi5AhjeeJ_EJMeGO8qJi7mOHOks_pMZHdDvzRjKWt4uefr4KfovRQQc-GcVqJTxvy1AVaZEuqf_Hy3742wKxFwf50ZyACh3C1xC4z9AvyaryGBcYwH530yLBiULjr9Wned5cFszb2TyTBPKOXb6Dv_QuW6Xh3kGW_fgkVJVruljBCkOmK1GHc75hkvi6_fsgacOuv6l6nAWWH9lhXEr0DNKQqYCPGFm1_UgFU-TvRRWSJ7e6h2sK5l5MsqlpFV9ekojCfNEnoflKJFwwWWqPW-RDZJFUCvQSkA_gkzSBM75WzDowopresKV7ha12zIsnV0D0olFCrlQNCdzQzcQxWohEJqa4dIWRVJ0v22Q2xnM-d4tej4blaiL-OYhafrl3UvPprA2hZu5letN0lE9iZx6vmXMjjjUK6yc61KfOowaUznPiBIPPbRKPgpC5UCDwx9R2cUigOkQWXT-9rhDtMIohS6kfyb9ORP1rDeV1J-Om6ctKmgf_00lFwrdNxAv6YDOHhde7Jtzxe-WeMPM8X8y5BAKXKZ97GS5FU6DdmAixiTLwG0lj-Ky7nui7sfNcSXXW7WIxHEDDIN264FUpTye-jVFE7CosRyxO6fj473tTp9tcG5UH5p-Gi_7yl8hcaZWiYLW_VGWnrIE8X8DXi44_IK0MaSw0qpGiTT3hT8rW6PPrukcQct0oDYXFYOA2bicyOoEdjm7EsGNddh38qUXlHADUF75ZvhTGY0Cf8cTtrNqHYsyUJj0qzqzecFyqptyk57KmOsKdZmp3nYzHksCqGkVjzZLBYZ0-pZ6R1U89NjSaRDWRI9iD3kpUqVFkth7slEFNlMBK7U3TD6Vy_YvRBTcjAhqrzZ-KZ99HAu_X0Cjmd_ZDyRViO-xHJPYt4UItvz1NH_jz0FWyyG5hyxyc-rMSeg4BwR52hEef-m0f7OEZ3w4IA_n7j3h6WrW6NtTSiYXrscekt82Iy6-4Z2iK51wyQ0vy6cCOydapCxvmus-k4e7hTvBT_CkskW-oFAsbxNZC2v7mqGtxDWqtEurKj3D3EsYSIcuK9FnHaxeKUKgVC936-FYVaQKxIkI3UfkFB8uGdj2nAeDYuP6chPn1OUu9kQFc1kUzdahJThh7aZhhXwezsTWD8x_1t9ZJCxuBBxjKOvc3PaW3yVp43aj51c7VljSc0Pt018NKtOVjYH3WHpF78G2THYAviBJzENec_t94ebTKDh0nwkyPHDJSLz2lqLiEELSyWtQKNFo_gAXOoxsyGtwZgMSJ-J7iyatRKKuZEsrU9n0hpO4ogAU9eG2qrIeZb3onRFVRFOeEImQI-9BU1GUPXvYb2OxpLgdxEIFcYtkVE10l_x7Wvua-NRMEjaZr_SUYZpu-r5D--x4HIG6ET8aqam2jw24tMgNGaBp0T7r3PTmYgKMzbbZOQgfjWxjM3HDMtLxCObS2QZM4hbxTIfTBHA3gR1gkn8492IwFKlvq1FgcfT_wnAYa3zRRvzeSeKBk3pKZbjM4N6mip0zyZ2OzUPqXg9Wb9FUlUz_5It2vadLDZtWw23As5lmokp3PyOTNc62qjxPM8I-ARDTlczAaxKoXh8b7jUQBtcMsIJ5BMs1_vz9v6B-okbUQ6GonzxF36CRvYLdHOWDIz-OxaKvY6_KhJ2ui5VWDDxmVfNkqkdjYHwjJw3BFxL7BcJ9wUDv8feUarNTBes9KI69UPJQVv166noSErO9fS7Qc5AdSHKYxabTZ9recbUM1oYN8Dt4NLTeV-cHjDfW6H5fuCqyUvDuUWPUwlwwwU8VjXB7igtqAwQqW6X60Cj4G-1t1wBo8mCDACQbmpkGrlr0ru2xfdDYcQGqZane7YkQVfcB0MZcFu07y6VQpRM_uvdiN0HEFV78BgrmIQUglI5VKtO6mPNE5BKkgYqQFun7hIzURn7tOPBOmCFqZ9-44c28teJ44ps-lxoOBnuxLxtmXyKaB9rcfhGdz6AKCoqHNNzD1IcGxBhL904sxXk1UoMBElJeDvPPxTb6GPRs5l5H8OPcPMqA4X4lHSYnnBpehcu8zJpoRiJ2i6fF2SQSXPnvaFQKWSOWXZV0TGd2HHndcGSiSSSo2A5Kk2f9q69ehXlJgDGhwvCM24EnTaeCx4PEDVV4Ws9GLCSnux1tOWUqTERDOWzUVK_CTebJZWOFDBh4VXPQNjwLl37eVUXsTmfU8ppITlwVK6UNRWNOFs3Axz2OzLTBx2riRUBUeUlypjiHqVDK9gt2m1BPPfzHf4e0Gjr4Ykpev-IONkYstSuZ8eHg3reAxQR68I3PDv568LRwql3AGqewiEV-ophaBVo1ubyjF3xhJXWO5mYo6XH45nNMP5tRtTJvA&opi=122715837) This manual page describes the GNU version of **tbl** , which is part of the groff document formatting system. **tbl** compiles descriptions of tables embedded within **troff** input files into commands that are understood by **troff** . Normally, it should be invoked using the **-t** option of **groff.** It is highly compatible with Unix **tbl** . The output generated by GNU **tbl** cannot be processed with Unix **troff** ; it must be processed with GNU **troff** . If no files are given on the command line, the standard input will be read. A filename of **-** will cause the standard input to be read.

## Options

**-C**
: Recognize **.TS** and **.TE** even when followed by a character other than space or newline.

**-v**
: Print the version number.

## Usage

**tbl** expects to find table descriptions wrapped in the **.TS** (table start) and **.TE** (table end) macros. The line immediately following the **.TS** macro may contain any of the following global options (ignoring the case of characters -- Unix tbl only accepts options with all characters lowercase or all characters uppercase):

**center**
: Centers the table (default is left-justified). The alternative keyword name **centre** is also recognized (this is a GNU tbl extension).

**delim(** *xy* **)**
: Use *x* and *y* as start and end delimiters for ***[eqn](https://linux.die.net/man/1/eqn)** (1)* .

**expand**
: Makes the table as wide as the current line length.

**box**
: Encloses the table in a box.

**doublebox**
: Encloses the table in a double box.

**allbox**
: Encloses each item of the table in a box.

**frame**
: Same as box (GNU tbl only).

**doubleframe**
: Same as doublebox (GNU tbl only).

**tab(** *x* **)**
: Uses the character *x* instead of a tab to separate items in a line of input data.

***linesize(** n **)***
: Sets lines or rules (e.g. from **box** ) in *n* -point type.

**nokeep**
: Don't use diversions to prevent page breaks (GNU tbl only). Normally **tbl** attempts to prevent undesirable breaks in the table by using diversions. This can sometimes interact badly with macro packages' own use of diversions, when footnotes, for example, are used.

**decimalpoint(** *c* **)**
: Set the character to be recognized as the decimal point in numeric columns (GNU tbl only).

**nospaces**
: Ignore leading and trailing spaces in data items (GNU tbl only).

The global options must end with a semicolon. There might be whitespace after an option and its argument in parentheses.

After global options come lines describing the format of each line of the table. Each such format line describes one line of the table itself, except that the last format line (which you must end with a period) describes all remaining lines of the table. A single key character describes each column of each line of the table. You may run format specs for multiple lines together on the same line by separating them with commas.

You may follow each key character with specifiers that determine the font and point size of the corresponding item, that determine column width, inter-column spacing, etc.

The longest format line defines the number of columns in the table; missing format descriptors at the end of format lines are assumed to be 'L'. Extra columns in the data (which have no corresponding format entry) are ignored.

The available key characters are:

c,C
: Centers item within the column.

r,R
: Right-justifies item within the column.

l,L
: Left-justifies item within the column.

n,N
: Numerically justifies item in the column: Units positions of numbers are aligned vertically.

s,S
: Spans previous item on the left into this column.

a,A
: Centers longest line in this column and then left-justifies all other lines in this column with respect to that centered line.

^
: Spans down entry from previous row in this column.

_,-
: Replaces this entry with a horizontal line.

=
: Replaces this entry with a double horizontal line.

|
: The corresponding column becomes a vertical rule (if two of these are adjacent, a double vertical rule).

A vertical bar to the left of the first key-letter or to the right of the last one produces a line at the edge of the table.

Here are the specifiers that can appear in suffixes to column key letters:

b,B
: Short form of fB (make affected entries bold).

i,I
: Short form of fI (make affected entries italic).

t,T
: Start an item vertically spanning rows at the top of its range rather than vertically centering it.

d,D
: Start an item vertically spanning rows at the bottom of its range rather than vertically centering it (GNU tbl only).

v,V
: Followed by a number, this indicates the vertical line spacing to be used in a multi-line table entry. If signed, the current vertical line spacing is incremented or decremented (using a signed number instead of a signed digit is a GNU tbl extension). A vertical line spacing specifier followed by a column separation number must be separated by one or more blanks. No effect if the corresponding table entry isn't a text block.

f,F
: Either of these specifiers may be followed by a font name (either one or two characters long), font number (a single digit), or long name in parentheses (the last form is a GNU tbl extension). A one-letter font name must be separated by one or more blanks from whatever follows.

p,P
: Followed by a number, this does a point size change for the affected fields. If signed, the current point size is incremented or decremented (using a signed number instead of a signed digit is a GNU tbl extension). A point size specifier followed by a column separation number must be separated by one or more blanks.

w,W
: Minimal column width value. Must be followed either by a ***[troff](https://linux.die.net/man/1/troff)** (1)* width expression in parentheses or a unitless integer. If no unit is given, en units are used. Also used as the default line length for included text blocks. If used multiple times, the last entry takes effect.

e,E
: Make equally-spaced columns.

u,U
: Move the corresponding column up one half-line.

z,Z
: Ignore the corresponding column for width-calculation purposes.

A number suffix on a key character is interpreted as a column separation in ens (multiplied in proportion if the **expand** option is on). Default separation is 3n.

The format lines are followed by lines containing the actual data for the table, followed finally by **.TE** . Within such data lines, items are normally separated by tab characters (or the character specified with the **tab** option). Long input lines can be broken across multiple lines if the last character on the line is '\' (which vanishes after concatenation).

A dot starting a line, followed by anything but a digit is handled as a troff command, passed through without changes. The table position is unchanged in this case.

If a data line consists of only '_' or '=', a single or double line, respectively, is drawn across the table at that point; if a single item in a data line consists of only '_' or '=', then that item is replaced by a single or double line, joining its neighbours. If a data item consists only of '\_' or '\=', a single or double line, respectively, is drawn across the field at that point which does not join its neighbours.

A data item consisting only of '\Rx' ('x' any character) is replaced by repetitions of character 'x' as wide as the column (not joining its neighbours).

A data item consisting only of '\^' indicates that the field immediately above spans downward over this row.

A text block can be used to enter data as a single entry which would be too long as a simple string between tabs. It is started with 'T{' and closed with 'T}'. The latter must start a line, probably followed by other data columns (separated with tabs).

To change the data format within a table, use the **.T&** command (at the start of a line). It is followed by format and data lines (but no global options) similar to the **.TS** request.

## Interaction with Eqn

***tbl** (1)* should always be called before ***[eqn](https://linux.die.net/man/1/eqn)** (1)* ( ***[groff](https://linux.die.net/man/1/groff)** (1)* automatically takes care of the correct order of preprocessors).

## GNU Tbl Enhancements

There is no limit on the number of columns in a table, nor any limit on the number of text blocks. All the lines of a table are considered in deciding column widths, not just the first 200. Table continuation ( **.T&** ) lines are not restricted to the first 200 lines.

Numeric and alphabetic items may appear in the same column.

Numeric and alphabetic items may span horizontally.

**tbl** uses register, string, macro and diversion names beginning with the digit~ **3** . When using **tbl** you should avoid using any names beginning with a~ **3** .

## Bugs

You should use **.TS H** / **.TH** in conjunction with a supporting macro package for *all* multi-page boxed tables. If there is no header that you wish to appear at the top of each page of the table, place the **.TH** line immediately after the format section. Do not enclose a multi-page table within keep/release macros, or divert it in any other way.

A text block within a table must be able to fit on one page.

The **bp** request cannot be used to force a page-break in a multi-page table. Instead, define **BP** as follows

- **.**
- **.ie '\\n(.z'' .bp \\$1**  
  **.el \!.BP \\$1**  
  **..**

and use **BP** instead of **bp** .

Using \a directly in a table to get leaders will not work. This is correct behaviour: \a is an **uninterpreted** leader. To get leaders use a real leader, either by using a control A or like this:

**.\..\.**

## Reference

Lesk, M.E.: "TBL -- A Program to Format Tables". For copyright reasons it cannot be included in the groff distribution, but copies can be found with a title search on the World Wide Web.

## See Also

***[groff](https://linux.die.net/man/1/groff)** (1)* , ***[troff](https://linux.die.net/man/1/troff)** (1)*
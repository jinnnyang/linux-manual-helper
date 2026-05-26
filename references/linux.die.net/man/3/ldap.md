---
title: ldap(3) - Linux man page
source: "https://linux.die.net/man/3/ldap"
---

# ldap(3) - Linux man page

## Name

ldap - OpenLDAP Lightweight Directory Access Protocol API

## Library

OpenLDAP LDAP (libldap, -lldap)

## Synopsis

```
#include <ldap.h>
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNOR2F4WWFLczVRREZabUc3Z0VkX1ljcEVRGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARLfEArQEGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3QxdjA5YjIwUy1GVFNnY1dTTVF5SEp2YU5YOGdjTVdfaEIxcmdDWU5hSF82dmNRUl9KcEVadjVuSmF6Q1dMQ0t6N19OWHVWUlRzMHg2c3pWOHUzdmlGR2ZwQ0ZncmF6VGFUZWdPOEExcDlWS2NlSFU1M0VJZDYyM3FLMDdhQlRUekZXTHpZSTRtSlVFR2tUT3U0Ql9CQjhGR2ZSZkE3N09Hbmh6QnIxOGZ0aTV1dHpHMktuZ2I4X0g3OEhqVEI4VWgybTZGdm9mYWJmVW5VTGJtbGFRWEtybVlXUnQtRElhaVd4M3VmMVlRMHZ6MGd4Ukx0dGNMUEhTRENYUTRMQk0tR3RHUmZQUndvQmZSaWN3d1IwZWpXcXdZYTJmeFh0VVZlRWk0UXZCb19TSGd4eWE0RTJnTVBuNWdWR1JUWmY4TGpEUlJLRHM2WDdvQ25pVUdIWUtqaVg1ZFk3Zm1DbEtWVC1KUG5FLS1zQ1ZBU0VMbHdCdl9ua29XQTIzbW95c2h5bExxazYzWFZpMUl1SVhjMVBOS3RfS2huMjAyZ2xtSmtIQ3Fyc0VsbnZtRndOdEFvam42TG9BdkJGaWRWd3RHSWpVR3lNcW9scF93UzJZT29XZmc3NzllYm9pRFozNzFaUm5nWGZkUzJxVUhFMVRCZktHYlRnMHQtLURXa29xdjB0YzZJX2daZFhZaXpxVDJsNmFnZkRGLWFJZ01kbDFoOWJscV9nRDcwWG03NVVkS050dkxvY01NRjBjSDl5ZU5CU3d1WGdyVmFUbUdMQUNiNVh3STFpd2RjRDJpd3lkd2lvbXc2THRwY3EtU0hDSVZ4ZXlDOUlfdGpiNk4tTEhLRG9Vd1lMZW8wdldVamN1Tm96QWt1XzZCTVR4SlFYV2d3cXJUQ2VuZFUtQ3ZtVGZYTkp0dGQ1MF9FUlg4NzF5NzN6ZVg2blhfVzVMLXhyRHpERjYwOTZQa0w0eUpJVHhvQlR3T3I0N3E0eGZhTmtyaUlLSTJza3NzU1k3dkhwc3lzQm5YeEpDQUhjVURIbHlGTGw3OTJSVGxwaUxRdmFOQ0JOdlBxRDQ0ZWhPREFrYkhBLWFZZUZTUG5NeVdOYnVsMldGZW43aWFBcEd6ZzEyNmt4R3FqeG5WRTRtNy0wQmRNaUZDd1l1UHF5UmNjYUVvTkhMeEJzVy1VajZETzdjcWFENkRwLXdLRWhMLXNqdmlkblJReVlaX2huOExqOHZpV0VRV2VyWEFRZlFlbThjQlo2TGxiNWpPZWJhSER6SUpYMXFOUnQ4NklIdGhGc0E0YXFBZUx4eG1hdjVLSmV2dzQ2UDF0TzdQRTNXcEI5Q18tdnRfcmJaa2kycm9oalpLSm5QaGNaQlhPRlJ3ZFpjRjVnYy1oMHY4RDRxZkZlMGRNaEtkYTdTLW5FNW0xTmVGMmxvTHlFOEotMUU5d1Q5Qm1EczRoTmZ3ZC1OX0RjS19hUDhQcDZPaUgwN1N6Z1ZzQ1Joa2tqY3ctQ0xidDhOM293VEtQTy0wN3M2VlE3T1IwMVVjOGlVQzJnWklydzhTS25PTzQ0cWppWVkxbk9iRWpKT0tIc0VGZTF3dTRzdlRJbEF6ZUxTR1FCeC1wQVlQSTRKeFpIc3B5MUdtMUlCV2hONExicS1rcEhMdk52NlMtMWJkOVJyRlFodjUzZkxrdVh3ZnBQU2tidmstMlJDSERzdUdoUFMxRTZJYjBuSmRUandDZVVEYWlkb0lxcjBBRlB0Y3cyWnJaQ3lzRmt3cXBoVWxTQ0hVckJkeWE0Qkt1WGg3SWVRYkJXc0lNRWZaZEtxc2RhYW9acHZfdFRjWlpGVzJnYktWZkF5YyZzYWk9QU1mbC1ZVGtTRHpOV0xWa2MyS29JdTF3cmlwVVdfLXdlc1R1X2E4MHZBcDI5Y0EyRWxmMHYxT2dycTBkb0lrSXNDbUpmVkt5eU04QWw3RkJET2liNEJvQlIzUVFBUkpaQVllRFVYaVVVaGM5UEU1M01NUF9oZHRsd0E1R1NlOW1HZ0NUWk1TOFl4RzVvYWN0UGNKM0hpbjJkWXl0MGJoVjBXMzZLNnJHa2cyS3NqT2pua0xRRVp2TUJRcnJpMHd1eG82aS1ib1hMMmVONjhYRy1YY3Fxb0I2Zm5FLXN5M0xILUhNb1g3X3pZcDQ3U1VURzJtVF92MmdyWFNpbHFVME1kMWlkSENMX2NDRy01aVU4ZmEzS1ZhR09WaW9oeVM4QXBFRXVMdnJteVdmOVZQbDB5LXRUb1NjSklfZmhrMEFLNm4tUVg0cm9zeFY3aGE3M3NNRFlyazRJSEZ1THcmc2lnPUNnMEFyS0pTekZQSEJHVnU0TVFCRUFFJmNpZD1DQVFTMFFFQUJhdWdmWmxPR2RLSFhneUdPYWdSbWU5dkpmekhWckFFR29YS191VlBMTUNLNlYtOU1oQkhBWTlUVUpZbzVTQXdPRUgxbUxOOGRzN3haUl82azBjXzJiYWFONUtWbGxBQUIxcTdIOEZER3lRdXZhWU5sYTI4Q1dab0o5dUJ1ekYzdzBONER6LWEtT1lDMDRKVE5qQTd6YzlWNDViekhTNGZfQk5CeDFKbTFGd1NlY0VacV9DT0JUdTBHMWNzSUJqRDFEQjBCWjJ4bFFHS24ySVRLVHJMNFN5ZVNjaTJzUU5LVGFudEVlTnlHTllGaDhPOTdITjF5UDc2aW5BVHVTYk1aQjlJckZWNlFGcEVJTVVyNVI3YWNSZ0ISABoAIAEoADAEOAAaHgoaQ05HYXhZYUtzNVFERlptRzdnRWRfWWNwRVEQBQ" id="largeLogo" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIc5Dy8ICapGJDZmNur8P_Y-miQGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByANIqgTcAU_QGvtvmBTNddLGZlwafewU4Kw13XjJn1H-XrP8znpRBWyrS1FCIcDrrXLo5oNGRBlNKnH7uMa0vf9k85zt0ftyt_KsxWc1Agb_U9UoRebyLpzdbMj0vQLRhIBrRW3_2ygjWMKvgJEPFt3tmpr8kdkeUPyHqldgBgG7ljL8zEU-DPeZConmsKlenIHZcYvR3wxkBj2FupcHAH7Qv12AwRdgeDTmPO4b0Qh2WRfZ3sOvRApM6sBa24lNzE9EIFon62Y8ETFHREGbsLjG0GMFzkljcRXI8afPTYSn2NPABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9_MSGirOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjlocWGirOUAxWZhu4BHf2HKRHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE&num=1&cid=CAQS0QEABaugfZlOGdKHXgyGOagRme9vJfzHVrAEGoXK_uVPLMCK6V-9MhBHAY9TUJYo5SAwOEH1mLN8ds7xZR_6k0c_2baaN5KVllAAB1q7H8FDGyQuvaYNla28CWZoJ9uBuzF3w0N4Dz-a-OYC04JTNjA7zc9V45bzHS4f_BNBx1Jm1FwSecEZq_COBTu0G1csIBjD1DB0BZ2xlQGKn2ITKTrL4SyeSci2sQNKTantEeNyGNYFh8O97HN1yP76inATuSbMZB9IrFV6QFpEIMUr5R7acRgB&sig=AOD64_1hChvLyXAHNdcJrjTmRq98Hbvwrw&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE)[OpenClaw  
一键部署，  
开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIc5Dy8ICapGJDZmNur8P_Y-miQGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByANIqgTcAU_QGvtvmBTNddLGZlwafewU4Kw13XjJn1H-XrP8znpRBWyrS1FCIcDrrXLo5oNGRBlNKnH7uMa0vf9k85zt0ftyt_KsxWc1Agb_U9UoRebyLpzdbMj0vQLRhIBrRW3_2ygjWMKvgJEPFt3tmpr8kdkeUPyHqldgBgG7ljL8zEU-DPeZConmsKlenIHZcYvR3wxkBj2FupcHAH7Qv12AwRdgeDTmPO4b0Qh2WRfZ3sOvRApM6sBa24lNzE9EIFon62Y8ETFHREGbsLjG0GMFzkljcRXI8afPTYSn2NPABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9_MSGirOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjlocWGirOUAxWZhu4BHf2HKRHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE&num=1&cid=CAQS0QEABaugfZlOGdKHXgyGOagRme9vJfzHVrAEGoXK_uVPLMCK6V-9MhBHAY9TUJYo5SAwOEH1mLN8ds7xZR_6k0c_2baaN5KVllAAB1q7H8FDGyQuvaYNla28CWZoJ9uBuzF3w0N4Dz-a-OYC04JTNjA7zc9V45bzHS4f_BNBx1Jm1FwSecEZq_COBTu0G1csIBjD1DB0BZ2xlQGKn2ITKTrL4SyeSci2sQNKTantEeNyGNYFh8O97HN1yP76inATuSbMZB9IrFV6QFpEIMUr5R7acRgB&sig=AOD64_1hChvLyXAHNdcJrjTmRq98Hbvwrw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIc5Dy8ICapGJDZmNur8P_Y-miQGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByANIqgTcAU_QGvtvmBTNddLGZlwafewU4Kw13XjJn1H-XrP8znpRBWyrS1FCIcDrrXLo5oNGRBlNKnH7uMa0vf9k85zt0ftyt_KsxWc1Agb_U9UoRebyLpzdbMj0vQLRhIBrRW3_2ygjWMKvgJEPFt3tmpr8kdkeUPyHqldgBgG7ljL8zEU-DPeZConmsKlenIHZcYvR3wxkBj2FupcHAH7Qv12AwRdgeDTmPO4b0Qh2WRfZ3sOvRApM6sBa24lNzE9EIFon62Y8ETFHREGbsLjG0GMFzkljcRXI8afPTYSn2NPABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9_MSGirOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjlocWGirOUAxWZhu4BHf2HKRHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE&num=1&cid=CAQS0QEABaugfZlOGdKHXgyGOagRme9vJfzHVrAEGoXK_uVPLMCK6V-9MhBHAY9TUJYo5SAwOEH1mLN8ds7xZR_6k0c_2baaN5KVllAAB1q7H8FDGyQuvaYNla28CWZoJ9uBuzF3w0N4Dz-a-OYC04JTNjA7zc9V45bzHS4f_BNBx1Jm1FwSecEZq_COBTu0G1csIBjD1DB0BZ2xlQGKn2ITKTrL4SyeSci2sQNKTantEeNyGNYFh8O97HN1yP76inATuSbMZB9IrFV6QFpEIMUr5R7acRgB&sig=AOD64_1hChvLyXAHNdcJrjTmRq98Hbvwrw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIc5Dy8ICapGJDZmNur8P_Y-miQGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByANIqgTcAU_QGvtvmBTNddLGZlwafewU4Kw13XjJn1H-XrP8znpRBWyrS1FCIcDrrXLo5oNGRBlNKnH7uMa0vf9k85zt0ftyt_KsxWc1Agb_U9UoRebyLpzdbMj0vQLRhIBrRW3_2ygjWMKvgJEPFt3tmpr8kdkeUPyHqldgBgG7ljL8zEU-DPeZConmsKlenIHZcYvR3wxkBj2FupcHAH7Qv12AwRdgeDTmPO4b0Qh2WRfZ3sOvRApM6sBa24lNzE9EIFon62Y8ETFHREGbsLjG0GMFzkljcRXI8afPTYSn2NPABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9_MSGirOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjlocWGirOUAxWZhu4BHf2HKRHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE&num=1&cid=CAQS0QEABaugfZlOGdKHXgyGOagRme9vJfzHVrAEGoXK_uVPLMCK6V-9MhBHAY9TUJYo5SAwOEH1mLN8ds7xZR_6k0c_2baaN5KVllAAB1q7H8FDGyQuvaYNla28CWZoJ9uBuzF3w0N4Dz-a-OYC04JTNjA7zc9V45bzHS4f_BNBx1Jm1FwSecEZq_COBTu0G1csIBjD1DB0BZ2xlQGKn2ITKTrL4SyeSci2sQNKTantEeNyGNYFh8O97HN1yP76inATuSbMZB9IrFV6QFpEIMUr5R7acRgB&sig=AOD64_1hChvLyXAHNdcJrjTmRq98Hbvwrw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE)[天翼云-安全隔离版  
OpenClaw部署服务,低至8.8  
元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIc5Dy8ICapGJDZmNur8P_Y-miQGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByANIqgTcAU_QGvtvmBTNddLGZlwafewU4Kw13XjJn1H-XrP8znpRBWyrS1FCIcDrrXLo5oNGRBlNKnH7uMa0vf9k85zt0ftyt_KsxWc1Agb_U9UoRebyLpzdbMj0vQLRhIBrRW3_2ygjWMKvgJEPFt3tmpr8kdkeUPyHqldgBgG7ljL8zEU-DPeZConmsKlenIHZcYvR3wxkBj2FupcHAH7Qv12AwRdgeDTmPO4b0Qh2WRfZ3sOvRApM6sBa24lNzE9EIFon62Y8ETFHREGbsLjG0GMFzkljcRXI8afPTYSn2NPABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli9_MSGirOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjlocWGirOUAxWZhu4BHf2HKRHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE&num=1&cid=CAQS0QEABaugfZlOGdKHXgyGOagRme9vJfzHVrAEGoXK_uVPLMCK6V-9MhBHAY9TUJYo5SAwOEH1mLN8ds7xZR_6k0c_2baaN5KVllAAB1q7H8FDGyQuvaYNla28CWZoJ9uBuzF3w0N4Dz-a-OYC04JTNjA7zc9V45bzHS4f_BNBx1Jm1FwSecEZq_COBTu0G1csIBjD1DB0BZ2xlQGKn2ITKTrL4SyeSci2sQNKTantEeNyGNYFh8O97HN1yP76inATuSbMZB9IrFV6QFpEIMUr5R7acRgB&sig=AOD64_1hChvLyXAHNdcJrjTmRq98Hbvwrw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI0ZrFhoqzlAMVmYbuAR39hykREAEYASAAEgIayvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVhh53D_m8pr7ypgrr6b2yGO2JtS3kwRW9pOaHsx8n-1VhoxEyC59ZmYu1OOta4l2GfkT9l6Iw_-WBaz2VXv7tYZU9WielAJjIuo73fq9QKRfgCFj-8Pe3WDfuc95MH98o29G5yW6aghy9_gzqYM0YVJ-iuoJ6X1qtMMzacrsMI1g5KYe_FjD5G4gjYVXM_vRvdOkaV1cRJpTrfmvBtJDf2VNyX_XSvQktTdgnv8n8SQU91N8a1-R_C8Q_-uFRHiygkrRqkCWOU_5ZCTj-Gc8iSNBiK4LFemGhk_TQPLSA1vqUIOoZhzjK-5q-7LKfY4GUSNkw0J-eAA2oMTDQGK9L5vuQS4lxGINNh38k2-PQ177aYD9hygHq2Gt5HMsk9f8KsZJgjEMlGF3fr8mxdzdrQT-UOjMbK-UQGproHvIwg6PZXNkbrVR7p6jrVpb3Rxp3E-4OkyApCG9yyeY6E6f4o-Hy4Hl9dl4JhHcHsSbkgeQr08hqa2PJgiys-YPZYN1-thFnhA8bNm-WU3lLGXu-UYzfZmB7kkO6jV37YVFSMWxkF07tg6ykaryOJmY3Ojpupdy4_nZN9xsB5GV5cAH6KP0zgCoyvuBh8rfLqLWwVg8nZIZY_e95GzOUd5BaqRq0AsuyUaBOloRCB70dh_CL815vZl9SjTw0FfpXms3qVgcWT_ftufNHCen_3uUjNM4vJ5lVWOXvkjZN72LvKRDJhRG69mxT74603bciDQjfg8z2xwanDeTEn8ARNZJxbdbDwfZqCN_y_7c5ZUSytw0a6wkbmzWVqDhILV36UvoMF0jf7V9Uu0bso8CDgmSbD8KqFYEYgtd35hxRZ2_3ZYETr2PCjSmwXis_Ha6UCJMR1sObjRqTC4htz9pxpQZoK33J0EXw5kndPO6O-D3iA4IDXEe65ZGFYsvD1u2jKAkAi-CsSfMEthEayzLZeBaSh6Fs4WTdtnTrUR7qvAzB56aeSSOqTaGiPQVGhd2zgkhhsI0VJWQZOUs1eyzjsuOcRrPu68-t8CyFzMQTR8P1RJG9uEwKQR-1ocVmXERyQVS1BplWlk_0nZrOEdA3TxpiV5rexS7uPXLAm9fxikU1MWIMAryHvMmRzDi6hoARsaA1583CTeTVye0uMxqm0IGJlU1J6TJ01lEUOfjMP7oeAo5L4DTECDMJaPScRxOMPCWeaIfScClqKLJRFaT4ZFnsJ-aIWZ1F2VxaJ74oBk1odL8pyxK78XGcV9cwOPVbp2lgjk95ndgQ3B3D-yLtX0gQnHoccy6bkf8gSKk2pG_CKy4RiaipXw1SUjV7_ZWQpAH48qVP9pJc6TvniHkbVrzHkMeJqtezeD5BS-GciRiyF10TMGxoVqyok707E5BfJ9c_7CqbfHScM71Y1RN_w8sjq0pBMh8wMO-vgia_idIkkRejmfImdSi6GTRnbz1MsNNjcObks2AZ9ZG-Xku-VgKljQFAD3kYD0vZuRiLaJ1acMf0CDrtcglxHh9eVNKC5Z9U6UgOz_2sG-6cCtyIReGUJ63TFF8Ic6OM6gu_V4ckB9fnOYSiGmXt6zJb1lxwvjzEAcndAZxeydpt_srXnjRhdrHFA0zSZbdD6B1Lh437UTstpgM3-84Yl9-jUXEydfadd7ZEaa-7vneOpiUxC85S__qd5ba_XPg06_Y73jg-fHp0jPnFbO4qHgDeZ75WiehmfJ3cohPXSsqFxT2p-0Rp3LmeEkni7uwn6AYu3R-8UiOPL47RrwtsK2fa7INJqHScvopl6IhKRSXY6B5nAneMcXWqkPIcdW-qJJtOS8CwfGsBWiNc9vuK1gcjsvN4UC9VtGWxvtwKNloz3H3R52a4jeKwp2_QisLSF31Y-qOAD7ZOoYS8qQyNf-378d2mm4fIJQ-xKqp-e6Fo1HaCwqpu-A6XJD-8uTZPOwZSWP7iRpqawRe9nQAQLcovKn9cx0oJVdCW-pUKL5rQaZaRga1ar7ZlJsQY03txU4sp7usOuJEQ7jxJgy6mpGtVBNsipT2WzsOFYFDY_2DpYXJQT7-H686B6UMD0Vjh-RsaB4o8y3P70oxIH1hnbgNH7ZNcS0XhtCoffQmS5ZDiFueyAr4ptCtlPeNRETXlmvIjR9ZD66DPPWtM-rA0uR7urxmpovx2_44bVjBjuFfOtglaiDjKSSMAhoM8aCHKHi5DzETO92RT52ihmnWHTDL8R80lDTlwksAu2RCq7UO8_GNOo_WOMVa2wO8ojzx7qJRGyFNCtCTLCcwln27ZW1GxGxy2FrWLG4t9Y7DXuw7AUiIO08N-gYU5wLrhg1dXtFUREKDump18UvYX1ObeF_hMsqHGLARERifsIY_EKoNzgQ7c0UJSn35S3rd63rfiGBIBCbjOJvm-LH2hBwU0QW4tOUvfppwh3&opi=122715837)

The Lightweight Directory Access Protocol (LDAP) (RFC 4510) provides access to X.500 directory services. These services may be stand-alone or part of a distributed directory service. This client API supports LDAP over TCP (RFC 4511), LDAP over TLS/SSL, and LDAP over IPC (UNIX domain sockets). This API supports SASL (RFC 4513) and Start TLS (RFC 4513) as well as a number of protocol extensions. This API is loosely based upon IETF/LDAPEXT C LDAP API draft specification, a (orphaned) work in progress.

The OpenLDAP Software package includes a stand-alone server in **[slapd](https://linux.die.net/man/8/slapd)** (8), various LDAP clients, and an LDAP client library used to provide programmatic access to the LDAP protocol. This man page gives an overview of the LDAP library routines.

Both synchronous and asynchronous APIs are provided. Also included are various routines to parse the results returned from these routines. These routines are found in the -lldap library.

The basic interaction is as follows. A session handle is created using **[ldap_initialize](https://linux.die.net/man/3/ldap_initialize)** (3) and set the protocol version to 3 by calling **[ldap_set_option](https://linux.die.net/man/3/ldap_set_option)** (3). The underlying session is established first operation is issued. This would generally be a Start TLS or Bind operation, or a Search operation to read attributes of the Root DSE. A Start TLS operation is performed by calling **[ldap_start_tls_s](https://linux.die.net/man/3/ldap_start_tls_s)** (3). A LDAP bind operation is performed by calling **[ldap_sasl_bind](https://linux.die.net/man/3/ldap_sasl_bind)** (3) or one of its friends. A Search operation is performed by calling **[ldap_search_ext_s](https://linux.die.net/man/3/ldap_search_ext_s)** (3) or one of its friends.

Subsequently, additional operations are performed by calling one of the synchronous or asynchronous routines (e.g., **[ldap_compare_ext_s](https://linux.die.net/man/3/ldap_compare_ext_s)** (3) or **[ldap_compare_ext](https://linux.die.net/man/3/ldap_compare_ext)** (3) followed by **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3)). Results returned from these routines are interpreted by calling the LDAP parsing routines such as **[ldap_parse_result](https://linux.die.net/man/3/ldap_parse_result)** (3). The LDAP association and underlying connection is terminated by calling **[ldap_unbind_ext](https://linux.die.net/man/3/ldap_unbind_ext)** (3). Errors can be interpreted by calling **[ldap_err2string](https://linux.die.net/man/3/ldap_err2string)** (3).

## LDAP versions

This library supports version 3 of the Lightweight Directory Access Protocol (LDAPv3) as defined in RFC 4510. It also supports a variant of version 2 of LDAP as defined by U-Mich LDAP and, to some degree, RFC 1777. Version 2 (all variants) are considered obsolete. Version 3 should be used instead.

For backwards compatibility reasons, the library defaults to version 2. Hence, all new applications (and all actively maintained applications) should use **[ldap_set_option](https://linux.die.net/man/3/ldap_set_option)** (3) to select version 3. The library manual pages assume version 3 has been selected.

## INPUT and OUTPUT PARAMETERS

All character string input/output is expected to be/is UTF-8 encoded Unicode (version 3.2).

Distinguished names (DN) (and relative distinguished names (RDN) to be passed to the LDAP routines should conform to RFC 4514 UTF-8 string representation.

Search filters to be passed to the search routines are to be constructed by hand and should conform to RFC 4515 UTF-8 string representation.

LDAP URLs to be passed to routines are expected to conform to RFC 4516 format. The **[ldap_url](https://linux.die.net/man/3/ldap_url)** (3) routines can be used to work with LDAP URLs.

LDAP controls to be passed to routines can be manipulated using the **[ldap_controls](https://linux.die.net/man/3/ldap_controls)** (3) routines.

## Displaying Results

Results obtained from the search routines can be output by hand, by calling **[ldap_first_entry](https://linux.die.net/man/3/ldap_first_entry)** (3) and **[ldap_next_entry](https://linux.die.net/man/3/ldap_next_entry)** (3) to step through the entries returned, **[ldap_first_attribute](https://linux.die.net/man/3/ldap_first_attribute)** (3) and **[ldap_next_attribute](https://linux.die.net/man/3/ldap_next_attribute)** (3) to step through an entry's attributes, and **[ldap_get_values](https://linux.die.net/man/3/ldap_get_values)** (3) to retrieve a given attribute's values. Attribute values may or may not be displayable.

## Utility Routines

Also provided are various utility routines. The **[ldap_sort](https://linux.die.net/man/3/ldap_sort)** (3) routines are used to sort the entries and values returned via the ldap search routines.

## Deprecated Interfaces

A number of interfaces are now considered deprecated. For instance, **[ldap_add](https://linux.die.net/man/3/ldap_add)** (3) is deprecated in favor of **[ldap_add_ext](https://linux.die.net/man/3/ldap_add_ext)** (3). Deprecated interfaces generally remain in the library. The macro LDAP_DEPRECATED can be defined to a non-zero value (e.g., -DLDAP_DEPRECATED=1) when compiling program designed to use deprecated interfaces. It is recommended that developers writing new programs, or updating old programs, avoid use of deprecated interfaces. Over time, it is expected that documentation (and, eventually, support) for deprecated interfaces to be eliminated.

## Ber Library

Also included in the distribution is a set of lightweight Basic Encoding Rules routines. These routines are used by the LDAP library routines to encode and decode LDAP protocol elements using the (slightly simplified) Basic Encoding Rules defined by LDAP. They are not normally used directly by an LDAP application program except in the handling of controls and extended operations. The routines provide a printf and scanf-like interface, as well as lower-level access. These routines are discussed in **[lber-decode](https://linux.die.net/man/3/lber-decode)** (3), **[lber-encode](https://linux.die.net/man/3/lber-encode)** (3), **[lber-memory](https://linux.die.net/man/3/lber-memory)** (3), and **[lber-types](https://linux.die.net/man/3/lber-types)** (3).

## Index

**[ldap_initialize](https://linux.die.net/man/3/ldap_initialize)** (3)

initialize the LDAP library without opening a connection to a server

**[ldap_result](https://linux.die.net/man/3/ldap_result)** (3)

wait for the result from an asynchronous operation
**[ldap_abandon_ext](https://linux.die.net/man/3/ldap_abandon_ext)** (3)

abandon (abort) an asynchronous operation

**[ldap_add_ext](https://linux.die.net/man/3/ldap_add_ext)** (3)

asynchronously add an entry

**[ldap_add_ext_s](https://linux.die.net/man/3/ldap_add_ext_s)** (3)

synchronously add an entry

**[ldap_sasl_bind](https://linux.die.net/man/3/ldap_sasl_bind)** (3)

asynchronously bind to the directory

**[ldap_sasl_bind_s](https://linux.die.net/man/3/ldap_sasl_bind_s)** (3)

synchronously bind to the directory

**[ldap_unbind_ext](https://linux.die.net/man/3/ldap_unbind_ext)** (3)

synchronously unbind from the LDAP server and close the connection
**[ldap_unbind](https://linux.die.net/man/3/ldap_unbind)** (3) and **[ldap_unbind_s](https://linux.die.net/man/3/ldap_unbind_s)** (3) are

equivalent to **[ldap_unbind_ext](https://linux.die.net/man/3/ldap_unbind_ext)** (3)

**[ldap_memfree](https://linux.die.net/man/3/ldap_memfree)** (3)

dispose of memory allocated by LDAP routines.

**[ldap_compare_ext](https://linux.die.net/man/3/ldap_compare_ext)** (3)

asynchronously compare to a directory entry
**[ldap_compare_ext_s](https://linux.die.net/man/3/ldap_compare_ext_s)** (3)

synchronously compare to a directory entry

: 
  **[ldap_delete_ext](https://linux.die.net/man/3/ldap_delete_ext)** (3)
  
  asynchronously delete an entry

**[ldap_delete_ext_s](https://linux.die.net/man/3/ldap_delete_ext_s)** (3)

synchronously delete an entry

**[ld_errno](https://linux.die.net/man/3/ld_errno)** (3)

LDAP error indication

**[ldap_errlist](https://linux.die.net/man/3/ldap_errlist)** (3)

list of LDAP errors and their meanings

**[ldap_err2string](https://linux.die.net/man/3/ldap_err2string)** (3)

convert LDAP error indication to a string
**[ldap_extended_operation](https://linux.die.net/man/3/ldap_extended_operation)** (3)

asynchronously perform an arbitrary extended operation

**[ldap_extended_operation_s](https://linux.die.net/man/3/ldap_extended_operation_s)** (3)

synchronously perform an arbitrary extended operation

**[ldap_first_attribute](https://linux.die.net/man/3/ldap_first_attribute)** (3)

return first attribute name in an entry

**[ldap_next_attribute](https://linux.die.net/man/3/ldap_next_attribute)** (3)

return next attribute name in an entry

**[ldap_first_entry](https://linux.die.net/man/3/ldap_first_entry)** (3)

return first entry in a chain of search results

**[ldap_next_entry](https://linux.die.net/man/3/ldap_next_entry)** (3)

return next entry in a chain of search results
**[ldap_count_entries](https://linux.die.net/man/3/ldap_count_entries)** (3)

return number of entries in a search result

**[ldap_get_dn](https://linux.die.net/man/3/ldap_get_dn)** (3)

extract the DN from an entry
**[ldap_get_values_len](https://linux.die.net/man/3/ldap_get_values_len)** (3)

return an attribute's values with lengths

**[ldap_value_free_len](https://linux.die.net/man/3/ldap_value_free_len)** (3)

free memory allocated by **[ldap_get_values_len](https://linux.die.net/man/3/ldap_get_values_len)** (3)

**[ldap_count_values_len](https://linux.die.net/man/3/ldap_count_values_len)** (3)

return number of values

: 
  **[ldap_modify_ext](https://linux.die.net/man/3/ldap_modify_ext)** (3)
  
  asynchronously modify an entry

**[ldap_modify_ext_s](https://linux.die.net/man/3/ldap_modify_ext_s)** (3)

synchronously modify an entry

**[ldap_mods_free](https://linux.die.net/man/3/ldap_mods_free)** (3)

free array of pointers to mod structures used by **[ldap_modify_ext](https://linux.die.net/man/3/ldap_modify_ext)** (3)

**[ldap_rename](https://linux.die.net/man/3/ldap_rename)** (3)

asynchronously rename an entry

**[ldap_rename_s](https://linux.die.net/man/3/ldap_rename_s)** (3)

synchronously rename an entry

**[ldap_msgfree](https://linux.die.net/man/3/ldap_msgfree)** (3)

free results allocated by **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3)

**[ldap_msgtype](https://linux.die.net/man/3/ldap_msgtype)** (3)

return the message type of a message from **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3)

**[ldap_msgid](https://linux.die.net/man/3/ldap_msgid)** (3)

return the message id of a message from **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3)

**[ldap_search_ext](https://linux.die.net/man/3/ldap_search_ext)** (3)

asynchronously search the directory
**[ldap_search_ext_s](https://linux.die.net/man/3/ldap_search_ext_s)** (3)

synchronously search the directory

**[ldap_is_ldap_url](https://linux.die.net/man/3/ldap_is_ldap_url)** (3)

check a URL string to see if it is an LDAP URL

**[ldap_url_parse](https://linux.die.net/man/3/ldap_url_parse)** (3)

break up an LDAP URL string into its components
**[ldap_sort_entries](https://linux.die.net/man/3/ldap_sort_entries)** (3)

sort a list of search results

: 
  **[ldap_sort_values](https://linux.die.net/man/3/ldap_sort_values)** (3)
  
  sort a list of attribute values

**[ldap_sort_strcasecmp](https://linux.die.net/man/3/ldap_sort_strcasecmp)** (3)

case insensitive string comparison

## See Also

**[ldap.conf](https://linux.die.net/man/5/ldap.conf)** (5), **[slapd](https://linux.die.net/man/8/slapd)** (8), **draft-ietf-ldapext-ldap-c-api-xx.txt** <[http://www.ietf.org](http://www.ietf.org)>

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

These API manual pages are loosely based upon descriptions provided in the IETF/LDAPEXT C LDAP API Internet Draft, a (orphaned) work in progress.

## Referenced By

**[ldap2zone](https://linux.die.net/man/1/ldap2zone)** (1), **[ldap_first_message](https://linux.die.net/man/3/ldap_first_message)** (3), **[ldap_first_reference](https://linux.die.net/man/3/ldap_first_reference)** (3), **[ldap_kerberos_bind_s](https://linux.die.net/man/3/ldap_kerberos_bind_s)** (3), **[ldap_modrdn_s](https://linux.die.net/man/3/ldap_modrdn_s)** (3), **[ldap_parse_reference](https://linux.die.net/man/3/ldap_parse_reference)** (3), **[ldap_sync](https://linux.die.net/man/3/ldap_sync)** (3), **[ldap_syntax_free](https://linux.die.net/man/3/ldap_syntax_free)** (3), **[ldapcompare](https://linux.die.net/man/1/ldapcompare)** (1), **[ldapdelete](https://linux.die.net/man/1/ldapdelete)** (1), **[ldapmodify](https://linux.die.net/man/1/ldapmodify)** (1), **[ldapmodrdn](https://linux.die.net/man/1/ldapmodrdn)** (1), **[ldapsearch](https://linux.die.net/man/1/ldapsearch)** (1), **[ldapurl](https://linux.die.net/man/1/ldapurl)** (1), **[ldapwhoami](https://linux.die.net/man/1/ldapwhoami)** (1), **[ldif](https://linux.die.net/man/5/ldif)** (5), **[slapacl](https://linux.die.net/man/8/slapacl)** (8), **[slapadd](https://linux.die.net/man/8/slapadd)** (8), **[slapauth](https://linux.die.net/man/8/slapauth)** (8), **[slapcat](https://linux.die.net/man/8/slapcat)** (8), **[slapd-config](https://linux.die.net/man/5/slapd-config)** (5), **[slapd-ldap](https://linux.die.net/man/5/slapd-ldap)** (5), **[slapd-monitor](https://linux.die.net/man/5/slapd-monitor)** (5), **[slapd.backends](https://linux.die.net/man/5/slapd.backends)** (5), **[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5), **[slapd.overlays](https://linux.die.net/man/5/slapd.overlays)** (5), **[slapd.replog](https://linux.die.net/man/5/slapd.replog)** (5), **[slapdn](https://linux.die.net/man/8/slapdn)** (8), **[slapindex](https://linux.die.net/man/8/slapindex)** (8), **[slapo-lastmod](https://linux.die.net/man/5/slapo-lastmod)** (5), **[slapo-ppolicy](https://linux.die.net/man/5/slapo-ppolicy)** (5), **[slapschema](https://linux.die.net/man/8/slapschema)** (8), **[slaptest](https://linux.die.net/man/8/slaptest)** (8), **[slurpd](https://linux.die.net/man/8/slurpd)** (8), **[zone2ldap](https://linux.die.net/man/1/zone2ldap)** (1)
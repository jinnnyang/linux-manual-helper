---
title: pam_cracklib(8) - Linux man page
source: "https://linux.die.net/man/8/pam_cracklib"
---

# pam_cracklib(8) - Linux man page

## Name

pam_cracklib - PAM module to check the password against dictionary words

## Synopsis

**pam_cracklib.so** [ *...* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNKQ1FsT2JOdFpRREZXc01SQWdkeFNza3NnGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES9BAK5RBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2LWVkR2ZFS2ltLWZxeDRHM01JRS1vU2l3LVJKTFpZSDlDRWM5MUlVRjZ4WTkzR3A4dU8wWUlBMGpNWmhfQlhhR1lrMU1IX0psWTRNZWtQbE1hSEk1bHkzMThUOWhIVHJnNjFCQ0k1c3luUVlTaXZiSGtDdTJhZWk1N0NkdDBjQTZMcWU4bUVZZU9ZVUhMRFhWZ0RiQW0zZ1UzV2ZxamxJbVJMOWZDWFhmMkg3ZjZVSmdhb1N0YWF4bjJIUWdwX25ObW4tRHdhdUxaRFVQTk9HQXBGZ1F2aWpGYTNSN21KMzBNVUJCRms4ckhmOXAzc0N4cE5Ua2JWUnNlRU8tUUpNaS1BRFY4NWNHckJKSnRnaHBHUHRsM1VpcnhFQm4tVzd1azlOdDdQZ3RuVVNHM0NkY2RkdnNCb2ZxakFQeE9McmhKeVUxR0tYYVVPZEJ5dGV0NmN1alBwVnlpS3JIYTN6eXZsZXh0WDRCSzk5cHllTGQ2dm1Rb2YzSVNxU2Q1S0VyMG8tU2hOdFI5RThhc0g0U0lkcnM3bGpiT0dEOEJKM0lqdXh3Y3BxMHR2cDhEd19UTUkxNFZCa1lYbkZtaFRlYVpfUjVid2lHWUF6TkhrR0EwVjNHTGZqV1FUeTRXUEhjd2ExeE1BaHR1eFoxcVhRazhhWE16SWZEeC1RV3ZOQVJUb09kY09fTWFhZkZBTE42TUE3N2VKRTg2UkpOc3dGLVJjV09ab2s5TkdZV3BYRUtFcEh5Y0dNMldqV1RNX2VNZy1VLXpITXAtRFk5N2NiR2x5N3Zod1RiaE9OcW5WMkNSYWtPa1VDbVJCcFd0eEV2WFZBZ2lic2txZUN0dnJ1NGg3QXVsdDd2a2FpOTNFazJEU3hxanFtcGd6bnlpSWZzZERnREtDemN5aHN0UmkzUTFlbjkxR3N0d3ZydS1XendoLV9pR3lqQUljX2xHMWdybXROeDlXM2pnTnp1ZWxTaWNRRElsLUllcjV4V2Vzckd5cmtXTGoxbElxd3k2dVJQUHREY0VUYmlmSFdqeVZkZGFiQzVSSUFFaFRxSW5ZTUVSc0tvNUFlVC1remRoc2tQUGw3bDdGbzJOSENQUVQxSkRzSWNKNVlWajBPQUtVZHc5ZGF3VXVKNzd4NWlBQWlnWUJyN213eVpqTDFERU5NLVJmVERsbjFmclFtWWpPQUhzNlZ5aHh0d1hsc2lyOV9iQXp1Y0t2WjF6VFhCSUZtQV9lVENYd3NhRzU2TVFuUzJCbUJOYTVycFhmS2NuUVRBMUNtaWR5U3p4SEJ4YkJsNXc5Q3E0dlVtcm1MakZ5Y2hpOUs2WU1TdDlibnF5elBjZzgydEVJTWVhRnRJc3BxcTg1TFNSMU0zOVpvOXdKOHUyV0FqRXRNNHQtOERIZHhJTHpfT0EtbTg4UUtNM0VMU25WbE96bExZODc2WjZ2WFc0THVXSnhZdTlfSHI4c2NudURqM0N5MHBHaDlVUUdMVnBPT3VCVTIxdWNtejJvSlNXeXdkeFFEb3dTeU5YZExWNFdGRnREMXRfRU16bXlWRHRHQzVfalVoQ2xINks0U04wR3RBd1k2TmRJbGRjV2t4Yi1WS2lyZl82cjFkOURkNGFla1pDcjNKd2pzRW94Q2VXdjJldWl3SGo1QmxXRTFHQzBIOFhKSEI3Mmg5amUzc1ZFSklCWFlsaGdnekZTVXZSd2FyWjZmZVQ5aGI2MS03dXV6aXRpYnFLV3pPcEtOcXNKdzYyTTA0RkFOOXdLc0RRYVMzcHJWM0p0ZVJxVVU2WUtxSnFSQzVvUUdCODR6bmRqRmlSckFIMG9vN1R4LTdMbnZKdzhRanZnd0lwX1ZIcnNubDcwZDlsVHRXOFBXaEkmc2FpPUFNZmwtWVFwRmZpbXl5ZXdhRU5YWkU0V2xyQTRtR0djVlBrZGp5MDhpMEZOYi0ySnAxb3ZXV3hyTGlLNEZmMXluR0c2WkdtXzRWNDB2d3V4SXdvUHlzbkY0dGp4ZWlsOWNkUTJCYkI5dnJXR0NGeUI1cGsyNjlsZ1A4b2Uwemx3Y1NDQ3lKMWtraHB0cWVLMnp1Sjc4RDJMd092d3B3amx6c29mdjhYRWFWSHRPNHVTQzh3OWNQS2ZkOEJYMVBhZnVISU1tcTdObURIMUd1TmJaenhYdnlyRDNqRWhNUWJFVUN3X19YSUdQNk05ck1McDJ2TGxuSUNhRko5SXY3bERfcVdma0JqSUNsUzlxTl9YQ0tpaU1lemx1dFdQWTFHQ2pWNi1TUFBOYW82WEl4dG0wbHkwckdyeURBLUNfRzZndm5xZlFiRm9kR0tuTXFsMEt1aUJKOVVMRGZCRUNnJnNpZz1DZzBBcktKU3pPN3hMajBqbmRfTEVBRSZjaWQ9Q0FRUzBRRUFCYXVnZlVUNThIdDJPeVNsaXd3OFlnaWVpc1kzampQa25HNG9NWjFzcmticE1nTEhDVm9JOXlPdTBYc3dpVUlNMGZveDQ2ekFXdHpRbFhIRnNYUk9mVEhtMThJSXBzUjZtOEwwMUFJYWxHLXotZTByX1FYSVV5MWprQXJFdFZFWEdITjFJTjFJVndTY3hQNGdiZ2R5YWJERUR2Y1Itc0lHakI1OFltbVQ0RUJsRGQ2MzFrWS1JTVpXc3B3cnFXeEhUTzZVcEZtMTJPRU5aUXZ3aDRMVGVHUHJtLVdtS3M0U1N1eWdLVG15bWxuTG9CQ3owUXdRNWxzQnk5NjJKYWdLUE5Ta3k5cVBPTXhzNklyNXNzdThWQmdCEgAaACABKAAwBDgAGh4KGkNKQ1FsT2JOdFpRREZXc01SQWdkeFNza3NnEAU" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square191" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgUGsRBYEapDeF-uYkPIPxdeQkQue4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTiAU_Qixpow6gFw0eJ5Gw6-rpAXWhXbqNGZL7ti-_pFGvv9GpO33vcImuIZgN_yD8u5dbH2dkpIdIJ8Om2biBxNaZbr9bG24PWEnD7wf2bRaWFC2tZ39UMq99DB8Otx8gofXnYOfZhnqbEcRrzGNg3Xf0qVSBWhKAAIGIru3tieQF2mxrdgWxYMQyOnX0_jHU2Gyy7H9K7PJU7M0Jl1QBlgemdWdbYH4QtrrMdo9IHAwCSHD633187dUkvcVh-HxPa14Akg2xDosU0iJfcPRa9pbiyTivb77J1hLD6anFnY3TUghfABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliU-5PmzbWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiwlJTmzbWUAxVrDEQIHcUrJLLwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE&num=1&cid=CAQS0QEABaugfUT58Ht2OySliww8YgieisY3jjPknG4oMZ1srkbpMgLHCVoI9yOu0XswiUIM0fox46zAWtzQlXHFsXROfTHm18IIpsR6m8L01AIalG-z-e0r_QXIUy1jkArEtVEXGHN1IN1IVwScxP4gbgdyabDEDvcR-sIGjB58YmmT4EBlDd631kY-IMZWspwrqWxHTO6UpFm12OENZQvwh4LTeGPrm-WmKs4SSuygKTmymlnLoBCz0QwQ5lsBy962JagKPNSky9qPOMxs6Ir5ssu8VBgB&sig=AOD64_3u13FF-7-MTitaHpqaAYn7skRQKw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgUGsRBYEapDeF-uYkPIPxdeQkQue4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTiAU_Qixpow6gFw0eJ5Gw6-rpAXWhXbqNGZL7ti-_pFGvv9GpO33vcImuIZgN_yD8u5dbH2dkpIdIJ8Om2biBxNaZbr9bG24PWEnD7wf2bRaWFC2tZ39UMq99DB8Otx8gofXnYOfZhnqbEcRrzGNg3Xf0qVSBWhKAAIGIru3tieQF2mxrdgWxYMQyOnX0_jHU2Gyy7H9K7PJU7M0Jl1QBlgemdWdbYH4QtrrMdo9IHAwCSHD633187dUkvcVh-HxPa14Akg2xDosU0iJfcPRa9pbiyTivb77J1hLD6anFnY3TUghfABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliU-5PmzbWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiwlJTmzbWUAxVrDEQIHcUrJLLwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE&num=1&cid=CAQS0QEABaugfUT58Ht2OySliww8YgieisY3jjPknG4oMZ1srkbpMgLHCVoI9yOu0XswiUIM0fox46zAWtzQlXHFsXROfTHm18IIpsR6m8L01AIalG-z-e0r_QXIUy1jkArEtVEXGHN1IN1IVwScxP4gbgdyabDEDvcR-sIGjB58YmmT4EBlDd631kY-IMZWspwrqWxHTO6UpFm12OENZQvwh4LTeGPrm-WmKs4SSuygKTmymlnLoBCz0QwQ5lsBy962JagKPNSky9qPOMxs6Ir5ssu8VBgB&sig=AOD64_3u13FF-7-MTitaHpqaAYn7skRQKw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgUGsRBYEapDeF-uYkPIPxdeQkQue4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTiAU_Qixpow6gFw0eJ5Gw6-rpAXWhXbqNGZL7ti-_pFGvv9GpO33vcImuIZgN_yD8u5dbH2dkpIdIJ8Om2biBxNaZbr9bG24PWEnD7wf2bRaWFC2tZ39UMq99DB8Otx8gofXnYOfZhnqbEcRrzGNg3Xf0qVSBWhKAAIGIru3tieQF2mxrdgWxYMQyOnX0_jHU2Gyy7H9K7PJU7M0Jl1QBlgemdWdbYH4QtrrMdo9IHAwCSHD633187dUkvcVh-HxPa14Akg2xDosU0iJfcPRa9pbiyTivb77J1hLD6anFnY3TUghfABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliU-5PmzbWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiwlJTmzbWUAxVrDEQIHcUrJLLwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE&num=1&cid=CAQS0QEABaugfUT58Ht2OySliww8YgieisY3jjPknG4oMZ1srkbpMgLHCVoI9yOu0XswiUIM0fox46zAWtzQlXHFsXROfTHm18IIpsR6m8L01AIalG-z-e0r_QXIUy1jkArEtVEXGHN1IN1IVwScxP4gbgdyabDEDvcR-sIGjB58YmmT4EBlDd631kY-IMZWspwrqWxHTO6UpFm12OENZQvwh4LTeGPrm-WmKs4SSuygKTmymlnLoBCz0QwQ5lsBy962JagKPNSky9qPOMxs6Ir5ssu8VBgB&sig=AOD64_3u13FF-7-MTitaHpqaAYn7skRQKw&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgUGsRBYEapDeF-uYkPIPxdeQkQue4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTiAU_Qixpow6gFw0eJ5Gw6-rpAXWhXbqNGZL7ti-_pFGvv9GpO33vcImuIZgN_yD8u5dbH2dkpIdIJ8Om2biBxNaZbr9bG24PWEnD7wf2bRaWFC2tZ39UMq99DB8Otx8gofXnYOfZhnqbEcRrzGNg3Xf0qVSBWhKAAIGIru3tieQF2mxrdgWxYMQyOnX0_jHU2Gyy7H9K7PJU7M0Jl1QBlgemdWdbYH4QtrrMdo9IHAwCSHD633187dUkvcVh-HxPa14Akg2xDosU0iJfcPRa9pbiyTivb77J1hLD6anFnY3TUghfABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliU-5PmzbWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiwlJTmzbWUAxVrDEQIHcUrJLLwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE&num=1&cid=CAQS0QEABaugfUT58Ht2OySliww8YgieisY3jjPknG4oMZ1srkbpMgLHCVoI9yOu0XswiUIM0fox46zAWtzQlXHFsXROfTHm18IIpsR6m8L01AIalG-z-e0r_QXIUy1jkArEtVEXGHN1IN1IVwScxP4gbgdyabDEDvcR-sIGjB58YmmT4EBlDd631kY-IMZWspwrqWxHTO6UpFm12OENZQvwh4LTeGPrm-WmKs4SSuygKTmymlnLoBCz0QwQ5lsBy962JagKPNSky9qPOMxs6Ir5ssu8VBgB&sig=AOD64_3u13FF-7-MTitaHpqaAYn7skRQKw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgUGsRBYEapDeF-uYkPIPxdeQkQue4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCl7qwGki_gz6oAwHIA8sEqgTiAU_Qixpow6gFw0eJ5Gw6-rpAXWhXbqNGZL7ti-_pFGvv9GpO33vcImuIZgN_yD8u5dbH2dkpIdIJ8Om2biBxNaZbr9bG24PWEnD7wf2bRaWFC2tZ39UMq99DB8Otx8gofXnYOfZhnqbEcRrzGNg3Xf0qVSBWhKAAIGIru3tieQF2mxrdgWxYMQyOnX0_jHU2Gyy7H9K7PJU7M0Jl1QBlgemdWdbYH4QtrrMdo9IHAwCSHD633187dUkvcVh-HxPa14Akg2xDosU0iJfcPRa9pbiyTivb77J1hLD6anFnY3TUghfABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliU-5PmzbWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiwlJTmzbWUAxVrDEQIHcUrJLLwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE&num=1&cid=CAQS0QEABaugfUT58Ht2OySliww8YgieisY3jjPknG4oMZ1srkbpMgLHCVoI9yOu0XswiUIM0fox46zAWtzQlXHFsXROfTHm18IIpsR6m8L01AIalG-z-e0r_QXIUy1jkArEtVEXGHN1IN1IVwScxP4gbgdyabDEDvcR-sIGjB58YmmT4EBlDd631kY-IMZWspwrqWxHTO6UpFm12OENZQvwh4LTeGPrm-WmKs4SSuygKTmymlnLoBCz0QwQ5lsBy962JagKPNSky9qPOMxs6Ir5ssu8VBgB&sig=AOD64_3u13FF-7-MTitaHpqaAYn7skRQKw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIkJCU5s21lAMVawxECB3FKySyEAEYASAAEgI6MvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUefZCsbL00POrDBvA9mdas0lpC72t6EXX6Z22c1mYZN1lMo1kgKJBwuhTPtW-nw1Kxy7vNyDa9Rodd7pQpt4FgIhAKSfBgstlLugqNZbAl8Kg3Yt2-w_JFVonB9f_8eDLCuTcEG5oDAQhLzpLN-U9fTJ3mi7vqQSDVXYjmbwI3T9c4ZaE91erB4evN7qxBa5w98fdrjEFi6L1ROfJ09egUa5v4PuIGhFB5VxvsTQVeLj1Vxah1FusMfPrINCm0LiUAK7z-ZkOKwx5Cegdmncl27yEl4kzT06A87OZMsyO6prAeJ2Say2Zndbqglc-T5BukQAqb6vOYEM4DZx665ZA72tnHKzyjIAHwZyWmNldihjDb3s_W-WvEClW8Ddo4jcRJs0sw5YVZocem7jrs6xs-kfelVUdNyK9jvyU9wKuVMRDD7wgyrySLjJMfsgMbzY4iu2C32rw9JHKLEopJvnrHk_lwCb8EyaIPyJRDHilFvrfYYkhc1Bao4HbkDGP5tnDyiTs0Nu0eE1hDJJEE9uepkDthZr--_-R8ql_J3TbwwslpUD-WWTICLGGGiqnfNwdD78XH9GTqgJXSrpUQzCcZ0jTtIqNVCpU_qu_NNspF_bk_9x9aUtek5j3y7tkJk9DXXVoYp_GfO-80WVTnmNf2rGpx4BcnNqOq6aQ-3KEXmBMON2K_P0HDniZvlP-KAU_0YD7uxveQUiR7cJOYP00sXJDC4Hao5sRP1KPK3lz7ID1AZ-jOdAjjjHECrODK6Nq5E5sJ0EKfwwj21llTsGc73wu1lqcuD4DxsSpfHH8tjqs-pSIgJqVhT4FsWK2dtpyCx4NzOrzk34kNDgD-nGnaFZJjCcqTzx604JG7yuz9Yvmp-4ljCzlmGofThi4Xuwww-aKbNwDM-205SBaUgmEzwFIuWL594I0m_7V59V3MHo46dyaQ-PS8mzPCsqqc_JqhrOWo0FFIwoTzJI-zhZ0pDwuH3TmRM9wcprAhsNWN7dDmgufGCblpT5rXTsGd8ZNbo585kSTS7QMUVS0oQ4u9SVgxzml2FSbJjtAbOuyovCbtLGJJlba9KXadhUvmYAY7E-jx6kLN3a7y0FnYem0pvPTeLbTK_KdbAWsNPUcTIpmtM9dLy-aewRBjma2NyCT0IP10x_KJ7nV__xBYfpLdqJYUWnjpD2tvfI6-9gCnWN50C-yQWirr8VIZTcsLIrlg4K12rg300K90rG5xVhcC9UzIbOMgOwab-oy-hgv1raczCn1EsaX01yp8yPog4KnrFbdAZX_B72UCvZ9__rnSQ_9ErDb9wIZ7nSlXs2iGBjJtVeBkB-K54Q5uhXnL_j8G8CFP1qpc0CfSS3r5zE_ddcfmHsK62WOcbEcCzhOyZZUsw2XonubG33uVW3iGcnVzc0EH3ySsc8ML4Z1lz0A8j9oXvWF--067RNixzXrqgwWi18D52l73m_4mVD5NSK6L9QGzJ9quOvwpdZKkYIU9qY-QIJCWCaJhWdoNuk2GRHuPqIJHx_CwThDlRerwpR7qW8V7iV0tqXG2NuxsHm79_D4PAsMKJ15U7QnT_aA-GJeIMG2auru5EOs3bftFbOcvltmkRF3805CbSM7nZyMXQ9fBp_SoGjRqzBMSI4cWqrgMehZdEMFpgr3eiCaFqo9d7R5i89A7M4z7XmPjPtxiy5824Uu03TTodfT82KSbodvBUsnboyqXRx2FrhH-FM3GFA2dCwKLbhH_eFDmOq0BGrsD8G0nn7UPQagYEZYe7Hwj-2qpkUaqzGrWaxkC0Ost1dXvJWFDv8iRmH4yu-DgVbfN8EMBoghBv4NjIlm9ktTrIXJ7ubfBsjTgPX0Nr4gW3mpaV2J_yWjijkWnA2JaEMuvR4afONRvTzq0z_thgatZCv7fYYA2vQfLKNkCFX81z_KYm2SmIAi17z62pxkGLU5ARLd5v1cli5iC2F2mzZQnl2VRprQ_8Wt-pyEsyeoxcjrCIp6nAzKOpovc3uJqEX_yC9ZedJabFMClEzPEwpAE-eV0pa44D8F1CioP3-tcx6Api8PNziEphHOx9R_4dIniOdwuR_Z_VkDzbvrastNeXt1QplByK5ZqNj9pbQqq_YcI-6HJF4I8zvItksIY7WX-9GDVmJbjbRCMoNgxHQdkcGtGP7lziVmI8VounSe6cQmtczemolVCgq6iCivJK49GdFzMWaudQD9VjWNHJ03mFPxyPCIYVwXnC1MsJbMn1Gx9Tz07UdsSpZLxkNgy2I-fCZC_SR7z6XBAd9OFbGnVyOcCutcRkMvawAMYkblnUieryU_2iOVqES7MhE4eaiNgoerdaN6fSgwMBlO9zRIWN3V3NrV65ofxl0N8geFNiojFrp9Igd6kUWJJX6xLHYgvw5WR7IahUYgLsDRzYuaYcLUKXZ8vz9zbTdWvh4CM-d7J&opi=122715837)

This module can be plugged into the *password* stack of a given application to provide some plug-in strength-checking for passwords.

The action of this module is to prompt the user for a password and check its strength against a system dictionary and a set of rules for identifying poor choices.

The first action is to prompt for a single password, check its strength and then, if it is considered strong, prompt for the password a second time (to verify that it was typed correctly on the first occasion). All being well, the password is passed on to subsequent modules to be installed as the new authentication token.

The strength checks works in the following manner: at first the **Cracklib** routine is called to check if the password is part of a dictionary; if this is not the case an additional set of strength checks is done. These checks are:

Palindrome

: Is the new password a palindrome?

Case Change Only
: Is the new password the the old one with only a change of case?

Similar
: Is the new password too much like the old one? This is primarily controlled by one argument, **difok** which is a number of character changes (inserts, removals, or replacements) between the old and new password that are enough to accept the new password. This defaults to 5 changes.

Simple
: Is the new password too small? This is controlled by 6 arguments **minlen** , **maxclassrepeat** , **dcredit** , **ucredit** , **lcredit** , and **ocredit** . See the section on the arguments for the details of how these work and there defaults.

Rotated
: Is the new password a rotated version of the old password?

Same consecutive characters
: Optional check for same consecutive characters.

Too long monotonic character sequence
: Optional check for too long monotonic character sequence.

Contains user name
: Optional check whether the password contains the user's name in some form.

This module with no arguments will work well for standard unix password encryption. With md5 encryption, passwords can be longer than 8 characters and the default settings for this module can make it hard for the user to choose a satisfactory new password. Notably, the requirement that the new password contain no more than 1/2 of the characters in the old password becomes a non-trivial constraint. For example, an old password of the form "the quick brown fox jumped over the lazy dogs" would be difficult to change... In addition, the default action is to allow passwords as small as 5 characters in length. For a md5 systems it can be a good idea to increase the required minimum size of a password. One can then allow more credit for different kinds of characters but accept that the new password may share most of these characters with the old password.

## Options

**debug**

: This option makes the module write information to **[syslog](https://linux.die.net/man/3/syslog)** (3) indicating the behavior of the module (this option does not write password information to the log file).

**authtok_type=** *XXX*
: The default action is for the module to use the following prompts when requesting passwords: "New UNIX password: " and "Retype UNIX password: ". The example word *UNIX* can be replaced with this option, by default it is empty.

**retry=** *N*
: Prompt user at most *N* times before returning with error. The default is *1* .

**difok=** *N*
: This argument will change the default of *5* for the number of character changes in the new password that differentiate it from the old password.

**minlen=** *N*
: The minimum acceptable size for the new password (plus one if credits are not disabled which is the default). In addition to the number of characters in the new password, credit (of +1 in length) is given for each different kind of character ( *other* , *upper* , *lower* and *digit* ). The default for this parameter is *9* which is good for a old style UNIX password all of the same type of character but may be too low to exploit the added security of a md5 system. Note that there is a pair of length limits in *Cracklib* itself, a "way too short" limit of 4 which is hard coded in and a defined limit (6) that will be checked without reference to **minlen** . If you want to allow passwords as short as 5 characters you should not use this module.

**dcredit=** *N*
: 
  (N >= 0) This is the maximum credit for having digits in the new password. If you have less than or *N* digits, each digit will count +1 towards meeting the current **minlen** value. The default for **dcredit** is 1 which is the recommended value for **minlen** less than 10.
  
  (N < 0) This is the minimum number of digits that must be met for a new password.

**ucredit=** *N*
: 
  (N >= 0) This is the maximum credit for having upper case letters in the new password. If you have less than or *N* upper case letters each letter will count +1 towards meeting the current **minlen** value. The default for **ucredit** is *1* which is the recommended value for **minlen** less than 10.
  
  (N < 0) This is the minimum number of upper case letters that must be met for a new password.

**lcredit=** *N*
: 
  (N >= 0) This is the maximum credit for having lower case letters in the new password. If you have less than or *N* lower case letters, each letter will count +1 towards meeting the current **minlen** value. The default for **lcredit** is 1 which is the recommended value for **minlen** less than 10.
  
  (N < 0) This is the minimum number of lower case letters that must be met for a new password.

**ocredit=** *N*
: 
  (N >= 0) This is the maximum credit for having other characters in the new password. If you have less than or *N* other characters, each character will count +1 towards meeting the current **minlen** value. The default for **ocredit** is 1 which is the recommended value for **minlen** less than 10.
  
  (N < 0) This is the minimum number of other characters that must be met for a new password.

**minclass=** *N*
: The minimum number of required classes of characters for the new password. The default number is zero. The four classes are digits, upper and lower letters and other characters. The difference to the **credit** check is that a specific class if of characters is not required. Instead *N* out of four of the classes are required.

**maxrepeat=** *N*
: Reject passwords which contain more than N same consecutive characters. The default is 0 which means that this check is disabled.

**maxsequence=** *N*
: Reject passwords which contain monotonic character sequences longer than N. The default is 0 which means that this check is disabled. Examples of such sequence are '12345' or 'fedcb'. Note that most such passwords will not pass the simplicity check unless the sequence is only a minor part of the password.

**maxclassrepeat=** *N*
: Reject passwords which contain more than N consecutive characters of the same class. The default is 0 which means that this check is disabled.

**reject_username**
: Check whether the name of the user in straight or reversed form is contained in the new password. If it is found the new password is rejected.

**gecoscheck**
: Check whether the words from the GECOS field (usualy full name of the user) longer than 3 characters in straight or reversed form are contained in the new password. If any such word is found the new password is rejected.

**enforce_for_root**
: The module will return error on failed check also if the user changing the password is root. This option is off by default which means that just the message about the failed check is printed but root can change the password anyway.

**use_authtok**
: This argument is used to *force* the module to not prompt the user for a new password but use the one provided by the previously stacked *password* module.

**dictpath=** */path/to/dict*
: Path to the cracklib dictionaries.

## Module Types Provided

Only the **password** module type is provided.

## Return Values

PAM_SUCCESS

: The new password passes all checks.

PAM_AUTHTOK_ERR
: No new password was entered, the username could not be determined or the new password fails the strength checks.

PAM_AUTHTOK_RECOVERY_ERR
: The old password was not supplied by a previous stacked module or got not requested from the user. The first error can happen if **use_authtok** is specified.

PAM_SERVICE_ERR
: A internal error occurred.

## Examples

For an example of the use of this module, we show how it may be stacked with the password component of **[pam_unix](https://linux.die.net/man/8/pam_unix)** (8)

: 
  ```
  #
  # These lines stack two password type modules. In this example the
  # user is given 3 opportunities to enter a strong password. The
  # "use_authtok" argument ensures that the pam_unix module does not
  # prompt for a password, but instead uses the one provided by
  # pam_cracklib.
  #
  passwd  password required       pam_cracklib.so retry=3
  passwd  password required       pam_unix.so use_authtok
  ```

Another example (in the /etc/pam.d/passwd format) is for the case that you want to use md5 password encryption:
: 
  ```
  #%PAM-1.0
  #
  # These lines allow a md5 systems to support passwords of at least 14
  # bytes with extra credit of 2 for digits and 2 for others the new
  # password must have at least three bytes that are not present in the
  # old password
  #
  password  required pam_cracklib.so \
                 difok=3 minlen=15 dcredit= 2 ocredit=2
  password  required pam_unix.so use_authtok nullok md5
  ```

And here is another example in case you don't want to use credits:
: 
  ```
  #%PAM-1.0
  #
  # These lines require the user to select a password with a minimum
  # length of 8 and with at least 1 digit number, 1 upper case letter,
  # and 1 other character
  #
  password  required pam_cracklib.so \
                 dcredit=-1 ucredit=-1 ocredit=-1 lcredit=0 minlen=8
  password  required pam_unix.so use_authtok nullok md5
  ```

## See Also

**[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

pam_cracklib was written by Cristian Gafton <[gafton@redhat.com](mailto:gafton@redhat.com)>
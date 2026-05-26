---
title: vci(3) - Linux man page
source: "https://linux.die.net/man/3/vci"
---

# vci(3) - Linux man page

## Name

VCI - A library for interacting with version-control systems.

## Synopsis

```
my $repository = VCI->connect(type => $type, repo => $repo);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNRGt2YkdQdHBRREZjaEdDQVFkRUI0UlB3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAESuhEKqxFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2bjF1eUsxNl9KUFZfcGJOd1BBbnpKdDlaaGQtMDRnRlQyam4yaXB3dlo5VFZ5QVE4TkNzaU95dUZDa3k3X2pXSEtTSHVqWmNDX1Zmc1JweVRhb000Y1MwZ0JRR1UyUVVNNTYyemNGbHNVY0FvbGNDbTdjVkRaTUJsd3A1OGhjVll6MUNQakNOd0h2amU4MTNYU0xMYWRsTEhFVTNQVjM5bTlWaXVWOGJSaDdDSU5VdDJ6b0tMc1UzYUtDTHJyT2JFYjNkckdaeTNuLW1rTmR6aHlyZ1hacDFIbnRQT0ZETEhJbGJHMk5yTmdRWjZQREwtYTJKd2NzVldjVWdzLXUyUGpoQTZUc1BJT3FaYzRUSHpIdzJBQW9vRy1UX1l5anVlTnRUYnFrUW9yVllBNTNaSVRZdXBDQW94VFNGVEVEZ0V2UHpyM0RRWkplUGh5MFFCaUlOajdSeEFCbXBWM1lKYzBpdkNwc1FkbHJnY0hpLVZHSmNmMW1QSlZvNEdISmJaYXE4ZmFwd1U3aXVqUHlvdDFtTUl1RTJoZmZLMko2WXVWQjJrRDFwTWhGbWRvSndaWkt0Y2FDYkI5X3dlRndOQ0VJNERfXzZ2TVp2eXVYelo0TFR1SE9sWXNXeUNMSzR5VGtSYjdTM0NPSHVVU09oNFo1OEhGR0ZKalE1dlBqUWpHQkh6WUNxRU1ZeTZZTW9RM2FkU1FXNUtWZ2FsWkNmYjdwWWsxaVA3a1FKQ09XcVJlOUs1REdiR3pQak9ONDZNQUdtS0xpdk0wTWt3MjgtbS02MDRGc1JDTmZIaXh2UVRJOXQyb1pTX0lqVnhYeldDT3NLb2ZJYzZ6UmRIMDl3QUJYc1FVdG84M0NYUVlWVktMaDVKVmFheFpGMFlFenNGX1hXaHB1Y25zZENBYTJoWUtGSnVIQlBQaDJtc3pfb3FGUnZCNEh5aTZtZnV2ZDNSYTI2S21IRUhoYWp4QTYtS0xfTk5JR0tqd3hVNldxWG9sbE1nRVYyczRMenBKanNTbjhqZHk4VTczVjk2UmptRGNKYjQ2UEdsX3ZfQ3JZN0hHMHJNUmtwUHB2RDl6c3NvUEFKQy1rQ1hPV3RKaDBTMHUySGhtb1kybFdqNWlGbnZUXzVzR2JMRXoybVRrejJVS3lrZkpnNlg2YlZCUmFpc3NXSEcyNEV0WVY3TC04dDlZS1hGM3luYjR3NENqNFJvcGh6MGFzbXUwYmhjNXhDVW91dDBWWHA3QXVnMjJNYjViOEVXZGVEb1hxZTNrVUpVWEExMkoySlJXa1RYbzFCWE4yUXJzd2JiYWxIMHZCZmsyamNiNHJ2M3VLRzdYZmdrLXFITFZzSHFNZ2w1bTk0Zzc3QkxCWm5qNlRHYlljTzVIZHNXd3BMaDZaRWtFUzVpNjFoRDJ1X3pRTVNBM2VVeDUwRWFkeGxqOEthTTd3NkRtRFVjb1FhWGRCR1RPSURKeEdDR3hUWGVKeHNHczJkY3E4WXlKLTJNUjgyMVdNRjUwU0dEMXdDQVRoR01tQ0s5WVJVdEJNZWlwY0JZM3U1a1dvSTNvWUNIdVFDU3o2UmtfeTBtUjlBTjdXMW9qMFdPbzY5YjJtZjB2V0pDYS1pVlgxSVhzN0lDQTR0M3lVNHNPdVA5S3dCdVpJOHdRX1NiYWNyQ3FPTk1GU3ZUSWJkSUY4NmhyWVYxdV93c0ZxTlpKZU9CQkxOT3V5YjhGRjlMTVYwMlZUUEt1LWxoRXBmcmVkU1VwNVIzMUUxaTI1TjRmWjdKYmVnT19DUGgxbnVGakJicVZWQ29Wb3JpV2VuejBUR1FlX1lieDYzSUw0SjJLamRjRXR3JnNhaT1BTWZsLVlTQTFBN0dXYURKc216blA2aGQ0b2NYdUNYZS1EVU4xbldVOEpSNXpDSTdtSVNLTnBUNjVFQnd0YnZVXzRsLUVhRjNUMjRZb3hBM18yVWU1cldKSm5lbjhLekd1OXVYTFFlNHpnZjh5RjZBUVV5aDB2NFd6OU81SUxNRzJzTXRyN0hJcHZQYkdDS0xsTGdxS1h2c1djX01BcDBZRElLZkxRSFltOE91cXZYVHlVYURRdDB6bXRicUhkRmxlS2dWM0Q5T2FHLVVhNlNReWhCalYxaG9fQklxUWZfUlV6NTNQWDZZR2VxbUdNcHNJM3FWTjc3MnlmaWl3aTUyeV9PbzhjTHZ5d05Rak0yWjdUZ2dZSHYxdWJfSnJDTUZFUTk4Mm5nRFNseE9wd2xwUUNxMkZab1c3X2FzdXI2SEFKcW1WVWwyV2tiWHBSVXg1NVJLbFFIRWFxN2tIMXBxNENnNERNQ2dMUHd1YjdsdmlVZ0kwbVBEYlUyMDNOOE1RZ2VTUE9mTFFxaks3QSZzaWc9Q2cwQXJLSlN6SVVJbXhQdlE0SWtFQUUmY2lkPUNBUVM5UUVBQmF1Z2ZiTG14M1E5c3VGdUN0TXhnOV9xV29EdmlsVTlEQTNzY3labmdfUUQxbzZjbzVfMDNwNHRfNkFPd19kWENKejIwTmIzVUNnMUp0bGVJVFg5QzMtVmxyeVdwUHZleUVzV09PWjlrbEtuUHd4RE9nM2tueHljdFZtRm15ODVhQTc5c2FXVmRQdzBGanJxU1Nid2dNeDBNWG00SndPV2VSeGNJWl9QT25PMFlRUDU0MGllQnAtVVgtZWFKMTVOdVQ4aWdoX0JjLVdBUDN6QmRMbnVoM1JDSEt2aFAzRi1wOHBRbFcxRENSbkpiMldYd0JlMlVKeF9xaHZZSk1mdGd5eFNOTGl4dkQtNzdnUE1WaDB4ZEhndXpmRE9JX2ltQ0lmT0xlMjVWQ1AxcUFvQVVDYWltR05TdVk1M0xOZUI3Snl6QXhnQhIAGgAgASgAMAQ4ABoeChpDTURrdmJHUHRwUURGY2hHQ0FRZEVCNFJQdxAF" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square191" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CZBifClsEasC3KMiNodAPkLzE-AOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE1QFP0LRUOd1ycjB1MpSc-WHHiUOv1eqsZg94BufR2zZTdmlgx5W5IwlFpOknydnlYMMj6dW_XBudTfIDF7TCbv24yCZ3qg1phdVKHszFCi6Gme2u48Ggbd4SlXdMfiHK_OSFJ2WAN0bFwLJygmtFQohReack1ySfvUlUDoxaqkqpe-eOEOYfOYuVkc58KL9wyHN5AGyVfaB3m-cxkSHLYlwpNV9b-hzv2HBktBsqO5epniLEE5G17wcs2WyjdRY3R8-wovy98S-lHOjw2irLwn_0EXzQCz7ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliDzb2xj7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjE672xj7aUAxXIRggEHRAeET_wDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE&num=1&cid=CAQS9QEABaugfbLmx3Q9suFuCtMxg9_qWoDvilU9DA3scyZng_QD1o6co5_03p4t_6AOw_dXCJz20Nb3UCg1JtleITX9C3-VlryWpPveyEsWOOZ9klKnPwxDOg3knxyctVmFmy85aA79saWVdPw0FjrqSSbwgMx0MXm4JwOWeRxcIZ_POnO0YQP540ieBp-UX-eaJ15NuT8igh_Bc-WAP3zBdLnuh3RCHKvhP3F-p8pQlW1DCRnJb2WXwBe2UJx_qhvYJMftgyxSNLixvD-77gPMVh0xdHguzfDOI_imCIfOLe25VCP1qAoAUCaimGNSuY53LNeB7JyzAxgB&sig=AOD64_1HBOdlrMKb8ruuA8l_x0UWf5erDQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CZBifClsEasC3KMiNodAPkLzE-AOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE1QFP0LRUOd1ycjB1MpSc-WHHiUOv1eqsZg94BufR2zZTdmlgx5W5IwlFpOknydnlYMMj6dW_XBudTfIDF7TCbv24yCZ3qg1phdVKHszFCi6Gme2u48Ggbd4SlXdMfiHK_OSFJ2WAN0bFwLJygmtFQohReack1ySfvUlUDoxaqkqpe-eOEOYfOYuVkc58KL9wyHN5AGyVfaB3m-cxkSHLYlwpNV9b-hzv2HBktBsqO5epniLEE5G17wcs2WyjdRY3R8-wovy98S-lHOjw2irLwn_0EXzQCz7ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliDzb2xj7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjE672xj7aUAxXIRggEHRAeET_wDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE&num=1&cid=CAQS9QEABaugfbLmx3Q9suFuCtMxg9_qWoDvilU9DA3scyZng_QD1o6co5_03p4t_6AOw_dXCJz20Nb3UCg1JtleITX9C3-VlryWpPveyEsWOOZ9klKnPwxDOg3knxyctVmFmy85aA79saWVdPw0FjrqSSbwgMx0MXm4JwOWeRxcIZ_POnO0YQP540ieBp-UX-eaJ15NuT8igh_Bc-WAP3zBdLnuh3RCHKvhP3F-p8pQlW1DCRnJb2WXwBe2UJx_qhvYJMftgyxSNLixvD-77gPMVh0xdHguzfDOI_imCIfOLe25VCP1qAoAUCaimGNSuY53LNeB7JyzAxgB&sig=AOD64_1HBOdlrMKb8ruuA8l_x0UWf5erDQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CZBifClsEasC3KMiNodAPkLzE-AOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE1QFP0LRUOd1ycjB1MpSc-WHHiUOv1eqsZg94BufR2zZTdmlgx5W5IwlFpOknydnlYMMj6dW_XBudTfIDF7TCbv24yCZ3qg1phdVKHszFCi6Gme2u48Ggbd4SlXdMfiHK_OSFJ2WAN0bFwLJygmtFQohReack1ySfvUlUDoxaqkqpe-eOEOYfOYuVkc58KL9wyHN5AGyVfaB3m-cxkSHLYlwpNV9b-hzv2HBktBsqO5epniLEE5G17wcs2WyjdRY3R8-wovy98S-lHOjw2irLwn_0EXzQCz7ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliDzb2xj7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjE672xj7aUAxXIRggEHRAeET_wDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE&num=1&cid=CAQS9QEABaugfbLmx3Q9suFuCtMxg9_qWoDvilU9DA3scyZng_QD1o6co5_03p4t_6AOw_dXCJz20Nb3UCg1JtleITX9C3-VlryWpPveyEsWOOZ9klKnPwxDOg3knxyctVmFmy85aA79saWVdPw0FjrqSSbwgMx0MXm4JwOWeRxcIZ_POnO0YQP540ieBp-UX-eaJ15NuT8igh_Bc-WAP3zBdLnuh3RCHKvhP3F-p8pQlW1DCRnJb2WXwBe2UJx_qhvYJMftgyxSNLixvD-77gPMVh0xdHguzfDOI_imCIfOLe25VCP1qAoAUCaimGNSuY53LNeB7JyzAxgB&sig=AOD64_1HBOdlrMKb8ruuA8l_x0UWf5erDQ&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CZBifClsEasC3KMiNodAPkLzE-AOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE1QFP0LRUOd1ycjB1MpSc-WHHiUOv1eqsZg94BufR2zZTdmlgx5W5IwlFpOknydnlYMMj6dW_XBudTfIDF7TCbv24yCZ3qg1phdVKHszFCi6Gme2u48Ggbd4SlXdMfiHK_OSFJ2WAN0bFwLJygmtFQohReack1ySfvUlUDoxaqkqpe-eOEOYfOYuVkc58KL9wyHN5AGyVfaB3m-cxkSHLYlwpNV9b-hzv2HBktBsqO5epniLEE5G17wcs2WyjdRY3R8-wovy98S-lHOjw2irLwn_0EXzQCz7ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliDzb2xj7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjE672xj7aUAxXIRggEHRAeET_wDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE&num=1&cid=CAQS9QEABaugfbLmx3Q9suFuCtMxg9_qWoDvilU9DA3scyZng_QD1o6co5_03p4t_6AOw_dXCJz20Nb3UCg1JtleITX9C3-VlryWpPveyEsWOOZ9klKnPwxDOg3knxyctVmFmy85aA79saWVdPw0FjrqSSbwgMx0MXm4JwOWeRxcIZ_POnO0YQP540ieBp-UX-eaJ15NuT8igh_Bc-WAP3zBdLnuh3RCHKvhP3F-p8pQlW1DCRnJb2WXwBe2UJx_qhvYJMftgyxSNLixvD-77gPMVh0xdHguzfDOI_imCIfOLe25VCP1qAoAUCaimGNSuY53LNeB7JyzAxgB&sig=AOD64_1HBOdlrMKb8ruuA8l_x0UWf5erDQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CZBifClsEasC3KMiNodAPkLzE-AOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE1QFP0LRUOd1ycjB1MpSc-WHHiUOv1eqsZg94BufR2zZTdmlgx5W5IwlFpOknydnlYMMj6dW_XBudTfIDF7TCbv24yCZ3qg1phdVKHszFCi6Gme2u48Ggbd4SlXdMfiHK_OSFJ2WAN0bFwLJygmtFQohReack1ySfvUlUDoxaqkqpe-eOEOYfOYuVkc58KL9wyHN5AGyVfaB3m-cxkSHLYlwpNV9b-hzv2HBktBsqO5epniLEE5G17wcs2WyjdRY3R8-wovy98S-lHOjw2irLwn_0EXzQCz7ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliDzb2xj7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjE672xj7aUAxXIRggEHRAeET_wDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE&num=1&cid=CAQS9QEABaugfbLmx3Q9suFuCtMxg9_qWoDvilU9DA3scyZng_QD1o6co5_03p4t_6AOw_dXCJz20Nb3UCg1JtleITX9C3-VlryWpPveyEsWOOZ9klKnPwxDOg3knxyctVmFmy85aA79saWVdPw0FjrqSSbwgMx0MXm4JwOWeRxcIZ_POnO0YQP540ieBp-UX-eaJ15NuT8igh_Bc-WAP3zBdLnuh3RCHKvhP3F-p8pQlW1DCRnJb2WXwBe2UJx_qhvYJMftgyxSNLixvD-77gPMVh0xdHguzfDOI_imCIfOLe25VCP1qAoAUCaimGNSuY53LNeB7JyzAxgB&sig=AOD64_1HBOdlrMKb8ruuA8l_x0UWf5erDQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwOS9sY-2lAMVyEYIBB0QHhE_EAEYASAAEgLmUvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUcFeX5S-szl2RswFhfu0OOHXMv2Awkv8sMTzRdvEZgloJYkEQipFB1Iyjkw4Y2eAztWdltFJnAv9S0ynHQ3eI7y363VFWkNxqExe0EZfE3EgY0llJ_aTeqYsHW5ZmBTe01PcQbDG-3-PCtZLBIzsoTwsP5lSeiK4j8wQk9n9Fy1D38NgmqNaiFc6NYasZCkqt6OrmYZ4vYFb2pUcqD2it9e3ewFV0n75rntdYsJRtTyY0-jqfge0Ky0dOw6nkkl0Gz-3J-T5ea3I-CpvNE2d9-CORtqjSNGIhKFCyWEOMdfLTEe4dIBxxWaEvzSEoJabY7aTq58KQpbryjrN9wqRz6CoYCiC03OwYaVK_5KyHVdYiZAzhl3qUfia9I4wq7U4TicSzno7jdyZS0XiUFp8E3Pq9mQ1R008ejj19Z9nnjMuOLe2plk2llhkH9_bximrViZ_K4crIIR6A4l3sxoGmI6N2UJkS2RImnM9XDeghn24YLKNe7EuOMp0sWUfAC9nhgqm78fJ8smjLXa4AJZvkAOjLxHKJf6ONfJFI5zo7Zr7_08LGOApWgKS4rrjtEziJUI4T4LTMii6sMJj8YWxTanKxuDpOwUlGUSGKHhPSB9R5YXQhZW7ruRQb8Lw_m2mhW7L6QZlUDkFtS-LeMz60TeUBWm-x5Q-qctENV0t65s26KkuBb_8D8PrDqroHuvkh2ZumG8B6QRYmm3JxXVBlw3zU1Mhh6g19v9LPTXllRUTvj36n9NShRyOWMG67UKJVA9VsNA7NlI9WWs4WXwETp2Gzw6dPE8MS1i7_BrEgw3Wrl0QmLJtMJ8WZH8mpof7GMxi1zfPueRXNyK2ym-dpW81z8cH6QG5K0ATe6AtBgSaPyFMryvssnjz-fufFQK4rrwAtJxaFZBOBFfMjre6wIYUZ8qKynVKkMDGPEaYZRFd6hQKsIo4J3_CdPS072TmjZlBi2Sv_JCyWYhQxqteAoJRiZ_fPSnlzRWqJ-2oT24Yxb7FgO4dEwboZmZVkbnt-p1DnPZSefR-J1maoups6Pw7VBwJrPLw3Z8qXoDa0vF5DFq4N1dd7sC84bEY6LovjBUwsFDiB2_0M9LYA5aziA9RHtmjD9_e7eGfGyTy8w_Yj6SisGETyBUXqsvnh1o9fyjG6yC8b0IVxbkm5P9b5o1khwAgIu-sSiS6tswTAR3HhH1qxz_2TFU6aRM9zm8RI6oWXB0W4P4Hp-3_wXgj3Un2FaKXGz1I5orBcYeNGkeraIrm1GbmqIXmqNkUnNSwPZFa6yb-94sDIl783NoyGPObHHlh7QiUYS0DIZQFJhrW-0JgME8agXcj5ZdX1TSj1dbK0mRX0IEGSgblQ42yBDxxCILWNwS3QT5NVPT4803_GQSXsAl7xCSC3G499keXIuInfE5px1XtY2OikZfyPM0ziIuqW2GxCC27dEYRNXuV9-z0yMhFzaYsVsmGcu-6VjQtPuNSpms55JaeG0dM9fp07ovDbhUyBxXQtPCLrkuHD-Nx2HcsNSaLLFE7HhqpLeqkm_reF0_4OJYdSKT73EG7rTyGabJdirkWg3rmgrUJvmKZDxBa5FeXHLL94KQnDoLEZlhaiPOu5S6bDr_zXZsUDnKCFIN5c6s8fABS7nCBJDDnPAm02IyhL7SYQ9Iw5YIIMlI6QFb_xg3fZmj75xX5kp-zxx2uNFr_vgusZA0uoJiz82M0fmtXbY2QLH63VAJK6BdXjZkCspcqHE59wOrM3IOshXNI7oDxnokyNFbb6a5jTE5INEtcKNY18nYBpLfW1CY69-r1fR2sQmcEq4zwzmc9NMX1ePRyryQiM5rc0AYBsN2WNklubA3iqgbHcsN4VvmZvNUL0cJEwOhkqr20mjSTr9Ku9G7H-gFnk6yO0jMmhLJt4cqhIKKZNlrQPw_2Q3S3_5wKT1VTKtCBy6fxZGAd9tusYkJeAx_bF-JU40nv-fy_AKjuUTUD3LSbyNCfJSInUFVxReIIOXtii_qTnHaTLDXv6cDmq5Rrrg1GTklDialO8JJwELTmGe-BmWcauc-kTOPa3oYXYU25rgN8XWgy_tZSnoTVljMxO-54cFZ0jgYFL1W4Tgx2trCm1PaefT-nsRu8rZe06cVdVF0nJOsTnFiR17hKbXaRYM8f-L9WVw7fuXN84azfaeybctOrNg5C3jwONGcg0_TYe_9Iwb0VUk4tE9DjSVV0mx92zNVWjL1MsDPcG1pJ0zhhzgDd0UDWU4ok-fKjg-RiTmVAEjebtBSrsSfbRkS4SAxRGbhekYmaTVhw3u5QQ41c6fNdahGk64akRLL6G4ZAuFcOifbNVZMgcaDpUhVNa3ObSWTEjYnFeD5X8V3YIxojd7N4K7Uqw7bOFmtfuMSuduGSdCYnGNS6g91NZiWbglEsiBMc5KcARkAXr3RvhpNVoFFLSEkKVO1sCFVLYoFzsT_y8jfqwrd8Lj_4B7jVvXg&opi=122715837)

This is VCI , the generic Version Control Interface. The goal of VCI is to create a common API that can interface with all version control systems (which are sometimes also called Software Configuration Management or " SCM " systems).

The VCI home page is at <[http://vci.everythingsolved.com/](http://vci.everythingsolved.com/)>.

**New to VCI ?**

If you aren't sure where to start, you want to first look at "connect" and then at VCI::Abstract::Repository.

Basically, when using VCI , you connect to a Repository, get a Project from that Repository, and then call methods on that Project.

The general interface of VCI is described in the various VCI::Abstract modules, and those contain the documentation you should read in order to find out how VCI works.

"Drivers" for different VCSes are in modules whose names start with "VCI::VCS". For example, VCI::VCS::Cvs is the " CVS support" for VCI . You only have to read VCI::VCS::Cvs or the manual of any other driver if you want to know:

• The "connect" syntax for that driver.

• The limitations of the driver. That is, any way that it differs from how VCI is supposed to work.

• Explanations of things that might be surprising or unexpected when dealing with that particular version-control system.

• Any extensions that that driver has implemented.
**Repositories and Projects**

A server that contains your version-controlled files is considered a "repository", and is represented by VCI::Abstract::Repository.

An actual set of code that you could check out of the repository is considered a "project", and is represented by VCI::Abstract::Project.

Almost all information that VCI gives is in relation to the *project* . For example, file paths are relative to the base directory of the project, not the base directory of the entire repository.

For information on how to get a Project object from a Repository, see VCI::Abstract::Repository.

**The Structure of VCI (VCI::Abstract vs. VCI::VCS )**

The general interface of VCI classes is described in the VCI::Abstract modules, but the specific implementations for particular VCSes are in the "VCI::VCS" namespace.

For example, the methods that you use on a File in your version-control system are described in VCI::Abstract::File, but the actual specific implementation for CVS is in "VCI::Cvs::File". "VCI::Cvs::File" **must** implement all of the methods described in VCI::Abstract::File, but it also may implement extension methods whose names start with "x_".

If you are going to use "isa" on objects to check their type, you should check that they are the abstract type, not the specific type. For example, to find out if an object is a File, you would do:

```
$obj->isa('VCI::Abstract::File')
```

## Version Numbering Scheme

VCI has three-number version numbers, like this:

"MAJOR.API.MINOR"_"DEVEL"

Here's what each number means:

**MAJOR**
: 
  As long as this number is 0, major breaking changes may occur to the API all the time. When this becomes 1, the API is stable. For numbers greater than 1, it means we made a major breaking change to the API .
  
  For example, VCI 2.0.1 would have breaking changes for the user or for the drivers, compared to VCI 1.0.1. But VCI 0.1.1 and 0.2.1 could contain breaking changes between them, also, because the first number is still 0.

**API**

VCI has various features, but the drivers may not implement all of these features. So, when we add new features that drivers must implement, the "API" number gets incremented.
For example, VCI 0.0.1 doesn't have support for authenticating to repositories, but VCI 0.2.1 might support it.

Drivers will say which VCI API they support. Using a driver that doesn't support the current VCI API will throw a warning if "debug" mode is on. Using a driver that supports an API *later* than the current VCI will throw an error.
**MINOR**
: 
  This indicates a bug-fix release, with the API staying the same.
  
  This will always be 1 or higher unless this is a development release, in which case it will be 0.

**DEVEL**
: If this is an unstable development release, this number will be included. In this case, the "MINOR" number should almost always be 0.

## Class Methods

**Constructors**

"connect"
: **Description**
: 
  Returns a VCI::Abstract::Repository object based on your parameters. This is how you "start" using VCI .
  
  Note that you cannot currently connect to repositories that require authentication, as VCI has no way of dealing with usernames or passwords. So you must connect to repositories that don't require authentication, or to which you have already authenticated. Future versions of VCI will support authentication.
: **Parameters**
: "repo" **(Required)**
: 
  This is a string representing the repository you want to connect to, in the exact same format that you'd pass to the command-line interface to your VCS . For example, for CVS this would be the contents of "CVSROOT".
  
  The documentation of individual drivers will explain what the format required for this field is.
  
  **Taint Mode** : VCI will throw an error if this is tainted, because drivers use this string to do various operations (such as filesystem operations) that could be unsafe with untrusted data. If VCI didn't throw the error, you'd instead get some weird error from some internal part of VCI or one of the modules it uses, so it's better to just throw it right here.
: "type" **(Required)**
: What VCI driver you want to use. For example, to use CVS (VCI::VCS::Cvs) you'd say "Cvs" for this parameter. It is case-sensitive, and must be the name of an installed module in the "VCI::VCS" namespace.
: "debug"
: 
  If you'd like VCI to print out a lot of information about what it's doing to "STDERR", set this to 1. Different drivers will print out different information.
  
  Some drivers will print out more information if you set "debug" to higher values than 1.
  
  (Note: This is an IntBool.)

"missing_requirements"
: 
  Some drivers have requirements beyond just Perl modules, in order to work. Calling this method will tell you if those requirements are installed. You would call this method like:
  
  ```
  use VCI::VCS::Cvs;
  my @need = VCI::VCS::Cvs->missing_requirements;
  ```
  
  Returns an array (not an arrayref) of strings representing items that still need to be installed in order for this driver to function. If the array is empty, then all non-Perl requirements for this driver are already installed and available.

"new"
: 
  This has the same parameters as "connect", but actually returns a "VCI" object, not a VCI::Abstract::Repository.
  
  You'll generally want use "connect" instead of this.

**Other**
"api_version"
: 
  This is for drivers, to indicate what API version they implement.
  
  Returns a hashref with two items:
  
  "major" - The major version number of the VCI API that this driver implements.
  
  "api" - The api version number of the VCI API that this driver implements.
  
  For more information about what these numbers mean, see " VERSION NUMBERING SCHEME ".

## Methods

**Accessors**

All of the fields that "connect" takes can also be accessed with methods named after them. In addition to the fields that you pass in to new, there are other accessors:

"repository"
: Returns the VCI::Abstract::Repository that this VCI is connected to. Generally you don't want to use this, and you just want to use "connect".

## How To Get Vci

VCI is available on CPAN , which is the recommended way to get it: <[http://search.cpan.org/dist/VCI/](http://search.cpan.org/dist/VCI/)>

VCI is also available from its source repository. You can get the latest development version by doing:

```
bzr co http://bzr.everythingsolved.com/vci/trunk
```

Note that if you check out code from the trunk repository, it may be unstable or completely broken.

You can get the latest stable version by doing:

```
bzr co http://bzr.everythingsolved.com/vci/stable
```

You have to do "perl Makefile.PL" and "make manifest" on any checked-out code before you can install it.

## Performance

VCI strives to perform well. It will never perform faster than the VCS being used, however. Also, on very large projects (tens of thousands of files or tens of thousands of commits) some operations may be slow (such as asking for the History of an entire Project). However, for most uses and for the majority of projects, VCI should be fast enough.

Using local repositories is always faster than using remote repositories, usually by orders of magnitude.

VCI uses Moose extensively, so installing the latest version of Moose often helps improve the performance of VCI .

If the performance of VCI is too slow for your project, please let the author know using one of the mechanisms described in " SUPPORT ". Without knowing exactly what sort of things are slow in real-world use, it's impossible to know what to optimize.

## Support

The author of VCI is available via IRC , on irc.mozilla.org, in #mozwebtools. His IRC name is "mkanat".

Otherwise, the best way to get support for VCI is just to email the author at "[mkanat@cpan.org](mailto:mkanat@cpan.org)".

VCI also has a home page at:

<[http://vci.everythingsolved.com/](http://vci.everythingsolved.com/)>

And there is a blog with updates about VCI at:

<[http://avatraxiom.livejournal.com/tag/vci](http://avatraxiom.livejournal.com/tag/vci)>

## Using Vci In Taint Mode

VCI strives to work properly and safely under taint mode. Unless specified otherwise in their POD , all VCS drivers work correctly under taint mode.

Various methods check their arguments for being tainted and throw an error if they are. Methods that do this have a note about **Taint Mode** in their documentation.

## GENERAL NOTES FOR VCI::VCS IMPLEMENTORS

This is information for people who want to hack on the internals of VCI or implement a driver for their VCS .

**Constructors**

VCI uses Moose, so all constructors for all objects are called "new" (although for VCI itself you'll want to use "connect"), and they all take named parameters as a hash (not a hashref). Generally users don't call constructors--we only call constructors internally.

**The POD is an API**

If the POD of the "VCI::Abstract" modules says something, **that is an API for VCI** . Unless the POD specifically *says* you can change the behavior of a method, you **must** not deviate from how the POD says the methods and accessors work.

You may add new "required" attributes to the constructors of various modules, but you must not add "required" attributes to methods other than what is already specified in the POD for that method.

**Extending VCI**

VCI provides a base set of functions that are common to all Version-Control Systems, but if your VCS can do special things, feel free to add extension methods.

So that your methods don't conflict with VCI methods, their names should start with "x_" (or "_x_" for private methods). VCI won't *enforce* that, but if you don't do it, your module could seriously break in the future if VCI implements a method with the same name as yours.

VCI promises not to have any abstract methods or accesors that start with "x_" or "_x_".

**The Design Goals of VCI**

In order of priority, the goals of VCI are:

1

Correctness

2

Ease of Driver Implementation

3

To implement as many VCS features as possible, not to only implement the common denominator of all VCSes.

4

Speed Efficiency
Memory Efficiency is a fourth consideration to be taken into account when writing drivers, but isn't considered as important as the above items.

*Correctness*

This means that drivers (and VCI ) should do exactly what the user asks, without any surprises or side-effects, and should conform fully to all required elements of the API .

If you have doubts about what is "correct", ask yourself the question, "What would be most logical for a web application that views and interacts with a repository?" That is the function that VCI was originally designed for.

*Ease of Driver Implementation*

VCI is designed to make life easy for implementors. The only things that you **must** implement are:
"_build_projects" in VCI::Abstract::Repository
"_build_history" in VCI::Abstract::Project
"_build_contents" in VCI::Abstract::Directory
"_build_revision" for VCI::Abstract::Committable objects (File and Directory), for objects that have no revision specified (meaning this is the " HEAD " revision).
"_build_time" for VCI::Abstract::Committable objects that have a revision but no time specified.
"_build_as_diff" in VCI::Abstract::Commit
"_build_content" in VCI::Abstract::File
That's basically the *minimum* you have to implement. The more you implement, the *faster* your VCI driver will be. But it will still be fully *correct* (if sometimes slow) with only the above implemented.

*Many Features, Not the Common Denominator of Features*

Many abstractions limit you to the common denominator of all the things they abstract. That is, we could say, "You can only do X with VCI if *all VCSes* can do X." But that's not the goal of VCI .

Instead, we say, " VCI allows you to do X. If the VCS can't do X, VCI will provide some reasonable default instead."

For example, not all VCSes track if a file is executable. But we provide "is_executable" in VCI::VCS::File, and it behaves sensibly when the VCS doesn't track that information.

*Efficiency*

In general, VCI strives to be efficient in terms of *speed* . Working with a version-control system can often be a slow experience, and we don't want to make that any worse than it already is.

This means that individual methods should do the least work possible to return the information that the user needs, and store it internally for later use.

For example, a file in a version control system has a first revision . If there's a fast way to just get the first revision, you should do that.

But if we've already read the whole history of a file, that has information about the first revision in it, so we should just be able to reference the history we already retrieved, instead of asking the version-control system for the first revision all over again.

**Order of Implementation**

This is just some tips to make your life easier if you're going to implement a driver for your version-control system.

First, you want to implement a method of connecting to your VCS , which means implementing VCI . Then VCI::Abstract::Repository, and then VCI::Abstract::Project.

After that you're probably going to want to implement VCI::Abstract::File and VCI::Abstract::Directory.

Then you can implement VCI::Abstract::History, and now that you have everything, you can implement VCI::Abstract::Commit.

## NOTES FOR IMPLEMENTORS OF VCI.pm

In general, you shouldn't override "connect". Also, using "before" on "connect" probably also isn't a good idea. You could use "after", but it mostly just makes sense to implement "_build_repository" and leave it at that.

If you *do* override connect, you **must** call *this* "connect" at some point in your "connect".

You **must** not add new "required" attributes to "connect".

**Optional Methods To Implement**

"_build_repository"
: Returns the VCI::Abstract::Repository object. (This is basically what "connect" returns, so this does the "heavy_lifting" for "connect".)

## See Also

VCI::Abstract::Repository

**Drivers** : VCI::VCS::Svn, VCI::VCS::Bzr, VCI::VCS::Hg, VCI::VCS::Git, and VCI::VCS::Cvs

## Todo

Eventually the drivers may be split into their own packages.

Need "user" and "pass" support for "connect".

Come up with a meaningful "branch" abstraction.

Commits need to understand "parent" and "children", for VCSes like Hg and Git that don't necessarily have a linear series of commits.

Commits need to have a "subcommits" accessor that gives minor commits that are part of this larger commit. (For example, "merge commits" in bzr or git.)

"moved" in VCI::Abstract::Commit should be a hashref that points to objects, not to strings.

## Bugs

All complex software has bugs, and VCI is probably no exception. However, VCI 's test suite has nearly 100% code coverage, and VCI currently passes all tests.

Some drivers do have limitations, see their documentation for details.

## Author

Max Kanat-Alexander <[mkanat@cpan.org](mailto:mkanat@cpan.org)>

## Copyright And License

Copyright 2007-2010 by Everything Solved, Inc.

<[http://www.everythingsolved.com](http://www.everythingsolved.com)>

This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.
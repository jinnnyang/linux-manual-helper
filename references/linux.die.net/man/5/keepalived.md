---
title: "keepalived.conf(5): config file for keepalived - Linux man page"
source: "https://linux.die.net/man/5/keepalived.conf"
---

# keepalived.conf(5) - Linux man page

## Name

/etc/keepalived/keepalived.conf - configuration file for keepalived

## Description

**keepalived.conf** is the configuration file which describes all the keepalived keywords. keywords are placed in hierachies of blocks (and subblocks), each layer being delimited by '{' and '}' pairs.

Comments start with '#' or '!' to the end of the line and can start anywhere in a line.

## Top Hierachy

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLZTdsTXF4dHBRREZVYzJSQWdkUGQ0eVRBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES1xEKyBFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzd3dzdENpdE5BZU9FSld4b3FBMUw0VldRX2RBejhSc3Q2aXJJZURvcFh2d193LTI3aGN3V2x1akJxZ0VOR0VvYXVXUktwdFZVSE1TSk5jNE5yaHJuaHNTSVZBQUs3MHBJU1hfNkZZZE1TSEM3VEYyLUw2RE5kV3dGaDRuam5mOWRfVEJLLXRmb3F5VWp6S0ZhUHd5bFYtYTBJWWVNallaVUZpTkhEYTJ5eFZmU09taW9oZEJVZHBRcHRqZ2gyTXRUenpJYmp2UTNVdHlwRFpOUXp2TE14TnItdWdJTzhqX19HRXZDeXpKZ0M5WThoRXNld2xlWXkyZTRrb1dMejFvckpDWmJLRkNOeUNrelNGRWQzcm5wbWY3N1g2cEtRZEU4bEY0UE9TZTRPTGUyMVBhMTZpWmxud1JyMXlvZGh0YU5TX210dzIxZjZ5alNKLVFOY2ZvYUlHbFdKZlFsdUhrSzZVeGNtQUh3Mk9DblYyTHF4R2JjN2RqREFrTlhCMEdrZTlhSmNjQmZ2ZFpvNl83X1ozOVl4dDRvOTF1Nzk1RzV0aG9qdmFtakhhaTYyaktQZG5oQlBrSzlFSjdSaW9CdW96SWZ6R0JBZ2RPX0Ytck05ZWRxOF9McDJKVjBvWGt0NDBVSUJvYWVDZU9aSzU4bUs4aVNiaVk2WlljVmhWTkIzcTFVSDVib19oXzJ6bHFtanZTaldxSnFfQVEtZUh0Rkc2UDU0R1l3cFljelU2amZ1Zll1RFhXRDdSRUdoN2pzMzlydWdnaGkxeXdvVHNnNUJjSEZiQ0E3aVVoTlk1VjZGalVKbS1zOEZzbTRnb1UwYVZLR2pVT0VGb0toOEY3YlRzeFBUM0hObHhTblU3NzluLTRiblNvYWdyRnRVTEhvZEpFRllXUnNQRWJSdXJNZ0oyWmNXeTNEeGplazU1TElqRFlLOW5OcVJHR1FZUE1sOFhCUU1CRFM2STdWLWpBUGVXaXo4ZzMycEM3RERZWFhWWllxV2hwWDlwS3Z3YTBKQk9MT1p4cmhqMHNXbUxmT1g5NmdOLTEtN3hFY0dDV3FVcjJvc2pweUJVR2c4OWcwVFZJS3dPX2xkd3RmV1NnaUVDbWpjcU40Sl9ma1lTSlNXOW1aMWUzSUR0UG9nc1pjS19sRjBwa1FtN0NNcmZQR0tyR2R2cDIyNzlLdFdldkNTWXhuckNYb0p5eFcwWG9vcWJPaGNBZXc5b2ZtSjV4SnZCNVhTbGRBTG1pNTBfN2hRVWtJb1F0LTVqdko2M2pLOFZLdXlFN0xRaVdVUjJLckF1SVF5ckhTSEM5T3ExQlhxMHZ6RUV1czJMWksxVDlyaHhQTDBQdWVFVVhDZnRXejVQa3BNY2JkNk5oaVhVYXJEd3JTNmFjc0s1bXEyV2I5ZWI0REZjR1NHMmNvZTVfMDNiamRpVmJhdUw4TlBkeDlPR3NPZmhpLUlsQm0yblFHNVItT2R0czZpRWJzNk84dFRRWnlad2ZYcFFWcEF3MTc4eUlzRHdnNFNoNlFLaXZnV0Yzd0JxMDJwQ2hla2NoMFE2aHVDOWhyVmN5TFEydnkxWUV6aXkwaWprWjlpOEtpZkxxaTZRRlR3LUljYkNVQkJIX0hhbjdXbEN2bkw3ZXJTaklDTWJUYlVwUVpGS2prdHpTbHI5YU9qVkdka3RxS2tVd2s5c1ZHandhckF2ZlNsZFFIOXZEOVJjNXRFZWhlNWxLNXpYdEE4ZTQ5VDl1eFUwY0pqM016cFRicFBkaDhrQmpsLU1EeTdZeWZ0ek1SZmJ4blQ2X0dkV0hscklPcW5qVk1ZQkVsa1d0T19qNkVoYzAzU09FYUhTQVZ5TnltaVl5MUp1WnUzc2NKZFFsdjRqaWpkZVEmc2FpPUFNZmwtWVFGZmd2OExqWTNxR0J4MDNOcFA4ZDBLamFuenpBVTNxQlF6ZEM5R2owNFV6WWM3a29BU3NNOW1YSmc2WlpZTVZnclhXMjNlZ2FkUFNOamZtMU85QWVDQ1RCbzVZNHpVZ05UODZIc2ladkFUT3Itc2NmSklwYmVEUDY1Yjg1T0F0UXVXS1FSNFVmY3pFZEo4UWFNOHBxNllPSDNQZTR1RlFuM1JPRExER3RfVnIzaFdNV2xYUDZWbnVYYzE1YTNkWW5fTHhoNnppZDVJY2FfZVNlUE42YXJlREs0RDNIWkhIN2xwOU1rM2hwczlVVHRJakFLRVd1T1NnYlVyS3FYWHdlVF8tTjIzM09HbzhaTk5qY015U0tKRlZBZlB2SmFZdHdodUNtZ2RLeTR0ZktLa3d3d3l3a2dVQzlrOWJWYUt1Mk94M05Nc3BOdjl3NThZYXdDbkhvSGNZdTBmUXpnSHlTc1otQkRmY1lZQW50THpvS3VSbUlRNnhYQlg2MzAwTnRzYU12TyZzaWc9Q2cwQXJLSlN6R3hvd0FoVG9Xa2tFQUUmY2lkPUNBUVM5QUVBQmF1Z2ZUaHVpbkVSbWd0bFJ4bUxLV0Vmb2toM1pyMzNIT1FXSkpsWlZWOWdCUWVlaEFwcHFpZWxFbFVpVkU5TEFRTzZBeUVvdVpvU3NfUzVDb0d1ZTJDNHFNYzl2TEFfb1NMY0ZRa2N4OFRzcTRnWGxRV0N1dzNscUNNR2VadWFpdUc2aTctSHk0Nk84QXkwZFpYQTBsakRHOExhMUFLMjEwQTNaMFNHeXBnRWc2ZHJJSTl4SndETC1GdWZRRUxzdURtaS00VHYtVlI1YnNDNHcxSFpJQ3hKbHlLT3d2RTZpV3I1Y2ZaeUwyNll1ejhLR2pPbmVfaGVKa280MjJQbGVoUUVIMjBkQW1MRkMyMWZTRTc5Yng4YXNZN214RnV5U3BQU3hxeEoyZV9wUGtUTWNDRU8weGhpNnRVVWlGN0ZpaUlzR0FFEgAaACABKAAwBDgAGh4KGkNLZTdsTXF4dHBRREZVYzJSQWdkUGQ0eVRBEAU" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFpSG5X4Eaue0DcfskPIPvbzL4QSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE6wFP0LUsToU-eFx-ybS1lkUi4SE14LPsJtZe_Swhz1kEEnksdIxnHIcA2gSkI_wCQJVKiAkXZCz3q3k8rucAfDADYWd0poXxdEARNuQGK0staLixibNAj6PJHkLy2YL3STtsMm4S-Ih4_tOW2NN7kBkL_EbzJAoCxo7vb1eASUXJrQzmWK0J9F5qkoG9IR9qfbKWuwOlHZvfxBGWpyU5Ujuefm1eeicPQ7KUzgce-JXTFRgTTCam4ZqRi-vTttR1S_c5msgmntVSehVOm5hcdin95D4FYszpDSOS29p5NfIaUlRF5JsHMUle-T61wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0puUyrG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI6cGUyrG2lAMVRzZECB093jJM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE&num=1&cid=CAQS9AEABaugfThuinERmgtlRxmLKWEfokh3Zr33HOQWJJlZVV9gBQeehAppqielElUiVE9LAQO6AyEouZoSs_S5CoGue2C4qMc9vLA_oSLcFQkcx8Tsq4gXlQWCuw3lqCMGeZuaiuG6i7-Hy46O8Ay0dZXA0ljDG8La1AK210A3Z0SGypgEg6drII9xJwDL-FufQELsuDmi-4Tv-VR5bsC4w1HZICxJlyKOwvE6iWr5cfZyL26Yuz8KGjOne_heJko422PlehQEH20dAmLFC21fSE79bx8asY7mxFuySpPSxqxJ2e_pPkTMcCEO0xhi6tUUiF7FiiIsGAE&sig=AOD64_2P2SMO6eGV5dqNqdXpCyqYUbKtYw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFpSG5X4Eaue0DcfskPIPvbzL4QSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE6wFP0LUsToU-eFx-ybS1lkUi4SE14LPsJtZe_Swhz1kEEnksdIxnHIcA2gSkI_wCQJVKiAkXZCz3q3k8rucAfDADYWd0poXxdEARNuQGK0staLixibNAj6PJHkLy2YL3STtsMm4S-Ih4_tOW2NN7kBkL_EbzJAoCxo7vb1eASUXJrQzmWK0J9F5qkoG9IR9qfbKWuwOlHZvfxBGWpyU5Ujuefm1eeicPQ7KUzgce-JXTFRgTTCam4ZqRi-vTttR1S_c5msgmntVSehVOm5hcdin95D4FYszpDSOS29p5NfIaUlRF5JsHMUle-T61wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0puUyrG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI6cGUyrG2lAMVRzZECB093jJM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE&num=1&cid=CAQS9AEABaugfThuinERmgtlRxmLKWEfokh3Zr33HOQWJJlZVV9gBQeehAppqielElUiVE9LAQO6AyEouZoSs_S5CoGue2C4qMc9vLA_oSLcFQkcx8Tsq4gXlQWCuw3lqCMGeZuaiuG6i7-Hy46O8Ay0dZXA0ljDG8La1AK210A3Z0SGypgEg6drII9xJwDL-FufQELsuDmi-4Tv-VR5bsC4w1HZICxJlyKOwvE6iWr5cfZyL26Yuz8KGjOne_heJko422PlehQEH20dAmLFC21fSE79bx8asY7mxFuySpPSxqxJ2e_pPkTMcCEO0xhi6tUUiF7FiiIsGAE&sig=AOD64_2P2SMO6eGV5dqNqdXpCyqYUbKtYw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFpSG5X4Eaue0DcfskPIPvbzL4QSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE6wFP0LUsToU-eFx-ybS1lkUi4SE14LPsJtZe_Swhz1kEEnksdIxnHIcA2gSkI_wCQJVKiAkXZCz3q3k8rucAfDADYWd0poXxdEARNuQGK0staLixibNAj6PJHkLy2YL3STtsMm4S-Ih4_tOW2NN7kBkL_EbzJAoCxo7vb1eASUXJrQzmWK0J9F5qkoG9IR9qfbKWuwOlHZvfxBGWpyU5Ujuefm1eeicPQ7KUzgce-JXTFRgTTCam4ZqRi-vTttR1S_c5msgmntVSehVOm5hcdin95D4FYszpDSOS29p5NfIaUlRF5JsHMUle-T61wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0puUyrG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI6cGUyrG2lAMVRzZECB093jJM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE&num=1&cid=CAQS9AEABaugfThuinERmgtlRxmLKWEfokh3Zr33HOQWJJlZVV9gBQeehAppqielElUiVE9LAQO6AyEouZoSs_S5CoGue2C4qMc9vLA_oSLcFQkcx8Tsq4gXlQWCuw3lqCMGeZuaiuG6i7-Hy46O8Ay0dZXA0ljDG8La1AK210A3Z0SGypgEg6drII9xJwDL-FufQELsuDmi-4Tv-VR5bsC4w1HZICxJlyKOwvE6iWr5cfZyL26Yuz8KGjOne_heJko422PlehQEH20dAmLFC21fSE79bx8asY7mxFuySpPSxqxJ2e_pPkTMcCEO0xhi6tUUiF7FiiIsGAE&sig=AOD64_2P2SMO6eGV5dqNqdXpCyqYUbKtYw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFpSG5X4Eaue0DcfskPIPvbzL4QSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE6wFP0LUsToU-eFx-ybS1lkUi4SE14LPsJtZe_Swhz1kEEnksdIxnHIcA2gSkI_wCQJVKiAkXZCz3q3k8rucAfDADYWd0poXxdEARNuQGK0staLixibNAj6PJHkLy2YL3STtsMm4S-Ih4_tOW2NN7kBkL_EbzJAoCxo7vb1eASUXJrQzmWK0J9F5qkoG9IR9qfbKWuwOlHZvfxBGWpyU5Ujuefm1eeicPQ7KUzgce-JXTFRgTTCam4ZqRi-vTttR1S_c5msgmntVSehVOm5hcdin95D4FYszpDSOS29p5NfIaUlRF5JsHMUle-T61wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0puUyrG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI6cGUyrG2lAMVRzZECB093jJM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE&num=1&cid=CAQS9AEABaugfThuinERmgtlRxmLKWEfokh3Zr33HOQWJJlZVV9gBQeehAppqielElUiVE9LAQO6AyEouZoSs_S5CoGue2C4qMc9vLA_oSLcFQkcx8Tsq4gXlQWCuw3lqCMGeZuaiuG6i7-Hy46O8Ay0dZXA0ljDG8La1AK210A3Z0SGypgEg6drII9xJwDL-FufQELsuDmi-4Tv-VR5bsC4w1HZICxJlyKOwvE6iWr5cfZyL26Yuz8KGjOne_heJko422PlehQEH20dAmLFC21fSE79bx8asY7mxFuySpPSxqxJ2e_pPkTMcCEO0xhi6tUUiF7FiiIsGAE&sig=AOD64_2P2SMO6eGV5dqNqdXpCyqYUbKtYw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFpSG5X4Eaue0DcfskPIPvbzL4QSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE6wFP0LUsToU-eFx-ybS1lkUi4SE14LPsJtZe_Swhz1kEEnksdIxnHIcA2gSkI_wCQJVKiAkXZCz3q3k8rucAfDADYWd0poXxdEARNuQGK0staLixibNAj6PJHkLy2YL3STtsMm4S-Ih4_tOW2NN7kBkL_EbzJAoCxo7vb1eASUXJrQzmWK0J9F5qkoG9IR9qfbKWuwOlHZvfxBGWpyU5Ujuefm1eeicPQ7KUzgce-JXTFRgTTCam4ZqRi-vTttR1S_c5msgmntVSehVOm5hcdin95D4FYszpDSOS29p5NfIaUlRF5JsHMUle-T61wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0puUyrG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI6cGUyrG2lAMVRzZECB093jJM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE&num=1&cid=CAQS9AEABaugfThuinERmgtlRxmLKWEfokh3Zr33HOQWJJlZVV9gBQeehAppqielElUiVE9LAQO6AyEouZoSs_S5CoGue2C4qMc9vLA_oSLcFQkcx8Tsq4gXlQWCuw3lqCMGeZuaiuG6i7-Hy46O8Ay0dZXA0ljDG8La1AK210A3Z0SGypgEg6drII9xJwDL-FufQELsuDmi-4Tv-VR5bsC4w1HZICxJlyKOwvE6iWr5cfZyL26Yuz8KGjOne_heJko422PlehQEH20dAmLFC21fSE79bx8asY7mxFuySpPSxqxJ2e_pPkTMcCEO0xhi6tUUiF7FiiIsGAE&sig=AOD64_2P2SMO6eGV5dqNqdXpCyqYUbKtYw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFpSG5X4Eaue0DcfskPIPvbzL4QSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE6wFP0LUsToU-eFx-ybS1lkUi4SE14LPsJtZe_Swhz1kEEnksdIxnHIcA2gSkI_wCQJVKiAkXZCz3q3k8rucAfDADYWd0poXxdEARNuQGK0staLixibNAj6PJHkLy2YL3STtsMm4S-Ih4_tOW2NN7kBkL_EbzJAoCxo7vb1eASUXJrQzmWK0J9F5qkoG9IR9qfbKWuwOlHZvfxBGWpyU5Ujuefm1eeicPQ7KUzgce-JXTFRgTTCam4ZqRi-vTttR1S_c5msgmntVSehVOm5hcdin95D4FYszpDSOS29p5NfIaUlRF5JsHMUle-T61wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0puUyrG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI6cGUyrG2lAMVRzZECB093jJM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE&num=1&cid=CAQS9AEABaugfThuinERmgtlRxmLKWEfokh3Zr33HOQWJJlZVV9gBQeehAppqielElUiVE9LAQO6AyEouZoSs_S5CoGue2C4qMc9vLA_oSLcFQkcx8Tsq4gXlQWCuw3lqCMGeZuaiuG6i7-Hy46O8Ay0dZXA0ljDG8La1AK210A3Z0SGypgEg6drII9xJwDL-FufQELsuDmi-4Tv-VR5bsC4w1HZICxJlyKOwvE6iWr5cfZyL26Yuz8KGjOne_heJko422PlehQEH20dAmLFC21fSE79bx8asY7mxFuySpPSxqxJ2e_pPkTMcCEO0xhi6tUUiF7FiiIsGAE&sig=AOD64_2P2SMO6eGV5dqNqdXpCyqYUbKtYw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CFpSG5X4Eaue0DcfskPIPvbzL4QSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE6wFP0LUsToU-eFx-ybS1lkUi4SE14LPsJtZe_Swhz1kEEnksdIxnHIcA2gSkI_wCQJVKiAkXZCz3q3k8rucAfDADYWd0poXxdEARNuQGK0staLixibNAj6PJHkLy2YL3STtsMm4S-Ih4_tOW2NN7kBkL_EbzJAoCxo7vb1eASUXJrQzmWK0J9F5qkoG9IR9qfbKWuwOlHZvfxBGWpyU5Ujuefm1eeicPQ7KUzgce-JXTFRgTTCam4ZqRi-vTttR1S_c5msgmntVSehVOm5hcdin95D4FYszpDSOS29p5NfIaUlRF5JsHMUle-T61wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0puUyrG2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI6cGUyrG2lAMVRzZECB093jJM8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE&num=1&cid=CAQS9AEABaugfThuinERmgtlRxmLKWEfokh3Zr33HOQWJJlZVV9gBQeehAppqielElUiVE9LAQO6AyEouZoSs_S5CoGue2C4qMc9vLA_oSLcFQkcx8Tsq4gXlQWCuw3lqCMGeZuaiuG6i7-Hy46O8Ay0dZXA0ljDG8La1AK210A3Z0SGypgEg6drII9xJwDL-FufQELsuDmi-4Tv-VR5bsC4w1HZICxJlyKOwvE6iWr5cfZyL26Yuz8KGjOne_heJko422PlehQEH20dAmLFC21fSE79bx8asY7mxFuySpPSxqxJ2e_pPkTMcCEO0xhi6tUUiF7FiiIsGAE&sig=AOD64_2P2SMO6eGV5dqNqdXpCyqYUbKtYw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp7uUyrG2lAMVRzZECB093jJMEAEYASAAEgIcC_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXbSmCX_Hk0JB3uDE8sSTcvmABtaJBazlZiHx8JVEzrcTXT5vLcpew7buJqzVWg8aMGOMZRN9s6x2iH3qond3Ht1vMXVLUt5Af3BucpkVMZ8Y9tQBj7jY1VYBcc_V5aigL1T0tMjBdZyISWidcjKLrgGgJXZrtUvkhPzUjpvwJyaLWs_fk5A_nS0MVx0qDUdM32xuWLoN_S7pVfFP_51D07oAsN--RUPt0R7xN29ENCGvwqXrrO111llb8fqva_4ohFRwpoLByiWWmaxMnz4ZKS47BvDd1LluupfYBfWYlFYYwuBribQk97iyGHx3OKkfD5z4qDAPAXZXreWqMO0wvFTh5apwaKL_ueYHfFS5k2OXXfwdhCTeuzpnRdAtEgG6F1iXPFUAbMky0rV06_JgIsDHuNtgp9sVsV4x-NhybXECFxYtpMboboNxoOejzENzTS019yVdkZJwaNf35Of7CrsRZ1jGIKsy3KARVdMtUkkb4GIHV7w7oRA5WqH4CapNdUZ3dt6M_OCwCt5cm4JwguSnjPqCFeQ00-NAqBOhC6ZMhnzzi2QnL0JDsuPQl1kK7em8QA0TFGKflCzVqsMurDJ-hBRN1_gpEuD8ZRtAFFdX1rEpUMoUKpwBe7VHT4V22cfuowwiZGf7ZJispFkNW-Eackekx558FILpmGnc31coMZgk09B-w3N5hBgxZwBtOVfcYBzunCay5ZXAjfNoAbEJk2kmILfakkxjdVnrX8iCDwdDtb9SuHhT2dlmpCEMGz1DswmzJ1lFb6kdkwZ71HtZLoFSATdw-cCo7xfmYUsZ_5v4Kzl_kYxH8LKHyIMRJoG-NfFKXv4ywZG3CBMcvrT2Wk88pQXs3rS-Qtl67ploiVgGlklAuO8tf6Ey70k0k4agpobiiXYQRmss3S4eq6AYD_oLH5177dpqF5gPPFln-YH2DUvUBjIo5SIfHYf06XyJPwPtlK8sxtiZmA9ZCkczPAnDLfF-1eECk0ha0ZNArAns6SX0OTxFFWhLNBK9HjGLTe1i4dVIWB_DETk1dC6xMEc0h4SoQkuJiwmP9G4iLSqFQLgun8AE-5m3RqKllj2JAZIrjlItr2YHQw8R570_ZxnSsdoPe8ygs7mycL78lp9G0WPdODMvQX7FAsbuzqweiAynWN7obqtaThKc_LvWlZQ2lfjWzSW3cAOaBt9f5OPB7Fp1le02LO6jgLaRj1ZZN6JCm91SeYMxTH882B8IhH4nLLxYHVtZSTCxgF8wXYPViG7CCcygaJbSmgCEdgZMtHdxRSp9QPQw0XC2ErryGqQ9rtc3ZQj4mclbEnPyGGuNDhzN2GwOlO_v0CzC-bh2Y-7LoykAIP8UQ0p1fVPPwfXW-pSr6Zg7y6Cji4StIVNEFpqt2xOajTKzNQRXbJBUPNkWpGS90zuEFwOQ_IT9pyz6bfhs03bQYcaGJ7KIe852QYIvEhvBRFPkXeAgtsTZEvrPCFHurzApCX6reC4XNA7IxJWhDDqo-Rr0KYQfs3QYquvUMTkNJ8PfRfQ4o4sGW-Nz5qghkkU3dHOX7cs2ucToVQ8k9pwmpgA02oC-eYakabLD8CAQNoiUaZBVDzLy-n25Zpyqjt1y0djdhbU6OCMGlipOqN6pU2Q4kKEmGLUejA3vOWepAKeNuObHwSQBKsNSkHSYFjN1w29ANV865VL3bBNBgl4ffmJ0r-ijt9-DtEMCzDNlLpgWy-WuoY0r8M_7JnkKaIbplQREn6zJblSbPWIzS2j8JhgL5oeGAIYtavdjX2E5AvtqaWok9hy0o9HWI6MydD-8f6YrmsmcYGGLHsbiuk9FS1voNGac1G7QrlGO_gAKpbM5TB0R7TQedD3IXCiP4EsmspuaEdn1vftJmfOeiykV0rQf3RaVUzNMNdJrP2Dkk5zVESqOtkzZJfyUBoKrxDYuIepAeBSn0ZnNQlrj9MYjfATW5SxqKSWAipifYdhc-CTCwZwMYqsp1JfpRz032Ry52DKeGVtsSm5z_DPs-Z5Jq5Cl9WH91kTuY9uBD7hlFUnOlcr7Gvn98ZbpBs4BTWjB27CDz7ebjookGsemvfXkRxZRv6s3Vw5WbqoYq66F3U0nJS2xmUX0KX_1mnGnQklZFeCrQcOeo7mxMg1IJEvJR5dJGuTFq-pmTVU1gVub68qvb6dWljRRb1DINQc3ORhPkFDXzPBsS2vcZxWB0axJxrfyNZNK_a1GT3akP5KcwkWNo6d_FEIpvwfv6mOKkR0AaErfjKmSqDTjsBUJEp0DP69IYXceqGDCc7IgXEhExhUaJLcRbDAM7eQfYV_TkWkPArsH910T2RQijA2NC-LeQeHNTgx7NPa1Xj8_JDjtMk6xbrhztVW2mZ43i_uSLZDI0kmLgJeqSj9OwdDnBhW6wrA4NQhfq_hShjJpPjmKxJTzO41dfK-D8GFwKlxUPrO0zJocThaUO5TXVC01xCaTw92Nit06ivk0JSBYjToST-Z8Mec-WgYoad6Uk&opi=122715837)

**GLOBAL CONFIGURATION**

**VRRPD CONFIGURATION**

**LVS CONFIGURATION**

## Global Configuration

contains subblocks of **Global definitions** and **Static routes**

## Global definitions

global_defs # Block id { notification_email # To: { [admin@example1.com](mailto:admin@example1.com) ... } # From: from address that will be in header notification_email_from admin@example.com smtp_server 127.0.0.1 # IP smtp_connect_timeout 30 # integer, seconds router_id my_hostname # string identifying the machine, # (doesn't have to be hostname). enable_traps # enable SNMP traps }

## Static routes/addresses

keepalived can configure static addresses and routes. These addresses are **NOT** moved by vrrpd, they stay on the machine. If you already have IPs and routes on your machines and your machines can ping each other, you don't need this section.

The syntax is the same as for virtual addresses and virtual routes.

static_ipaddress { 192.168.1.1/24 dev eth0 scope global ... }

static_routes { 192.168.2.0/24 via 192.168.1.100 dev eth0 ... }

## Vrrpd Configuration

contains subblocks of **VRRP synchronization **group** (s)** and **VRRP **instance** (s)**

## VRRP synchronization **group** (s)

#string, name of group of IPs that failover together vrrp_sync_group VG_1 { group { inside_network # name of vrrp_instance (below) outside_network # One for each moveable IP. ... }

# notify scripts and alerts are optional # # filenames of scripts to run on transitions # can be unquoted (if just filename) # or quoted (if has parameters) # to MASTER transition notify_master /path/to_master.sh # to BACKUP transition notify_backup /path/to_backup.sh # FAULT transition notify_fault "/path/fault.sh VG_1"

# for ANY state transition. # "notify" script is called AFTER the # notify_* **script** (s) and is executed # with 3 arguments provided by keepalived # (ie don't include parameters in the notify line). # arguments # $1 = "GROUP"|"INSTANCE" # $2 = name of group or instance # $3 = target state of transition # ("MASTER"|"BACKUP"|"FAULT") notify /path/notify.sh

# Send email notifcation during state transition, # using addresses in global_defs above. smtp_alert }

## VRRP **instance** (s)

describes the moveable IP for each instance of a group in vrrp_sync_group. Here are described two IPs (on inside_network and on outside_network), on machine "my_hostname", which belong to the group VG_1 and which will transition together on any state change. #You will need to write another block for outside_network. vrrp_instance inside_network { # Initial state, MASTER|BACKUP # As soon as the other **machine** (s) come up, # an election will be held and the machine # with the highest "priority" will become MASTER. # So the entry here doesn't matter a whole lot. state MASTER

# interface for inside_network, bound by vrrp interface eth0

# Use VRRP Virtual MAC. use_vmac <VMAC_INTERFACE>

# Ignore VRRP interface faults (default unset) dont_track_primary

# optional, monitor these as well. # go to FAULT state if any of these go down. track_interface { eth0 eth1 ... }

#default IP for binding vrrpd is the primary IP #on interface. If you want to hide location of vrrpd, #use this IP as src_addr for multicast vrrp packets. #(since it's multicast, vrrpd will get the reply #packet no matter what src_addr is used). #optional mcast_src_ip <IPADDR>

# Binding interface for lvs syncd lvs_sync_daemon_interface eth1

# delay for gratuitous ARP after transition to MASTER garp_master_delay 10 # secs, default 5

# arbitary unique number 0..255 # used to differentiate multiple instances of vrrpd # running on the same NIC (and hence same socket). virtual_router_id 51

# for electing MASTER, highest priority wins. # to be MASTER, make 50 more than other machines. priority 100

# VRRP Advert interval, secs (use default) advert_int 1 authentication { # Authentication block # PASS||AH # PASS - Simple Passwd (suggested) # AH - IPSEC (not recommended)) auth_type PASS # Password for accessing vrrpd. # should be the same for all machines. # Only the first eight (8) characters are used. auth_pass 1234

#addresses add|del on change to MASTER, to BACKUP. #With the same entries on other machines, #the opposite transition will be occuring. virtual_ipaddress { <IPADDR>/<MASK> brd <IPADDR> dev <STRING> scope <SCOPE> label <LABEL> 192.168.200.17/24 dev eth1 192.168.200.18/24 dev eth2 label eth2:1 }

#VRRP IP excluded from VRRP #optional. #For cases with large numbers (eg 200) of IPs #on the same interface. To decrease the number #of packets sent in adverts, you can exclude #most IPs from adverts. #The IPs are add|del as for virtual_ipaddress. virtual_ipaddress_excluded { <IPADDR>/<MASK> brd <IPADDR> dev <STRING> scope <SCOPE> <IPADDR>/<MASK> brd <IPADDR> dev <STRING> scope <SCOPE> ... } # routes add|del when changing to MASTER, to BACKUP virtual_routes { # src <IPADDR> [to] <IPADDR>/<MASK> via|gw <IPADDR> [or <IPADDR>] dev <STRING> scope <SCOPE> tab src 192.168.100.1 to 192.168.109.0/24 via 192.168.200.254 dev eth1 192.168.110.0/24 via 192.168.200.254 dev eth1 192.168.111.0/24 dev eth2 192.168.112.0/24 via 192.168.100.254

192.168.113.0/24 via 192.168.200.254 or 192.168.100.254 dev eth1

blackhole 192.168.114.0/24 }
# VRRP will normally preempt a lower priority # machine when a higher priority machine comes # online. "nopreempt" allows the lower priority # machine to maintain the master role, even when # a higher priority machine comes back online. # NOTE: For this to work, the initial state of this # entry must be BACKUP. nopreempt

# Seconds after startup until preemption # (if not disabled by "nopreempt"). # Range: 0 (default) to 1,000 # NOTE: For this to work, the initial state of this # entry must be BACKUP. preempt_delay 300 # waits 5 minutes

# Debug level, not implemented yet. debug

# notify scripts, alert as above notify_master <STRING>|<QUOTED-STRING> notify_backup <STRING>|<QUOTED-STRING> notify_fault <STRING>|<QUOTED-STRING> notify <STRING>|<QUOTED-STRING> smtp_alert }

## Lvs Configuration

contains subblocks of **Virtual server **group** (s)** and **Virtual **server** (s)**

The subblocks contain arguments for ***[ipvsadm](https://linux.die.net/man/8/ipvsadm)** (8).* A knowlege of ***[ipvsadm](https://linux.die.net/man/8/ipvsadm)** (8)* will be helpful here.

## Virtual server **group** (s)

# optional # this groups allows a service on a real_server # to belong to multiple virtual services # and to be only health checked once. # Only for very large LVSs. virtual_server_group <STRING> { #VIP port <IPADDR> <PORT> <IPADDR> <PORT> ... # # <IPADDR RANGE> has the form # XXX.YYY.ZZZ.WWW-VVV eg 192.168.200.1-10 # range includes both .1 and .10 address <IPADDR RANGE> <PORT># VIP range VPORT <IPADDR RANGE> <PORT> ... fwmark <INT> # fwmark fwmark <INT> ... }

## Virtual **server** (s)

A virtual_server can be a declaration of one of

**vip vport (IPADDR PORT pair)**
**fwmark <INT>**
**(virtual server) group <STRING>**
: 
  #setup service virtual_server IP port | virtual_server fwmark int | virtual_server group string { # delay timer for service polling delay_loop <INT>
  
  # LVS scheduler lb_algo rr|wrr|lc|wlc|lblc|sh|dh # LVS forwarding method lb_kind NAT|DR|TUN # LVS persistence timeout, sec persistence_timeout <INT> # LVS granularity mask (-M in ipvsadm) persistence_granularity <NETMASK> # Only TCP is implemented protocol TCP # If VS IP address is not set, # suspend healthchecker's activity ha_suspend
  
  # VirtualHost string for HTTP_GET or SSL_GET # eg virtualhost www.firewall.loc virtualhost <STRING>
  
  # Assume silently all RSs down and healthchecks # failed on start. This helps preventing false # positive actions on startup. Alpha mode is # disabled by default. alpha
  
  # On daemon shutdown, consider quorum and RS # down notifiers for execution, where appropriate. # Omega mode is disabled by default. omega
  
  # Minimum total weight of all live servers in # the pool necessary to operate VS with no # quality regression. Defaults to 1. quorum <INT>
  
  # Tolerate this much weight units compared to the # nominal quorum, when considering quorum gain # or loss. A flap dampener. Defaults to 0. hysteresis <INT>
  
  # Script to launch when quorum is gained. quorum_up <STRING>|<QUOTED-STRING>
  
  # Script to launch when quorum is lost. quorum_down <STRING>|<QUOTED-STRING>
  
  # setup **realserver** (s)
  
  # RS to add when all realservers are down sorry_server <IPADDR> <PORT>

# one entry for each realserver

: real_server <IPADDR> <PORT> { # relative weight to use, default: 1 weight <INT> # Set weight to 0 # when healthchecker detects failure inhibit_on_failure
: 
  # Script to launch when healthchecker # considers service as up. notify_up <STRING>|<QUOTED-STRING> # Script to launch when healthchecker # considers service as down. notify_down <STRING>|<QUOTED-STRING>
  
  # pick one healthchecker # HTTP_GET|SSL_GET|TCP_CHECK|SMTP_CHECK|MISC_CHECK
  
  # HTTP and SSL healthcheckers HTTP_GET|SSL_GET { # A url to test # can have multiple entries here url { #eg path / , or path /mrtg2/ path <STRING> # healthcheck needs status_code # or status_code and digest # Digest computed with genhash # eg digest 9b3a0c85a887a256d6939da88aabd8cd digest <STRING> # status code returned in the HTTP header # eg status_code 200 status_code <INT> } #IP, tcp port for service on realserver connect_port <PORT> bindto <IPADDR> # Timeout connection, sec connect_timeout <INT> # number of get retry nb_get_retry <INT> # delay before retry delay_before_retry <INT> } #HTTP_GET|SSL_GET
  
  #TCP healthchecker (bind to IP port) TCP_CHECK { connect_port <PORT> bindto <IPADDR> connect_timeout <INT> } #TCP_CHECK
  
  # SMTP healthchecker SMTP_CHECK { # An optional host interface to check. # If no host directives are present, only # the ip address of the real server will # be checked. host { # IP address to connect to connect_ip <IP ADDRESS> # Optional port to connect to if not # the default of 25 connect_port <PORT> # Optional interface to use to # originate the connection bindto <IP ADDRESS> } # Connection and read/write timeout # in seconds connect_timeout <INTEGER> # Number of times to retry a failed check retry <INTEGER> # Delay in seconds before retrying delay_before_retry <INTEGER> # Optional string to use for the smtp HELO request helo_name <STRING>|<QUOTED-STRING> } #SMTP_CHECK
  
  #MISC healthchecker, run a program MISC_CHECK { # External system script or program misc_path <STRING>|<QUOTED-STRING> # Script execution timeout misc_timeout <INT>
  
  # If set, exit code from healthchecker is used # to dynamically adjust the weight as follows: # exit status 0: svc check success, weight # unchanged. # exit status 1: svc check failed. # exit status 2-255: svc check success, weight # changed to 2 less than exit status. # (for example: exit status of 255 would set # weight to 253) misc_dynamic } } # realserver defn } # virtual service

## Author

Joseph Mack.  
Information derived from doc/keepalived.conf.SYNOPSIS, doc/samples/keepalived.conf.* and Changelog by Alexandre Cassen for keepalived-1.1.4, and from HOWTOs by Adam Fletcher and Vince Worthington.

## See Also

**[ipvsadm](https://linux.die.net/man/8/ipvsadm)** (8), ip --help.

## Referenced By

**[genhash](https://linux.die.net/man/1/genhash)** (1), **[keepalived](https://linux.die.net/man/8/keepalived)** (8)
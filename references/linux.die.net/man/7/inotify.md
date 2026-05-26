---
title: "inotify(7): monitoring file system events - Linux man page"
source: "https://linux.die.net/man/7/inotify"
---

# inotify(7) - Linux man page

## Name

inotify - monitoring file system events

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJQ1N2SnVxdHBRREZlcVo3Z0VkblRjUUVBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES4hAK0xBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1TV91N1JhWG44d25kSmtjWTl6TWxRNHZWQlZUUmRuQnVDTlNFWm9TUkpfaktSenZpRWljVjk2LVVNNWJQN2h3N3c0SjE4dlFyQVFXVEdZcnY3am9xd002RkhnY1J0eHBPUzU0OGVRZkVmYTd6NkZBYUpTd0x1aU1Jal9UZG40WUJrUEM1ZE5ZRUlESnc5d1JjLWMyYkZpU2pfMmU0b0tHS2xzN1VVRkRmYXNnaWRnVDNPMkkwVnlpM1hZZk5uVFR2c1dRVXdObTZPS2ZkaFliMXJJdVRIcUROa0QxQXA0VV82NmlfNHYtYlNYaXo3c0d4MG10UE5sWmRkck9ScFFVUTdOTklHeVcxUzBpLWZheXl3UzBkU1dLdFdZTlZvalBUWHlWdzhIOTVITl9UbW5Gend0VVdTQ01ONzNlVWo2cVg2RW5hakZKSjI2SmdjTW8xOHF4S1JsTXBKUHB5S3JwbHJYWnRfTXg5WTB6SUVmUkRPYXZkaG9rS014d2RRVWllTE1ZVUxZV2JPN0Q5VGpzal9KaU1OYktycTlod2FkYUI2d1Z3Vzk3ZWJGZVBXT1pIWTRDQnF2QmxNMlFXLWw2cEgyUXNLdnBNN3VSUDZCM0E3c0FqOXNIaWxtdFBxZG1vZE1CZjQ3LVNjQzctdnIxcFlJbC1hV0lKQWhCbl9IaGwwWVFzTGotT012X0lCdlRkX0YwazJlVmhBbU5EcVJ5YzNRT2JDODg4RmFJRjkyUVJIOW9zM1NBMXU1M3dNMy1sOElmMlZ4eU5rbUJYcHNzVW05UTVJUzVnMUZPcFJqemdLdGJnTkI4Nkh4cWVtQV9xbVFfSUUwRUExMW9TM3M2UmJWZ3Z0MHlxSGhMS1l6UjRfRzVRWU5SQlcydmFRWVg4VENFeTRvNlFpTTR2RVVWWW5OcEh3a2JrakYyQXRSQW9jRkR5b2tITmhsY3ZnNDdWWDJRWmYyM3N1QzNmQkNibnpyTWZpTjNwYjNhTTFmLTE0VDRSVF9yWVktWFpxeXNTcUs1NF9VbWdmVTVDbldabHRuTXVSVHNacVIxbGdvSURfeVRUTFN2eGZReXhDMTRybmhtMmZzMjFfVkx5WUdyMVVvUkxaYlRkWngwUkJKaXFIUDh0VHRaY3hnLV9tMW1KbFNqamF1a0tScTRmWUV3WnJrYkRHQTh4dE54Z0l4dHRIUlVEMmROcHZwOE5yZ2JiNEpwRGtMMncxejNrZ1ZGdmtral9YanJEc0ExN2xZRVcyWHpMSXo3YjdMUGxYLThGeU53UGx0SWpLdFZsTmtFNGVmVlIyTGZRTHNVUnh5ZWxWcVltTW1aMGR4M3J0QTBONTNHUTdYWFYtWFUzTUZkTDdoMVpIMDJhR18zblY3SVRJSGpvVm1SNURYNUgwNndoMHYyQklsNkJrazgtYWNIZ0pXOVZUcEdDUTRPdXQ1b2FpUkQySjQ5b2huNmhkMi1hQzdTVUxLWTF2NkhuUHcyd0l5R0Mxdi0zZVB0SlEtdDlHbmVGSnFJV0FMSUZraHlnRUJwWWJGYlJ6THFuOGFxV3I3a256aTVxNnFGLVdaSXdoN2wxNXdqam5GZFZFTkZnRGZyVU9abWZBVWlTMnk3OTEzR3dMVWlHbGF5RlBLbGozQWRwYVlMYWVuakc0dWg3Ykx6dVV4a1JDM0FUUmdFMFlCdmdVQXJkWWRLd0h5UHMwM2htaDB5bVlKU0RDMEt4UFVvNDZFSjZ3UkxXdy1GZWVZVTV0d2xCNnBpOE9GTkdzRUs4TThnOEJNMmdicENRNUFZNk9LSEF2SEpLcjBQMXRGbldjZUVjd0VocVczYzkxdm9BdHFKNVE1a1kmc2FpPUFNZmwtWVFSNXU4WDJtZ1FpRHV4S01LVEhDUllLdlNvZHFDRUhzTGRsTnpxdTJ2S2dvS3d2dERIZ1FKY3B1UUVDeC1kbzZzR2Jrc3pQS3FOR2cwT3pjYmkzTUJwcjZ5bWUwelZEUzl5WG01RE41eDhxdlNBdU1MMURMQ2l6MWpiSFdGS2RqT3NQQkR4RG1YeEEtUFN1VGJpTDMyLVRIVEhGWng3cmhVdnNHN3VlTE11OWhjUkF2Y2dlRU1ETWwweVFTVXBmcmNPckhDTS1KcGFCamRlUUdHQ0hRRHVURDliQldxVjVLWGpnWHpKaWhjWlBfdE5MX2Jmc3VMbVZ0Mm1FUVgwb3ItUGJvcnFQUE5hRVVoSHFFMnR4eTVmQ2p3azBrNzJVbUxFTS1ZbWI1R2VNajdkMDRBYjRlWkFodk5lVFYxMmFCSFFDa0c3S2I4OFZfMEVRRGFMSmdjQmZzSSZzaWc9Q2cwQXJLSlN6S0RxbDZjT0tFSV9FQUUmY2lkPUNBUVMwZ0VBQmF1Z2ZXbHBxQmtudV9UMGk0bmpfMmhaWm9GWjgwSzNpcXhUdXZwRmg3VU1PS0w3VjFKc3ZmVDU3U2VoVmttb2w4UkdaakNRcTdIWl9QUzVNZ09OUHBwY21lVXFjbTZJTjV3d2tvM1RzMzJDOW8zaEctTHoyOEZTeTFEVEJma2VBOTJJSk12YjBnYmEtVmJ3NkduS2VDQ3gyendZV1VJLU9adEpRcDNLNWd6TkhDVU9iSThHUE1NTVU5MkRGOGtnQ1ZWbjBvWU1WdXVyNl9lWlg2STFkNFUtbVRIaWVKdV9IZmNZUmc5VVVjOC0tM2dOYUtTWmMzQnZSaHZUVUlPeEJBZE14NWRKUzdVSEw4S0ZtOWhUd0pvWUFREgAaACABKAAwBDgAGh4KGkNJQ1N2SnVxdHBRREZlcVo3Z0VkblRjUUVBEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRzevLHcEaoDMD-qzur8Pne_AgAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE3wFP0Cn3SsUpiiuOWgQ738Zv2gILULPzj__i2bS8n6hzpqWZsk1IOho5vURH87O_BHgDIz3erpCwiMLIXanYY9Tgz9wYAL70vt9x96JzuHLO5mgWjM5BLFVgEg3Qm6du1a1-t2eIFReWzqr5yk57YBEZGc6LpKpZ1MonrsovxprME2p8sxIh6UkoL7yX_X-HZJA5E4pGmQ5z3iCdwhho4OzzbWXWlChEzx4DQaoWAgZFXP3nnvf1FMQeUTX4akNam3o0xYDk81ZZplWWTjb-FHzmNdXOYLNglMXncpI4UHxSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY5Oy7m6q2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI7pm8m6q2lAMV6pnuAR2dNxAQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAGA-5kASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE&num=1&cid=CAQS0gEABaugfWlpqBknu_T0i4nj_2hZZoFZ80K3iqxTuvpFh7UMOKL7V1JsvfT57SehVkmol8RGZjCQq7HZ_PS5MgONPppcmeUqcm6IN5wwko3Ts32C9o3hG-Lz28FSy1DTBfkeA92IJMvb0gba-Vbw6GnKeCCx2zwYWUI-OZtJQp3K5gzNHCUObI8GPMMMU92DF8kgCVVn0oYMVuur6_eZX6I1d4U-mTHieJu_HfcYRg9UUc8--3gNaKSZc3BvRhvTUIOxBAdMx5dJS7UHL8KFm9hTwJoYAQ&sig=AOD64_2D64EZpl-WOODvVkMUom0TRZmhMg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRzevLHcEaoDMD-qzur8Pne_AgAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE3wFP0Cn3SsUpiiuOWgQ738Zv2gILULPzj__i2bS8n6hzpqWZsk1IOho5vURH87O_BHgDIz3erpCwiMLIXanYY9Tgz9wYAL70vt9x96JzuHLO5mgWjM5BLFVgEg3Qm6du1a1-t2eIFReWzqr5yk57YBEZGc6LpKpZ1MonrsovxprME2p8sxIh6UkoL7yX_X-HZJA5E4pGmQ5z3iCdwhho4OzzbWXWlChEzx4DQaoWAgZFXP3nnvf1FMQeUTX4akNam3o0xYDk81ZZplWWTjb-FHzmNdXOYLNglMXncpI4UHxSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY5Oy7m6q2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI7pm8m6q2lAMV6pnuAR2dNxAQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAGA-5kASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE&num=1&cid=CAQS0gEABaugfWlpqBknu_T0i4nj_2hZZoFZ80K3iqxTuvpFh7UMOKL7V1JsvfT57SehVkmol8RGZjCQq7HZ_PS5MgONPppcmeUqcm6IN5wwko3Ts32C9o3hG-Lz28FSy1DTBfkeA92IJMvb0gba-Vbw6GnKeCCx2zwYWUI-OZtJQp3K5gzNHCUObI8GPMMMU92DF8kgCVVn0oYMVuur6_eZX6I1d4U-mTHieJu_HfcYRg9UUc8--3gNaKSZc3BvRhvTUIOxBAdMx5dJS7UHL8KFm9hTwJoYAQ&sig=AOD64_2D64EZpl-WOODvVkMUom0TRZmhMg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRzevLHcEaoDMD-qzur8Pne_AgAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE3wFP0Cn3SsUpiiuOWgQ738Zv2gILULPzj__i2bS8n6hzpqWZsk1IOho5vURH87O_BHgDIz3erpCwiMLIXanYY9Tgz9wYAL70vt9x96JzuHLO5mgWjM5BLFVgEg3Qm6du1a1-t2eIFReWzqr5yk57YBEZGc6LpKpZ1MonrsovxprME2p8sxIh6UkoL7yX_X-HZJA5E4pGmQ5z3iCdwhho4OzzbWXWlChEzx4DQaoWAgZFXP3nnvf1FMQeUTX4akNam3o0xYDk81ZZplWWTjb-FHzmNdXOYLNglMXncpI4UHxSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY5Oy7m6q2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI7pm8m6q2lAMV6pnuAR2dNxAQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAGA-5kASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE&num=1&cid=CAQS0gEABaugfWlpqBknu_T0i4nj_2hZZoFZ80K3iqxTuvpFh7UMOKL7V1JsvfT57SehVkmol8RGZjCQq7HZ_PS5MgONPppcmeUqcm6IN5wwko3Ts32C9o3hG-Lz28FSy1DTBfkeA92IJMvb0gba-Vbw6GnKeCCx2zwYWUI-OZtJQp3K5gzNHCUObI8GPMMMU92DF8kgCVVn0oYMVuur6_eZX6I1d4U-mTHieJu_HfcYRg9UUc8--3gNaKSZc3BvRhvTUIOxBAdMx5dJS7UHL8KFm9hTwJoYAQ&sig=AOD64_2D64EZpl-WOODvVkMUom0TRZmhMg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRzevLHcEaoDMD-qzur8Pne_AgAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE3wFP0Cn3SsUpiiuOWgQ738Zv2gILULPzj__i2bS8n6hzpqWZsk1IOho5vURH87O_BHgDIz3erpCwiMLIXanYY9Tgz9wYAL70vt9x96JzuHLO5mgWjM5BLFVgEg3Qm6du1a1-t2eIFReWzqr5yk57YBEZGc6LpKpZ1MonrsovxprME2p8sxIh6UkoL7yX_X-HZJA5E4pGmQ5z3iCdwhho4OzzbWXWlChEzx4DQaoWAgZFXP3nnvf1FMQeUTX4akNam3o0xYDk81ZZplWWTjb-FHzmNdXOYLNglMXncpI4UHxSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY5Oy7m6q2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI7pm8m6q2lAMV6pnuAR2dNxAQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAGA-5kASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE&num=1&cid=CAQS0gEABaugfWlpqBknu_T0i4nj_2hZZoFZ80K3iqxTuvpFh7UMOKL7V1JsvfT57SehVkmol8RGZjCQq7HZ_PS5MgONPppcmeUqcm6IN5wwko3Ts32C9o3hG-Lz28FSy1DTBfkeA92IJMvb0gba-Vbw6GnKeCCx2zwYWUI-OZtJQp3K5gzNHCUObI8GPMMMU92DF8kgCVVn0oYMVuur6_eZX6I1d4U-mTHieJu_HfcYRg9UUc8--3gNaKSZc3BvRhvTUIOxBAdMx5dJS7UHL8KFm9hTwJoYAQ&sig=AOD64_2D64EZpl-WOODvVkMUom0TRZmhMg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRzevLHcEaoDMD-qzur8Pne_AgAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE3wFP0Cn3SsUpiiuOWgQ738Zv2gILULPzj__i2bS8n6hzpqWZsk1IOho5vURH87O_BHgDIz3erpCwiMLIXanYY9Tgz9wYAL70vt9x96JzuHLO5mgWjM5BLFVgEg3Qm6du1a1-t2eIFReWzqr5yk57YBEZGc6LpKpZ1MonrsovxprME2p8sxIh6UkoL7yX_X-HZJA5E4pGmQ5z3iCdwhho4OzzbWXWlChEzx4DQaoWAgZFXP3nnvf1FMQeUTX4akNam3o0xYDk81ZZplWWTjb-FHzmNdXOYLNglMXncpI4UHxSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY5Oy7m6q2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI7pm8m6q2lAMV6pnuAR2dNxAQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAGA-5kASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE&num=1&cid=CAQS0gEABaugfWlpqBknu_T0i4nj_2hZZoFZ80K3iqxTuvpFh7UMOKL7V1JsvfT57SehVkmol8RGZjCQq7HZ_PS5MgONPppcmeUqcm6IN5wwko3Ts32C9o3hG-Lz28FSy1DTBfkeA92IJMvb0gba-Vbw6GnKeCCx2zwYWUI-OZtJQp3K5gzNHCUObI8GPMMMU92DF8kgCVVn0oYMVuur6_eZX6I1d4U-mTHieJu_HfcYRg9UUc8--3gNaKSZc3BvRhvTUIOxBAdMx5dJS7UHL8KFm9hTwJoYAQ&sig=AOD64_2D64EZpl-WOODvVkMUom0TRZmhMg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRzevLHcEaoDMD-qzur8Pne_AgAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE3wFP0Cn3SsUpiiuOWgQ738Zv2gILULPzj__i2bS8n6hzpqWZsk1IOho5vURH87O_BHgDIz3erpCwiMLIXanYY9Tgz9wYAL70vt9x96JzuHLO5mgWjM5BLFVgEg3Qm6du1a1-t2eIFReWzqr5yk57YBEZGc6LpKpZ1MonrsovxprME2p8sxIh6UkoL7yX_X-HZJA5E4pGmQ5z3iCdwhho4OzzbWXWlChEzx4DQaoWAgZFXP3nnvf1FMQeUTX4akNam3o0xYDk81ZZplWWTjb-FHzmNdXOYLNglMXncpI4UHxSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY5Oy7m6q2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI7pm8m6q2lAMV6pnuAR2dNxAQ8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAGA-5kASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE&num=1&cid=CAQS0gEABaugfWlpqBknu_T0i4nj_2hZZoFZ80K3iqxTuvpFh7UMOKL7V1JsvfT57SehVkmol8RGZjCQq7HZ_PS5MgONPppcmeUqcm6IN5wwko3Ts32C9o3hG-Lz28FSy1DTBfkeA92IJMvb0gba-Vbw6GnKeCCx2zwYWUI-OZtJQp3K5gzNHCUObI8GPMMMU92DF8kgCVVn0oYMVuur6_eZX6I1d4U-mTHieJu_HfcYRg9UUc8--3gNaKSZc3BvRhvTUIOxBAdMx5dJS7UHL8KFm9hTwJoYAQ&sig=AOD64_2D64EZpl-WOODvVkMUom0TRZmhMg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIgJK8m6q2lAMV6pnuAR2dNxAQEAEYASAAEgL1VPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUWVoHcxIE9hVrlgqVrBSd_WYSPYtX45lwSwauCFsa-12aDgO4EQDUpXSfFjacl4fhTZUyz5KwoKkNI7Q0mXMDagSKqoPufYEy0K9o-o9gISHMSc0fqPNMBeTRSNY8h8ZarFab-Wwh6cdtrVLNgZuqFQ1yYY0nJYhw47Z2mQW2v_Psi0ACfiJ2PF6v1AjLCFtjBZ7UKiUDlE5xvL_qUN_EJQaGpIPd7wCl_UAnlV35G6g17pKhiJ4e20yBDZhO4_NM52W_-uO_yHOE69pUTtsAep81JwAD8h5bm3z6Q3JhL45z526iQukSx9tsB6Tuu3RMvU8PLciQIwlaU_5EW_CB34j2IbS4_E7zecetr-yBQUBDaVXbYg2ypwdUdCePalCoqJyI_vzK0QswMf-5Rb8RQsH5eUsYT_F4qhgKtHUn1TeEjrmDlxaCwLwcaIL62Ahf7c27GGkKxyr323R5xC67u_jcBjpWw2c1kULD1V_py2Lx627nDLe5sSmMIL3NDaVRG0b0Fgsz5wH7BPiqGm7k-QTy8oFv1C2lOUZkGBugOXlW4mw2ZqAk6NjSlKP8OfWVexNOXFUn2BzcHbikLJzYFmblhDCsR8y6CgUBc685X_1vgKLp2Kt2KqQiny0pJCiQiyErjwDwt50usWjxjFS-0uDfTOshUxcMW3LEEWkrXfBxsyLz-dWrBOsuqdGVUYjBPaRXUu5p_GWVrzv7jO6apDjr8k9uR7Xskp-_ADq7igpThxB-Ew3bQsxxhr1arwJKcf8MfVdcS4MYpODMtVdCUT5ZypK977VTqO9xUnbXvbTuokwl9986HBKXpM5-4cdJO5Q4ImUr6ejABwRqVDh-tyoOTP7Agj675-zIVfEo-C5vE8418AzhFwF4P3_oa8UG6GmwfJmtyCkfGvuVT0uWzJhjNhaqJH0NGjaC7PaKVnHhSSsGGc9Lx9OflII8WYtKxgVws3_QETOgrnhD-Nw3R981svtgQza4_kkvZeR2CMYhJYxWUjXmQgjuaB6UL8Cu3wnRQo2hrH6iY4w_6X3gNwsNn1ll1LZKjpiBGhac4OaGRBz_zY2YVRQvUdcEZEHvQDxJitVlicADip_c6vMsr4wscgRsj78fWtjtf9XcYoustzqBE1Llcyj5lncxgTimVvZrrfR1JbdVJISwhGmBNlObQdTaaCUwaUDm7ighrprV0lHl2aKp4NiYcXIwh4qAK5xxkHThmpXPcU6a2nSvb22kH6p65aDBqC5QlMebvNHOWAYXHWTWYf15UQ4BMJH-wq_Uy2oPayP1Hnn6u3RUfkyT-Ls2Bkcx53bQ777U9WZw4FT7_V5x8MDwit6Rar7Zj1bTWW6DIUOoRTDu2XBvOFcH4tlfuekC634sqwqM7aflTbu8nORDVBzlil89ItWzyWL2DHjasDi4NJ-SdS65Fg923W3K1EkTKmd5a_joHLTjIkKKFaVpJzPHl8x3GxaInn3nNJQ-E3m3li4xMw_poTDL-XL_nLkXb2e8mJBLDkyVr7MSMg95y6bHyBsIvgJiGpOKfSyOc2YgNCtkthYq_WjGSP9qX3LmjLxK8sS1QXk48MdN1JXL6x62HOk-usagZGCt0YmUf2fe8V4AYvh5pCgIpsIePAbnTTD-FlfXkZqQoOM2RY9nVoioj64Rd0H11rhKVt0HS6_ZT9aYrjATAia2W3L00_zHJ2O3dHeapM2yz5LdQ6rh5L1GVEiwiUOfKPZtNdlWiUareRBky40zT_wtltmt4blpaoDgX2xMQVf7INR675c3ZWLDSeQx5X8_AymwAUxBi0vQbp1FfeX_4ZRxPnoOJ0FJo_JE2aEGRwOY2blnAr3DzrLWVhMBtrfvY6FaZ0H4dRYFoKR5-qFZr8S_RRT-OyatmrL5RJnwWHk6qjRrmv193htrYk2IADy8o5IE-V5duzUKBy1VzPHAkdtXngTnmtNT5UKmgmBCRKoYrz-8pCIgCH6JKBjpm8az2hVkZc5Wgoq3vndg11ToKanFngAlWj5hsBTyzG4Fm_599H5d2yGA30IrcCYbQngDNOn4f9yEB1vtjFjJCHkvCvtEj_EzAzGgojbBbkzcB8lJ_NTMOIO4CEvTQlArEMZH6Eo7I3_8wboMfM6vpAaj6cqdKJmBwK5jW67I2GZ_SmAIDdRx6SwqKFWOirFWoN6s160DaA7aOcAXO6JGjg1ivxPFikdXIQBPo0LeXxN76NuZQ-9IOjpPxjDCla_JVRs9x69SwzL-9Bq9oKRFgrQm-f2En9NU0DpNQDlYKejWVfifnHKop4YdcsP3LUUN3PQ8n-6Ra0GbA-_2AB4aWkvC8wLJjmxYrfFP0se2Admpa4ZLINQJ4yJ_IDEBP8N-wjz1EiIDgdq7YlHJt2ksJh7jpRWixdyZa8M0gacIoBN3PmLk&opi=122715837)

The *inotify* API provides a mechanism for monitoring file system events. Inotify can be used to monitor individual files, or to monitor directories. When a directory is monitored, inotify will return events for the directory itself, and for files inside the directory.

The following system calls are used with this API: **[inotify_init](https://linux.die.net/man/2/inotify_init)** (2) (or **[inotify_init1](https://linux.die.net/man/2/inotify_init1)** (2)), **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2), **[inotify_rm_watch](https://linux.die.net/man/2/inotify_rm_watch)** (2), **[read](https://linux.die.net/man/2/read)** (2), and **[close](https://linux.die.net/man/2/close)** (2).

**[inotify_init](https://linux.die.net/man/2/inotify_init)** (2) creates an inotify instance and returns a file descriptor referring to the inotify instance. The more recent **[inotify_init1](https://linux.die.net/man/2/inotify_init1)** (2) is like **[inotify_init](https://linux.die.net/man/2/inotify_init)** (2), but provides some extra functionality.

**[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2) manipulates the "watch list" associated with an inotify instance. Each item ("watch") in the watch list specifies the pathname of a file or directory, along with some set of events that the kernel should monitor for the file referred to by that pathname. **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2) either creates a new watch item, or modifies an existing watch. Each watch has a unique "watch descriptor", an integer returned by **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2) when the watch is created.

**[inotify_rm_watch](https://linux.die.net/man/2/inotify_rm_watch)** (2) removes an item from an inotify watch list.

When all file descriptors referring to an inotify instance have been closed, the underlying object and its resources are freed for reuse by the kernel; all associated watches are automatically freed.

To determine what events have occurred, an application **[read](https://linux.die.net/man/2/read)** (2)s from the inotify file descriptor. If no events have so far occurred, then, assuming a blocking file descriptor, **[read](https://linux.die.net/man/2/read)** (2) will block until at least one event occurs (unless interrupted by a signal, in which case the call fails with the error **EINTR** ; see **[signal](https://linux.die.net/man/7/signal)** (7)).

Each successful **[read](https://linux.die.net/man/2/read)** (2) returns a buffer containing one or more of the following structures:

: 
  ```
  struct inotify_event {
      int      wd;       /* Watch descriptor */
      uint32_t mask;     /* Mask of events */
      uint32_t cookie;   /* Unique cookie associating related
                            events (for  rename (2)) */
      uint32_t len;      /* Size of  name  field */
      char     name[];   /* Optional null-terminated name */
  };
  ```

*wd* identifies the watch for which this event occurs. It is one of the watch descriptors returned by a previous call to **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2).

*mask* contains bits that describe the event that occurred (see below).

*cookie* is a unique integer that connects related events. Currently this is only used for rename events, and allows the resulting pair of **IN_MOVED_FROM** and **IN_MOVED_TO** events to be connected by the application. For all other event types, *cookie* is set to 0.

The *name* field is only present when an event is returned for a file inside a watched directory; it identifies the file pathname relative to the watched directory. This pathname is null-terminated, and may include further null bytes to align subsequent reads to a suitable address boundary.

The *len* field counts all of the bytes in *name* , including the null bytes; the length of each *inotify_event* structure is thus *sizeof(struct inotify_event)+len* .

The behavior when the buffer given to **[read](https://linux.die.net/man/2/read)** (2) is too small to return information about the next event depends on the kernel version: in kernels before 2.6.21, **[read](https://linux.die.net/man/2/read)** (2) returns 0; since kernel 2.6.21, **[read](https://linux.die.net/man/2/read)** (2) fails with the error **EINVAL** . Specifying a buffer of size

sizeof(struct inotify_event) + NAME_MAX + 1

will be sufficient to read at least one event.

**inotify events**

The **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2) *mask* argument and the *mask* field of the *inotify_event* structure returned when **[read](https://linux.die.net/man/2/read)** (2)ing an inotify file descriptor are both bit masks identifying inotify events. The following bits can be specified in *mask* when calling **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2) and may be returned in the *mask* field returned by **[read](https://linux.die.net/man/2/read)** (2):
: 
  **IN_ACCESS**
  
  File was accessed (read) (*).
  
  **IN_ATTRIB**
  
  Metadata changed, e.g., permissions, timestamps, extended attributes, link count (since Linux 2.6.25), UID, GID, etc. (*).
  
  **IN_CLOSE_WRITE**
  
  File opened for writing was closed (*).
  
  **IN_CLOSE_NOWRITE**
  
  File not opened for writing was closed (*).
  
  **IN_CREATE**
  
  File/directory created in watched directory (*).
  
  **IN_DELETE**
  
  File/directory deleted from watched directory (*).
  
  **IN_DELETE_SELF**
  
  Watched file/directory was itself deleted.
  
  **IN_MODIFY**
  
  File was modified (*).
  
  **IN_MOVE_SELF**
  
  Watched file/directory was itself moved.
  
  **IN_MOVED_FROM**
  
  File moved out of watched directory (*).
  
  **IN_MOVED_TO**
  
  File moved into watched directory (*).
  
  **IN_OPEN**
  
  File was opened (*).

When monitoring a directory, the events marked with an asterisk (*) above can occur for files in the directory, in which case the *name* field in the returned *inotify_event* structure identifies the name of the file within the directory.

The **IN_ALL_EVENTS** macro is defined as a bit mask of all of the above events. This macro can be used as the *mask* argument when calling **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2).

Two additional convenience macros are **IN_MOVE** , which equates to IN_MOVED_FROM|IN_MOVED_TO, and **IN_CLOSE** , which equates to IN_CLOSE_WRITE|IN_CLOSE_NOWRITE.

The following further bits can be specified in *mask* when calling **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2):
: **IN_DONT_FOLLOW** (since Linux 2.6.15)

Don't dereference *pathname* if it is a symbolic link.

: **IN_EXCL_UNLINK** (since Linux 2.6.36)

By default, when watching events on the children of a directory, events are generated for children even after they have been unlinked from the directory. This can result in large numbers of uninteresting events for some applications (e.g., if watching */tmp* , in which many applications create temporary files whose names are immediately unlinked). Specifying **IN_EXCL_UNLINK** changes the default behavior, so that events are not generated for children after they have been unlinked from the watched directory.

: 
  **IN_MASK_ADD**
  
  Add (OR) events to watch mask for this pathname if it already exists (instead of replacing mask).
  
  **IN_ONESHOT**
  
  Monitor *pathname* for one event, then remove from watch list.
: **IN_ONLYDIR** (since Linux 2.6.15)

Only watch *pathname* if it is a directory.

The following bits may be set in the *mask* field returned by **[read](https://linux.die.net/man/2/read)** (2):
: 
  **IN_IGNORED**
  
  Watch was removed explicitly ( **[inotify_rm_watch](https://linux.die.net/man/2/inotify_rm_watch)** (2)) or automatically (file was deleted, or file system was unmounted).
  
  **IN_ISDIR**
  
  Subject of this event is a directory.
  
  **IN_Q_OVERFLOW**
  
  Event queue overflowed ( *wd* is -1 for this event).
  
  **IN_UNMOUNT**
  
  File system containing watched object was unmounted.

**/proc interfaces**

The following interfaces can be used to limit the amount of kernel memory consumed by inotify:
*/proc/sys/fs/inotify/max_queued_events*
: The value in this file is used when an application calls **[inotify_init](https://linux.die.net/man/2/inotify_init)** (2) to set an upper limit on the number of events that can be queued to the corresponding inotify instance. Events in excess of this limit are dropped, but an **IN_Q_OVERFLOW** event is always generated.

*/proc/sys/fs/inotify/max_user_instances*
: This specifies an upper limit on the number of inotify instances that can be created per real user ID.

*/proc/sys/fs/inotify/max_user_watches*
: This specifies an upper limit on the number of watches that can be created per real user ID.

## Versions

Inotify was merged into the 2.6.13 Linux kernel. The required library interfaces were added to glibc in version 2.4. ( **IN_DONT_FOLLOW** , **IN_MASK_ADD** , and **IN_ONLYDIR** were only added in version 2.5.)

## Conforming To

The inotify API is Linux-specific.

## Notes

Inotify file descriptors can be monitored using **[select](https://linux.die.net/man/2/select)** (2), **[poll](https://linux.die.net/man/2/poll)** (2), and **[epoll](https://linux.die.net/man/7/epoll)** (7). When an event is available, the file descriptor indicates as readable.

Since Linux 2.6.25, signal-driven I/O notification is available for inotify file descriptors; see the discussion of **F_SETFL** (for setting the **O_ASYNC** flag), **F_SETOWN** , and **F_SETSIG** in **[fcntl](https://linux.die.net/man/2/fcntl)** (2). The *siginfo_t* structure (described in **[sigaction](https://linux.die.net/man/2/sigaction)** (2)) that is passed to the signal handler has the following fields set: *si_fd* is set to the inotify file descriptor number; *si_signo* is set to the signal number; *si_code* is set to **POLL_IN** ; and **POLLIN** is set in *si_band* .

If successive output inotify events produced on the inotify file descriptor are identical (same *wd* , *mask* , *cookie* , and *name* ) then they are coalesced into a single event if the older event has not yet been read (but see BUGS).

The events returned by reading from an inotify file descriptor form an ordered queue. Thus, for example, it is guaranteed that when renaming from one directory to another, events will be produced in the correct order on the inotify file descriptor.

The **FIONREAD ioctl** (2) returns the number of bytes available to read from an inotify file descriptor.

**Limitations and caveats**

Inotify monitoring of directories is not recursive: to monitor subdirectories under a directory, additional watches must be created. This can take a significant amount time for large directory trees.

The inotify API provides no information about the user or process that triggered the inotify event. In particular, there is no easy way for a process that is monitoring events via inotify to distinguish events that it triggers itself from those that are triggered by other processes.

Note that the event queue can overflow. In this case, events are lost. Robust applications should handle the possibility of lost events gracefully.

The inotify API identifies affected files by filename. However, by the time an application processes an inotify event, the filename may already have been deleted or renamed.

If monitoring an entire directory subtree, and a new subdirectory is created in that tree, be aware that by the time you create a watch for the new subdirectory, new files may already have been created in the subdirectory. Therefore, you may want to scan the contents of the subdirectory immediately after adding the watch.

## Bugs

In kernels before 2.6.16, the **IN_ONESHOT** *mask* flag does not work.

Before kernel 2.6.25, the kernel code that was intended to coalesce successive identical events (i.e., the two most recent events could potentially be coalesced if the older had not yet been read) instead checked if the most recent event could be coalesced with the *oldest* unread event.

## See Also

**[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2), **[inotify_init](https://linux.die.net/man/2/inotify_init)** (2), **[inotify_init1](https://linux.die.net/man/2/inotify_init1)** (2), **[inotify_rm_watch](https://linux.die.net/man/2/inotify_rm_watch)** (2), **[read](https://linux.die.net/man/2/read)** (2), **[stat](https://linux.die.net/man/2/stat)** (2)

*Documentation/filesystems/inotify.txt* in the Linux kernel source tree

## Referenced By

**[credentials](https://linux.die.net/man/7/credentials)** (7), **[cron](https://linux.die.net/man/8/cron)** (8), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[init](https://linux.die.net/man/5/init)** (5), **[inotifywait](https://linux.die.net/man/1/inotifywait)** (1), **[inotifywatch](https://linux.die.net/man/1/inotifywatch)** (1), **[iv_inotify_watch_unregister](https://linux.die.net/man/3/iv_inotify_watch_unregister)** (3), **[nscd](https://linux.die.net/man/8/nscd)** (8), **[proc](https://linux.die.net/man/5/proc)** (5), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[status](https://linux.die.net/man/8/status)** (8), **[telinit](https://linux.die.net/man/8/telinit)** (8)
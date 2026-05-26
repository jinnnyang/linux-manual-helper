---
title: "vis(3): visually encode char - Linux man page"
source: "https://linux.die.net/man/3/vis"
---

# vis(3) - Linux man page

## Name

**vis** , **strvis** , **strnvis** , **strvisx** - visually encode characters

## Library

Utility functions from BSD systems (libbsd, -lbsd)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNTHQzdG0xdHBRREZjNVZDQVFkZjJvNTdnGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES1xAKyBBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1OUJ6emNVNHItSEhWTF9qbV80TnBneG53SzJSaEpJT1dvYVZuRFFkNFVRSWRYLVJSNjR3Y2xjUWdjM0JCU3pWcHpWcVhBd1pRa0tQOG40ODVhUWZYN1gzcmhpajhONmFCLWRxVDR6X29LdnEyZ2xUaUg1WlktZElUdW5ZSkpuNGprUFpoV0xpem16Q2tnRHhvNUNoVXpGYUkzSUI2aDZQRW44ZnFPakN6Vld6U0RCa1ZOTjYtV25wVWluQ1FtamRvV3Y4ZWZlbnFmQ3JyNTdmS0FrRVVFOUhGRDRfb3NMV1JxRkFzRHEzcVBZTzU4Zk1BeXA5c25HY3FzX1BCaTVyX2dWMkJjbmlwXzZJV09UNVBIc1Z0d2x1aVg0bEhJWC1XWHBlMGp3aVEyN3piSzVwTVZkVFc0Q3JrYmdzb0MyV2JGbjhYM1pyRTdjdmFnUkk4NDhRWGVoWE4zSlQ0c3NrOWZMdzVxTWRGOFNaVjVQNkh0LXp4OTFNUmZPUDk1bVlkbklDTUc5eTJZdmZvTzQwdDhxTU1nZ01KcURMaHl1N3plV2ZsalVHS1dCY0hoeldRYlRHSGltUjlrbVpYeGtKeWRLeHRVa1lQQXN0TTdhaVlnNVJrWEJPTEhSS0EyeTZjVVE4YXhsbXgwRm52NzJ6TEh2Q2piT0VNaXZlVjJTbWZSWVNWUFlOTFgtdHRKWW1LVWlxZGRrYWxZUzBKbTBlR1pIWE5IQU5DUXRremg4UTNHS29kZ0R6bXlkbklqLV9mRVdNQzRpZm1IcmJOMEk4QzBScHJLb3UtZTE4MDBiNkZ5dkp4dGtWZ3VkaFJ5VTNEdE9nOFIzTFFxUS1FVi1xX19UeEotVTNGaDlKTkpDbkloangtZm4yZXlWaDhwNnRGTWxOUk9FdnNVS2dfbFZfZnV1LVFhZGc4SVJ4ZnhCbWpJbTE1OWhlajV3OGo0MnBwdUpWd25wdlpqOFV6WEFqRFZFT3RLZGtOYmhrMG8waEkxbm9OWERCMWkta1JwSC13a0ZtdkphLWRZRnNOYkJvSzZ4VkFZQi1ac29Cd0RpdWxqQ0gzdzFFck1oYk5ILXlKV29adC1POGtIMy00LWtlNERzZGV5RUcwMWFrRzhuQ0dtWEhlMEFidlFuVm9jTlhxMi1oRVlpVThWMnR2LVhDVWVqTlBoNlR4cldOYXZWek5WdFotQlJNR0xXcHBabjkyWks5dkVPRHgwaWFHb1RQejVNRmxkZHExV0EwaTU5RkdXMHluYzRXVTUwd05admdMdUpkSGdVaHpwZERvS3pqTzhQemtSS3hCMjk1SmM1UDUzUm4waXdqQVlObUc4RjNpTkw5ZGpJT1ZYN0w1VW1lREJHOHhwa0piQ3B3bDBrbXNaTVp2WnR6YVlocTc5VFJwSjh3VlhTdm8xR2ljZjZaV0lkV3NlS1UwbjQ4RlVVUlFkRTZVYUdHLWVyTWpGS1pSUnAycUpWcGRlMzNlNkQtNzc0cEtiTllpZTVYMTFpU3QzWE9fY2hibmppV04taV9VMmtNblM2ajdEdkhVbWZxckVPTUZzck5OSWNtcllCYm1EMXFCYVZ3LUhrcTFRUkhqS0NkNnc0eURrd2ZIWFhVSk4ybzlSZGZkMEVkbm1KaXVqTG10R3FNX1Z3dDIwTnlfMThaYlk1MFNGODFlOXkzVFR1NThwSHFUT2pkX1E0WGxEMUl0TU9fVml4MWxINVJsdlRfbzZzY01DbUdieE90QnRTZ1haTlZGNTRBU1BMclRscnlIVWxMcTlqc2ktNnRFcHc4Q0xtRlhzb1pYUXlubm9OYUlsNWRSRGk3Y3dFVmRCJnNhaT1BTWZsLVlUdEVfZnBPMGk1MU9lZGtpVUVWVWU3dkpiOE1fbWtwMlZRdWpsbExiLXczTWtXVjlxUTVDQkZvRnVWU01zRXc1Sm9qak5YRnkyTnkwcnJQb2JfLXpRRFlyZkQ3b284X0xoTmZ1WldPZzZ3ZEh2RUNvVW1wQkRtbjRCUk1CV2d3YmZnM3BvYUNUZXF4ZDF2cHNnTi1CTE1NNGlMdTZWMXdFampsckJzU1ZyWGRFMHVRV0U5MG5jMF9ON3B1UzV2MV95WTNwWnBlSEVKbDBfSVFWNThjV1NiSWs3UldTQ3NXb2FXcm9ETHJuRXNYOFFBMVRwcEZRTFA0cE1UdlFBYTZmS2w3aEtpLUNHQ3o1YXdpRVIyTW1DV2x3VkgybkxhbmQwejlyOFo5cFhfVjhLRmhpeXNTOXdIYzFOWVQyZDF2dlhPdHl2V0pKTU8taVoyeGdfdVRYM1B6VU0mc2lnPUNnMEFyS0pTekJFVDQxUTQ3NmhXRUFFJmNpZD1DQVFTMGdFQUJhdWdmU3gzV3c1UVBXYjJGSzdlLVhJbU4xZ2VkWXZyaFRfbjZXZHpoM3hZZkpLTFZRMW9TMWtUUWpXdzI5QUR6ejJoM3RTU3lXNjNTSko4OTkwN0x5Ulg1dEJ3TjJlQ1FVclk2bVZ0X05hcTJ0VkplQmpockp2QkFPejJkVmoxWFUtVkJFM0dxeWoySkNDVGpNcHhkV29zQ3lUSFNjaVZyNVFhM0FvQWZoMXJuS3R4a3h5S200Q09ZT0FpdzF4WmtzUGRYU3ZzWDlhbTZCOUcwQ0dLU0V4T1Y3M2tHMFlKZHZ5S214WmVIT3JXaUtxM0hwSXk2SHZnVlNuU0JBOFZoMm12bVhDWWlPMGNSZ0VIeEE0Y0wwUVlBURIAGgAgASgAMAQ4ABoeChpDTUx0M3RtMXRwUURGYzVWQ0FRZGYybzU3ZxAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C9eMQN4MEaoL2Js6rodAP_9Tl8Q6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2QFP0HGjUBjq0S8Dud_LSMjhdTEN-3nmhp-oGZ4MqVjNykvvpAPFLk0anIUTDXQkeA_yJewFxGsGWzJK3OtzYlZxRfVSvzL-KiHiIMyjvNARyRGFimCr7nMvYW9aOAr8bu2wxHn5PFI40PGARm3UA0RbKnVBtriSuIfZR7vCp0yDq2mBaQkm-TpbjmMMJPnPEAKyNvvwoa2yZOvYouLy26ySsKF5hBjvZjQlNjjQb5iJG38fclFeBFEUBn8j4ytGg-Dw3dcBsTiV4lNkWbVSFUc7fUh2XSf8z6fawATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYh8Te2bW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIjvTe2bW2lAMVzlUIBB1_ajnu8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE&num=1&cid=CAQS0gEABaugfSx3Ww5QPWb2FK7e-XImN1gedYvrhT_n6Wdzh3xYfJKLVQ1oS1kTQjWw29ADzz2h3tSSyW63SJJ89907LyRX5tBwN2eCQUrY6mVt_Naq2tVJeBjhrJvBAOz2dVj1XU-VBE3Gqyj2JCCTjMpxdWosCyTHSciVr5Qa3AoAfh1rnKtxkxyKm4COYOAiw1xZksPdXSvsX9am6B9G0CGKSExOV73kG0YJdvyKmxZeHOrWiKq3HpIy6HvgVSnSBA8Vh2mvmXCYiO0cRgEHxA4cL0QYAQ&sig=AOD64_24smDJ6p-VzMuSnh5XT_AvVYimWw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C9eMQN4MEaoL2Js6rodAP_9Tl8Q6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2QFP0HGjUBjq0S8Dud_LSMjhdTEN-3nmhp-oGZ4MqVjNykvvpAPFLk0anIUTDXQkeA_yJewFxGsGWzJK3OtzYlZxRfVSvzL-KiHiIMyjvNARyRGFimCr7nMvYW9aOAr8bu2wxHn5PFI40PGARm3UA0RbKnVBtriSuIfZR7vCp0yDq2mBaQkm-TpbjmMMJPnPEAKyNvvwoa2yZOvYouLy26ySsKF5hBjvZjQlNjjQb5iJG38fclFeBFEUBn8j4ytGg-Dw3dcBsTiV4lNkWbVSFUc7fUh2XSf8z6fawATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYh8Te2bW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIjvTe2bW2lAMVzlUIBB1_ajnu8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE&num=1&cid=CAQS0gEABaugfSx3Ww5QPWb2FK7e-XImN1gedYvrhT_n6Wdzh3xYfJKLVQ1oS1kTQjWw29ADzz2h3tSSyW63SJJ89907LyRX5tBwN2eCQUrY6mVt_Naq2tVJeBjhrJvBAOz2dVj1XU-VBE3Gqyj2JCCTjMpxdWosCyTHSciVr5Qa3AoAfh1rnKtxkxyKm4COYOAiw1xZksPdXSvsX9am6B9G0CGKSExOV73kG0YJdvyKmxZeHOrWiKq3HpIy6HvgVSnSBA8Vh2mvmXCYiO0cRgEHxA4cL0QYAQ&sig=AOD64_24smDJ6p-VzMuSnh5XT_AvVYimWw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C9eMQN4MEaoL2Js6rodAP_9Tl8Q6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2QFP0HGjUBjq0S8Dud_LSMjhdTEN-3nmhp-oGZ4MqVjNykvvpAPFLk0anIUTDXQkeA_yJewFxGsGWzJK3OtzYlZxRfVSvzL-KiHiIMyjvNARyRGFimCr7nMvYW9aOAr8bu2wxHn5PFI40PGARm3UA0RbKnVBtriSuIfZR7vCp0yDq2mBaQkm-TpbjmMMJPnPEAKyNvvwoa2yZOvYouLy26ySsKF5hBjvZjQlNjjQb5iJG38fclFeBFEUBn8j4ytGg-Dw3dcBsTiV4lNkWbVSFUc7fUh2XSf8z6fawATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYh8Te2bW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIjvTe2bW2lAMVzlUIBB1_ajnu8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE&num=1&cid=CAQS0gEABaugfSx3Ww5QPWb2FK7e-XImN1gedYvrhT_n6Wdzh3xYfJKLVQ1oS1kTQjWw29ADzz2h3tSSyW63SJJ89907LyRX5tBwN2eCQUrY6mVt_Naq2tVJeBjhrJvBAOz2dVj1XU-VBE3Gqyj2JCCTjMpxdWosCyTHSciVr5Qa3AoAfh1rnKtxkxyKm4COYOAiw1xZksPdXSvsX9am6B9G0CGKSExOV73kG0YJdvyKmxZeHOrWiKq3HpIy6HvgVSnSBA8Vh2mvmXCYiO0cRgEHxA4cL0QYAQ&sig=AOD64_24smDJ6p-VzMuSnh5XT_AvVYimWw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C9eMQN4MEaoL2Js6rodAP_9Tl8Q6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2QFP0HGjUBjq0S8Dud_LSMjhdTEN-3nmhp-oGZ4MqVjNykvvpAPFLk0anIUTDXQkeA_yJewFxGsGWzJK3OtzYlZxRfVSvzL-KiHiIMyjvNARyRGFimCr7nMvYW9aOAr8bu2wxHn5PFI40PGARm3UA0RbKnVBtriSuIfZR7vCp0yDq2mBaQkm-TpbjmMMJPnPEAKyNvvwoa2yZOvYouLy26ySsKF5hBjvZjQlNjjQb5iJG38fclFeBFEUBn8j4ytGg-Dw3dcBsTiV4lNkWbVSFUc7fUh2XSf8z6fawATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYh8Te2bW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIjvTe2bW2lAMVzlUIBB1_ajnu8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE&num=1&cid=CAQS0gEABaugfSx3Ww5QPWb2FK7e-XImN1gedYvrhT_n6Wdzh3xYfJKLVQ1oS1kTQjWw29ADzz2h3tSSyW63SJJ89907LyRX5tBwN2eCQUrY6mVt_Naq2tVJeBjhrJvBAOz2dVj1XU-VBE3Gqyj2JCCTjMpxdWosCyTHSciVr5Qa3AoAfh1rnKtxkxyKm4COYOAiw1xZksPdXSvsX9am6B9G0CGKSExOV73kG0YJdvyKmxZeHOrWiKq3HpIy6HvgVSnSBA8Vh2mvmXCYiO0cRgEHxA4cL0QYAQ&sig=AOD64_24smDJ6p-VzMuSnh5XT_AvVYimWw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C9eMQN4MEaoL2Js6rodAP_9Tl8Q6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2QFP0HGjUBjq0S8Dud_LSMjhdTEN-3nmhp-oGZ4MqVjNykvvpAPFLk0anIUTDXQkeA_yJewFxGsGWzJK3OtzYlZxRfVSvzL-KiHiIMyjvNARyRGFimCr7nMvYW9aOAr8bu2wxHn5PFI40PGARm3UA0RbKnVBtriSuIfZR7vCp0yDq2mBaQkm-TpbjmMMJPnPEAKyNvvwoa2yZOvYouLy26ySsKF5hBjvZjQlNjjQb5iJG38fclFeBFEUBn8j4ytGg-Dw3dcBsTiV4lNkWbVSFUc7fUh2XSf8z6fawATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYh8Te2bW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIjvTe2bW2lAMVzlUIBB1_ajnu8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE&num=1&cid=CAQS0gEABaugfSx3Ww5QPWb2FK7e-XImN1gedYvrhT_n6Wdzh3xYfJKLVQ1oS1kTQjWw29ADzz2h3tSSyW63SJJ89907LyRX5tBwN2eCQUrY6mVt_Naq2tVJeBjhrJvBAOz2dVj1XU-VBE3Gqyj2JCCTjMpxdWosCyTHSciVr5Qa3AoAfh1rnKtxkxyKm4COYOAiw1xZksPdXSvsX9am6B9G0CGKSExOV73kG0YJdvyKmxZeHOrWiKq3HpIy6HvgVSnSBA8Vh2mvmXCYiO0cRgEHxA4cL0QYAQ&sig=AOD64_24smDJ6p-VzMuSnh5XT_AvVYimWw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C9eMQN4MEaoL2Js6rodAP_9Tl8Q6e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2QFP0HGjUBjq0S8Dud_LSMjhdTEN-3nmhp-oGZ4MqVjNykvvpAPFLk0anIUTDXQkeA_yJewFxGsGWzJK3OtzYlZxRfVSvzL-KiHiIMyjvNARyRGFimCr7nMvYW9aOAr8bu2wxHn5PFI40PGARm3UA0RbKnVBtriSuIfZR7vCp0yDq2mBaQkm-TpbjmMMJPnPEAKyNvvwoa2yZOvYouLy26ySsKF5hBjvZjQlNjjQb5iJG38fclFeBFEUBn8j4ytGg-Dw3dcBsTiV4lNkWbVSFUc7fUh2XSf8z6fawATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYh8Te2bW2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIjvTe2bW2lAMVzlUIBB1_ajnu8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE&num=1&cid=CAQS0gEABaugfSx3Ww5QPWb2FK7e-XImN1gedYvrhT_n6Wdzh3xYfJKLVQ1oS1kTQjWw29ADzz2h3tSSyW63SJJ89907LyRX5tBwN2eCQUrY6mVt_Naq2tVJeBjhrJvBAOz2dVj1XU-VBE3Gqyj2JCCTjMpxdWosCyTHSciVr5Qa3AoAfh1rnKtxkxyKm4COYOAiw1xZksPdXSvsX9am6B9G0CGKSExOV73kG0YJdvyKmxZeHOrWiKq3HpIy6HvgVSnSBA8Vh2mvmXCYiO0cRgEHxA4cL0QYAQ&sig=AOD64_24smDJ6p-VzMuSnh5XT_AvVYimWw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwu3e2bW2lAMVzlUIBB1_ajnuEAEYASAAEgIvqfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWnmh3jwIDzEULwKWaZRBQxRMaGHWL2GB_4DzGcFXW9mm6UhJpONRwX5p5UApkMo2Q46EesW_ULLr6V0UABMwxBvTxiXUudcf49OqYTdCg5O-Rxm3o2QjvAujxmpcqAqbl8OHXxUJG0pdrxiILHKPBDEGNGv-ubhSiRTJsCL7_7BVP1oI2z0EEOfjTjezxqk6qOnMhH9k0ABNqDMclbt5Pcaf5-WwUEQNeFKNmfBH_dFw31IqXMps3W2-YNObEMT5NjHxmogzOJ2hUL4XwR0f6VUExdc4Jnfsen9pKC_CUA1IoBGlshFgitS50ig-z7jRZp2YeT0SL-iGPwYfeb4ZuOCJqTQqo650zkq2PK5D3D_cYZe12noYd9El8skpWMR4AA62iJ-mu3feQAZjH3e1uJ6kg7C2KoNaISMPFldoluAuCEUR9pD5hEQo6ZqOehrhWB_lEQnYdCUtmb-5XaaJ2hSBKwUC0tzZOfWFpm3BCoiQnxWXsvBQPv90BFDlLtYTC4iY_w9HjLycoO25fg__2p-4RWisc_1xbHX8bGRZL71UJm7Xpvp6Nidc7NPc4Wm8QCWcd9CbN3ibjlqGfQnN6h94ZCE7fSIAKyVoqyqpJ9le6Hp9dBIZUpyrVp_ZNX_yP9LjEEELkbGwpsx6akhUMimCLIFOUoT-Kvun_ZQ4iOkBayAUTfwcZQVHzK0PIjHuON9_RWjEwedRiTkade54edHMi4yUVxMIazMU5YTDzyAxoyWmgfGchMeazPp1a5PF3A_LeWKnx16Nn63D6DzIZVegXXCf9ZQuPdSR39TABPcbQeWYiFkgonHYYWusMIX6d9vKAwnczzc3blCtPG0MuKb2MfEIHZms261ICiD1yMGWAQb6UaZq0OvAYY9tjaLidM_AgrbzmYx_xgMh1akn6tWPV_6FRoc5E8JdjPVwaSVtSqBAyQBfuhRe_-6MgN6vOZRBTaap2ry6gcPsWaSNcILLnVOcSHqO1sEyQ_P4A3PANXKh5dZrVXg-nC8rfpTm-QPJqnubNdHv9MowRL3lCw9O8PZ3lWpZes6DtUhC2DFMLCOxoIe5NPfgq0dyeE6cZ18dt1Ww_HRFORU9acQVlNYMm68vVQh9XsbjqGCqL2YPcwRO_j-GhX8XkK7dKrSB6VD7W2OyjyicIcOXQHkJniiU9nWRfyTJgu-LbS2AEm7n-Z0wqltZf3uXmAcz6h8k2vfSv8E4jJ4hYncHNAxTHmaDaEsenlQbu4yBLAmwkOIsqMu8wNb6bWHeZ_9ZDuLDiI3gS_tQOTBgYdeRzfqPUbqW0pftVoTIQU7gjPesyCV2xNpDWuNK-_WsKOBWN4NMtySVIyf4IYoSkXqXpCypTffYgMtGkau5T2R7hM63YoFNK-6_je7OSSkg8I5NNHTnSYQA4ZB7R0J8bjmvpZqdO1nUhk88nB-nqtZxiPyOYcfF7RN_QWvX40FV-NLJ5-liNdBDCuNhUNEgglPliA6rv-bw_7dY9KY9Mdi8E1qCQ6SGXb-hGr60hsij-F7IYWVIT5v5eUa8A8OXZMUf8aZDRMO-EgbQaNmWh8BErnFaEFR3kNL6A-sPUlBcP1r-9ypYfgGvY_lYT5UvM7YLInGJnfOjwcCIOVYZf58zi9018uwYu98KUYCrwBV4Na3WHOWNaolbN6kN1MWd2WxacRDkOaW_btv-UCDmwbEqHGppG8ZYfa3TxAoeyzuXY6PQrH5uH5a9R9nVRdBsjznDdXCjN00cBSocubSJvPXFDgHAPZF9TI-6SKGQVWaemPk69iSTMSs6cb15RDe_6KxrOIMEEJzv2VjwLKyqYcZp16vMANEDZOvGL9175vdWKcw_BVnctfuI7RZlXqrCE5aJtIFBFN4BN4laADKEhx1sBuyzSMs4KXnjc1ybwVhjKE-yy7VGsguHnfYmSDciJLaxNaf6OrQCINY048YhUu1SqTZyfd0anglRRSXHliLswLyw8stBF0rdMJDSW8Sx654tzTYKZZRKlB9IUoqHT7FeVi5-agj6xcJfj_x0eOHBi7Yxp9fJ71NfBBCWJGJ8V1c0fBy9mel3OItNOCSz1g5JlOVd6q9nUEB5Gjk1F3B4V2HBMvuPx7x0hNe2JYIpyzaAQGsiLH6D9PMjvjomsbW7nR6B_mjDAn7XuirNXBELVyHEg7NmOs4ctNszg1gTnw9HfH_jgMINxkV39i8C0Yp1pmNiEQNjnvyLMRj43MZAy9oTL9sw92K0x4Cwc_s9mmSoqdAAqnZHqxS1LWHoMJWz9EhoJdwzWsFPtlJ35objGGYdlIne51fVg17nqQNK4E2aCoRcNDSc3yE6lXvE_1qdiXxu4qNGZcrLKu9Z7hAq3-aTLDLx_kx6V-UNp2VnNarZPl5cJtvNn23F0FFEs5&opi=122715837)

**#include <[stdlib.h](https://linux.die.net/include/stdlib.h)>  
#include <bsd/vis.h>**

*char **

**vis** ( *char *dst* , *int c* , *int flag* , *int nextc* );

*int*

**strvis** ( *char *dst* , *const char *src* , *int flag* );

*int*

**strnvis** ( *char *dst* , *const char *src* , *size_t size* , *int flag* );

*int*

**strvisx** ( *char *dst* , *const char *src* , *size_t len* , *int flag* );

: 
  ## Description

The **vis** () function copies into *dst* a string which represents the character *c* . If *c* needs no encoding, it is copied in unaltered. The string is NUL terminated and a pointer to the end of the string is returned. The maximum length of any encoding is four characters (not including the trailing NUL); thus, when encoding a set of characters into a buffer, the size of the buffer should be four times the number of characters encoded, plus one for the trailing NUL. The *flag* parameter is used for altering the default range of characters considered for encoding and for altering the visual representation. The additional character, *nextc* , is only used when selecting the VIS_CSTYLE encoding format (explained below).

The **strvis** (), **strnvis** () and **strvisx** () functions copy into *dst* a visual representation of the string *src* . The **strvis** () function encodes characters from *src* up to the first NUL. The **strnvis** () function encodes characters from *src* up to the first NUL or the end of *dst* , as indicated by *size* . The **strvisx** () function encodes exactly *len* characters from *src* (this is useful for encoding a block of data that may contain NULs). All three forms NUL terminate *dst* , except for **strnvis** () when *size* is zero, in which case *dst* is not touched. For **strvis** () and **strvisx** (), the size of *dst* must be four times the number of characters encoded from *src* (plus one for the NUL). **strvis** () and **strvisx** () return the number of characters in *dst* (not including the trailing NUL). **strnvis** () returns the length that *dst* would become if it were of unlimited size (similar to **[snprintf](https://linux.die.net/man/3/snprintf)** (3) or **[strlcpy](https://linux.die.net/man/3/strlcpy)** (3)). This can be used to detect truncation but it also means that the return value of **strnvis** () must not be used without checking it against *size* .

The encoding is a unique, invertible representation composed entirely of graphic characters; it can be decoded back into the original form using the **[unvis](https://linux.die.net/man/3/unvis)** (3) or **strunvis** (3) functions.

There are two parameters that can be controlled: the range of characters that are encoded, and the type of representation used. By default, all non-graphic characters except space, tab, and newline are encoded (see **[isgraph](https://linux.die.net/man/3/isgraph)** (3)). The following flags alter this:

```
VIS_GLOB'            Also encode magic characters recognized by  glob (3)('*', '?', '[') and '#'.
```

: 
  VIS_SP' Also encode space.
  
  VIS_TAB' Also encode tab.
  
  VIS_NL' Also encode newline.
  
  VIS_WHITE  
  Synonym for VIS_SP | VIS_TAB | VIS_NL.
  
  VIS_SAFE' Only encode ''unsafe'' characters. These are control characters which may cause common terminals to perform unexpected functions. Currently this form allows space, tab, newline, backspace, bell, and return -- in addition to all graphic characters -- unencoded.
  
  There are three forms of encoding. All forms use the backslash '\' character to introduce a special sequence; two backslashes are used to represent a real backslash. These are the visual formats:
  
  (default)  
  Use an 'M' to represent meta characters (characters with the 8th bit set), and use a caret '^' to represent control characters (see **[iscntrl](https://linux.die.net/man/3/iscntrl)** (3)). The following formats are used:
  
  \^C' Represents the control character 'C'. Spans characters '\000' through '\037', and '\177' (as '\^?').
  
  \M-C  
  Represents character 'C' with the 8th bit set. Spans characters '\241' through '\376'.
  
  \M^C  
  Represents control character 'C' with the 8th bit set. Spans characters '\200' through '\237', and '\377' (as '\M^?').
  
  \040  
  Represents ASCII space.
  
  \240  
  Represents Meta-space.
  
  VIS_CSTYLE  
  Use C-style backslash sequences to represent standard non-printable characters. The following sequences are used to represent the indicated characters:
  
  \a - BEL (007)  
  \b - BS (010)  
  \f - NP (014)  
  \n - NL (012)  
  \r - CR (015)  
  \s - SP (040)  
  \t - HT (011)  
  \v - VT (013)  
  \0 - NUL (000)
  
  When using this format, the *nextc* parameter is looked at to determine if a NUL character can be encoded as '\0' instead of '\000'. If *nextc* is an octal digit, the latter representation is used to avoid ambiguity.

```
VIS_OCTAL
```

: 
  Use a three digit octal sequence. The form is '\ddd' where *d* represents an octal digit.
  
  There is one additional flag, VIS_NOSLASH, which inhibits the doubling of backslashes and the backslash before the default format (that is, control characters are represented by '^C' and meta characters as 'M-C'). With this flag set, the encoding is ambiguous and non-invertible.
  
  ## See Also

**unvis** (1), **vis** (1), **[snprintf](https://linux.die.net/man/3/snprintf)** (3), **[strlcpy](https://linux.die.net/man/3/strlcpy)** (3), **[unvis](https://linux.die.net/man/3/unvis)** (3)

## History

The **vis** (), **strvis** () and **strvisx** () functions first appeared in 4.4BSD. The **strnvis** () function first appeared in OpenBSD 2.9.

BSD April 14, 2013 BSD
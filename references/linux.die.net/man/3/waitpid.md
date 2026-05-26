---
title: waitpid(3) - Linux man page
source: "https://linux.die.net/man/3/waitpid"
---

# waitpid(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

wait, waitpid - wait for a child process to stop or terminate

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNRFl4SktJczVRREZZU2U3Z0VkWTVFYm9nGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKLfy8fX7_____wEwt_Lx9QM4AUABSABQARLPEArAEGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3RZSTgyMDJsSGZyc0dhN0pod0tXRXRKd2FHN0ZZczNSTGVOTW0tWmpDUG1XWDNIbkctQUhHYS16SmtjUmkwZ09WQTVQZXVkU2lzUFkxNEJmZkEzWWMwQnQ1RTlhLUo3RnJSalNLOXhpcG5QRnpvLXlFYWlHQ2pkRXBYc0ZXWjZuQTJGRHlJd2lzNHQ1N3VIOVJ2RXdxLWpqSDVYZ05pVXN2Z1B0MHBJMGozSHZvZ0xXTDFIWDVBYThSdjY1Wmk5Vk90LVFpcHFFTzd0eU5jRndDVlBITndpT3dqSlI1UVNJcXhLZzVfdUxYbDFRMi1pVFJYRHpoS1NqX09JVy1tc2lwcVIycHRYRlZXTWdiZ0hjZllKX2Z6b05RekszbTZ0b3pjVFdsOUdpZmdQOXhMWk5DeU4wSzlzNE92SHdDZ0lTb2lUTHhYQlpqekxMOGZ6Nk5NR1ZyWFZqaTV4Tk9meWppdUhnVmNWVk5teVZsVVZHblktWTM2RlRIbl9zVVRJZ2RLY1p0RkhMSGtJM3AzdUdLNXhGMDQxaXZGeVR2RF9DNzZfNVM1cHBfcnFaUno4UWxXRF9TUHd3TDhlX2hQMi02ZEdTbmRmc3Z5b3FJVndnNmRfU0I2elBxOFMyVUxid3Q2eVZXWVNXdUJxNWQ4WEJacWszOEY3VWhQbElldElveEpWNUV1V3ozNmFwMTdjV3g5ems5bzBlZzZOS2U0c0hkZTNBVEhMQlU2V0I2d0dyQkp3WUFrN1NhbERxcThvNVJQemRodS1SSkdRLUMwaWNpMGkxazlaeEN4dWczTU00SmtXVFcwRklIVUNFOTVpZnVJQW1odWVLcTZoOEZXTWRfSEFGQUw5UlVXR1FXdzRXN2dlUTFLZi1nTk9xenptOThtbmpUQk1zYk05ZHhXSWY3V3lwQ01CYW1yUTh0TkI4Y0NTWkJOcFI2aHdtSVpYQ3d0eDRRdjZTM1k4eTNFVWx6RTAyUlctQUN0RjRSYzZPWmFHUGNZUVJfRmZubmFhNFlRYlZzUVB4WmtjM2t6Ul9sSjN1b3RidkFORXFHdTRRLUhqWmxNcHhMZXdwaEFZQWdzeWtHTkY4YWNNYjhtWU02bUlpQ01rSnVTRGN3eVdJd1pZRkNBUVI3VlRhUmpQM0Nnc1M5Rkt0RkFrelRIbkFOMld3bG5nUDBfazdqa1cyYm15LWp4V3BzSW9SZUZjU1hkdWdVWXBRd0Z5dEtsMWM3U2U3WjdHbThpcjFPSGRYYTRpdEgxNUdxUlRnb3E3bHNHbWQ5ektvUUZLd242bWZTYjFrMTN0U3BXbElhU3Z2MDFEYzdodHp5cFdOZHEtWGpoaVJsd292dzJ1U2NWMmVaWlgtRGY1WjBqR3J3RENWWGF6cjZhQmNZRUJoNDR5dEE2S2VFS0JKTlY4b09MNmtQTkZYLVpjRk1pS2E0aXFQVU9sdXNCaDVMaGRVRDNQNy1FYk5qa0QzMzBERGNIZ1gtUjdfam9BaFlwUFpuakFVa3k1YTJyNnpwaUtwUlB3bkcyM3NaWUpFNUlHaHY1Si04OFBhNHJpamY1eVNHRTZqZkJSLS1lUnlYUmI2N0xneGJObUF3QklPTE0wREJneHRNdFE3Umk4U1NpMjIxOUFYYXEyLUdZN2xVZnZJVjlxdG1DZmhlOGZ3TWxXSGRmd1Q1X1NhMDJyek41UC15TEZZTXdmemk1Y1k5ODNGTXBfeDdua09KV2hJeHRtQzZydE9mRzMyZUgzOE10QVpQaVpIMkFNTWdkVEcyeVd0STJkN3J6VFh2MHVKLURweGZuY3hsS3h6RXgtS3hkUlVnJnNhaT1BTWZsLVlTNTk4UVIwZnBjc2xmRDhBMjJjeFFaODFMSUpWMk43SXFyY3B5VGtweEREQ2J2QjNLZzAxclFNTkZ0Sk5KYXZ6U1V2RzZXRGY2OC0xZVlzRWJacDNhMERsQVl5NmhKeERaNWlIU2JXVlFtVi03U19sczhEMVptWXZwaUdDYWlSU2lLOGY3Qzc4dXkwRXduaDhZWUNZYlJHYndvY1AxWkRaMjVYeUtzMGthWC03OGZSRFZnWjRmV2dRb216Ty1qWlF3YjlRNmcxUWRZV2FCb0ROTkVyX2ZJNHNzWUxOWlMxOFhCX2dyRnItS1NxbG9CemZTQlpXNzNtU2tDc3hBeU5rNjhVSzZuQVlyaE5XMElZYlZVWDY5UUVGUlk2UTUzS2JLUzRKTlhnWW9ydUVCdDh3LWY2b3VLQjZEamdwdFNGM0x6SXRDN0xHSXNKcXVtbHpEalN2MGNPdyZzaWc9Q2cwQXJLSlN6Tk1WdDVUc3RDY1BFQUUmY2lkPUNBUVMwUUVBQmF1Z2ZYWVFXM1BOYlhDWVpRY1FfNW4tMzhHeU94VlNhSno4akcxYUQ4UHd0QnplSzZNVEhEY2JoWWJUWWJBNWxxMEgzM0ozV1NMaFlvdWhTdi1MdjRPcEIwSXNCb3ZCQ2UyWXlpaHVxZHcyS2drSGRrY0NvVWtWcnh4ZXQ1LUZQN2Fyc0MyQjk4WkpJamxTQi1xLWg1WEJoUFJUNktBclZIR3pHQ2NJZXFnZ19GV1JGaTJxVEVySm8yUGxpdDB6RHhnUm10dDBMS0ExQko1X0V6bEtnUHdHOUhValN0amR4UWRXVTgxODN4T1ZaQUNBOHd1LVd3SzByRXlVUzR5LUtqTVFaYjNHVFQ4c3Jkb1lDTFF1a2hnQhIAGgAgASgAMAQ4ABoeChpDTURZeEpLSXM1UURGWVNlN2dFZFk1RWJvZxAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVH98y8ACaoDHHoS9ur8P46LukAqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAnOSP_1mwYM-qAMByAPLBKoE2QFP0PP6-wP731b_0vBoAzDmTKCFp3EBak3fR8KQGD4wS2hWf0Ojg-9dWvhsWkt8OeRxc1BkD6J_n2YGQH8wJK-6qqRiPxM27_5EFUKu6d-g56hnyoMtPcXyZQRBRa4p5YyYyPmKi9PXz9P8oMo19ThQEhEGI1udopHgL-LwYMwO_voB4s3rK-dcUiKf9wEPLRG3osK_fswHl1-73GEGKmSfexMkxc1jbsq3UbGkLlCH4Nwsiwq5Chu50rlhc11LUWZj6B2xFaDb7fuc_RMo8y1vlO6TE15-sv4AwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjb7EkoizlAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMIotzEkoizlAMVhJ7uAR1jkRui8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE&num=1&cid=CAQS0QEABaugfXYQW3PNbXCYZQcQ_5n-38GyOxVSaJz8jG1aD8PwtBzeK6MTHDcbhYbTYbA5lq0H33J3WSLhYouhSv-Lv4OpB0IsBovBCe2Yyihuqdw2KgkHdkcCoUkVrxxet5-FP7arsC2B98ZJIjlSB-q-h5XBhPRT6KArVHGzGCcIeqgg_FWRFi2qTErJo2Plit0zDxgRmtt0LKA1BJ5_EzlKgPwG9HUjStjdxQdWU8183xOVZACA8wu-WwK0rEyUS4y-KjMQZb3GTT8srdoYCLQukhgB&sig=AOD64_1nL0ICJu10tvVX-DQOjF3j1CLQLg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE)[9.9元囤算力，  
Token一站式  
调用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVH98y8ACaoDHHoS9ur8P46LukAqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAnOSP_1mwYM-qAMByAPLBKoE2QFP0PP6-wP731b_0vBoAzDmTKCFp3EBak3fR8KQGD4wS2hWf0Ojg-9dWvhsWkt8OeRxc1BkD6J_n2YGQH8wJK-6qqRiPxM27_5EFUKu6d-g56hnyoMtPcXyZQRBRa4p5YyYyPmKi9PXz9P8oMo19ThQEhEGI1udopHgL-LwYMwO_voB4s3rK-dcUiKf9wEPLRG3osK_fswHl1-73GEGKmSfexMkxc1jbsq3UbGkLlCH4Nwsiwq5Chu50rlhc11LUWZj6B2xFaDb7fuc_RMo8y1vlO6TE15-sv4AwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjb7EkoizlAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMIotzEkoizlAMVhJ7uAR1jkRui8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE&num=1&cid=CAQS0QEABaugfXYQW3PNbXCYZQcQ_5n-38GyOxVSaJz8jG1aD8PwtBzeK6MTHDcbhYbTYbA5lq0H33J3WSLhYouhSv-Lv4OpB0IsBovBCe2Yyihuqdw2KgkHdkcCoUkVrxxet5-FP7arsC2B98ZJIjlSB-q-h5XBhPRT6KArVHGzGCcIeqgg_FWRFi2qTErJo2Plit0zDxgRmtt0LKA1BJ5_EzlKgPwG9HUjStjdxQdWU8183xOVZACA8wu-WwK0rEyUS4y-KjMQZb3GTT8srdoYCLQukhgB&sig=AOD64_1nL0ICJu10tvVX-DQOjF3j1CLQLg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE)[打开](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVH98y8ACaoDHHoS9ur8P46LukAqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAnOSP_1mwYM-qAMByAPLBKoE2QFP0PP6-wP731b_0vBoAzDmTKCFp3EBak3fR8KQGD4wS2hWf0Ojg-9dWvhsWkt8OeRxc1BkD6J_n2YGQH8wJK-6qqRiPxM27_5EFUKu6d-g56hnyoMtPcXyZQRBRa4p5YyYyPmKi9PXz9P8oMo19ThQEhEGI1udopHgL-LwYMwO_voB4s3rK-dcUiKf9wEPLRG3osK_fswHl1-73GEGKmSfexMkxc1jbsq3UbGkLlCH4Nwsiwq5Chu50rlhc11LUWZj6B2xFaDb7fuc_RMo8y1vlO6TE15-sv4AwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjb7EkoizlAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMIotzEkoizlAMVhJ7uAR1jkRui8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE&num=1&cid=CAQS0QEABaugfXYQW3PNbXCYZQcQ_5n-38GyOxVSaJz8jG1aD8PwtBzeK6MTHDcbhYbTYbA5lq0H33J3WSLhYouhSv-Lv4OpB0IsBovBCe2Yyihuqdw2KgkHdkcCoUkVrxxet5-FP7arsC2B98ZJIjlSB-q-h5XBhPRT6KArVHGzGCcIeqgg_FWRFi2qTErJo2Plit0zDxgRmtt0LKA1BJ5_EzlKgPwG9HUjStjdxQdWU8183xOVZACA8wu-WwK0rEyUS4y-KjMQZb3GTT8srdoYCLQukhgB&sig=AOD64_1nL0ICJu10tvVX-DQOjF3j1CLQLg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVH98y8ACaoDHHoS9ur8P46LukAqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAnOSP_1mwYM-qAMByAPLBKoE2QFP0PP6-wP731b_0vBoAzDmTKCFp3EBak3fR8KQGD4wS2hWf0Ojg-9dWvhsWkt8OeRxc1BkD6J_n2YGQH8wJK-6qqRiPxM27_5EFUKu6d-g56hnyoMtPcXyZQRBRa4p5YyYyPmKi9PXz9P8oMo19ThQEhEGI1udopHgL-LwYMwO_voB4s3rK-dcUiKf9wEPLRG3osK_fswHl1-73GEGKmSfexMkxc1jbsq3UbGkLlCH4Nwsiwq5Chu50rlhc11LUWZj6B2xFaDb7fuc_RMo8y1vlO6TE15-sv4AwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjb7EkoizlAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMIotzEkoizlAMVhJ7uAR1jkRui8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE&num=1&cid=CAQS0QEABaugfXYQW3PNbXCYZQcQ_5n-38GyOxVSaJz8jG1aD8PwtBzeK6MTHDcbhYbTYbA5lq0H33J3WSLhYouhSv-Lv4OpB0IsBovBCe2Yyihuqdw2KgkHdkcCoUkVrxxet5-FP7arsC2B98ZJIjlSB-q-h5XBhPRT6KArVHGzGCcIeqgg_FWRFi2qTErJo2Plit0zDxgRmtt0LKA1BJ5_EzlKgPwG9HUjStjdxQdWU8183xOVZACA8wu-WwK0rEyUS4y-KjMQZb3GTT8srdoYCLQukhgB&sig=AOD64_1nL0ICJu10tvVX-DQOjF3j1CLQLg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVH98y8ACaoDHHoS9ur8P46LukAqf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAnOSP_1mwYM-qAMByAPLBKoE2QFP0PP6-wP731b_0vBoAzDmTKCFp3EBak3fR8KQGD4wS2hWf0Ojg-9dWvhsWkt8OeRxc1BkD6J_n2YGQH8wJK-6qqRiPxM27_5EFUKu6d-g56hnyoMtPcXyZQRBRa4p5YyYyPmKi9PXz9P8oMo19ThQEhEGI1udopHgL-LwYMwO_voB4s3rK-dcUiKf9wEPLRG3osK_fswHl1-73GEGKmSfexMkxc1jbsq3UbGkLlCH4Nwsiwq5Chu50rlhc11LUWZj6B2xFaDb7fuc_RMo8y1vlO6TE15-sv4AwATB9KXH5QWIBbrMy-FYgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjb7EkoizlAOxCQsFICQVc6P_gAoBmAsByAsBqg0CQ07IDQHqDRMIotzEkoizlAMVhJ7uAR1jkRui8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE&num=1&cid=CAQS0QEABaugfXYQW3PNbXCYZQcQ_5n-38GyOxVSaJz8jG1aD8PwtBzeK6MTHDcbhYbTYbA5lq0H33J3WSLhYouhSv-Lv4OpB0IsBovBCe2Yyihuqdw2KgkHdkcCoUkVrxxet5-FP7arsC2B98ZJIjlSB-q-h5XBhPRT6KArVHGzGCcIeqgg_FWRFi2qTErJo2Plit0zDxgRmtt0LKA1BJ5_EzlKgPwG9HUjStjdxQdWU8183xOVZACA8wu-WwK0rEyUS4y-KjMQZb3GTT8srdoYCLQukhgB&sig=AOD64_1nL0ICJu10tvVX-DQOjF3j1CLQLg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIwNjEkoizlAMVhJ7uAR1jkRuiEAEYASAAEgJWdvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVgpb2pE0RXZkYaYaYgtv8Q5mmVXT1kM1Wx-gRSylvho73LJJwY4xoGtFSjR5rWvYmXBJbymWT8gI4KXtIg5IyXkCDwTis8L-QduK3-Zo5PbncX7LQn700nPJaWp0XXSJnWcL5r7osGawZ2CM5v_axqh3qqR5nYpyUsG4k4cXd5My4qZGDn-3YOozeve3b3W12kwliX6jaMblqVoVIvCw1r3hfIwq1-D5z2e6iER7dBBX-mHpJAZG1Mi-c-dP6cA5W20sdliQz1vRFTkiiyJBcDUkCEl8b5wtXQSnAgsihAu8blZqMl2Vfef-Llm62XPTFvWI5zOEKdE5w1DhJJd_pkKlTXMzHJBg0jHTQ-RVICDZauSsGyGKneNaZpgKDytwZdCHdWmlzflnVKNLoe6YnLzqmoiUjQqcOBOTAmKKi_SrQnYssP-fORocGi-fN5V414czJmJOPOUiDmhchBrHeAwJOOoJ5FToAD7AJ51crpuSeyMCm8aNz40N7Ly9--PKXq6DOnEVktTNEc9K07xAqw-IQmMAMwklNXIguQV0HCqELIPTyAmFRYGsTzo6umJpycpaLW6UVB9Ip2AgCsdWIohT94vRDv4tVzfOy0urqrOcyPXXlbRHqXaG2p68SeNFaSTTXVqxVbO_sIjAUqfCau7UaiXRDeu0QaYlO8omlE1_PS2iIzQF_fVxouzfSsM7Hc2QPSAlSCgi0-cefFidryz-hY3aAcS0qsW9qSoJ4KtBx8n3GiohA_xRsz54eGgyR4he_2XjQkviKbeEQj5U0TtZ3WPk8EoOZjMcFnNxU1nJUCScxSbC4YWrESSb_qK6EpbVvnWZ4yvDpbWWvb8H_DraZ9KONeDeGKDu0PPn1lTiBr7348bBXSet2Cj8OEbwowxkZtJAT1kbMsl70FLNezYLfM87iY_U2sSlm48yuxuBUEQ1piUnlCp78sAiuRIcM8pTFFUUJ-IkfHtL7_aAbGE1hhmm2_ZeuDbCH6jafK_3DLj_0sC5-tBz88Wsqrd7HtLkqzG-4Gg27hH7y2bOc4gdcbozRtLZJjEeyBWdfZa60A-qvlL4wcdUoFi_Upar8Z1G9y0Uft42zBpIuDSKwqyexxNGrJ1uzsY2XDj1g8iTwhHnjvRnfRTCNwK0ADv9TpUfObFbC5dt0tvnLNkzCdMNCuZjzNnM_a_R8rQLIMSTXleYNRAWl7kvrHWoYc3yXYlXzziSohr8vuspV92BG8oQh599aiqrZuG0KnSl5epFvkblXUSkyzB4Br890NCT3uCRw40epVy5QeGLnw_zYRMdu6JAq7I21_-MFbgZ6bZe1CGZUcGzV3U_GK_1lDvuVL89cQSQk8CLgLRyciJfuN6IjZng1Sar5togaOOS9wgW7mqmY9s0RDWdoPI6s9Ox3Ks_hgbzZBGRKwSwQzuxqEFSzFX4ng4BpGcP9Td-YGx_NjRkanp6GGBLXAO_YKL5B5OuTQJbMeyNp4-BHGvSZ5XPDyMV66Q_FnMq770RQvAwPgmdeqASnv8LUaBDCOeuUSrTcKbKbZvY-EEmzFiGuo4nx4-vG1jW6Cm9rkXWGhwSORHXtKBmWLrioktGlD_9binBUkC0dEUo1pMr4jxK6aKvA8Uh5qNsXNUWVQqO3aPo63KEglWTO2obuL5KFaIOURVMSxWIVbfFCsJCpxwe7M5WwFtBwnKeu17DG-boU40o0nfzmsC6OHt_4tJVqJwK4_jfAaFQqMe09fEKCxlo4qzz5O5-TVF7qHJlwrbky1iiyp_Mn9TKZmTxZl8-AsPUfBYHSIlc1t8MmzCgmgFWp0fah4tmFo2TV2zo8Kixf0uHvPSSD8MHJav4pXif8TRiS_1TNe8Dj_eYgDeSwa9s2oDJIgmJQ9rUxMSQR4RP8_Kt5DZ55EAZ2st_A_-1l_C4bqhaakXxcN_Jj_GL3jfzeLWeIu5KExklz16ArLOCPOmaK-nPN7J9RVi_8RilBOf0heEIdGqWjP-RKXnHwqSwmzts9ItdQM54IbIeHtw0_5qlwuZB5S1y63No7pZhBn9jD5Q0XXyUkU000n3w6Y6BaalHwieYlbChjmBKeLR5lOdDgNvLnDUKbFFfYVcYqT0FpxWsFJwRBIjBbaNeGyovm6akXCbZAR87O5twy6W-W31m4F_v2ECKPMtSecgJ99qlcmjjoThj1lH6-knv1XcMoM33qz3wwLmKh_p5bhf6owus0s1slKMnZZa4bFftKlls73hvpoxL973pTcYJlwmgh1NkWkcTkMJo8O3lNBzPBQUWrPkgK-6qgPaMINnwgDPJobMzQ0gRo5QuHBxZ2oD60AkUjuGejM1J59lXhG1hU3YELDRzCg8fVUce7p0MffkqaxWwsgisxiWwIiU0-dfQd7l4Sx_w&opi=122715837)

**#include <[sys/wait.h](https://linux.die.net/include/sys/wait.h)>  
**

pid_t wait(int * *stat_loc* **);  
** pid_t waitpid(pid_t *pid* **, int *** *stat_loc* **, int** *options* **);  
**

## Description

The *wait* () and *waitpid* () functions shall obtain status information pertaining to one of the caller's child processes. Various options permit status information to be obtained for child processes that have terminated or stopped. If status information is available for two or more child processes, the order in which their status is reported is unspecified.

The *wait* () function shall suspend execution of the calling thread until status information for one of the terminated child processes of the calling process is available, or until delivery of a signal whose action is either to execute a signal-catching function or to terminate the process. If more than one thread is suspended in *wait* () or *waitpid* () awaiting termination of the same process, exactly one thread shall return the process status at the time of the target process termination. If status information is available prior to the call to *wait* (), return shall be immediate.

The *waitpid* () function shall be equivalent to *wait* () if the *pid* argument is ( **pid_t** )-1 and the *options* argument is 0. Otherwise, its behavior shall be modified by the values of the *pid* and *options* arguments.

The *pid* argument specifies a set of child processes for which *status* is requested. The *waitpid* () function shall only return the status of a child process from this set:

*
: If *pid* is equal to ( **pid_t** )-1, *status* is requested for any child process. In this respect, *waitpid* () is then equivalent to *wait* ().

*
: If *pid* is greater than 0, it specifies the process ID of a single child process for which *status* is requested.

*
: If *pid* is 0, *status* is requested for any child process whose process group ID is equal to that of the calling process.

*
: If *pid* is less than ( **pid_t** )-1, *status* is requested for any child process whose process group ID is equal to the absolute value of *pid* .

The *options* argument is constructed from the bitwise-inclusive OR of zero or more of the following flags, defined in the *<[sys/wait.h](https://linux.die.net/include/sys/wait.h)>* header:

WCONTINUED
: The *waitpid* () function shall report the status of any continued child process specified by *pid* whose status has not been reported since it continued from a job control stop.

WNOHANG
: The *waitpid* () function shall not suspend execution of the calling thread if *status* is not immediately available for one of the child processes specified by *pid* .

WUNTRACED
: The status of any child processes specified by *pid* that are stopped, and whose status has not yet been reported since they stopped, shall also be reported to the requesting process.

If the calling process has SA_NOCLDWAIT set or has SIGCHLD set to SIG_IGN, and the process has no unwaited-for children that were transformed into zombie processes, the calling thread shall block until all of the children of the process containing the calling thread terminate, and *wait* () and *waitpid* () shall fail and set *errno* to [ECHILD].

If *wait* () or *waitpid* () return because the status of a child process is available, these functions shall return a value equal to the process ID of the child process. In this case, if the value of the argument *stat_loc* is not a null pointer, information shall be stored in the location pointed to by *stat_loc* . The value stored at the location pointed to by *stat_loc* shall be 0 if and only if the status returned is from a terminated child process that terminated by one of the following means:

1.
: The process returned 0 from *main* ().

2.
: The process called *_exit* () or *exit* () with a *status* argument of 0.

3.
: The process was terminated because the last thread in the process terminated.

Regardless of its value, this information may be interpreted using the following macros, which are defined in *<[sys/wait.h](https://linux.die.net/include/sys/wait.h)>* and evaluate to integral expressions; the *stat_val* argument is the integer value pointed to by *stat_loc* .

WIFEXITED( *stat_val* )
: 
  Evaluates to a non-zero value if *status* was returned for a child process that terminated normally.

WEXITSTATUS( *stat_val* )
: 
  If the value of WIFEXITED( *stat_val* ) is non-zero, this macro evaluates to the low-order 8 bits of the *status* argument that the child process passed to *_exit* () or *exit* (), or the value the child process returned from *main* ().

WIFSIGNALED( *stat_val* )
: 
  Evaluates to a non-zero value if *status* was returned for a child process that terminated due to the receipt of a signal that was not caught (see *<[signal.h](https://linux.die.net/include/signal.h)>* ).

WTERMSIG( *stat_val* )
: 
  If the value of WIFSIGNALED( *stat_val* ) is non-zero, this macro evaluates to the number of the signal that caused the termination of the child process.

WIFSTOPPED( *stat_val* )
: 
  Evaluates to a non-zero value if *status* was returned for a child process that is currently stopped.

WSTOPSIG( *stat_val* )
: 
  If the value of WIFSTOPPED( *stat_val* ) is non-zero, this macro evaluates to the number of the signal that caused the child process to stop.

WIFCONTINUED( *stat_val* )
: 
  Evaluates to a non-zero value if *status* was returned for a child process that has continued from a job control stop.

It is unspecified whether the *status* value returned by calls to *wait* () or *waitpid* () for processes created by *posix_spawn* () or *posix_spawnp* () can indicate a WIFSTOPPED( *stat_val* ) before subsequent calls to *wait* () or *waitpid* () indicate WIFEXITED( *stat_val* ) as the result of an error detected before the new process image starts executing.

It is unspecified whether the *status* value returned by calls to *wait* () or *waitpid* () for processes created by *posix_spawn* () or *posix_spawnp* () can indicate a WIFSIGNALED( *stat_val* ) if a signal is sent to the parent's process group after *posix_spawn* () or *posix_spawnp* () is called.

If the information pointed to by *stat_loc* was stored by a call to *waitpid* () that specified the WUNTRACED flag and did not specify the WCONTINUED flag, exactly one of the macros WIFEXITED(* *stat_loc* ), WIFSIGNALED(* *stat_loc* ), and WIFSTOPPED(* *stat_loc* ) shall evaluate to a non-zero value.

If the information pointed to by *stat_loc* was stored by a call to *waitpid* () that specified the WUNTRACED and WCONTINUED flags, exactly one of the macros WIFEXITED(* *stat_loc* ), WIFSIGNALED(* *stat_loc* ), WIFSTOPPED(* *stat_loc* ), and WIFCONTINUED(* *stat_loc* ) shall evaluate to a non-zero value.

If the information pointed to by *stat_loc* was stored by a call to *waitpid* () that did not specify the WUNTRACED or WCONTINUED flags, or by a call to the *wait* () function, exactly one of the macros WIFEXITED(* *stat_loc* ) and WIFSIGNALED(* *stat_loc* ) shall evaluate to a non-zero value.

If the information pointed to by *stat_loc* was stored by a call to *waitpid* () that did not specify the WUNTRACED flag and specified the WCONTINUED flag, or by a call to the *wait* () function, exactly one of the macros WIFEXITED(* *stat_loc* ), WIFSIGNALED(* *stat_loc* ), and WIFCONTINUED(* *stat_loc* ) shall evaluate to a non-zero value.

If _POSIX_REALTIME_SIGNALS is defined, and the implementation queues the SIGCHLD signal, then if *wait* () or *waitpid* () returns because the status of a child process is available, any pending SIGCHLD signal associated with the process ID of the child process shall be discarded. Any other pending SIGCHLD signals shall remain pending.

Otherwise, if SIGCHLD is blocked, if *wait* () or *waitpid* () return because the status of a child process is available, any pending SIGCHLD signal shall be cleared unless the status of another child process is available.

For all other conditions, it is unspecified whether child *status* will be available when a SIGCHLD signal is delivered.

There may be additional implementation-defined circumstances under which *wait* () or *waitpid* () report *status* . This shall not occur unless the calling process or one of its child processes explicitly makes use of a non-standard extension. In these cases the interpretation of the reported *status* is implementation-defined.

If a parent process terminates without waiting for all of its child processes to terminate, the remaining child processes shall be assigned a new parent process ID corresponding to an implementation-defined system process.

## Return Value

If *wait* () or *waitpid* () returns because the status of a child process is available, these functions shall return a value equal to the process ID of the child process for which *status* is reported. If *wait* () or *waitpid* () returns due to the delivery of a signal to the calling process, -1 shall be returned and *errno* set to [EINTR]. If *waitpid* () was invoked with WNOHANG set in *options* , it has at least one child process specified by *pid* for which *status* is not available, and *status* is not available for any process specified by *pid* , 0 is returned. Otherwise, ( **pid_t** )-1 shall be returned, and *errno* set to indicate the error.

## Errors

The *wait* () function shall fail if:

**ECHILD**
: The calling process has no existing unwaited-for child processes.

**EINTR**
: The function was interrupted by a signal. The value of the location pointed to by *stat_loc* is undefined.

The *waitpid* () function shall fail if:

**ECHILD**
: The process specified by *pid* does not exist or is not a child of the calling process, or the process group specified by *pid* does not exist or does not have any member process that is a child of the calling process.

**EINTR**
: The function was interrupted by a signal. The value of the location pointed to by *stat_loc* is undefined.

**EINVAL**
: The *options* argument is not valid.

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

A call to the *wait* () or *waitpid* () function only returns *status* on an immediate child process of the calling process; that is, a child that was produced by a single *fork* () call (perhaps followed by an *exec* or other function calls) from the parent. If a child produces grandchildren by further use of *fork* (), none of those grandchildren nor any of their descendants affect the behavior of a *wait* () from the original parent process. Nothing in this volume of IEEE Std 1003.1-2001 prevents an implementation from providing extensions that permit a process to get *status* from a grandchild or any other process, but a process that does not use such extensions must be guaranteed to see *status* from only its direct children.

The *waitpid* () function is provided for three reasons:

1.
: To support job control

2.
: To permit a non-blocking version of the *wait* () function

3.
: To permit a library routine, such as *system* () or *pclose* (), to wait for its children without interfering with other terminated children for which the process has not waited

The first two of these facilities are based on the *wait3* () function provided by 4.3 BSD. The function uses the *options* argument, which is equivalent to an argument to *wait3* (). The WUNTRACED flag is used only in conjunction with job control on systems supporting job control. Its name comes from 4.3 BSD and refers to the fact that there are two types of stopped processes in that implementation: processes being traced via the *ptrace* () debugging facility and (untraced) processes stopped by job control signals. Since *ptrace* () is not part of this volume of IEEE Std 1003.1-2001, only the second type is relevant. The name WUNTRACED was retained because its usage is the same, even though the name is not intuitively meaningful in this context.

The third reason for the *waitpid* () function is to permit independent sections of a process to spawn and wait for children without interfering with each other. For example, the following problem occurs in developing a portable shell, or command interpreter:

> ```
> stream = popen("/bin/true");
> (void) system("sleep 100");
> (void) pclose(stream);
> ```

On all historical implementations, the final *pclose* () fails to reap the *wait* () *status* of the *popen* ().

The status values are retrieved by macros, rather than given as specific bit encodings as they are in most historical implementations (and thus expected by existing programs). This was necessary to eliminate a limitation on the number of signals an implementation can support that was inherent in the traditional encodings. This volume of IEEE Std 1003.1-2001 does require that a *status* value of zero corresponds to a process calling **_exit** (0), as this is the most common encoding expected by existing programs. Some of the macro names were adopted from 4.3 BSD.

These macros syntactically operate on an arbitrary integer value. The behavior is undefined unless that value is one stored by a successful call to *wait* () or *waitpid* () in the location pointed to by the *stat_loc* argument. An early proposal attempted to make this clearer by specifying each argument as * *stat_loc* rather than *stat_val* . However, that did not follow the conventions of other specifications in this volume of IEEE Std 1003.1-2001 or traditional usage. It also could have implied that the argument to the macro must literally be * *stat_loc* ; in fact, that value can be stored or passed as an argument to other functions before being interpreted by these macros.

The extension that affects *wait* () and *waitpid* () and is common in historical implementations is the *ptrace* () function. It is called by a child process and causes that child to stop and return a *status* that appears identical to the *status* indicated by WIFSTOPPED. The *status* of *ptrace* () children is traditionally returned regardless of the WUNTRACED flag (or by the *wait* () function). Most applications do not need to concern themselves with such extensions because they have control over what extensions they or their children use. However, applications, such as command interpreters, that invoke arbitrary processes may see this behavior when those arbitrary processes misuse such extensions.

Implementations that support **core** file creation or other implementation-defined actions on termination of some processes traditionally provide a bit in the *status* returned by *wait* () to indicate that such actions have occurred.

Allowing the *wait* () family of functions to discard a pending SIGCHLD signal that is associated with a successfully waited-for child process puts them into the *sigwait* () and *sigwaitinfo* () category with respect to SIGCHLD.

This definition allows implementations to treat a pending SIGCHLD signal as accepted by the process in *wait* (), with the same meaning of "accepted" as when that word is applied to the *sigwait* () family of functions.

Allowing the *wait* () family of functions to behave this way permits an implementation to be able to deal precisely with SIGCHLD signals.

In particular, an implementation that does accept (discard) the SIGCHLD signal can make the following guarantees regardless of the queuing depth of signals in general (the list of waitable children can hold the SIGCHLD queue):

1.
: If a SIGCHLD signal handler is established via *sigaction* () without the SA_RESETHAND flag, SIGCHLD signals can be accurately counted; that is, exactly one SIGCHLD signal will be delivered to or accepted by the process for every child process that terminates.

2.
: A single *wait* () issued from a SIGCHLD signal handler can be guaranteed to return immediately with status information for a child process.

3.
: When SA_SIGINFO is requested, the SIGCHLD signal handler can be guaranteed to receive a non-NULL pointer to a **siginfo_t** structure that describes a child process for which a wait via *waitpid* () or *waitid* () will not block or fail.

4.
: The *system* () function will not cause a process' SIGCHLD handler to be called as a result of the *fork* ()/ *exec* executed within *system* () because *system* () will accept the SIGCHLD signal when it performs a *waitpid* () for its child process. This is a desirable behavior of *system* () so that it can be used in a library without causing side effects to the application linked with the library.

An implementation that does not permit the *wait* () family of functions to accept (discard) a pending SIGCHLD signal associated with a successfully waited-for child, cannot make the guarantees described above for the following reasons:

Guarantee #1
: 
  Although it might be assumed that reliable queuing of all SIGCHLD signals generated by the system can make this guarantee, the counter-example is the case of a process that blocks SIGCHLD and performs an indefinite loop of *fork* ()/ *wait* () operations. If the implementation supports queued signals, then eventually the system will run out of memory for the queue. The guarantee cannot be made because there must be some limit to the depth of queuing.

Guarantees #2 and #3
: 
  These cannot be guaranteed unless the *wait* () family of functions accepts the SIGCHLD signal. Otherwise, a *fork* ()/ *wait* () executed while SIGCHLD is blocked (as in the *system* () function) will result in an invocation of the handler when SIGCHLD is unblocked, after the process has disappeared.

Guarantee #4
: 
  Although possible to make this guarantee, *system* () would have to set the SIGCHLD handler to SIG_DFL so that the SIGCHLD signal generated by its *fork* () would be discarded (the SIGCHLD default action is to be ignored), then restore it to its previous setting. This would have the undesirable side effect of discarding all SIGCHLD signals pending to the process.

## Future Directions

None.

## See Also

*exec* (), *exit* (), *fork* (), *waitid* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[signal.h](https://linux.die.net/include/signal.h)>* , *<[sys/wait.h](https://linux.die.net/include/sys/wait.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[perlos2](https://linux.die.net/man/1/perlos2)** (1)
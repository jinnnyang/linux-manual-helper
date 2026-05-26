---
title: "va_copy(3): variable argument lists - Linux man page"
source: "https://linux.die.net/man/3/va_copy"
---

# va_copy(3) - Linux man page

## Name

stdarg, va_start, va_arg, va_end, va_copy - variable argument lists

## Synopsis

**#include <stdarg.h>**

**void va_start(va_list** *ap* **,** *last* **);** *  
type* **va_arg(va_list** *ap* **,** *type* **);  
void va_end(va_list** *ap* **);  
void va_copy(va_list** *dest* **, va_list** *src* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPN0k2N1dOdHBRREZYMEY3d0lkQTU4SU5nGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES3RAKzhBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzV0JnSzYzR3pWWkRhb0VpaFRMLVFiUDNzR1lpNXB0cmdXY1BtZU43V0RURjhDR25DbWM4RGNTNUVuM1hDRXNVZk1QOWViTFJ4WlktVVBoa2dCRXhLbHFIMjNnNWN3d3kzMXdudUFPd0RjZmI5bU9Qa2plNjhPT0JyRTl0VjV1TjFOOVNRYXMyTWdYT3c1V0E0R2doLXQtdkRWbFI4dVg0ZDBjTDJqakNaMy1OcTlpb0p5Z3ZOelphR1dSOGkzM0tlQW9iU0NDRVNNc01KZkwyX3lvYmpjRFNqQnY1RFFTYjBza3ExODh5bnB3emxVcUhicFI5SHRrYm55Z2ktQWtKZ1hLLTUyeFFvTjN6S3FINGZtcGxUb2luSXB4ZEJ1SURJT1ZVQnF5VE5vWFpiZldZeFh4QVN4bDNZSmR0UktHWkFvZEUzdlhwWmQ0ZFlUSnRzcWc4cW5TNGZLblZMcXJmcmZ4U0VOdVR1NTI1RGVfeGNaaUhXMDl6MDFwYmg2aWZoWENRb0VEcnJZenBkQ2Z3QUZwYk9YT2NPRXJnZFZnam5aOF9RYlIycnhXb1Q1SEc1M0FsR0lGRDBUTEgxSmhRN2JpeWRlRDFKOHctakxKUlhCX2t4VmFId1YzU1F1NFBIbkxoVXpyVDItZlZHWjVZM0RvLXpQVFpwMG5kbFJUdkhyNVo5d19RSGJBcnZvOUg0ZHlPSm1aQ0ZZbFJldUQ1cHhWZFN2NWlMVXpZZ2ZIU3RhVUFMakl0eTFmSWdFdWZOQTZnRmFKbTdKQ19EZEl6MG1vYWl4RWZrQnhQaWpjMThyVllHNVdPMFBXd1NXbHFDRkFCVHJIeWwzTU5KT0dkYVVkQm9KZGd1WlRmMzZHWlpiZTJMcWNyUG9GenBReVBXRWlSUjl2N3NTdF84US1NdUt1Z05ob0xzRU1FWmQyWkxmVndTOExHbHpXZldEOG9DalZwdzU3SHlPb19kUHlQQVk1emFqVTZQUVZDS29TUGk1WUlyZGo0Y21YcUJ1elJ4QlVmb1ZTT2d0UG02RXREc1k4bmhtRlJHblllRmlXVkpFZWJJUnlCR05RUUtiZFY0VGo3bzR6M3BhRVAwTjZCdlV6RlRFaGFvNzN4al9WeTVyTkFrZ2EtbnpreFk2bTNMTl8zZVlXUVp2TEo1X1lNbjJ5d282a2hZSGtuVkV0ZzBDdWdiSWNQVHc1QlJNbnhUdFhqeVJvcnFmdml2UnIwVlduQnp3OVJ2VzByN1NoaUthQ1NiRnNENGc3UnNCbUVBUlF4TUVWeU9TUzRqNEVMeUlyQ2hCejlaMzdBWFFrZkVNYVNqam1xMlhJWVdmOEltVmtBR1lsNHRUMTVoMEVTSmo1ZWgtWUpoRGIwSmxqX20wZUNrLUJFNHUwLTFKRDQwWlBwOThIejNiRGhydWhUeVVIcHRHdmRsVWJHY1oyaGNJd2xaRjhFOHk0V2xoaml1U25ELUlhalpuaVVnS3VrUXUzVkQycUpHdVVpUXhwbUFZUTdvRUdOSjZ2R0xrektxTVl3QW9LUmYxTTBKa2hpLVBGN3VTTDlGZ181Wlh5X09EaGZZbF9jWVVsWEh4c1VoUDA1VkZ5cnBydm5OY1REU3NMNkpUMzBRNExJZk92YmtiYXdzdDNJTTF3eHhTSXBfSmRBcjNDQWZZMG44V0hUV2xEMjRGbjJKYno4YzNXaVpETm5MNnNBTDJ1SmNnaXBxelJienkyYXg4N1NMRUlfQnc5TWhqVjhteUxXNnFSRlNRdWx6OElHWEZkYkI2R3VsM0FrNGV4SXgxMi0xSjZWVS1hWmdCaEhoUkZCU2hmMk8wdF9Ba3ZnJnNhaT1BTWZsLVlSNF9STWdVcHZaQVJ2UmxXUXIwaEpURkpYMWhsSWN1NUJaNUNMSkh6OHduQXhpcWRNcklzVkwxN204bWQtNlZBSTN4VE1Hby1jRjBZRzB2a2Z4VWpKa1R0d05hb2NQSXpKMzJmUzJ3RmVYeWJVbXFaZjA0amthYmZ2TTlsVWFRNi1mb1FJeThyWFVNU1Q4R25DV19vYTdoLTJ0RkJlZnA5aW1NZDdoWGNnNzJiZGg0NlgtUTZldGRlNkp5bm5jLWdYb01WN3JqSllTSkdDUG9ab1J1TnNSMGR6a3ItRTVTYVhqeXB4U0xiRzdhYjRCeG90clE1Rk9pWV9CWUo0N1hTdWUxdi1pYnkzZkkzN3FvZW1ucjlFVzhhTjJoOVg2S3h3dTRsNW14M1dHa3lNOWl2bW1RM1JlTHhKc3JvM0R4MUxabWxnT1UwbEFtVjhadHFiczlGN3JWTGsmc2lnPUNnMEFyS0pTeksyZ2k2ZXFYbEVyRUFFJmNpZD1DQVFTMGdFQUJhdWdmU19pTVE1RHhVNEZ1bXRmWlI2MUV2anBKZm9EcFEtNFJhYWFsclcxUTB5SlVzNDBaYXNVMlFrZEhOMlJVT1hrakQxQXlsMVRJNHN3aG5aX3FScmNVM1MtalFTOGlYa0hOWGZJZ3RHSWpBU0FPVXYxZWZyOHlVQ0FnVnNkTUFzamw0VDhXWEF5Tng0SndYRDRPVTc5ZjNpUm53dHROMVVMaXJUOVF1aUhxVmlxSllCaU9GY0c4OTR5LWtmamRRT3o4b2hCZ1ZXbXN3UVJHNEx0ZmRTZnZrM2N5ZXJMNWo0aVBLdGhLenBTbjZqamMzZ2ZGbW1obDN4Qng2MmxDM0I5LXJDMHdiWG42ZTZPYUVBZ0V5NFlBURIAGgAgASgAMAQ4ABoeChpDTzdJNjdXTnRwUURGWDBGN3dJZEE1OElOZxAF" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Cn2aS-lgEau7jOP2KvMcPg76isAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAhFZw92Pw4M-qAMByAPLBKoE2QFP0D0xeRs7CKWrugKUglOUY910ZU7kpjmfbnygBZpj6ePtFB_4qSwAIYWUFJLBO9MaXsmDxALHFc7tJxiQXGsFKO4z2PSUf6FhQMrWdncW7xsP3lrmUPAFf0CkpfAn4Gd_92SsiTovzIn1a-HsBxb24JPdIDV0bcv5eqtAGoAU72zaEvSFFveSZnZWVsPn5FPJBPmPIV9TdACD0LGru-G7wUplAHpgKCvBqex59z66UqkKf_B5oFwpUK_QzDorBORjMGIKegyuci1c5-g7Zhwqx0fKWG7wecNowATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qnrtY22lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI-87rtY22lAMVfQXvAh0Dnwg28A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs40ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE&num=1&cid=CAQS0gEABaugfS_iMQ5DxU4FumtfZR61EvjpJfoDpQ-4RaaalrW1Q0yJUs40ZasU2QkdHN2RUOXkjD1Ayl1TI4swhnZ_qRrcU3S-jQS8iXkHNXfIgtGIjASAOUv1efr8yUCAgVsdMAsjl4T8WXAyNx4JwXD4OU79f3iRnwttN1ULirT9QuiHqViqJYBiOFcG894y-kfjdQOz8ohBgVWmswQRG4LtfdSfvk3cyerL5j4iPKthKzpSn6jjc3gfFmmhl3xBx62lC3B9-rC0wbXn6e6OaEAgEy4YAQ&sig=AOD64_0AQZk7tAgQyTugWQACiuD20moGJg&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE)[OpenClaw一键部署，开箱即用](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Cn2aS-lgEau7jOP2KvMcPg76isAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAhFZw92Pw4M-qAMByAPLBKoE2QFP0D0xeRs7CKWrugKUglOUY910ZU7kpjmfbnygBZpj6ePtFB_4qSwAIYWUFJLBO9MaXsmDxALHFc7tJxiQXGsFKO4z2PSUf6FhQMrWdncW7xsP3lrmUPAFf0CkpfAn4Gd_92SsiTovzIn1a-HsBxb24JPdIDV0bcv5eqtAGoAU72zaEvSFFveSZnZWVsPn5FPJBPmPIV9TdACD0LGru-G7wUplAHpgKCvBqex59z66UqkKf_B5oFwpUK_QzDorBORjMGIKegyuci1c5-g7Zhwqx0fKWG7wecNowATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qnrtY22lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI-87rtY22lAMVfQXvAh0Dnwg28A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs40ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE&num=1&cid=CAQS0gEABaugfS_iMQ5DxU4FumtfZR61EvjpJfoDpQ-4RaaalrW1Q0yJUs40ZasU2QkdHN2RUOXkjD1Ayl1TI4swhnZ_qRrcU3S-jQS8iXkHNXfIgtGIjASAOUv1efr8yUCAgVsdMAsjl4T8WXAyNx4JwXD4OU79f3iRnwttN1ULirT9QuiHqViqJYBiOFcG894y-kfjdQOz8ohBgVWmswQRG4LtfdSfvk3cyerL5j4iPKthKzpSn6jjc3gfFmmhl3xBx62lC3B9-rC0wbXn6e6OaEAgEy4YAQ&sig=AOD64_0AQZk7tAgQyTugWQACiuD20moGJg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Cn2aS-lgEau7jOP2KvMcPg76isAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAhFZw92Pw4M-qAMByAPLBKoE2QFP0D0xeRs7CKWrugKUglOUY910ZU7kpjmfbnygBZpj6ePtFB_4qSwAIYWUFJLBO9MaXsmDxALHFc7tJxiQXGsFKO4z2PSUf6FhQMrWdncW7xsP3lrmUPAFf0CkpfAn4Gd_92SsiTovzIn1a-HsBxb24JPdIDV0bcv5eqtAGoAU72zaEvSFFveSZnZWVsPn5FPJBPmPIV9TdACD0LGru-G7wUplAHpgKCvBqex59z66UqkKf_B5oFwpUK_QzDorBORjMGIKegyuci1c5-g7Zhwqx0fKWG7wecNowATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qnrtY22lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI-87rtY22lAMVfQXvAh0Dnwg28A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs40ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE&num=1&cid=CAQS0gEABaugfS_iMQ5DxU4FumtfZR61EvjpJfoDpQ-4RaaalrW1Q0yJUs40ZasU2QkdHN2RUOXkjD1Ayl1TI4swhnZ_qRrcU3S-jQS8iXkHNXfIgtGIjASAOUv1efr8yUCAgVsdMAsjl4T8WXAyNx4JwXD4OU79f3iRnwttN1ULirT9QuiHqViqJYBiOFcG894y-kfjdQOz8ohBgVWmswQRG4LtfdSfvk3cyerL5j4iPKthKzpSn6jjc3gfFmmhl3xBx62lC3B9-rC0wbXn6e6OaEAgEy4YAQ&sig=AOD64_0AQZk7tAgQyTugWQACiuD20moGJg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Cn2aS-lgEau7jOP2KvMcPg76isAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAhFZw92Pw4M-qAMByAPLBKoE2QFP0D0xeRs7CKWrugKUglOUY910ZU7kpjmfbnygBZpj6ePtFB_4qSwAIYWUFJLBO9MaXsmDxALHFc7tJxiQXGsFKO4z2PSUf6FhQMrWdncW7xsP3lrmUPAFf0CkpfAn4Gd_92SsiTovzIn1a-HsBxb24JPdIDV0bcv5eqtAGoAU72zaEvSFFveSZnZWVsPn5FPJBPmPIV9TdACD0LGru-G7wUplAHpgKCvBqex59z66UqkKf_B5oFwpUK_QzDorBORjMGIKegyuci1c5-g7Zhwqx0fKWG7wecNowATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qnrtY22lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI-87rtY22lAMVfQXvAh0Dnwg28A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs40ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE&num=1&cid=CAQS0gEABaugfS_iMQ5DxU4FumtfZR61EvjpJfoDpQ-4RaaalrW1Q0yJUs40ZasU2QkdHN2RUOXkjD1Ayl1TI4swhnZ_qRrcU3S-jQS8iXkHNXfIgtGIjASAOUv1efr8yUCAgVsdMAsjl4T8WXAyNx4JwXD4OU79f3iRnwttN1ULirT9QuiHqViqJYBiOFcG894y-kfjdQOz8ohBgVWmswQRG4LtfdSfvk3cyerL5j4iPKthKzpSn6jjc3gfFmmhl3xBx62lC3B9-rC0wbXn6e6OaEAgEy4YAQ&sig=AOD64_0AQZk7tAgQyTugWQACiuD20moGJg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE)[天翼云](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Cn2aS-lgEau7jOP2KvMcPg76isAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAhFZw92Pw4M-qAMByAPLBKoE2QFP0D0xeRs7CKWrugKUglOUY910ZU7kpjmfbnygBZpj6ePtFB_4qSwAIYWUFJLBO9MaXsmDxALHFc7tJxiQXGsFKO4z2PSUf6FhQMrWdncW7xsP3lrmUPAFf0CkpfAn4Gd_92SsiTovzIn1a-HsBxb24JPdIDV0bcv5eqtAGoAU72zaEvSFFveSZnZWVsPn5FPJBPmPIV9TdACD0LGru-G7wUplAHpgKCvBqex59z66UqkKf_B5oFwpUK_QzDorBORjMGIKegyuci1c5-g7Zhwqx0fKWG7wecNowATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qnrtY22lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI-87rtY22lAMVfQXvAh0Dnwg28A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs40ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE&num=1&cid=CAQS0gEABaugfS_iMQ5DxU4FumtfZR61EvjpJfoDpQ-4RaaalrW1Q0yJUs40ZasU2QkdHN2RUOXkjD1Ayl1TI4swhnZ_qRrcU3S-jQS8iXkHNXfIgtGIjASAOUv1efr8yUCAgVsdMAsjl4T8WXAyNx4JwXD4OU79f3iRnwttN1ULirT9QuiHqViqJYBiOFcG894y-kfjdQOz8ohBgVWmswQRG4LtfdSfvk3cyerL5j4iPKthKzpSn6jjc3gfFmmhl3xBx62lC3B9-rC0wbXn6e6OaEAgEy4YAQ&sig=AOD64_0AQZk7tAgQyTugWQACiuD20moGJg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE)[查看详情](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Cn2aS-lgEau7jOP2KvMcPg76isAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAhFZw92Pw4M-qAMByAPLBKoE2QFP0D0xeRs7CKWrugKUglOUY910ZU7kpjmfbnygBZpj6ePtFB_4qSwAIYWUFJLBO9MaXsmDxALHFc7tJxiQXGsFKO4z2PSUf6FhQMrWdncW7xsP3lrmUPAFf0CkpfAn4Gd_92SsiTovzIn1a-HsBxb24JPdIDV0bcv5eqtAGoAU72zaEvSFFveSZnZWVsPn5FPJBPmPIV9TdACD0LGru-G7wUplAHpgKCvBqex59z66UqkKf_B5oFwpUK_QzDorBORjMGIKegyuci1c5-g7Zhwqx0fKWG7wecNowATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qnrtY22lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI-87rtY22lAMVfQXvAh0Dnwg28A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs40ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE&num=1&cid=CAQS0gEABaugfS_iMQ5DxU4FumtfZR61EvjpJfoDpQ-4RaaalrW1Q0yJUs40ZasU2QkdHN2RUOXkjD1Ayl1TI4swhnZ_qRrcU3S-jQS8iXkHNXfIgtGIjASAOUv1efr8yUCAgVsdMAsjl4T8WXAyNx4JwXD4OU79f3iRnwttN1ULirT9QuiHqViqJYBiOFcG894y-kfjdQOz8ohBgVWmswQRG4LtfdSfvk3cyerL5j4iPKthKzpSn6jjc3gfFmmhl3xBx62lC3B9-rC0wbXn6e6OaEAgEy4YAQ&sig=AOD64_0AQZk7tAgQyTugWQACiuD20moGJg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=Cn2aS-lgEau7jOP2KvMcPg76isAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAhFZw92Pw4M-qAMByAPLBKoE2QFP0D0xeRs7CKWrugKUglOUY910ZU7kpjmfbnygBZpj6ePtFB_4qSwAIYWUFJLBO9MaXsmDxALHFc7tJxiQXGsFKO4z2PSUf6FhQMrWdncW7xsP3lrmUPAFf0CkpfAn4Gd_92SsiTovzIn1a-HsBxb24JPdIDV0bcv5eqtAGoAU72zaEvSFFveSZnZWVsPn5FPJBPmPIV9TdACD0LGru-G7wUplAHpgKCvBqex59z66UqkKf_B5oFwpUK_QzDorBORjMGIKegyuci1c5-g7Zhwqx0fKWG7wecNowATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qnrtY22lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI-87rtY22lAMVfQXvAh0Dnwg28A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs40ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE&num=1&cid=CAQS0gEABaugfS_iMQ5DxU4FumtfZR61EvjpJfoDpQ-4RaaalrW1Q0yJUs40ZasU2QkdHN2RUOXkjD1Ayl1TI4swhnZ_qRrcU3S-jQS8iXkHNXfIgtGIjASAOUv1efr8yUCAgVsdMAsjl4T8WXAyNx4JwXD4OU79f3iRnwttN1ULirT9QuiHqViqJYBiOFcG894y-kfjdQOz8ohBgVWmswQRG4LtfdSfvk3cyerL5j4iPKthKzpSn6jjc3gfFmmhl3xBx62lC3B9-rC0wbXn6e6OaEAgEy4YAQ&sig=AOD64_0AQZk7tAgQyTugWQACiuD20moGJg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7sjrtY22lAMVfQXvAh0Dnwg2EAEYASAAEgL5gvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVUnOKxaNlb3W9A_iq4CshGArwReFyyt-E5u1tyObdm2yE9T-FMQeI-7usjUfqxcyiHUviT3US53KYIrYuhXTEQgi6WgPVnbggivezQYsWA6xZ3mXwigtIqgmXrM8P4sjVIA3qhyv5MTX0is1afkrpPu5paqw8gsctg5udFSiu2qGrQSUuw1A6-wmYMNAWdgYXQQGEoEV0iQlgAmwv0OptnwhNt9_N40osmn0jJVVVw6_udmeJWDOzy5n0l-teLCvBUddhJlB_9OUXWMvC9VobtLX-VcrKWGUJ2qGLRb4JrCpsZfTw3NWiZYbeDq3vsyr5dG5rbLoLPGjoimroJvhqkF1UV437SiisED5lxPeQBiyqe2Y1OyRwOG8SkLQ8lGJmeCu0zXQ0LNznY3NQXDtG9PbmygJDykh2BsCnHsLJLm2XRuwywoqpPthm7EeSKaPuToJ-G0WkmanoRJ20Qnw0wGtwBJc7598t0qR_-X5qTlKYmuI3-LtqsUBGMW0NaDCu0iqHNuAI2_sslgQTb_Gs4e6ywUum-5cDnPiEWhSutd70mEGM_ns2TDDhbMb-JtC4sGKkJFuNXTZ-zaiTeYeqwnBxCsxjPG5F47hkrdJY2C0HrYtMz9-rbu5iJbSawzh7WnBlKIy5gGH3ongvZGCDtL0eq--uF4Ta0xZMr94SKyi1r40zyK8SOh_GFFwl6245qoZMbQz47ZKoGrwE2L9RyxNC5UUVKTe_4penK5DDH7zmSvP1AgCNOV8XslUJWrDFsE3c6HCeoyQKKB4tPjnJ0NTCu7l62XynqcmqSGDHpJuYky9gPjMJmbFfaGUoxAqQC2IxBGLeEBGVOq-YLzxISWflbhEJC_iI4ufmnOOOcqUQKF3nc8Ij7BXCcsz9jhlf3m5Y10HTayh5W4qZr0LiWEQxYHcxJCEUwSv6-I6B8txtC1EeJzCzfZRoHcIBPt7-d9jPJsisqhLvR2e32x6rChCI4btDPEDKvNLMRKkeZWcR54kv1ijBq9F5d22UgpT-yx30nSmOZsg-XiZPZpfb8yS5av-FZPtg-WiNyfjY7i9C_WtXFt6dBouReqxN8SEbJrFFD56vJcYJt5eIEuk7hBetARYpV9YocebQYqxBLzI3F0MJuWZ9uPZ8m0cgDlb0w3d28vHGqJU7Ryt2huwbeY2l0CPeBIYnKHC5dYDPJoKzNQem3jpSgVJN5zmrffaOOOaH3Cu0uk-YC9OlUMG7GqkEiLto9y6gPnJFFLs_Cu9YCVaRTplrOKeVNI8CJxqqHzA2XJaUOMxw0CuGVtFtWMdrASX_OEaWeFhEJSp-P_9lKe31vPV3LmnX0C50YZhOFONRpq8zkdADAFeuMO-vWChTj6YTre2VsG6f3gCmshuWNSRuLcFsT6nmszf8GdMdj_8AkoIWYFqU_Qn9F43TL2loYO14y9mtBF2ERNacEuVw4B8f7pUr-6uTa6cTNYQolrG_WhLQo-kDf38IbWv0d36Upshg3fwAGzmQQwAoofsvUB6-OD2yllKo0m7fdE0NR-vMxOrfm4N2ohhNiViabXIA8CVdNF9y5bQDIkoyK_yVxlWk6TWYUJ_RYFAUvQDY4L832e1yg3Kn_J199zyB_T7xULayAZR3b1hURgZA6Ua186QFp4-GOSSuq8JM-04UhgCOQvQkyelbgoA2h3qgM_G3TrKORJNO_bCRwm4pSC9MaeTZ3lkD1Ron4ZVIS9FS5OnqTzZp_AraS1Q3XcL_U9No5yMNb4KyhSFlOstn9Yf7DE3_m3AVzRHnb0DSn8hv5v-lNe5PlXKPWAyhOANUdzV3gWoJMtq1NjH65WwvkWxzdxTMJ9_7U_QuX7rj94XpTFo67NzYHXMyEGbWBRKq4ipVDpY-kQz__VrQNAnBpCbqSeVgJJP2_zTQ71PqMTfX9GZ8B8AB9gHqEZ1QZYPq_Z0tuDYXgd0mv6Ub-W7qcRICFyApiZv7Pud9AL-30XlS9_c1NoKKtGCPnDxDfif2mKGAG2m4Gn656rUkhwMEpdsyRjgpPaxbgEQp_eT8qIRDEinlt1l7mtSRHz4Yf6H8INu1Do35jlBteSTMgUlJSj7s3JE9QO7ryg7mB_7rymaN8rI7hsBmnWS0rm6RV3xc2S_U_V0wdwpy8Z6CmKxM2By3iJyulK1rj4UaslE3gTW-Nkb4kGDE0rGTazyOnZTIeFTHsUmbgOHSASM0U_TGyT0yGBxVfLVWF4LNmCmlWpv-15C89dVsyD9wWz8QDbRJsYPZe5jWACLtf6ZaRbV7CWgpRnGgVJMQy9DgW_ijXuDRRBe2gaL5rssSalk8gGM1y7IeFogxJ4xNpf7p4kZa7aN4E2d33epZvk1BRG5n3edLPGpl90xSrjxTMYkmkdXmB-qzgjn360C_5MhhbnIplgXE&opi=122715837)

A function may be called with a varying number of arguments of varying types. The include file *<stdarg.h>* declares a type *va_list* and defines three macros for stepping through a list of arguments whose number and types are not known to the called function.

The called function must declare an object of type *va_list* which is used by the macros **va_start** (), **va_arg** (), and **va_end** ().

**va_start()**

The **va_start** () macro initializes *ap* for subsequent use by **va_arg** () and **va_end** (), and must be called first.

The argument *last* is the name of the last argument before the variable argument list, that is, the last argument of which the calling function knows the type.

Because the address of this argument may be used in the **va_start** () macro, it should not be declared as a register variable, or as a function or an array type.

**va_arg()**

The **va_arg** () macro expands to an expression that has the type and value of the next argument in the call. The argument *ap* is the *va_list ap* initialized by **va_start** (). Each call to **va_arg** () modifies *ap* so that the next call returns the next argument. The argument *type* is a type name specified so that the type of a pointer to an object that has the specified type can be obtained simply by adding a * to *type* .

The first use of the **va_arg** () macro after that of the **va_start** () macro returns the argument after *last* . Successive invocations return the values of the remaining arguments.

If there is no next argument, or if *type* is not compatible with the type of the actual next argument (as promoted according to the default argument promotions), random errors will occur.

If *ap* is passed to a function that uses **va_arg(** *ap* **,** *type* **)** then the value of *ap* is undefined after the return of that function.

**va_end()**

Each invocation of **va_start** () must be matched by a corresponding invocation of **va_end** () in the same function. After the call **va_end(** *ap* **)** the variable *ap* is undefined. Multiple traversals of the list, each bracketed by **va_start** () and **va_end** () are possible. **va_end** () may be a macro or a function.

**va_copy()**

The **va_copy** () macro copies the (previously initialized) variable argument list *src* to *dest* . The behavior is as if **va_start** () were applied to *dest* with the same *last* argument, followed by the same number of **va_arg** () invocations that was used to reach the current state of *src* .

An obvious implementation would have a *va_list* be a pointer to the stack frame of the variadic function. In such a setup (by far the most common) there seems nothing against an assignment
: 
  ```
  va_list aq = ap;
  ```

Unfortunately, there are also systems that make it an array of pointers (of length 1), and there one needs
: 
  ```
  va_list aq;
  *aq = *ap;
  ```

Finally, on systems where arguments are passed in registers, it may be necessary for **va_start** () to allocate memory, store the arguments there, and also an indication of which argument is next, so that **va_arg** () can step through the list. Now **va_end** () can free the allocated memory again. To accommodate this situation, C99 adds a macro **va_copy** (), so that the above assignment can be replaced by
: 
  ```
  va_list aq;
  va_copy(aq, ap);
  ...
  va_end(aq);
  ```

Each invocation of **va_copy** () must be matched by a corresponding invocation of **va_end** () in the same function. Some systems that do not supply **va_copy** () have **__va_copy** instead, since that was the name used in the draft proposal.

## Conforming To

The **va_start** (), **va_arg** (), and **va_end** () macros conform to C89. C99 defines the **va_copy** () macro.

## Notes

These macros are *not* compatible with the historic macros they replace. A backward-compatible version can be found in the include file *<varargs.h>* .

The historic setup is:

: 
  ```
  #include <varargs.h>
  
  void
  foo(va_alist)
      va_dcl
  {
      va_list ap;
  
     va_start(ap);
      while (...) {
          ...
          x = va_arg(ap, type);
          ...
      }
      va_end(ap);
  }
  ```

On some systems, *va_end* contains a closing '}' matching a '{' in *va_start* , so that both macros must occur in the same function, and in a way that allows this.

## Bugs

Unlike the **varargs** macros, the **stdarg** macros do not permit programmers to code a function with no fixed arguments. This problem generates work mainly when converting **varargs** code to **stdarg** code, but it also creates difficulties for variadic functions that wish to pass all of their arguments on to a function that takes a *va_list* argument, such as **[vfprintf](https://linux.die.net/man/3/vfprintf)** (3).

## Example

The function *foo* takes a string of format characters and prints out the argument associated with each format character based on the type.

```
#include <stdio.h>
#include <stdarg.h>

void
foo(char *fmt, ...)
{
    va_list ap;
    int d;
    char c, *s;

   va_start(ap, fmt);
    while (*fmt)
        switch (*fmt++) {
        case 's':              /* string */
            s = va_arg(ap, char *);
            printf("string %s\n", s);
            break;
        case 'd':              /* int */
            d = va_arg(ap, int);
            printf("int %d\n", d);
            break;
        case 'c':              /* char */
            /* need a cast here since va_arg only
               takes fully promoted types */
            c = (char) va_arg(ap, int);
            printf("char %c\n", c);
            break;
        }
    va_end(ap);
}
```
---
title: "xfs_io(8): debug I/O path of XFS filesystem - Linux man page"
source: "https://linux.die.net/man/8/xfs_io"
---

# xfs_io(8) - Linux man page

## Name

xfs_io - debug the I/O path of an XFS filesystem

## Synopsis

**xfs_io** [ **-adFfmrRstx** ] [ **-c** *cmd* ] ... [ **-p** *prog* ] *file*

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLdjVydTZLczVRREZWRU9SQWdkZ0RrTmJRGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARLREQrCEWh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3NtbXBOZzk2S1daRWt5b3V6Tk5HMkJ3eVRnNDhqOFhyblZzSE1DZTcxUnBmR1E5OGZxRzREUkd0REo4aDljNEpNU0p3UXVVbHAybWkyVE1rN1ZmdnFGZXJsbXlWdGhQRG1xMmhpVjBNc19BbWdVMHlfOEdqa0JPTXNXUnFkNUNZRmtsVmtHUXdZTTUtVXNVX2QtOGk1TVJCQlViS0Y4dU9IN2NQRkhhTTgwajFqOVNSdnZkUVB6RFBBeVJtWVFDTGhGVVhBb19Nd1JqV05YVng2aXl5QW5OU2I1cmlWNU1SbjJZQXgwYUcxZUxtNnhLaUxfOFgyMG9DWjgxZnRQaGdFS2psRXEzNVJEbzNwMDhQOFFsN0JvSklWRVRteS1XTmlMd1Rid3pkUTFoVWRuZTE3ZlNGdkdMbkcxZ1FNYm11dUFkQVlmUjJqd3R4azgzWGZ2ZE1SMEVHZUY5WWk0cXgtN1J3dWkzZTdxT1dfUHJ0Tkk1bnlJLTFjdG9wRGkzZHlCTl9jeWhFQlc0VHJZTkhtT0lCWkJvSnJoMW9jNk9hSi1WV0lJNS1mZFR1VXJ3dnlnSENMQ2NscFdlLW5UcnhlZlF2MGcyUWpKd2lUQjJqZzRDeHJMVGh4RDdnb1RNYmRYTEh5YUJXNkFHdGdMLXZrdnp6YmZPaEFrUVE0MWpxNEU3NENYWkU3Z3ljUlJLMjY2NHFoMzhnUTE3WmFUcHlEQTFQYUdfR2pkTHNza3BLWVNnVlFjaTVjel9wV0FadE9WX1k5dzJodGpLUWF4R3pJQTlsSTc0OW9OWnlyZmhxVVNsYmJtNmgyakNGdndzQktmZGRMWFppSjdGam03SDJEeU5yZGFMR3RrbXpvUkVfN3VjWmNQMC1sSGJFOTR1NlZHNU5ZdFNzSUZlZVRXRW5sMlUtVGt6Q2Z1MXVsV3R4VEhMblVkUC1JNW9EWUJNV2VUbU92enAwRmVuX0FTdXVncHRUMjUzd3JPZXE5bWREWUktMkw1TGdXYTVFLTJmRzFkWkxWMGtnM1VCLWNyVzQ2UW5qTHotd1puSXZmSUJnbEw0RG5CbGlZQTlrLXBWTzF3d0kxbHFrQmlwMi1iTmNTaFhzZ1ltS3R1Sl8yc09FR0ZhQldZUjd5eDJWbnNaVld4dFREV1NocklKaXJCdTJGSU5nMGR2UnRPSm5oRU4xRmJrQ0otaXRUNUZQa0tPVU9udk9sTW44QUhnanl4VjdHdG56NWNZaV9WdU9fcF9adHBTdnNMTjBrNm43a1otTHJUa1BCMXpIaUNjeHBpR3JXcVhsenVXZkw2anlPMEhIaU9URWlSakVnMzh1cUxBTlRfalZzYkVZV3ZwR1dSQlVPSTlnQVJwek14YUFVTGh0RENUZEdQbDd3Z0FlOUFFOGZ1bXZUNjlGNGZvUkpuZDBtNmxOUWVKdDRrb09WSUxIM3BrSjVrTHhIYllUV0syS1hKTmJpaUcwekFnRDcxMERNWjZyenRWcFJhTzVBOHlIQUNDeVZMNi00QUluMnotczNOaVRNdkFURms5d3diWVpkb2NhcUJ6QnRUOEZiMmgxX19nd3JvcmNIeG1OdWdtVGJvNlhNbXdpeThtbzJMNWdRN1B1Ry1TOVlTU3FMbU1vVkUxS05DRXVqbmpzd0N0MHVxRlUwRll5MWFGaWNQZzl2WGlIVV9FQkNjcG1fQzg4Wk1PU2JLSFdWNFZNUUtDdVZzblhmMmx5ZV9XUzZuaDllZkFiN2Y0U1JPUk9PTTFmSEg0S3pVUDJHa1o5NFctMFlWd3VaMElycEp0S25ubHZnMlBBM0JMeG1USGlRQmFFOUg1N0VSUFNlUVVCWWJaYXJMUU5wYnhQc2p3VVhrQ1NWdyZzYWk9QU1mbC1ZUWxVUGF2c0dVWk9iVm5lYVV1WXo3VzcybkhmTnJQUWlCVkNOTUtOR2NQSDBQa2NMbUNSa3o0bnFrRWNQVFJrUkk2NTg1SkNJUGlTbG9DVl9iSkJQRXNYYlBRRUxBQklFbGh0UTZvUGpPYXlRVVM0cXZkRHd4S1NSTWJ2VVJKdnRZb2lSWURvSHhjTXcwNmxBdlQzS19qcHBZeXFkZzRFY3lqaEN3YV9YMmVLTFdPb0RscmxUMzlucFVJaHBOSUQ2cWNqQ0dPMFdyM0RMM2J5MXZ4S2o0ckhnc3dmNmxkMGxJZ3hjRlo0bk9YaEluUlBvWVBiajZwRW5Nd1g4RFJoNDNUblpveElhU3FpVVNfd2oweUJvV2V5MlotSkY2WDFiSGdaN1YtQnlYR2R2YXh5Z2p4YTFFanoxdHVfWVVQSlVIcWcxTE96LWtybU56bW43WVN0Y2I3R2ZZdmtsUEM0cGxfdTlQNkVBMEZXb0pzc2NNS19wNnFGWTlMWWNKZ201cXRJb0pBJnNpZz1DZzBBcktKU3pKekJMTF9nNlJ0QkVBRSZjaWQ9Q0FRUzlBRUFCYXVnZmZRM2NzSkhIZ3NFVVdFUFNPVXpSUURDeWFYUnpRWkRVelFTbUpyLS1oTnJVOWE3YktzWkk2TVlhNnB0S241RlZWeHZaekF6dHFJamx0b3Z4SjlkRko5dy1Qc0dDZEtQR21WclE3NHotU09DWDBKTzctWW1LTWU1d2s3bFBrTkt6bHpJRW9qLTIwaHhISlFIWHczZUl4SEluZVZLTUFQcXBKZDRrSjJhVzJYMk82NmM2cFFpNjZxX2ItdUN6RnpMcGxONkV3ZnkxN0I2X1U1SFltX1lRLXlpRjN5bFRrUkVDWmRXY202U21CclZqdjMycFptMHd6eS1JSGp1aDhFWDdXclZLLXgxVTk1S0tkSzI1T2Z0Q0d0VnBmaDVkclphZGNiS0VmZDZ3MUdUS2xEQ1U5c3JWbldYSnN3RUNuRUtHQUUSABoAIAEoADAEOAAaHgoaQ0t2NXJ1NktzNVFERlZFT1JBZ2RnRGtOYlEQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C5Z0vpMMCaquXOtGckPIPgPO06Aae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3AFP0KuGqks-qMC-CRE2XQpSMcLHWkKg90DQ4b3dZxd-IkQ0FeS-giTjyedXXWzZK1XxHlCXrKHbaUnPX6oQ7pIKlH_jtepL2rnXifbBBmu29EF6alxZEmkbUDec2Mq-_hzCnBAYWK6QWgxa5uPtltkWXczWCzkZsZhfL5MRCW1Y42ZAGpt1RG9sR53zdx4Tjdus68B5mCzIfoeV-VX3UOrlHtB0i964Uns7V0RosCiOK0V1w_H1LNcJ5zRuWStBTqBn51GdgtRIStZpfTAPkD5uqg5UWpaVoQ58EGunwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYlN6u7oqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI_vyu7oqzlAMVUQ5ECB2AOQ1t8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE&num=1&cid=CAQS9AEABaugffQ3csJHHgsEUWEPSOUzRQDCyaXRzQZDUzQSmJr--hNrU9a7bKsZI6MYa6ptKn5FVVxvZzAztqIjltovxJ9dFJ9w-PsGCdKPGmVrQ74z-SOCX0JO7-YmKMe5wk7lPkNKzlzIEoj-20hxHJQHXw3eIxHIneVKMAPqpJd4kJ2aW2X2O66c6pQi66q_b-uCzFzLplN6Ewfy17B6_U5HYm_YQ-yiF3ylTkRECZdWcm6SmBrVjv32pZm0wzy-IHjuh8EX7WrVK-x1U95KKdK25OftCGtVpfh5drZadcbKEfd6w1GTKlDCU9srVnWXJswECnEKGAE&sig=AOD64_2sTIP3I7Xsiefd8kJUW8nMMbM3gg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C5Z0vpMMCaquXOtGckPIPgPO06Aae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3AFP0KuGqks-qMC-CRE2XQpSMcLHWkKg90DQ4b3dZxd-IkQ0FeS-giTjyedXXWzZK1XxHlCXrKHbaUnPX6oQ7pIKlH_jtepL2rnXifbBBmu29EF6alxZEmkbUDec2Mq-_hzCnBAYWK6QWgxa5uPtltkWXczWCzkZsZhfL5MRCW1Y42ZAGpt1RG9sR53zdx4Tjdus68B5mCzIfoeV-VX3UOrlHtB0i964Uns7V0RosCiOK0V1w_H1LNcJ5zRuWStBTqBn51GdgtRIStZpfTAPkD5uqg5UWpaVoQ58EGunwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYlN6u7oqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI_vyu7oqzlAMVUQ5ECB2AOQ1t8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE&num=1&cid=CAQS9AEABaugffQ3csJHHgsEUWEPSOUzRQDCyaXRzQZDUzQSmJr--hNrU9a7bKsZI6MYa6ptKn5FVVxvZzAztqIjltovxJ9dFJ9w-PsGCdKPGmVrQ74z-SOCX0JO7-YmKMe5wk7lPkNKzlzIEoj-20hxHJQHXw3eIxHIneVKMAPqpJd4kJ2aW2X2O66c6pQi66q_b-uCzFzLplN6Ewfy17B6_U5HYm_YQ-yiF3ylTkRECZdWcm6SmBrVjv32pZm0wzy-IHjuh8EX7WrVK-x1U95KKdK25OftCGtVpfh5drZadcbKEfd6w1GTKlDCU9srVnWXJswECnEKGAE&sig=AOD64_2sTIP3I7Xsiefd8kJUW8nMMbM3gg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C5Z0vpMMCaquXOtGckPIPgPO06Aae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3AFP0KuGqks-qMC-CRE2XQpSMcLHWkKg90DQ4b3dZxd-IkQ0FeS-giTjyedXXWzZK1XxHlCXrKHbaUnPX6oQ7pIKlH_jtepL2rnXifbBBmu29EF6alxZEmkbUDec2Mq-_hzCnBAYWK6QWgxa5uPtltkWXczWCzkZsZhfL5MRCW1Y42ZAGpt1RG9sR53zdx4Tjdus68B5mCzIfoeV-VX3UOrlHtB0i964Uns7V0RosCiOK0V1w_H1LNcJ5zRuWStBTqBn51GdgtRIStZpfTAPkD5uqg5UWpaVoQ58EGunwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYlN6u7oqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI_vyu7oqzlAMVUQ5ECB2AOQ1t8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE&num=1&cid=CAQS9AEABaugffQ3csJHHgsEUWEPSOUzRQDCyaXRzQZDUzQSmJr--hNrU9a7bKsZI6MYa6ptKn5FVVxvZzAztqIjltovxJ9dFJ9w-PsGCdKPGmVrQ74z-SOCX0JO7-YmKMe5wk7lPkNKzlzIEoj-20hxHJQHXw3eIxHIneVKMAPqpJd4kJ2aW2X2O66c6pQi66q_b-uCzFzLplN6Ewfy17B6_U5HYm_YQ-yiF3ylTkRECZdWcm6SmBrVjv32pZm0wzy-IHjuh8EX7WrVK-x1U95KKdK25OftCGtVpfh5drZadcbKEfd6w1GTKlDCU9srVnWXJswECnEKGAE&sig=AOD64_2sTIP3I7Xsiefd8kJUW8nMMbM3gg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C5Z0vpMMCaquXOtGckPIPgPO06Aae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3AFP0KuGqks-qMC-CRE2XQpSMcLHWkKg90DQ4b3dZxd-IkQ0FeS-giTjyedXXWzZK1XxHlCXrKHbaUnPX6oQ7pIKlH_jtepL2rnXifbBBmu29EF6alxZEmkbUDec2Mq-_hzCnBAYWK6QWgxa5uPtltkWXczWCzkZsZhfL5MRCW1Y42ZAGpt1RG9sR53zdx4Tjdus68B5mCzIfoeV-VX3UOrlHtB0i964Uns7V0RosCiOK0V1w_H1LNcJ5zRuWStBTqBn51GdgtRIStZpfTAPkD5uqg5UWpaVoQ58EGunwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYlN6u7oqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI_vyu7oqzlAMVUQ5ECB2AOQ1t8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE&num=1&cid=CAQS9AEABaugffQ3csJHHgsEUWEPSOUzRQDCyaXRzQZDUzQSmJr--hNrU9a7bKsZI6MYa6ptKn5FVVxvZzAztqIjltovxJ9dFJ9w-PsGCdKPGmVrQ74z-SOCX0JO7-YmKMe5wk7lPkNKzlzIEoj-20hxHJQHXw3eIxHIneVKMAPqpJd4kJ2aW2X2O66c6pQi66q_b-uCzFzLplN6Ewfy17B6_U5HYm_YQ-yiF3ylTkRECZdWcm6SmBrVjv32pZm0wzy-IHjuh8EX7WrVK-x1U95KKdK25OftCGtVpfh5drZadcbKEfd6w1GTKlDCU9srVnWXJswECnEKGAE&sig=AOD64_2sTIP3I7Xsiefd8kJUW8nMMbM3gg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C5Z0vpMMCaquXOtGckPIPgPO06Aae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3AFP0KuGqks-qMC-CRE2XQpSMcLHWkKg90DQ4b3dZxd-IkQ0FeS-giTjyedXXWzZK1XxHlCXrKHbaUnPX6oQ7pIKlH_jtepL2rnXifbBBmu29EF6alxZEmkbUDec2Mq-_hzCnBAYWK6QWgxa5uPtltkWXczWCzkZsZhfL5MRCW1Y42ZAGpt1RG9sR53zdx4Tjdus68B5mCzIfoeV-VX3UOrlHtB0i964Uns7V0RosCiOK0V1w_H1LNcJ5zRuWStBTqBn51GdgtRIStZpfTAPkD5uqg5UWpaVoQ58EGunwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYlN6u7oqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI_vyu7oqzlAMVUQ5ECB2AOQ1t8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE&num=1&cid=CAQS9AEABaugffQ3csJHHgsEUWEPSOUzRQDCyaXRzQZDUzQSmJr--hNrU9a7bKsZI6MYa6ptKn5FVVxvZzAztqIjltovxJ9dFJ9w-PsGCdKPGmVrQ74z-SOCX0JO7-YmKMe5wk7lPkNKzlzIEoj-20hxHJQHXw3eIxHIneVKMAPqpJd4kJ2aW2X2O66c6pQi66q_b-uCzFzLplN6Ewfy17B6_U5HYm_YQ-yiF3ylTkRECZdWcm6SmBrVjv32pZm0wzy-IHjuh8EX7WrVK-x1U95KKdK25OftCGtVpfh5drZadcbKEfd6w1GTKlDCU9srVnWXJswECnEKGAE&sig=AOD64_2sTIP3I7Xsiefd8kJUW8nMMbM3gg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C5Z0vpMMCaquXOtGckPIPgPO06Aae4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3AFP0KuGqks-qMC-CRE2XQpSMcLHWkKg90DQ4b3dZxd-IkQ0FeS-giTjyedXXWzZK1XxHlCXrKHbaUnPX6oQ7pIKlH_jtepL2rnXifbBBmu29EF6alxZEmkbUDec2Mq-_hzCnBAYWK6QWgxa5uPtltkWXczWCzkZsZhfL5MRCW1Y42ZAGpt1RG9sR53zdx4Tjdus68B5mCzIfoeV-VX3UOrlHtB0i964Uns7V0RosCiOK0V1w_H1LNcJ5zRuWStBTqBn51GdgtRIStZpfTAPkD5uqg5UWpaVoQ58EGunwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYlN6u7oqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI_vyu7oqzlAMVUQ5ECB2AOQ1t8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE&num=1&cid=CAQS9AEABaugffQ3csJHHgsEUWEPSOUzRQDCyaXRzQZDUzQSmJr--hNrU9a7bKsZI6MYa6ptKn5FVVxvZzAztqIjltovxJ9dFJ9w-PsGCdKPGmVrQ74z-SOCX0JO7-YmKMe5wk7lPkNKzlzIEoj-20hxHJQHXw3eIxHIneVKMAPqpJd4kJ2aW2X2O66c6pQi66q_b-uCzFzLplN6Ewfy17B6_U5HYm_YQ-yiF3ylTkRECZdWcm6SmBrVjv32pZm0wzy-IHjuh8EX7WrVK-x1U95KKdK25OftCGtVpfh5drZadcbKEfd6w1GTKlDCU9srVnWXJswECnEKGAE&sig=AOD64_2sTIP3I7Xsiefd8kJUW8nMMbM3gg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIq_mu7oqzlAMVUQ5ECB2AOQ1tEAEYASAAEgLkzvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXezt2Ap7b5cflN3ciHIq91LxgT9088RR65_xQgxZkawyp4Ziv_vaVm7ci1yaIB_BhGFZUT16ctXzJqw6crJDC2DJy8ngBqYl06Vt0kNKTGCZT-1kJoqvkI4YWY7wLYsL8e0N8nE6ELgg1Ob6azSDCu-ecUGyYJaEkTiA2PRyB99X8Bb0l6ypjxoiZuGegTXD47RDE2dGk3rG2Iw0nAjsMoodOwLE8i1Hi7R3VTkW7a3k0hYMFMCg4fYXuO235G9n3sVU_Mh4OeSHOZWZ2vPJn65oPFi-W7K174B3S3EAY_64a3HF2pX7WjmL3vP4Y6yVFZQZ75ja8DVpvleNDVLnAT-rxawIawGiTqqMxyEOThxJxOjeI9LwzYyEGRX1-pXyCTNrLgAdZSjGjLWx2ViXW2yvWD-YbhN-oacfj2OGuSeRi59O_rriC5QxaRN_3dfR-JUwiE3-eo7n2nSpO5uEb-rBMgxF77jrg8xrGNQtLw_a0MbL_9r5AMiQnrQLIjmYlLGde90ifOSTRUMccRLD2qwI042U5BNBymXbMSRcckr5cvHGFqMWPcaFgWHS71oUEuJkQlNXGx35Y0F8RhalE2tmCWgX7RllNtOofe6a9fql8_JhEoM31QEHxJqyc66MRav8krWY9BOhHCnyhYfWUHWc2xnd0_xDuYQORN1wpPHmE9h_5BR45LymJ2aKOD3yG7pe9bDU1yjtXXLTZHlc7Iq3shbNTck2NC_E0l-mUjAPJ-Ny2GBSeIcwhytZ0_E3lJeETNhbRVYWThr4Lg6tKCsNQbKzo4MMMgP_tA7hdsOJEReIhgYWmxoQjjC5G0simgyMMRMY3G1qBUCl1FCM8lGShfyyW48uRHQzvfgW9tgibvTAFmtlj-JBKWa71ezw3wtKisWeliNSh95y-_D-TVvPJ0XrlnmSZPDC6EROEmtPAhdzFxUMeS55dtzzjKa9fzgW9OUCOMpbw_llAgEvhVol7Afc0uhThV1usDyeK1iEYZHuVTNNA6XXFD3AQgHWLc98EEMtLWrQIMAqaxHmWBFb-r2CHSTC922RitCkUJK83ckGqWKswAwdtbOnAQqazP8XhgxBADQSbiJSPYcxgVYHNratC-6gjTdVbmEDm8VRoCDJHG6I38z_EoBeF_QEZlZnj9xC3kUkKW__z0nCfJQnRXcuiHS-KmsbGWZ3t7I5xCm_741ySR0Qh1_WiqPs09Npm6cMJOpZXifb-p2J3eg3NSBjLWqFeBrl6HXDQfwtQ11joVGS3haV8sZVtt1TcfbTbNCc4hR0ppbisMjbiMkUfKdF5RbMIkQLegmm35bg8cn0SealkHwtdZ8MvjTtZEMVdrFKzI18j5WqZwxwZWLARChuZ5-Qwx6X3NdNvMIhnvhDzwrfrJYKQZH24b_eSh5KmXLKwcaoy7unFALpJj40_exZ15M6O3EQ_87fg8RfHdiw6ADVOE9noYiM7DQOALpmftx03WBotMB50A7avdOoAcV-aA5aWwxLKHODDVSXk879Ym6oRy3C7YnxNx-nspQQdrad7Q0snCdFoQ0w1mivG2AQcVlN1ncXK3tccrkndDKkSZrYtWovSGFIu80mKMD6iSLi19_YQGtzHwYdGaD8NNTDDcWVgFA4mH9_X7M-dahfhL2F8dEMjKflwz4OtXIW0VfKwnIcBWRsWjTQTaQHpI2OkzB6EYXBSCLUuDYhMlvEMd3PLDe2OIWZ0TclJXNiFyhZ0G933k5O-4ElFXxmX3cJesexcBtSJlZsuLNxZ6pjoIXujUBLrMI4yYXWVmkMPwNT5BqLfmkaI11mE1mIXBEzwZ3iqK78mhQKQEDK-bs0T-pr0a_Lty4m9m8-5fUBmEFz_IYCNCTp5ynxjNyPwW7VoNqebbuib-PAg8LeoC95OVpYdpZ2V0GPyQjjM_kVN2V36nlEbxauLrwb1SAj7BF7a18CDFeewEqWIe95npqGgVu3baXbvJoOjS_mr3mhmy5XZssQ_BU1QBpgCkiCFlwtWbdq31e7UdJqckYwCY5YQdnom7AC-mQdZw20ctLbnGYHt2DlJQC_u91paOyRyyANxKHAXaSnjAYaZQPmz9jkW1o-ecraGAiGMJyL6UPeq4kKnZkh-zw0oOdABaiph1YTwOdZEH8ohKDU4jrlmj4TzWf7z9dC_GBHxR00n5KaikZJmiGgVMKYAqSnh9OGb1VVU7_bcSdst21vUcSkjVfg9Aea4Ixk9gEhj6kKseiXYFjF3oJc6GmCy_U4D6jtLDxAhRVWJoaDKDhQvijgiRxvuERGr9jnEBPuENwsrBSSQvC0dq-5W-klvwUaR7fCGx8zo92pxA8Mq4MDIHerIQaJQ-E_aFEbrWC9Eosb0p7aeRjX845S24Z056Ig8tHeDNgXw2McXI2tI3MDvZ7MZnU9eCYuJw-KgEWB9_tZnxgn9G4sqF-NRXH02H7r3olZHpdqlFX8dZlKC6pPMzxXCUMRyN_D2W_OTaBW3_&opi=122715837)

**xfs_io** is a debugging tool like **[xfs_db](https://linux.die.net/man/8/xfs_db)** (8), but is aimed at examining the regular file I/O paths rather than the raw XFS volume itself. These code paths include not only the obvious read/write/mmap interfaces for manipulating files, but also cover all of the XFS extensions (such as space preallocation, additional inode flags, etc).

## Options

**-c** *cmd*

**xfs_io** commands may be run interactively (the default) or as arguments on the command line. Multiple **-c** arguments may be given. The commands are run in the sequence given, then the program exits.

**-p** *prog*

Set the program name for prompts and some error messages, the default value is **xfs_io** .

**-F**

Allow *file* to reside in non-XFS (foreign) filesystems. This mode has a restricted set of commands.

**-f**

Create *file* if it does not already exist.

**-r**

Open *file* read-only, initially. This is required if *file* is immutable or append-only.

**-x**

Expert mode. Dangerous commands are only available in this mode. These commands also tend to require additional privileges.
The other **[open](https://linux.die.net/man/2/open)** (2) options described below are also available from the command line.

## Concepts

**xfs_io** maintains a number of open files and memory mappings. Files can be initially opened on the command line (optionally), and additional files can also be opened later.

**xfs_io** commands can be broken up into three groups. Some commands are aimed at doing regular file I/O - read, write, sync, space preallocation, etc.

The second set of commands exist for manipulating memory mapped regions of a file - mapping, accessing, storing, unmapping, flushing, etc.

The remaining commands are for the navigation and display of data structures relating to the open files, mappings, and the filesystems where they reside.

Many commands have extensive online help. Use the **help** command for more details on any command.

## FILE I/O COMMANDS

**file [** *N* **]**

: Display a list of all open files and (optionally) switch to an alternate current open file.

**open [[ -FacdfrstR ]** *path* **]**
: Closes the current file, and opens the file specified by *path* instead. Without any arguments, displays statistics about the current file - see the **stat** command.

**-F**

allows non-XFS (foreign) files to be opened and operated on with a restricted command set.

**-a**

opens append-only (O_APPEND).

**-d**

opens for direct I/O (O_DIRECT).

**-f**

creates the file if it doesn't already exist (O_CREAT).

**-r**

opens read-only (O_RDONLY).

**-s**

opens for synchronous I/O (O_SYNC).

**-t**

truncates on open (O_TRUNC).

**-R**

marks the file as a realtime XFS file after opening it, if it is not already marked as such.

**o**
See the **open** command.
**close**

Closes the current open file, marking the next open file as current (if one exists).

**c**

See the **close** command.
**pread [ -b** *bsize* **] [ -v ]** *offset length*
: Reads a range of bytes in a specified blocksize from the given *offset* .

**-b**

can be used to set the blocksize into which the **[read](https://linux.die.net/man/2/read)** (2) requests will be split. The default blocksize is 4096 bytes.

**-v**

dump the contents of the buffer after reading, by default only the count of bytes actually read is dumped.

**r**
See the **pread** command.
**pwrite [ -i** *file* **] [ -d ] [ -s** *skip* **] [ -b** *size* **] [ -S** *seed* **]** *offset length*
: Writes a range of bytes in a specified blocksize from the given *offset* . The bytes written can be either a set pattern or read in from another file before writing.

**-i**

allows an input *file* to be specified as the source of the data to be written.

**-d**

causes direct I/O, rather than the usual buffered I/O, to be used when reading the input file.

**-s**

specifies the number of bytes to *skip* from the start of the input file before starting to read.

**-b**

used to set the blocksize into which the **[write](https://linux.die.net/man/2/write)** (2) requests will be split. The default blocksize is 4096 bytes.

**-S**

used to set the (repeated) fill pattern which is used when the data to write is not coming from a file. The default buffer fill pattern value is 0xcdcdcdcd.

**w**
See the **pwrite** command.
**bmap [ -adlpv ] [ -n** *nx* **]**
: Prints the block mapping for the current open file. Refer to the **[xfs_bmap](https://linux.die.net/man/8/xfs_bmap)** (8) manual page for complete documentation.

**extsize [ -R | -D ] [** *value* **]**
: Display and/or modify the preferred extent size used when allocating space for the currently open file. If the **-R** option is specified, a recursive descent is performed for all directory entries below the currently open file ( **-D** can be used to restrict the output to directories only). If the target file is a directory, then the inherited extent size is set for that directory (new files created in that directory inherit that extent size). The *value* should be specified in bytes, or using one of the usual units suffixes (k, m, g, b, etc). The extent size is always reported in units of bytes.

**allocsp** *size* **0**
: Sets the size of the file to *size* and zeroes any additional space allocated using the XFS_IOC_ALLOCSP/XFS_IOC_FREESP system call described in the **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3) manual page. **allocsp** and **freesp** do exactly the same thing.

**freesp** *size* **0**
: See the **allocsp** command.

**fadvise [ -r | -s | [[ -d | -n | -w ]** *offset length* **]]**
: On platforms which support it, allows hints be given to the system regarding the expected I/O patterns on the file. The range arguments are required by some advise commands ([*] below), and the others must have no range arguments. With no arguments, the POSIX_FADV_NORMAL advice is implied (default readahead).
: 
  **-d**
  
  the data will not be accessed again in the near future (POSIX_FADV_DONTNEED[*]).
  
  **-n**
  
  data will be accessed once and not be reused (POSIX_FADV_NOREUSE[*]).
  
  **-r**
  
  expect access to data in random order (POSIX_FADV_RANDOM), which sets readahead to zero.
  
  **-s**
  
  expect access to data in sequential order (POSIX_FADV_SEQUENTIAL), which doubles the default readahead on the file.
  
  **-w**
  
  advises the specified data will be needed again (POSIX_FADV_WILLNEED[*]) which forces the maximum readahead.

**fdatasync**
: Calls **[fdatasync](https://linux.die.net/man/2/fdatasync)** (2) to flush the file's in-core data to disk.

**fsync**

Calls **[fsync](https://linux.die.net/man/2/fsync)** (2) to flush all in-core file state to disk.

**s**

See the **fsync** command.
**resvsp** *offset length*
: Allocates reserved, unwritten space for part of a file using the XFS_IOC_RESVSP system call described in the **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3) manual page.

**unresvsp** *offset length*
: Frees reserved space for part of a file using the XFS_IOC_UNRESVSP system call described in the **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3) manual page.

**falloc [ -k ]** *offset length*
: Allocates reserved, unwritten space for part of a file using the fallocate routine as described in the **fallocate** (3) manual page.
: 
  **-k**
  
  will set the FALLOC_FL_KEEP_SIZE flag as described in **fallocate** (3).

**truncate** *offset*
: Truncates the current file at the given offset using **[ftruncate](https://linux.die.net/man/2/ftruncate)** (2).

**sendfile -i** *srcfile* **| -f** *N* **[** *offset length* **]**
: On platforms which support it, allows a direct in-kernel copy between two file descriptors. The current open file is the target, the source must be specified as another open file ( **-f** ) or by path ( **-i** ).

## MEMORY MAPPED I/O COMMANDS

**mmap [** *N* **| [[ -rwx ]** *offset length* **]]**

: With no arguments, **mmap** shows the current mappings. Specifying a single numeric argument *N* sets the current mapping. If two arguments are specified (a range specified by *offset* and *length* ), a new mapping is created spanning the range, and the protection mode can be given as a combination of PROT_READ ( **-r** ), PROT_WRITE ( **-w** ), and PROT_EXEC ( **-x** ).

**mm**

See the **mmap** command.

**munmap**

Unmaps the current memory mapping.

**mu**

See the **munmap** command.
**mread [ -f | -v ] [ -r ] [** *offset length* **]**
: Accesses a segment of the current memory mapping, optionally dumping it to the standard output stream (with **-v** or **-f** option) for inspection. The accesses are performed sequentially from the start *offset* by default, but can also be done from the end backwards through the mapping if the **-r** option in specified. The two verbose modes differ only in the relative offsets they display, the **-f** option is relative to file start, whereas **-v** shows offsets relative to the start of the mapping.

**mr**

See the **mread** command.
**mwrite [ -r ] [ -S** *seed* **] [** *offset length* **]**
: Stores a byte into memory for a range within a mapping. The default stored value is 'X', repeated to fill the range specified, but this can be changed using the **-S** option. The memory stores are performed sequentially from the start offset by default, but can also be done from the end backwards through the mapping if the **-r** option in specified.

**mw**

See the **mwrite** command.
**msync [ -i ] [ -a | -s ] [** *offset length* **]**
: Writes all modified copies of pages over the specified range (or entire mapping if no range specified) to their backing storage locations. Also, optionally invalidates ( **-i** ) so that subsequent references to the pages will be obtained from their backing storage locations (instead of cached copies). The flush can be done synchronously ( **-s)** or asynchronously ( **-a** ).

**ms**

See the **msync** command.
**madvise [ -d | -r | -s | -w ] [** *offset length* **]**
: Modifies page cache behavior when operating on the current mapping. The range arguments are required by some advise commands ([*] below). With no arguments, the POSIX_MADV_NORMAL advice is implied (default readahead).

**-d**

the pages will not be needed

: (POSIX_MADV_DONTNEED[*]).
: 
  **-r**
  
  expect random page references (POSIX_MADV_RANDOM), which sets readahead to zero.
: 
  **-s**
  
  expect sequential page references (POSIX_MADV_SEQUENTIAL), which doubles the default readahead on the file.
  
  **-w**
  
  advises the specified pages will be needed again (POSIX_MADV_WILLNEED[*]) which forces the maximum readahead.

**mincore**
: Dumps a list of pages or ranges of pages that are currently in core, for the current memory mapping.

## Other Commands

**print**

Display a list of all open files and memory mapped regions. The current file and current mapping are distinguishable from any others.

**p**

See the **print** command.

**quit**

Exit **xfs_io** .

**q**

See the **quit** command.
**lsattr** [ **-R** | **-D** | **-a** | **-v** ]
: List extended inode flags on the currently open file. If the **-R** option is specified, a recursive descent is performed for all directory entries below the currently open file ( **-D** can be used to restrict the output to directories only). This is a depth first descent, it does not follow symlinks and it also does not cross mount points.

**chattr** [ **-R** | **-D** ] [ **+** / **-riasAdtPneEfS** ]
: Change extended inode flags on the currently open file. The **-R** and **-D** options have the same meaning as above. The mapping between each letter and the inode flags (refer to **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3) for the full list) is available via the **help** command.

**freeze**

Suspend all write I/O requests to the filesystem of the current file. Only available in expert mode and requires privileges.

**thaw**

Undo the effects of a filesystem freeze operation. Only available in expert mode and requires privileges.
**inject [** *tag* **]**
: Inject errors into a filesystem to observe filesystem behavior at specific points under adverse conditions. Without the *tag* argument, displays the list of error tags available. Only available in expert mode and requires privileges.

**resblks [** *blocks* **]**
: Get and/or set count of reserved filesystem blocks using the XFS_IOC_GET_RESBLKS or XFS_IOC_SET_RESBLKS system calls. Note -- this can be useful for exercising out of space behavior. Only available in expert mode and requires privileges.

**shutdown** [ **-f** ]
: Force the filesystem to shutdown (with or without flushing the log). Only available in expert mode and requires privileges.

**stat** [ **-v** ]
: Selected statistics from **[stat](https://linux.die.net/man/2/stat)** (2) and the XFS_IOC_GETXATTR system call on the current file. If the **-v** option is specified, the atime (last access), mtime (last modify), and ctime (last change) timestamps are also displayed.

**statfs**

Selected statistics from **[statfs](https://linux.die.net/man/2/statfs)** (2) and the XFS_IOC_FSGEOMETRY system call on the filesystem where the current file resides.
**parent** [ **-cpv** ]
: By default this command prints out the parent inode numbers, inode generation numbers and basenames of all the hardlinks which point to the inode of the current file.
: 
  **-p**
  
  the output is similar to the default output except pathnames up to the mount-point are printed out instead of the component name.
  
  **-c**
  
  the file's filesystem will check all the parent attributes for consistency.
  
  **-v**
  
  verbose output will be printed.
: **[NOTE: Not currently operational on Linux.]**

## See Also

**[mkfs.xfs](https://linux.die.net/man/8/mkfs.xfs)** (8), **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3), **[xfs_bmap](https://linux.die.net/man/8/xfs_bmap)** (8), **[xfs_db](https://linux.die.net/man/8/xfs_db)** (8), **[xfs](https://linux.die.net/man/5/xfs)** (5), **[fdatasync](https://linux.die.net/man/2/fdatasync)** (2), **[fstat](https://linux.die.net/man/2/fstat)** (2), **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2), **[fsync](https://linux.die.net/man/2/fsync)** (2), **[ftruncate](https://linux.die.net/man/2/ftruncate)** (2), **[mmap](https://linux.die.net/man/2/mmap)** (2), **[msync](https://linux.die.net/man/2/msync)** (2), **[open](https://linux.die.net/man/2/open)** (2), **[pread](https://linux.die.net/man/2/pread)** (2), **[pwrite](https://linux.die.net/man/2/pwrite)** (2).

## Referenced By

**[xfs_fsr](https://linux.die.net/man/8/xfs_fsr)** (8)
---
title: ftpd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/ftpd_selinux"
---

# ftpd_selinux(8) - Linux man page

## Name

ftpd_selinux - Security Enhanced Linux Policy for the ftpd processes

## Description

Security-Enhanced Linux secures the ftpd processes via flexible mandatory access control.

The ftpd processes execute with the ftpd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep ftpd_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNKZlVpWUNVdHBRREZVNkg3Z0VkeHBVWm5nGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES7RAK3hBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzM2RuZ1J3WE9qM3ZlNkN3MGJ5T1pObm02RGZLb21RaUxYeHlFc1Rkb0R2QXQtcmxqSGFVMnJUNHphVkxfUFBGanNxMlQzV2tkNXNDUGZaOEZ3MC1TUzdQZ3M2R0hKd2d0M19zd2RELV9KOFVuNDR0ekR5STNQUGg2cGxMZ1pmdkwyZGgtRWE0LTVTT0lvaFRqNmdlRzVCclROWXFXaDZnSzlLVXlxRWFSbVJTNnJ1RE12c0xRREQzajh4ZXBYdVM3RnlXYnFuU3ktSy1Ea3kycF9FNEdmaHZmVE1ZSzlXekpjYy1nNE5SQTdCOXl5WHhsWTFYaFozWExrWDUyRnRPb3hSQzN1aXo0dXFZRXRKSl80V2dhOXduRjVOMjhIVkh2V1JyLWFKeWpMNXpxX0lIZm9uSS1ITXlnaEtSejQtN3hwN2phVnRzcWlwZ1NNaE9MXzJ2ODI5cno5Q2pwdFA3ZTJkTGlYQnlwNFg5U1RsNDdvcHVvUmJlcG05bzVHajNINGFmUTZReGtIMldxb05xcmxBLTc2SzhKZUUyek85a09hSXlxMExnY012VVphMFQ4Q3ZERDd4bjNpTnRZYTdZcVdaNnQyYzYxb1NNSzV5dnJQelo0V1U0U1JHNHYwWENlX2lNS1R0YTNDS1Jld3o2SkF0UTdNbEM2amF6ZDYyTVVDTHFsT000T2xsMGpXTHZZdUMzQVc0ZTJwOVIwV3BsZ0EtYzFyN3BmVkFxeFhBVTA2OXVXaEh1akFNeUl2WnhoNDd6UVN0WXBCUnlGeE9xcmFjNHk0MmNmQTdZaW5kN2JBaG9mQzh1NEV5amhQdl9PX285aGRlU0F3bTJMQzJNdEdveHo5dGxhS2xxUUFQSTRoVFhZOTlENGxIZ1NSekxHVjVaMTRqeHlBc0Zsam43TzROSGNhRnVJU2QxTWU1ZHkwb0tVSVZhQW9nc1pOMUYyMldoeTY1U2V5U3dDTFhlQXZ6ak9ILXpRNFg5RnR1WVFhNWRucGVmQWkwa1R6WVdYME9oYnlUSjJUVV9Rc0tKZFJvLUI0WWdzc0dBZHZISmdkT01OMjB6YXRkTWFEY1N1TzRrcmR5RDl2eWNVdmhXWEhhTktvYVJacFpjZHRZLWU4YjFkcXNrS0RpaTJXSi15enJFeVJWNVdWSlhMby1RT2FiRHRIQnJYS1YtUElOR0tFM29ZTHdzbWFEVkNOalNRUGxzZVNxU3BhMUplSVY2ZGI4alNNdEUwUnB4c2p2c21HTThhMVZuOU9VY290dUd6Mm9keThCYWFlYm5EMFlfQTBFRlA3dzBOMkI3bVdBWHZmbjR1M2NwN0ZENERmT3k1QndzUW9mTUZjT0J2aU9CZFZKS3UxTVNJWnBfaV9POG9pXzFnclhoWlhyb1Iwc2N3ZFdhdWJ0QWJDRTJzc0NDcTNxbzB2U2dIV1Y0SHJTLWdLUXVUM25pY2NMQThObXJ6NnZuSzhZRFJlLVdCVjcxNUtVNnRGaVNsTVNnSVhDT1JtUWRLVnpRSG00M1RwWFhJSElFcHJmRlV0NUFveWJ1R05sMTZuZk56QXV1aFJhbVlKZHEtNEktRGJfQ3otOVdRWkJfaXliRnlMVWpVLU9TZ2Ftd2w3OFdfa3dOa2RqaUF1SEVJSUVBa2xndFJMb2ZSY0g2cHczVFd1N0NuSFgwQWN6NkwxSFNaMTltUWYtYUVSZWh4bkZqLThEOWVlcGU0RVNocTkzM3Zud2M2bGdKUEEyblRRaG1XX0I4TjY4V3hka0ZsaDkxNUtnTS1KM2dYY1lHZjF0RTBYV1M2WTJQNjV2VXNWTUV3N0daNHFEaDA2NUFmTkNMVFVNbkphWExXSm1IRGVidyZzYWk9QU1mbC1ZUTJnT21PNmFFd01mTGQ0S0JLeV9Mc05ndXh2Z2RfM1ctcW1JMVRuVDYzQ1BDeFBleC1LRDh6RzRzd295ck9IQk1ZM254QmFuRWxZVFhFQ3RHZzVxSnpaZWZEUEw2T09reUxUUnVtcWR3Z2pYa3Vxa1Z1WUgyUnU2dGg3TzZ3TGpGbDJtRTlYbkhRSms1Q1FldXdfaTRrZVd3akQ2T1JXQ004eUVWRUYxTWs5dlJBTFZNNzlxdjNpUTl2MC02ZmdLNDNnSnplLTBEMmtQWGMwdHZFcUxHZXc5VkwtUG1JZkswOE14bG9OdzdRZkt1WUNZMDFteE50LUo3bWVPdlo0V3hwT1dMZjI4MFh3OTAyREpLRTlyM0ZFc0owY2x2N0ZfUEFuQ0IySFdoTUZhcjBHOVN6MVdFa2lsQjdGQXBGU2ZiZEh0eUltcGtQaEtUemRvZ1o1MHVQLWZFJnNpZz1DZzBBcktKU3pJRGE0ci1iN2ZyLUVBRSZjaWQ9Q0FRUzBnRUFCYXVnZlVZR1BMbVdmWEkxYUVOSVhnUmxlVzNWZ251RTg1OTBCdWFCQVNETXFsYTFfUFM3TmtJNkh0eVRhODE0aGE4TGR4WlUxX3VxeXlPUXVMYnkxU0czWlB0b1NmdFNpNS1HUkJDOWxLVVRqTnc3ZVhFM1N6djhhX3lMNHBnMmQ3akxGZ2stazR4aWdwU2FjSHhuUVRvbWd2TEtOTWNoZmlyWHpQcWRXQ0hvWndHU1VlMDU1alhiSGNXY0dmRl9IQkNYM3NzUTB5T2cwRWRLcjllSGczN1pRQ19UT1dLalFlY2d6b2JtSUVoYldCUWpINTNRX2Q4VEh2WG5sUXdUWGY5MFg3ODdrc0JnelU1YTFKVTZlRVFZQVESABoAIAEoADAEOAAaHgoaQ0pmVWlZQ1V0cFFERlU2SDdnRWR4cFVabmcQBQ" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Ceehp4V8EatffDc6Our8Pxqvm8Ame4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE4gFP0J415uvXfULvgXmOpqFQATVCvq8pLjfY5fCRLWYSHsAhEPX01U2-FDkI7JyzZ9OUfrioVSd8adve51ZnoxMJTZYYucBGnh09B7B4iQ_agtV7rY6cR1FwKjlxpGXnb4m1QUIRzJjbkLvSQ6irL-X42IipuYawhGesB3NsZYsZHcEac3sSS9lZohwM-vgT7cfzd12_sV51QJllSOaNLfRp-ZXWxNFXosq3VIryeZFdMUV0szr4F4Ju_yuATr-H05lfsKS2Lf5Bbw2Y2vZPohbRBnJ4KvWGKGoXDlXyvXRMVn8TwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4LmJgJS2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIudqJgJS2lAMVTofuAR3GlRme8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE&num=1&cid=CAQS0gEABaugfUYGPLmWfXI1aENIXgRleW3VgnuE8590BuaBASDMqla1_PS7NkI6HtyTa814ha8LdxZU1_uqyyOQuLby1SG3ZPtoSftSi5-GRBC9lKUTjNw7eXE3Szv8a_yL4pg2d7jLFgk-k4xigpSacHxnQTomgvLKNMchfirXzPqdWCHoZwGSUe055jXbHcWcGfF_HBCX3ssQ0yOg0EdKr9eHg37ZQC_TOWKjQecgzobmIEhbWBQjH53Q_d8THvXnlQwTXf90X787ksBgzU5a1JU6eEQYAQ&sig=AOD64_3AJnzOPGH-aLWXnjxN_CwfvQ1zFw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Ceehp4V8EatffDc6Our8Pxqvm8Ame4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE4gFP0J415uvXfULvgXmOpqFQATVCvq8pLjfY5fCRLWYSHsAhEPX01U2-FDkI7JyzZ9OUfrioVSd8adve51ZnoxMJTZYYucBGnh09B7B4iQ_agtV7rY6cR1FwKjlxpGXnb4m1QUIRzJjbkLvSQ6irL-X42IipuYawhGesB3NsZYsZHcEac3sSS9lZohwM-vgT7cfzd12_sV51QJllSOaNLfRp-ZXWxNFXosq3VIryeZFdMUV0szr4F4Ju_yuATr-H05lfsKS2Lf5Bbw2Y2vZPohbRBnJ4KvWGKGoXDlXyvXRMVn8TwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4LmJgJS2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIudqJgJS2lAMVTofuAR3GlRme8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE&num=1&cid=CAQS0gEABaugfUYGPLmWfXI1aENIXgRleW3VgnuE8590BuaBASDMqla1_PS7NkI6HtyTa814ha8LdxZU1_uqyyOQuLby1SG3ZPtoSftSi5-GRBC9lKUTjNw7eXE3Szv8a_yL4pg2d7jLFgk-k4xigpSacHxnQTomgvLKNMchfirXzPqdWCHoZwGSUe055jXbHcWcGfF_HBCX3ssQ0yOg0EdKr9eHg37ZQC_TOWKjQecgzobmIEhbWBQjH53Q_d8THvXnlQwTXf90X787ksBgzU5a1JU6eEQYAQ&sig=AOD64_3AJnzOPGH-aLWXnjxN_CwfvQ1zFw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Ceehp4V8EatffDc6Our8Pxqvm8Ame4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE4gFP0J415uvXfULvgXmOpqFQATVCvq8pLjfY5fCRLWYSHsAhEPX01U2-FDkI7JyzZ9OUfrioVSd8adve51ZnoxMJTZYYucBGnh09B7B4iQ_agtV7rY6cR1FwKjlxpGXnb4m1QUIRzJjbkLvSQ6irL-X42IipuYawhGesB3NsZYsZHcEac3sSS9lZohwM-vgT7cfzd12_sV51QJllSOaNLfRp-ZXWxNFXosq3VIryeZFdMUV0szr4F4Ju_yuATr-H05lfsKS2Lf5Bbw2Y2vZPohbRBnJ4KvWGKGoXDlXyvXRMVn8TwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4LmJgJS2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIudqJgJS2lAMVTofuAR3GlRme8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE&num=1&cid=CAQS0gEABaugfUYGPLmWfXI1aENIXgRleW3VgnuE8590BuaBASDMqla1_PS7NkI6HtyTa814ha8LdxZU1_uqyyOQuLby1SG3ZPtoSftSi5-GRBC9lKUTjNw7eXE3Szv8a_yL4pg2d7jLFgk-k4xigpSacHxnQTomgvLKNMchfirXzPqdWCHoZwGSUe055jXbHcWcGfF_HBCX3ssQ0yOg0EdKr9eHg37ZQC_TOWKjQecgzobmIEhbWBQjH53Q_d8THvXnlQwTXf90X787ksBgzU5a1JU6eEQYAQ&sig=AOD64_3AJnzOPGH-aLWXnjxN_CwfvQ1zFw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Ceehp4V8EatffDc6Our8Pxqvm8Ame4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE4gFP0J415uvXfULvgXmOpqFQATVCvq8pLjfY5fCRLWYSHsAhEPX01U2-FDkI7JyzZ9OUfrioVSd8adve51ZnoxMJTZYYucBGnh09B7B4iQ_agtV7rY6cR1FwKjlxpGXnb4m1QUIRzJjbkLvSQ6irL-X42IipuYawhGesB3NsZYsZHcEac3sSS9lZohwM-vgT7cfzd12_sV51QJllSOaNLfRp-ZXWxNFXosq3VIryeZFdMUV0szr4F4Ju_yuATr-H05lfsKS2Lf5Bbw2Y2vZPohbRBnJ4KvWGKGoXDlXyvXRMVn8TwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4LmJgJS2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIudqJgJS2lAMVTofuAR3GlRme8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE&num=1&cid=CAQS0gEABaugfUYGPLmWfXI1aENIXgRleW3VgnuE8590BuaBASDMqla1_PS7NkI6HtyTa814ha8LdxZU1_uqyyOQuLby1SG3ZPtoSftSi5-GRBC9lKUTjNw7eXE3Szv8a_yL4pg2d7jLFgk-k4xigpSacHxnQTomgvLKNMchfirXzPqdWCHoZwGSUe055jXbHcWcGfF_HBCX3ssQ0yOg0EdKr9eHg37ZQC_TOWKjQecgzobmIEhbWBQjH53Q_d8THvXnlQwTXf90X787ksBgzU5a1JU6eEQYAQ&sig=AOD64_3AJnzOPGH-aLWXnjxN_CwfvQ1zFw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Ceehp4V8EatffDc6Our8Pxqvm8Ame4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE4gFP0J415uvXfULvgXmOpqFQATVCvq8pLjfY5fCRLWYSHsAhEPX01U2-FDkI7JyzZ9OUfrioVSd8adve51ZnoxMJTZYYucBGnh09B7B4iQ_agtV7rY6cR1FwKjlxpGXnb4m1QUIRzJjbkLvSQ6irL-X42IipuYawhGesB3NsZYsZHcEac3sSS9lZohwM-vgT7cfzd12_sV51QJllSOaNLfRp-ZXWxNFXosq3VIryeZFdMUV0szr4F4Ju_yuATr-H05lfsKS2Lf5Bbw2Y2vZPohbRBnJ4KvWGKGoXDlXyvXRMVn8TwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4LmJgJS2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIudqJgJS2lAMVTofuAR3GlRme8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE&num=1&cid=CAQS0gEABaugfUYGPLmWfXI1aENIXgRleW3VgnuE8590BuaBASDMqla1_PS7NkI6HtyTa814ha8LdxZU1_uqyyOQuLby1SG3ZPtoSftSi5-GRBC9lKUTjNw7eXE3Szv8a_yL4pg2d7jLFgk-k4xigpSacHxnQTomgvLKNMchfirXzPqdWCHoZwGSUe055jXbHcWcGfF_HBCX3ssQ0yOg0EdKr9eHg37ZQC_TOWKjQecgzobmIEhbWBQjH53Q_d8THvXnlQwTXf90X787ksBgzU5a1JU6eEQYAQ&sig=AOD64_3AJnzOPGH-aLWXnjxN_CwfvQ1zFw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Ceehp4V8EatffDc6Our8Pxqvm8Ame4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE4gFP0J415uvXfULvgXmOpqFQATVCvq8pLjfY5fCRLWYSHsAhEPX01U2-FDkI7JyzZ9OUfrioVSd8adve51ZnoxMJTZYYucBGnh09B7B4iQ_agtV7rY6cR1FwKjlxpGXnb4m1QUIRzJjbkLvSQ6irL-X42IipuYawhGesB3NsZYsZHcEac3sSS9lZohwM-vgT7cfzd12_sV51QJllSOaNLfRp-ZXWxNFXosq3VIryeZFdMUV0szr4F4Ju_yuATr-H05lfsKS2Lf5Bbw2Y2vZPohbRBnJ4KvWGKGoXDlXyvXRMVn8TwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4LmJgJS2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIudqJgJS2lAMVTofuAR3GlRme8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE&num=1&cid=CAQS0gEABaugfUYGPLmWfXI1aENIXgRleW3VgnuE8590BuaBASDMqla1_PS7NkI6HtyTa814ha8LdxZU1_uqyyOQuLby1SG3ZPtoSftSi5-GRBC9lKUTjNw7eXE3Szv8a_yL4pg2d7jLFgk-k4xigpSacHxnQTomgvLKNMchfirXzPqdWCHoZwGSUe055jXbHcWcGfF_HBCX3ssQ0yOg0EdKr9eHg37ZQC_TOWKjQecgzobmIEhbWBQjH53Q_d8THvXnlQwTXf90X787ksBgzU5a1JU6eEQYAQ&sig=AOD64_3AJnzOPGH-aLWXnjxN_CwfvQ1zFw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Ceehp4V8EatffDc6Our8Pxqvm8Ame4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAjowtDvkwoM-qAMByAPLBKoE4gFP0J415uvXfULvgXmOpqFQATVCvq8pLjfY5fCRLWYSHsAhEPX01U2-FDkI7JyzZ9OUfrioVSd8adve51ZnoxMJTZYYucBGnh09B7B4iQ_agtV7rY6cR1FwKjlxpGXnb4m1QUIRzJjbkLvSQ6irL-X42IipuYawhGesB3NsZYsZHcEac3sSS9lZohwM-vgT7cfzd12_sV51QJllSOaNLfRp-ZXWxNFXosq3VIryeZFdMUV0szr4F4Ju_yuATr-H05lfsKS2Lf5Bbw2Y2vZPohbRBnJ4KvWGKGoXDlXyvXRMVn8TwATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY4LmJgJS2lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMIudqJgJS2lAMVTofuAR3GlRme8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE&num=1&cid=CAQS0gEABaugfUYGPLmWfXI1aENIXgRleW3VgnuE8590BuaBASDMqla1_PS7NkI6HtyTa814ha8LdxZU1_uqyyOQuLby1SG3ZPtoSftSi5-GRBC9lKUTjNw7eXE3Szv8a_yL4pg2d7jLFgk-k4xigpSacHxnQTomgvLKNMchfirXzPqdWCHoZwGSUe055jXbHcWcGfF_HBCX3ssQ0yOg0EdKr9eHg37ZQC_TOWKjQecgzobmIEhbWBQjH53Q_d8THvXnlQwTXf90X787ksBgzU5a1JU6eEQYAQ&sig=AOD64_3AJnzOPGH-aLWXnjxN_CwfvQ1zFw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIl9SJgJS2lAMVTofuAR3GlRmeEAEYASAAEgLUoPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXSTRkiCnbqNPEfMQelBG_v1dP_7bARfDNJJSV7nMY4EXThj2zwbBZxo2LyIZXxRGLJ57kpGt7uskZsrI7i_S617G9WQFF_W2vQJdw3SbIWXjo7l06Akil070WJqNec9-K9hLUoRZB7KILIjz0xzPPATzwKI0p6bfC3FmL-CkTxWn67X67qgqOXOU-m_YPTo4O5t776191mY95qFA7gGNleAmYFv9Jen4rieoyk8KPqdKbD25Z5IlvCHYAci6x11oKSIScVstEwgawtom9Y3Oc5ssMaYQXHjWLcAm4BFDCuZn5kWH-OBA7Tzvg0DasQykiMIJtZvfN-tL1gQeEqP3juC7SHJAi6AO4r46Hfwpmhdtve42m6u9roH2GHu7oeNFumC1o0fw9ysB4w6b6cjef0PEylyYja5-DRAjWcWKjkpe7qeU5ZiaNfr9Y9CmOMs3vfr_Tr9QRQP-6z5oNm6ffR_EZt8Tqv4qiojtnj5X_ZyF9AZxzs4Z-FSvHVY2Wntn9oMXPF3_-BITEsWxqYEJj66SpO75q89zAi5CjK5R6v64IyrlwRVrA6wjGBb9-IxClvCLM8Oz2xQtejVmRbuRvJuhDKpVi2_S0RSUcRUkaaAA_F5LYxHyJoDU6EBS6669JAUvWfkUfyxEqOfH66M9M8ZdwRyqVcblN4bi82CQN1jvUdV5C4crN88ebXVOCboJTFdw2jjbkM39wqGg9oVWAPXoUmzUCgdQo058Elt5QcxGUTfxr3r9WfzMV5Nri6HKUagKn7gOORAiripSwwlaer3xHI7o6gzHlaY_kWV92RvGOPW72n3iNfgZzeh6Z7gguL-6LL8RQNbquhyyw3EWDqknmF0Lo0kdmhWcG1ACahnI6Fc1UJeFJpKG-YbLj2uuNUlqq4lOiDyqNsZfw3qp6JbL2n2dCephYw8PLubFmE8841_lJJijVG61nifMdMdwcJU5bzIMruM9oVRfsN6vk52byW1UVyR5YKeZaltEtHR4g28MIbNNYEs3EjtMvT7CvNx9qzwUgBX8rbKYlpAnCAkJ-J3z520K021UwylrqJtsnj6UpnRwtpxKyYnTW-EsltQczarYkvJKNlgs1c6Wa9sXTS4bRrJHtyYOlOopE8OPKHQ61iyyj6LPtgOsDpEHHdlUX0Dcc4TEBpj7WG_HAMdO4bKoNod01eBOnzmXwbWLcCv-0ws-zPfnNNHGwcz4wQA12lkEEClqSWpJ4dxmLi4H6_QSFG0RNHNP0c_l6Og47Dm0-FamPYw-BmrcemHVDei4fEKxYcooHYB_5mHnfg75jrbHGJRWdj9I3jf_QUuoXuH6tJ5fy7zCBqri5Sm_Dj73QOIL2Hoo2gEZdcC-LEA3q-HXDwNinIcUhpwNROyk7FWV5HygqAp5J7ZpJSWUToWgxgCqwPj5lYXVPRblheYRqBpHTByvH1GBRxIfgckITKxIWM-JTD6XuzPcE3FIvtiFLmjmtLjRxakTapcXM6MNeaFSBHGWEvdWbpySuxKnWalwoZvKidoP4dfG2PIlpsBsF_zsgYz91xeiEg1vvjAb1eW6ubsQlNZs0qWe_EOGUqkPiu9lrixTLjk43UNoFuBkLNkWHvTkRKrC70W5jB6q1CsoFkHOOCCvyAgYZ6BOWMt4dJq2E0Y-261NCHitxr41ygZ7dSweykJ-tAbsxm5pYxfMHQgVUJlj-02VnlhobTXHXNVviplcRxaw86dNzA6ix_qfrsCsiiTgYbbTe5n2grkE0KrNLuBjdP9ZB4mc5Wfa9mliGgXl3uCVa-LR8s0GmfLb5CadS7JxOeA27LtrwOJICeNjltW9d_rHiRRQ2EsSyXNVc_nNP-__NkXBY9T9p0Lsu-ig2XMm0RtZW9Ue5amvZT56cQK8a1_UUDO9NCglPdBPZKEkN0KdeG4OS263_uwy8i8HbiChYpFi2dUvzZNQI3io-bqf2mTKf9m8sUsLi2azFaME0aZGDFVNJiuSclCBjXU605nTtfZ0hHuOOLqO3CpxTQWJbbqavOId9-dBfiopTQE8gwZHY3839pS4A56X9XZ4XJBtTZwXzG73ZtVTzo3yw1k1hfjg6cvd27CeOx9-PXY5b9pe7njH_iHGXJtmeNOxpcK1tbdiWTdedII7FyeNJUXi3v782lyRy_6JfpD6uyrhalkhkvWJncwtXzoY1NhsJ82X8soMhj4pT_LKQgoMdcoYZFUqlA0fcydQ8ez9tkYl0fZ4cwpm3DwbGOwiuJHa3ea-EcvFXEKErxGGZd44Jm5mgZrpyLnIrvU1DxP5HJth5ChgirHxW-SyTBGq27Qfmp9NAUVIpmYTWI8tUUAV3iMO9dDC5uYkc4bKW-Dc-bW99CivdjJABm2bc7Y0IrHiFVaaoGxgCjqR6Rr65eYTZvaNuWYFcY3I9eIx3yNvJw2iJvVTE&opi=122715837)

The ftpd_t SELinux type can be entered via the "ftpd_exec_t" file type. The default entrypoint paths for the ftpd_t domain are the following:"

/usr/sbin/ftpwho, /usr/sbin/vsftpd, /usr/sbin/in.ftpd, /usr/sbin/proftpd, /usr/sbin/muddleftpd, /usr/kerberos/sbin/ftpd, /etc/cron.monthly/proftpd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux ftpd policy is very flexible allowing users to setup their ftpd processes in as secure a method as possible.

The following process types are defined for ftpd:

**ftpd_t, ftpdctl_t**

Note: **semanage permissive -a ftpd_t**

can be used to make the process type ftpd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. ftpd policy is extremely flexible and has several booleans that allow you to manipulate the policy and run ftpd with the tightest access possible.

If you want to allow ftp servers to login to local users and read/write all files on the system, governed by DAC, you must turn on the allow_ftpd_full_access boolean.

**setsebool -P allow_ftpd_full_access 1**

If you want to allow ftp servers to use cifs used for public file transfer services, you must turn on the allow_ftpd_use_cifs boolean.

**setsebool -P allow_ftpd_use_cifs 1**

If you want to allow httpd to act as a FTP server by listening on the ftp port, you must turn on the httpd_enable_ftp_server boolean.

**setsebool -P httpd_enable_ftp_server 1**

If you want to allow ftp servers to use nfs used for public file transfer services, you must turn on the allow_ftpd_use_nfs boolean.

**setsebool -P allow_ftpd_use_nfs 1**

If you want to allow ftp servers to use bind to all unreserved ports for passive mode, you must turn on the ftpd_use_passive_mode boolean.

**setsebool -P ftpd_use_passive_mode 1**

If you want to allow ftp to read and write files in the user home directories, you must turn on the ftp_home_dir boolean.

**setsebool -P ftp_home_dir 1**

If you want to allow ftp servers to use connect to mysql database, you must turn on the ftpd_connect_db boolean.

**setsebool -P ftpd_connect_db 1**

If you want to allow ftp servers to login to local users and read/write all files on the system, governed by DAC, you must turn on the allow_ftpd_full_access boolean.

**setsebool -P allow_ftpd_full_access 1**

If you want to allow ftp servers to use cifs used for public file transfer services, you must turn on the allow_ftpd_use_cifs boolean.

**setsebool -P allow_ftpd_use_cifs 1**

If you want to allow httpd to act as a FTP server by listening on the ftp port, you must turn on the httpd_enable_ftp_server boolean.

**setsebool -P httpd_enable_ftp_server 1**

If you want to allow ftp servers to use nfs used for public file transfer services, you must turn on the allow_ftpd_use_nfs boolean.

**setsebool -P allow_ftpd_use_nfs 1**

If you want to allow ftp servers to use bind to all unreserved ports for passive mode, you must turn on the ftpd_use_passive_mode boolean.

**setsebool -P ftpd_use_passive_mode 1**

If you want to allow ftp to read and write files in the user home directories, you must turn on the ftp_home_dir boolean.

**setsebool -P ftp_home_dir 1**

If you want to allow ftp servers to use connect to mysql database, you must turn on the ftpd_connect_db boolean.

**setsebool -P ftpd_connect_db 1**

If you want to allow tftp to modify public files used for public file transfer services, you must turn on the tftp_anon_write boolean.

**setsebool -P tftp_anon_write 1**

If you want to allow ftp servers to upload files, used for public file transfer services. Directories must be labeled public_content_rw_t, you must turn on the allow_ftpd_anon_write boolean.

**setsebool -P allow_ftpd_anon_write 1**

## Sharing Files

If you want to share files with multiple domains (Apache, FTP, rsync, Samba), you can set a file context of public_content_t and public_content_rw_t. These context allow any of the above domains to read the content. If you want a particular domain to write to the public_content_rw_t domain, you must set the appropriate boolean.

Allow ftpd servers to read the /var/ftpd directory by adding the public_content_t file type to the directory and by restoring the file type.
**semanage fcontext -a -t public_content_t "/var/ftpd(/.*)?"  
restorecon -F -R -v /var/ftpd**
Allow ftpd servers to read and write /var/tmp/incoming by adding the public_content_rw_t type to the directory and by restoring the file type. This also requires the allow_ftpdd_anon_write boolean to be set.
**semanage fcontext -a -t public_content_rw_t "/var/ftpd/incoming(/.*)?"  
restorecon -F -R -v /var/ftpd/incoming**

If you want to allow tftp to modify public files used for public file transfer services., you must turn on the tftp_anon_write boolean.

**setsebool -P tftp_anon_write 1**

If you want to allow ftp servers to upload files, used for public file transfer services. Directories must be labeled public_content_rw_t., you must turn on the allow_ftpd_anon_write boolean.

**setsebool -P allow_ftpd_anon_write 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux ftpd policy is very flexible allowing users to setup their ftpd processes in as secure a method as possible.

The following file types are defined for ftpd:

**ftpd_etc_t**

- Set files with the ftpd_etc_t type, if you want to store ftpd files in the /etc directories.

**ftpd_exec_t**

- Set files with the ftpd_exec_t type, if you want to transition an executable to the ftpd_t domain.

**ftpd_initrc_exec_t**

- Set files with the ftpd_initrc_exec_t type, if you want to transition an executable to the ftpd_initrc_t domain.

**ftpd_keytab_t**

- Set files with the ftpd_keytab_t type, if you want to treat the files as kerberos keytab files.

**ftpd_lock_t**

- Set files with the ftpd_lock_t type, if you want to treat the files as ftpd lock data, stored under the /var/lock directory

**ftpd_tmp_t**

- Set files with the ftpd_tmp_t type, if you want to store ftpd temporary files in the /tmp directories.

**ftpd_tmpfs_t**

- Set files with the ftpd_tmpfs_t type, if you want to store ftpd files on a tmpfs file system.

**ftpd_var_run_t**

- Set files with the ftpd_var_run_t type, if you want to store the ftpd files under the /run directory.

**ftpdctl_exec_t**

- Set files with the ftpdctl_exec_t type, if you want to transition an executable to the ftpdctl_t domain.

**ftpdctl_tmp_t**

- Set files with the ftpdctl_tmp_t type, if you want to store ftpdctl temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux ftpd policy is very flexible allowing users to setup their ftpd processes in as secure a method as possible.

The following port types are defined for ftpd:

**ftp_data_port_t**
Default Defined Ports:
: tcp 20

**ftp_port_t**
Default Defined Ports:
: tcp 21,990 udp 990

## Managed Files

The SELinux process type ftpd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

**ftpd_lock_t**

**ftpd_tmp_t**

**ftpd_tmpfs_t**

**ftpd_var_run_t**

/var/run/proftpd.*

**initrc_tmp_t**

**initrc_var_run_t**

/var/run/utmp

/var/run/random-seed

/var/run/runlevel.dir

/var/run/setmixer_flag

**krb5_host_rcache_t**

/var/cache/krb5rcache(/.*)?

/var/tmp/host_0

/var/tmp/HTTP_23

**mnt_t**

/mnt(/[^/]*)

/mnt(/[^/]*)?

/rhev(/[^/]*)?

/media(/[^/]*)

/media(/[^/]*)?

/etc/rhgb(/.*)?

/media/.hal-.*

/net

/afs

/misc

/rhev

**pcscd_var_run_t**

/var/run/pcscd.events(/.*)?

/var/run/pcscd.pid

/var/run/pcscd.pub

/var/run/pcscd.comm

**root_t**

/

/initrd

**security_t**

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**wtmp_t**

/var/log/wtmp.*

**xferlog_t**

/var/log/vsftpd.*

/var/log/xferlog.*

/var/log/proftpd(/.*)?

/var/log/xferreport.*

/var/log/muddleftpd.log.*

/usr/libexec/webmin/vsftpd/webalizer/xfer_log

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[ftpd](https://linux.die.net/man/8/ftpd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8), **[ftpdctl_selinux](https://linux.die.net/man/8/ftpdctl_selinux)** (8)
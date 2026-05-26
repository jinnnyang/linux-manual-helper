---
title: "pam_filter(8): PAM filter module - Linux man page"
source: "https://linux.die.net/man/8/pam_filter"
---

# pam_filter(8) - Linux man page

## Name

pam_filter - PAM filter module

## Synopsis

**pam_filter.so** [debug] [new_term] [non_term] run1|run2 *filter* [ *...* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CokBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNX0UwcnZodFpRREZRSkFMUVFkaEhnN2RBGAEiFgjsECDsECgCMAI4AV09Chc_6gECCBko_bqbyvj_____ATD9uptKOAFAAUgAUAESlQgKhghodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2UVQyYzRlTEdJZ3J5WDdLYkJJMkp5UmtyQmRfODFxZkZzSkdRQUllc3VucEo5am1sVDZ5QUlOWENiQWVaQUlYT3FMSl84eXZQVFVRMXRjLTVpSG9vamdlMHRxUjdoQi05bS1DVkg3QzlrbTl6ODZZM2o4MmVOM0ZocUI5SmlicU1GOU1KMkIyVzZsR2ZhMmpIc0RVeTFWbFB3SzkwUnFhU3Z4Z0RIb2RzYVM4ZjVNSjRidVJ6c1pIMEVsVkozbVZ5NThpVHZXYTNCWEo4bDd2QWdfUFkmc2FpPUFNZmwtWVJjUERFYW9zUmFnS1EySlBsM000TUJDT2pXb2M2aEo2V1ktcUMwWlZhTHVnRnpjM1lpcnZMbFU1Rm5pR2RHdWxXc2xtc1A0MFF1c1J0RGdGOHM5WEN3ZVNSQTFPY3pTcVZpYkR2azFRZ2lRbkpkNG9iNjVmMG9JMEF6UHRLeEN0ZkZLRWU4WlQ4OVhodjVXbjZIN3plTnhBcEhmbzR2SDVfMEpyTENGbkdVSkNBS1c4X2htVjE1YkRVZzBINlc2Zy1TRDM2d21tMEpUajVjSDBscjhEcFRCcWNsVFpmNjd0LTkzZWhQa2dWZkNVSVFoX1VMU09XM3FSUWMzRTJHMHZtYlNvVUUxcFNjcG5HRjJlSS1ma3ZyMTNBRjZqVW9VT3ZJbDQwLU5uUUJxTUlab3duOE1jSjNSRTBQRlF5aUVEQ184Smo2eUNSSGJhaUdDZW5yeTVvWlU2eFRydTRnc1BIMzFXVkpxMHhVMFdnaUZEWTRPVWxmJnNpZz1DZzBBcktKU3pQRTU0Rl9yRkJKS0VBRSZjaWQ9Q0FRUzlRRUFCYXVnZlZ4bTV5NU5WS09NMkVkS3A3Y25mZjA0WFg0LUlVY3V3UmJNcUp2SFRyaHI5TnRtaFZlN2dTTFFsdTFJMVNubjB6NUF1MHhzS3hCWXR0VzJrZ1VxM1dzc2MwNWtIT2c2eGdBQ3l3VVh6WUNGVU8xcEJSemp1MkcyczUwR3lSUDMyNmlRWG9HWm9CRGpSOXpNVWlVcUd2aWdPS0J2a01aUDF4djl4Mk9BR1RFSTF5U2M4VS1YZnpGRlF6d0tiSXBFNjU5WEhVVGs0N3VkSF9LbGI2UkpTdUJjXy1NSnB6clJMdnluTVVxYldvVWFkUXJpVjAzSjRMbzhLMDhVMWdZX2oyZG8yYnFVR2xOQXFwV1ctVFBBYllWSmFPaXRyVWJMZGR0Y1ZVZUplc0FINWFxWXEySEtqcVl4cExVMmpjYUl0QmdCEgAaACABKAAwBDgAGh4KGkNNX0UwcnZodFpRREZRSkFMUVFkaEhnN2RBEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[日本独享5M  
带宽，仅需25元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVrGA4yoEao_HOYKAtdEPhPHtoQeepKr8hgGYu4eh8xOorrimtBAQASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTZAU_QgEhERNy0jnCurfyG0DAjNCTZfAnmGOJDAZH-JR_ZtK_hUQEIFI2joiL-_x2Ty57kf4mNkB1laitRENqNOs4ZEKR8u3acvRI3XflIIRstr5O1EnWiUANYcnFAsb0MRDw2IbMsTwH6byNHRvOAC3776jLlxpaejedZAHBQRzGKy02WILZeyrKu1NcA9s7tDSPF_ssJUpAij4n4Yi4UN_r4OA-ifQXkSd1Yay_Vk0H9CaDAba1HJY2TTjjFN7WKlXAjK7zdZkoy5dShr0dWA__A9QfvVIgtmM_ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLe6zrvhtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCNPN0rvhtZQDFQJALQQdhHg7dPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABEohFBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIz8TSu-G1lAMVAkAtBB2EeDt0EAEYASAAEgIobPD_BwE&num=1&cid=CAQS9QEABaugfVxm5y5NVKOM2EdKp7cnff04XX4-IUcuwRbMqJvHTrhr9NtmhVe7gSLQlu1I1Snn0z5Au0xsKxBYttW2kgUq3Wssc05kHOg6xgACywUXzYCFUO1pBRzju2G2s50GyRP326iQXoGZoBDjR9zMUiUqGvigOKBvkMZP1xv9x2OAGTEI1ySc8U-XfzFFQzwKbIpE659XHUTk47udH_Klb6RJSuBc_-MJpzrRLvynMUqbWoUadQriV03J4Lo8K08U1gY_j2do2bqUGlNAqpWW-TPAbYVJaOitrUbLddtcVUeJesAH5aqYq2HKjqYxpLU2jcaItBgB&sig=AOD64_1q9AsiQeGo4eZnZRcUSvDSBBs3RQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIz8TSu-G1lAMVAkAtBB2EeDt0EAEYASAAEgIobPD_BwE)[香港云服务器，仅需19元起，同时还  
有国内，日本多地可选，丰富您的  
业务，拓展您的渠道。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVrGA4yoEao_HOYKAtdEPhPHtoQeepKr8hgGYu4eh8xOorrimtBAQASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTZAU_QgEhERNy0jnCurfyG0DAjNCTZfAnmGOJDAZH-JR_ZtK_hUQEIFI2joiL-_x2Ty57kf4mNkB1laitRENqNOs4ZEKR8u3acvRI3XflIIRstr5O1EnWiUANYcnFAsb0MRDw2IbMsTwH6byNHRvOAC3776jLlxpaejedZAHBQRzGKy02WILZeyrKu1NcA9s7tDSPF_ssJUpAij4n4Yi4UN_r4OA-ifQXkSd1Yay_Vk0H9CaDAba1HJY2TTjjFN7WKlXAjK7zdZkoy5dShr0dWA__A9QfvVIgtmM_ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLe6zrvhtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCNPN0rvhtZQDFQJALQQdhHg7dPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABEohFBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIz8TSu-G1lAMVAkAtBB2EeDt0EAEYASAAEgIobPD_BwE&num=1&cid=CAQS9QEABaugfVxm5y5NVKOM2EdKp7cnff04XX4-IUcuwRbMqJvHTrhr9NtmhVe7gSLQlu1I1Snn0z5Au0xsKxBYttW2kgUq3Wssc05kHOg6xgACywUXzYCFUO1pBRzju2G2s50GyRP326iQXoGZoBDjR9zMUiUqGvigOKBvkMZP1xv9x2OAGTEI1ySc8U-XfzFFQzwKbIpE659XHUTk47udH_Klb6RJSuBc_-MJpzrRLvynMUqbWoUadQriV03J4Lo8K08U1gY_j2do2bqUGlNAqpWW-TPAbYVJaOitrUbLddtcVUeJesAH5aqYq2HKjqYxpLU2jcaItBgB&sig=AOD64_1q9AsiQeGo4eZnZRcUSvDSBBs3RQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIz8TSu-G1lAMVAkAtBB2EeDt0EAEYASAAEgIobPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVrGA4yoEao_HOYKAtdEPhPHtoQeepKr8hgGYu4eh8xOorrimtBAQASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTZAU_QgEhERNy0jnCurfyG0DAjNCTZfAnmGOJDAZH-JR_ZtK_hUQEIFI2joiL-_x2Ty57kf4mNkB1laitRENqNOs4ZEKR8u3acvRI3XflIIRstr5O1EnWiUANYcnFAsb0MRDw2IbMsTwH6byNHRvOAC3776jLlxpaejedZAHBQRzGKy02WILZeyrKu1NcA9s7tDSPF_ssJUpAij4n4Yi4UN_r4OA-ifQXkSd1Yay_Vk0H9CaDAba1HJY2TTjjFN7WKlXAjK7zdZkoy5dShr0dWA__A9QfvVIgtmM_ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLe6zrvhtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCNPN0rvhtZQDFQJALQQdhHg7dPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABEohFBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIz8TSu-G1lAMVAkAtBB2EeDt0EAEYASAAEgIobPD_BwE&num=1&cid=CAQS9QEABaugfVxm5y5NVKOM2EdKp7cnff04XX4-IUcuwRbMqJvHTrhr9NtmhVe7gSLQlu1I1Snn0z5Au0xsKxBYttW2kgUq3Wssc05kHOg6xgACywUXzYCFUO1pBRzju2G2s50GyRP326iQXoGZoBDjR9zMUiUqGvigOKBvkMZP1xv9x2OAGTEI1ySc8U-XfzFFQzwKbIpE659XHUTk47udH_Klb6RJSuBc_-MJpzrRLvynMUqbWoUadQriV03J4Lo8K08U1gY_j2do2bqUGlNAqpWW-TPAbYVJaOitrUbLddtcVUeJesAH5aqYq2HKjqYxpLU2jcaItBgB&sig=AOD64_1q9AsiQeGo4eZnZRcUSvDSBBs3RQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIz8TSu-G1lAMVAkAtBB2EeDt0EAEYASAAEgIobPD_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CVrGA4yoEao_HOYKAtdEPhPHtoQeepKr8hgGYu4eh8xOorrimtBAQASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTZAU_QgEhERNy0jnCurfyG0DAjNCTZfAnmGOJDAZH-JR_ZtK_hUQEIFI2joiL-_x2Ty57kf4mNkB1laitRENqNOs4ZEKR8u3acvRI3XflIIRstr5O1EnWiUANYcnFAsb0MRDw2IbMsTwH6byNHRvOAC3776jLlxpaejedZAHBQRzGKy02WILZeyrKu1NcA9s7tDSPF_ssJUpAij4n4Yi4UN_r4OA-ifQXkSd1Yay_Vk0H9CaDAba1HJY2TTjjFN7WKlXAjK7zdZkoy5dShr0dWA__A9QfvVIgtmM_ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLe6zrvhtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCNPN0rvhtZQDFQJALQQdhHg7dPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABEohFBEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIz8TSu-G1lAMVAkAtBB2EeDt0EAEYASAAEgIobPD_BwE&num=1&cid=CAQS9QEABaugfVxm5y5NVKOM2EdKp7cnff04XX4-IUcuwRbMqJvHTrhr9NtmhVe7gSLQlu1I1Snn0z5Au0xsKxBYttW2kgUq3Wssc05kHOg6xgACywUXzYCFUO1pBRzju2G2s50GyRP326iQXoGZoBDjR9zMUiUqGvigOKBvkMZP1xv9x2OAGTEI1ySc8U-XfzFFQzwKbIpE659XHUTk47udH_Klb6RJSuBc_-MJpzrRLvynMUqbWoUadQriV03J4Lo8K08U1gY_j2do2bqUGlNAqpWW-TPAbYVJaOitrUbLddtcVUeJesAH5aqYq2HKjqYxpLU2jcaItBgB&sig=AOD64_1q9AsiQeGo4eZnZRcUSvDSBBs3RQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIz8TSu-G1lAMVAkAtBB2EeDt0EAEYASAAEgIobPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX9YmkqKJI8RqarxO3AVnh6ikHKKBocVG2Sxg8YfgE6M5tRFSGD5rnxq9d4h5kCq1nlZnFbEbWLENvI5l3cLTegCLqQXtm_IrInKZvaHFpzVJSx_rN03OQdtQvVNDkFmmALuejPlewhf3a1P15P2nLd2UCDau74mbCii58l5aqCnDRc6q1NfPgH59w6Wzso-WfwjSeT3CukP9BHxt1UNzREsVdEQ820pLPd6NWuqEuIlRNckb14Xf1o8rMmbbBvEGaQMBzmSnjRy-Q9_pBEwMw1oVbS5uwrtuRiUUuChVhKrY9GmF-qIAkM3T_dcUcrC78kBK-OOCLvJsPhoOc-xrH32NyQOxnErUmMCSCiVATrWEF7_Yf3bV5ZHZ8YSKVED0kuQiWYzFRic_gyw2D1YXQAQjpupvxq53CBBSzfEP0brmqQeD33RIYMpzY9xacDzXou-2M4T4r3Vwr9L7i6n9ZLlaWvYsU1YGkCtnfTbE8y6z7nnNMWPAfQ6kg1c-EsRkABQTvDN31xeETAYsXj-yBQDBXqHJGrHYwm7mUFo6P-6EC9_2L45UAoUH8UQT4O_PAA5fawbJjHMwdxlmFpw8Emo4LsSTZR8-Pv7uT87FV0hzdZe4hwiLrlWunxna_NEaScmD2Sx30i12gle4WgiOhmlypPyVcLBVjJP6oteoRZ22Y3HHaulmzOrnZN5eWoC4Bi23u9KaYNIT4tT6HWv_IppWfyj-zxCP1ldf56MTA7tDlJZyJ9nrHadJsluLeOodHMevIKyccLUqXnf-6aikCjH1zACd93zV-F_WNxXjVT30f1PJYJ6SubuP3mRGiuDvhptJXf6kPWrteNDklfSFTrniPro5QmCoKvSL_lCX_p_6QXwguSvPtmuR0ZHSAwFwi_PVYKd9svb-0z_IOewUQT29YQ6LAJtw3dZ2nxrXUaELUcmC3GSUNK_VJ0nQ07qK7uGakeZ-U-lCcoXEFv2fyNecbAxdBmi-4HUgT85VvUCgyHyNeGOFh4Y7T4owur-TYnaOxhSDDaK9FitgNq13CRs2pcn82GwDKMdC1JC-NuB7xcXAbyHuZ-ZWkc7rK0KBfR-ypRa3TqrGg8wVA52BmyhInfF7KlX2K6d1thoBzZVA-X6BZVb_GS_JEhTDzdX4wTNEoa-cWkSFrW7mHjZXtA-9HNKMkT99Jm6z4iooh88ARX_XUw-c2tFpfzAOYhs3W5AZfjz4A5ayOq3mmVhvO-2dIyGNEmXK_7nC5gwNxFVC8iNLUYFlKZXggMPrOMaRaz34PAGZMJh9NeGtA9f7Z4hElUgnjCSfi4t0mfgW63hMdH6P8kGsYhVIMXjuQaRLoHmGQJNH-M8TPAf4kxnnV5W0JLUxHAvLscaYOitxzAmbSvQE0FWmzrt0y-3wKDPv6P6KrmJ0xzcGVEDsLAkAisrq58gV6toCHNl4bjMSRRVhugwlOtqTFB5D9V5k5UyuuWiTtMPg82A_UZ2UzaTcjO8wUaVzJFSRLzuEn_VqDdbe74xvMEwfEHjKa2PHPrc1bMuNsNc1C0Can-SZsuOnfO6TLNc7FQw-AxbarbaiPtrOo1QwqtyVZR2HdT06mTh_c9qBZ41WuT7cO77ZXL-pyQ067a4nRgrdEa8T1dj3iMJb4xzJ-Wzxc75Yut8cOIvZQfzBxsccnwcQmE5koOx_-Fh1joPTWzsKhhQnBD12CvyjKOGbAEtLcaQCoPcwb8ZBbSpY-PxKPXCea7zbrH1wJkeJL385rQBse5sZgc6swVHLuLtpFQbIa6j9wvcuup0Ejbuw-FaAkBy0uILiQD6I4txm-m4xuowlGYJ-urhpoT69QGcyTEwyuQCAv12JU66Gf7R4sMC6mRq0yYKajdL7lBxb8tCo7lCbuJGYA1XOYLRThW9v2Jy-qvXwWpFqQeS55kB_kkLEdTDnnIEaw76SU0RBjIRLA66eQP-sGbNXlsxfLqc3EjdVIVodmRUX3sBXdlJ4gtM_UjNN8mkG9lOP-gTMwV0DYmInbAqNh_UZTqwG5RkJgEXflknSiVcvTTBUjE6R60nLjXxMARGAIW3tK71ywA_VsyN_MRANtf_56ld8Za3TSre3eMREtMrj-xoSupOFBTv07nqECkpFhnhVK56NLKHq6X3EGytJjrK5yQx-BIwZ-avvFaCGihTLeeZ6m7Frtt677IkK6wWjy0gOpHtRtDk7v1DxqvUm-IfzMiJu0aGSGoSgky22rOG28WZkFu-o5MkmbGSM7C9a3dcBupJgX-YQ09Jvvsa3Hfk1t6UZZbo0IMdRaQUm9e9GDilcd2jzPiPmThAmfoLrtL24PuDsJbY0TGolvupaDI08f3OYHiCHkG4l0VUqB1af07LBZfCfJZ6ERVxjIwA3E13WFMnGfYWkNSXYusFW_Joovqph-x56SodKFYNLFbqOzjL8zehEiHBmKKyFKwP0sOzNdQvxpSaUWbxuT7QGuV&opi=122715837)

This module is intended to be a platform for providing access to all of the input/output that passes between the user and the application. It is only suitable for tty-based and (stdin/stdout) applications.

To function this module requires *filters* to be installed on the system. The single filter provided with the module simply transposes upper and lower case letters in the input and output streams. (This can be very annoying and is not kind to termcap based editors).

Each component of the module has the potential to invoke the desired filter. The filter is always **execv** (2) with the privilege of the calling application and *not* that of the user. For this reason it cannot usually be killed by the user without closing their session.

## Options

**debug**

: Print debug information.

**new_term**
: The default action of the filter is to set the *PAM_TTY* item to indicate the terminal that the user is using to connect to the application. This argument indicates that the filter should set *PAM_TTY* to the filtered pseudo-terminal.

**non_term**
: don't try to set the *PAM_TTY* item.

**runX**
: 
  In order that the module can invoke a filter it should know when to invoke it. This argument is required to tell the filter when to do this.
  
  Permitted values for *X* are *1* and *2* . These indicate the precise time that the filter is to be run. To understand this concept it will be useful to have read the **[pam](https://linux.die.net/man/3/pam)** (3) manual page. Basically, for each management group there are up to two ways of calling the module's functions. In the case of the *authentication* and *session* components there are actually two separate functions. For the case of authentication, these functions are **[pam_authenticate](https://linux.die.net/man/3/pam_authenticate)** (3) and **[pam_setcred](https://linux.die.net/man/3/pam_setcred)** (3), here **run1** means run the filter from the **pam_authenticate** function and **run2** means run the filter from **pam_setcred** . In the case of the session modules, *run1* implies that the filter is invoked at the **[pam_open_session](https://linux.die.net/man/3/pam_open_session)** (3) stage, and *run2* for **[pam_close_session](https://linux.die.net/man/3/pam_close_session)** (3).
  
  For the case of the account component. Either *run1* or *run2* may be used.
  
  For the case of the password component, *run1* is used to indicate that the filter is run on the first occasion of **[pam_chauthtok](https://linux.die.net/man/3/pam_chauthtok)** (3) (the *PAM_PRELIM_CHECK* phase) and *run2* is used to indicate that the filter is run on the second occasion (the *PAM_UPDATE_AUTHTOK* phase).

**filter**
: The full pathname of the filter to be run and any command line arguments that the filter might expect.

## Module Types Provided

All module types ( **auth** , **account** , **password** and **session** ) are provided.

## Return Values

PAM_SUCCESS

: The new filter was set successfully.

PAM_ABORT
: Critical error, immediate abort.

## Examples

Add the following line to /etc/pam.d/login to see how to configure login to transpose upper and lower case letters once the user has logged in:

: 
  ```
  session required pam_filter.so run1 /lib/security/pam_filter/upperLOWER
  ```

## See Also

**[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

pam_filter was written by Andrew G. Morgan <[morgan@kernel.org](mailto:morgan@kernel.org)>.
---
title: body_checks(5) - Linux man page
source: "https://linux.die.net/man/5/body_checks"
---

# body_checks(5) - Linux man page

## Name

header_checks - Postfix built-in content inspection

## Synopsis

```
header_checks = pcre:/etc/postfix/header_checks
mime_header_checks = pcre:/etc/postfix/mime_header_checks
nested_header_checks = pcre:/etc/postfix/nested_header_checks
body_checks = pcre:/etc/postfix/body_checks

postmap -q "  string  " pcre:/etc/postfix/  filename
  postmap -q - pcre:/etc/postfix/  filename  < inputfile
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPWEpzNVN1dHBRREZTbVI3Z0VkUDNjbklRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES5hEK1xFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0Zll2aTQ5anZSeUNNRnhXTHNIVTBHV2ZtQWd4TGQ4dHF2akN6TXJPV0V0Vk9KbnRqUXF4b1ZXVmhEYzlyVGE5dmVjWkFIeFYzWm11VnVyZHhYdTUyLWJuWjdhUVZrY2l1cGVfUlMwWmQ0REZJN1RnN21xV3AzT3pDNXRNRFZGZHpiTFlraDNhWm5LemVLdENkOHgwbEN5Z0QwT20wZUpnV2dHWGhDbzFFT2hwWnZCRE5yS3hZeXBONnFEZVZTUERETF9JdDlBeWZYQjVaTVZkeFN5aUdUbU5Cem9LODZ3RU5wWUVQNXh5WWRxT0hndUsxS1kxc0J3aWZ0VmVVSkIxb2RJc28tdk5QZ1BIRVEtYlVaenVGMThJX0F6eHZ5Y0FtVTlWOFVEZFlsTkVIcHV4Ylk4UWRXZDBhdDZ0MTk4WjJGWmtpc1V5a3hYN2JnVWdxRHhhQjFrU0tUYkZkWGlmUWZlUU1pM1k3dHYwdFhVckl6aGZYUnJYYS16ZEFxYjlLWjdua2ZLTEZhVEhadjQ4bF91OE5hZ09XdmVxSDdEMDVnZ1hMcGNRb3Z4ckZYa2dSeDEzMUFMOHZvcWJXaTZDS1U2WngxWXRpNkFlZ09HN0VWdGdtYjNOOTFCeEtfQ2VGM1pxaVRoR1ZZalk3cE56amtCck5UVUdQWFJPSXJxYTBNOUZCTmRTMDNXRnNkQ3ZGT19xdnBmRG0zMVo5eGFWbVg3UE03a3N5S3l5ZkZQZE9nalMzSWhHX1ZwMVFKZUM2VjlIQWxNazlVbGt1ZllKcGdXdlNWNEdxVE1Eek41WjhTbGR2UmluZ3REYkFpMkljLUpDZ3F5YktPNFpoQXpFS0ljNV92cFd1ZTNRbkFKV3NxbHljclhQZXYycHExOU9oakRHcXdtdHZZQUdsZ0VwV3RYWXpmU2UtNWlTX243S3lTM0pyUjVEcVItdUZMd0FwU0FxT0tnaWkyODJiMFFNQnkwTWpzam5uR3FjWjJOblA0NklCeFdPVHpnTUx6alF6andTSVZ6VXFIZ0tTVE5WbmJGYm45NHVNRkx2blRtaGRsVXhtdTUzaEExNUJ1cE9KNzdSNnk2NmtKT05jcE1ndWhkWFcxZDh4eUhOTEd6U2JaSm9LNTktRU82di1MeGtXS0cxWEUxbk1Ic2JJcG1DS0huR3VGTThoSHM5Y2UyRGRIVERSZWZhSWhMTTBXS0ZZVXoyWkxPOXEwcC1jLWYzekhfcGhYSEZFekx2LXJFeDhVRnhCeV9rRDBKQnZoNEozQlZwMmtXODR3dExDX1FNdTBFUFhUYWVWcnFfMWptY1VsM0pfcEJmaVdBZnRGWkNVcXdkbVBCR2g2RXNmVEEzenhzUFQ4MWRMNGIzejl5NF85RHRJQVBYMmhMc3NpOXVOSF9fMGM1R0RCeFZUN3M0Uk8yR09MeG5QLVM2V0NCUnZ2enI5UzBGUjVWUm5mSkdUWWZ0cmxTY1ptWXJVbzJkb1JRalNtcHZZd05TZ3pjSlRtSGRnaGhtQm1rODBBZlpSRFg0c2FnNDZaNXl2cVJEa0hwZmc4TzBMU0ZMV1dXc2tvMUFPOEpxYnc2Y1AxbnlSWUpmVW9OUE9POGJxcVJwOUZremNkR0hLRi1PaG5LOThmSExJUC1rODZnRExVdGZmMWZ6Tk93VlI4Mi1IOF9iNlJLWXRzckNhVWJnRzZtZ2tWdG1JejRJM0lNVkh3aWN4TVdzdVNnODZFX1k2dENhdnpsNldBNURFOHpYZG5yR0tWQmdUWlBtX19Oek10TlBXM1hldnVUQXQ2YUdnbEw2c3pwZ1owbHp5cW9CaXlvZXhmckl4TDFIOHNCTW9VcHlra2wtUUgyU1AxYlBmaEdVN1NrbjdUSDFsTmN3ZUlxb0RNc0Emc2FpPUFNZmwtWVF6ZWEtUGtjUFVubjdxWm5WVXd6S3BtNTFxNksxRjlZS0hCT0hMX2hlYUJITncxOTdpV081TGR3WGhyclhYWWo1bWo0NW82eUZ3VTZWVHZmaTVITi13QmRUTkhGVzRxRldpSDhKZVRZQ2JRWE4wZFZSTnBUeFkyYnFDekdwaEQ2TGFzQ1dfZ1F2WFZQcE5xWENPcUwwdTRUOU1rd3dBYWxQWmZuZEhmaUx2c09weVlyY2dvenVNaS1XYkRZV285M2R6OEh4b2I5MmpiOWFJOWphemNIMlBwLXJKMVhQLTc0Vmp6XzZ5TDQwdUdiLXMxNlV2NmEzaDZvblFzZnNzQVc0UXBZMXlKQmJnWFloVWxfMTM1VEszZllmaldZejdjM1NtQ2ZpNXVXdFhxZm9FdUMzZHp6NDdiel9ObU9hNC1nbk0wbFBiRVNXNHNULTVRZngtNnRpbmlQMUlnU3Fhcldpa29VN1VhOU5NSmxwaGI5UmJnTWU4RGlHWlI0S2RVQk9FelU4RTd3JnNpZz1DZzBBcktKU3pNbVRoYloyVFM3MUVBRSZjaWQ9Q0FRUzlRRUFCYXVnZlUyMG1XZ2VkdkFIWEFmblh4STdQMXVhNTBnZFhFYmI5R2ZRRDlTXzVvOGl0dzkzMHBjdGZmbF8zZzlabmc4dFllSENaYng0MWU0X1RfWFlSRzFRbkQ0UF9VSGdwWWQtVkJUU0JhUE1GLWNaUW9oekppYUx4UTZzR3hJa0pZSmxONjQ5NURPOVBaR2hTVmhySDR5OWNGQlo0V3YwODJPRFI2d0QyTTNEZXFzTkFFVzlwZHFNa1FsNW1Ud3ZXci1EMUNqRjlaR3I3RS1va1BNbVptZ0dsVlJkZzVyYUhEbmxwN0xjOFhxM05XMDhiWThZanA5ckctSG1zdWlZV1ZWaWdZNHlrb0d3TjFuVy1FWWVfaUNoVXpVUzBvTWxwMkxrQy1QdmhjTE42SHctT3psMXQ2SWhFeHJLZ1F5NnpjblJrUmdCEgAaACABKAAwBDgAGh4KGkNPWEpzNVN1dHBRREZTbVI3Z0VkUDNjbklREAU" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cj9lST3sEaqXmCqmiur8Pv-6diQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCwwboeazDgz6oAwHIA8sEqgThAU_QHPfSbUKIarnoh14fzRBE7ivpyr9pBeDsavDFy2KsKvdVvQOi3hsweNeocMR6uws03W7H7gTp7szu-yZlHTzlFKuS5Nm9Y20RKQXC_3xP-zO3x3mAml8mkySx99LjImstioi9321Tc0msGADSZzDR4ZJOK_4ahq2CH49MuJMGhxOyuaaP4WuhGu8kHdksGLEkotP2BTi6EYPzdjemZk7Q6pcX-R-XRO67u8pz6cQP0R2YvcUxdHI-N3NNh1_3aSQCIVrDnEelSgFwGDTnbPQ-SqKi0sUprXpcAm0Wh2pDY8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJWxs5SutpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCM3Ps5SutpQDFSmR7gEdP3cnIfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE&num=1&cid=CAQS9QEABaugfU20mWgedvAHXAfnXxI7P1ua50gdXEbb9GfQD9S_5o8itw930pctffl_3g9Zng8tYeHCZbx41e4_T_XYRG1QnD4P_UHgpYd-VBTSBaPMF-cZQohzJiaLxQ6sGxIkJYJlN6495DO9PZGhSVhrH4y9cFBZ4Wv082ODR6wD2M3DeqsNAEW9pdqMkQl5mTwvWr-D1CjF9ZGr7E-okPMmZmgGlVRdg5raHDnlp7Lc8Xq3NW08bY8Yjp9rG-HmsuiYWVVigY4ykoGwN1nW-EYe_iChUzUS0oMlp2LkC-PvhcLN6Hw-Ozl1t6IhExrKgQy6zcnRkRgB&sig=AOD64_05PurPj0kDpUVPOTLV-bljLfw6NA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cj9lST3sEaqXmCqmiur8Pv-6diQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCwwboeazDgz6oAwHIA8sEqgThAU_QHPfSbUKIarnoh14fzRBE7ivpyr9pBeDsavDFy2KsKvdVvQOi3hsweNeocMR6uws03W7H7gTp7szu-yZlHTzlFKuS5Nm9Y20RKQXC_3xP-zO3x3mAml8mkySx99LjImstioi9321Tc0msGADSZzDR4ZJOK_4ahq2CH49MuJMGhxOyuaaP4WuhGu8kHdksGLEkotP2BTi6EYPzdjemZk7Q6pcX-R-XRO67u8pz6cQP0R2YvcUxdHI-N3NNh1_3aSQCIVrDnEelSgFwGDTnbPQ-SqKi0sUprXpcAm0Wh2pDY8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJWxs5SutpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCM3Ps5SutpQDFSmR7gEdP3cnIfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE&num=1&cid=CAQS9QEABaugfU20mWgedvAHXAfnXxI7P1ua50gdXEbb9GfQD9S_5o8itw930pctffl_3g9Zng8tYeHCZbx41e4_T_XYRG1QnD4P_UHgpYd-VBTSBaPMF-cZQohzJiaLxQ6sGxIkJYJlN6495DO9PZGhSVhrH4y9cFBZ4Wv082ODR6wD2M3DeqsNAEW9pdqMkQl5mTwvWr-D1CjF9ZGr7E-okPMmZmgGlVRdg5raHDnlp7Lc8Xq3NW08bY8Yjp9rG-HmsuiYWVVigY4ykoGwN1nW-EYe_iChUzUS0oMlp2LkC-PvhcLN6Hw-Ozl1t6IhExrKgQy6zcnRkRgB&sig=AOD64_05PurPj0kDpUVPOTLV-bljLfw6NA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cj9lST3sEaqXmCqmiur8Pv-6diQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCwwboeazDgz6oAwHIA8sEqgThAU_QHPfSbUKIarnoh14fzRBE7ivpyr9pBeDsavDFy2KsKvdVvQOi3hsweNeocMR6uws03W7H7gTp7szu-yZlHTzlFKuS5Nm9Y20RKQXC_3xP-zO3x3mAml8mkySx99LjImstioi9321Tc0msGADSZzDR4ZJOK_4ahq2CH49MuJMGhxOyuaaP4WuhGu8kHdksGLEkotP2BTi6EYPzdjemZk7Q6pcX-R-XRO67u8pz6cQP0R2YvcUxdHI-N3NNh1_3aSQCIVrDnEelSgFwGDTnbPQ-SqKi0sUprXpcAm0Wh2pDY8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJWxs5SutpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCM3Ps5SutpQDFSmR7gEdP3cnIfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE&num=1&cid=CAQS9QEABaugfU20mWgedvAHXAfnXxI7P1ua50gdXEbb9GfQD9S_5o8itw930pctffl_3g9Zng8tYeHCZbx41e4_T_XYRG1QnD4P_UHgpYd-VBTSBaPMF-cZQohzJiaLxQ6sGxIkJYJlN6495DO9PZGhSVhrH4y9cFBZ4Wv082ODR6wD2M3DeqsNAEW9pdqMkQl5mTwvWr-D1CjF9ZGr7E-okPMmZmgGlVRdg5raHDnlp7Lc8Xq3NW08bY8Yjp9rG-HmsuiYWVVigY4ykoGwN1nW-EYe_iChUzUS0oMlp2LkC-PvhcLN6Hw-Ozl1t6IhExrKgQy6zcnRkRgB&sig=AOD64_05PurPj0kDpUVPOTLV-bljLfw6NA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cj9lST3sEaqXmCqmiur8Pv-6diQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCwwboeazDgz6oAwHIA8sEqgThAU_QHPfSbUKIarnoh14fzRBE7ivpyr9pBeDsavDFy2KsKvdVvQOi3hsweNeocMR6uws03W7H7gTp7szu-yZlHTzlFKuS5Nm9Y20RKQXC_3xP-zO3x3mAml8mkySx99LjImstioi9321Tc0msGADSZzDR4ZJOK_4ahq2CH49MuJMGhxOyuaaP4WuhGu8kHdksGLEkotP2BTi6EYPzdjemZk7Q6pcX-R-XRO67u8pz6cQP0R2YvcUxdHI-N3NNh1_3aSQCIVrDnEelSgFwGDTnbPQ-SqKi0sUprXpcAm0Wh2pDY8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJWxs5SutpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCM3Ps5SutpQDFSmR7gEdP3cnIfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE&num=1&cid=CAQS9QEABaugfU20mWgedvAHXAfnXxI7P1ua50gdXEbb9GfQD9S_5o8itw930pctffl_3g9Zng8tYeHCZbx41e4_T_XYRG1QnD4P_UHgpYd-VBTSBaPMF-cZQohzJiaLxQ6sGxIkJYJlN6495DO9PZGhSVhrH4y9cFBZ4Wv082ODR6wD2M3DeqsNAEW9pdqMkQl5mTwvWr-D1CjF9ZGr7E-okPMmZmgGlVRdg5raHDnlp7Lc8Xq3NW08bY8Yjp9rG-HmsuiYWVVigY4ykoGwN1nW-EYe_iChUzUS0oMlp2LkC-PvhcLN6Hw-Ozl1t6IhExrKgQy6zcnRkRgB&sig=AOD64_05PurPj0kDpUVPOTLV-bljLfw6NA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cj9lST3sEaqXmCqmiur8Pv-6diQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCwwboeazDgz6oAwHIA8sEqgThAU_QHPfSbUKIarnoh14fzRBE7ivpyr9pBeDsavDFy2KsKvdVvQOi3hsweNeocMR6uws03W7H7gTp7szu-yZlHTzlFKuS5Nm9Y20RKQXC_3xP-zO3x3mAml8mkySx99LjImstioi9321Tc0msGADSZzDR4ZJOK_4ahq2CH49MuJMGhxOyuaaP4WuhGu8kHdksGLEkotP2BTi6EYPzdjemZk7Q6pcX-R-XRO67u8pz6cQP0R2YvcUxdHI-N3NNh1_3aSQCIVrDnEelSgFwGDTnbPQ-SqKi0sUprXpcAm0Wh2pDY8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJWxs5SutpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCM3Ps5SutpQDFSmR7gEdP3cnIfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE&num=1&cid=CAQS9QEABaugfU20mWgedvAHXAfnXxI7P1ua50gdXEbb9GfQD9S_5o8itw930pctffl_3g9Zng8tYeHCZbx41e4_T_XYRG1QnD4P_UHgpYd-VBTSBaPMF-cZQohzJiaLxQ6sGxIkJYJlN6495DO9PZGhSVhrH4y9cFBZ4Wv082ODR6wD2M3DeqsNAEW9pdqMkQl5mTwvWr-D1CjF9ZGr7E-okPMmZmgGlVRdg5raHDnlp7Lc8Xq3NW08bY8Yjp9rG-HmsuiYWVVigY4ykoGwN1nW-EYe_iChUzUS0oMlp2LkC-PvhcLN6Hw-Ozl1t6IhExrKgQy6zcnRkRgB&sig=AOD64_05PurPj0kDpUVPOTLV-bljLfw6NA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cj9lST3sEaqXmCqmiur8Pv-6diQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCwwboeazDgz6oAwHIA8sEqgThAU_QHPfSbUKIarnoh14fzRBE7ivpyr9pBeDsavDFy2KsKvdVvQOi3hsweNeocMR6uws03W7H7gTp7szu-yZlHTzlFKuS5Nm9Y20RKQXC_3xP-zO3x3mAml8mkySx99LjImstioi9321Tc0msGADSZzDR4ZJOK_4ahq2CH49MuJMGhxOyuaaP4WuhGu8kHdksGLEkotP2BTi6EYPzdjemZk7Q6pcX-R-XRO67u8pz6cQP0R2YvcUxdHI-N3NNh1_3aSQCIVrDnEelSgFwGDTnbPQ-SqKi0sUprXpcAm0Wh2pDY8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJWxs5SutpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCM3Ps5SutpQDFSmR7gEdP3cnIfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE&num=1&cid=CAQS9QEABaugfU20mWgedvAHXAfnXxI7P1ua50gdXEbb9GfQD9S_5o8itw930pctffl_3g9Zng8tYeHCZbx41e4_T_XYRG1QnD4P_UHgpYd-VBTSBaPMF-cZQohzJiaLxQ6sGxIkJYJlN6495DO9PZGhSVhrH4y9cFBZ4Wv082ODR6wD2M3DeqsNAEW9pdqMkQl5mTwvWr-D1CjF9ZGr7E-okPMmZmgGlVRdg5raHDnlp7Lc8Xq3NW08bY8Yjp9rG-HmsuiYWVVigY4ykoGwN1nW-EYe_iChUzUS0oMlp2LkC-PvhcLN6Hw-Ozl1t6IhExrKgQy6zcnRkRgB&sig=AOD64_05PurPj0kDpUVPOTLV-bljLfw6NA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cj9lST3sEaqXmCqmiur8Pv-6diQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCwwboeazDgz6oAwHIA8sEqgThAU_QHPfSbUKIarnoh14fzRBE7ivpyr9pBeDsavDFy2KsKvdVvQOi3hsweNeocMR6uws03W7H7gTp7szu-yZlHTzlFKuS5Nm9Y20RKQXC_3xP-zO3x3mAml8mkySx99LjImstioi9321Tc0msGADSZzDR4ZJOK_4ahq2CH49MuJMGhxOyuaaP4WuhGu8kHdksGLEkotP2BTi6EYPzdjemZk7Q6pcX-R-XRO67u8pz6cQP0R2YvcUxdHI-N3NNh1_3aSQCIVrDnEelSgFwGDTnbPQ-SqKi0sUprXpcAm0Wh2pDY8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJWxs5SutpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCM3Ps5SutpQDFSmR7gEdP3cnIfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE&num=1&cid=CAQS9QEABaugfU20mWgedvAHXAfnXxI7P1ua50gdXEbb9GfQD9S_5o8itw930pctffl_3g9Zng8tYeHCZbx41e4_T_XYRG1QnD4P_UHgpYd-VBTSBaPMF-cZQohzJiaLxQ6sGxIkJYJlN6495DO9PZGhSVhrH4y9cFBZ4Wv082ODR6wD2M3DeqsNAEW9pdqMkQl5mTwvWr-D1CjF9ZGr7E-okPMmZmgGlVRdg5raHDnlp7Lc8Xq3NW08bY8Yjp9rG-HmsuiYWVVigY4ykoGwN1nW-EYe_iChUzUS0oMlp2LkC-PvhcLN6Hw-Ozl1t6IhExrKgQy6zcnRkRgB&sig=AOD64_05PurPj0kDpUVPOTLV-bljLfw6NA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5cmzlK62lAMVKZHuAR0_dychEAEYASAAEgJXxvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWdFDaYuaikVtMj4QtpfchU6kF47Ig3oWyxwP4Fzs8Eivb3WCMw5WwyJXZ1YlcYmP-LNDNXb7JA_M9bc--pIkVedZzsAw-ZCQziVKwMfGDT_PyEqRPxQgGrQ_jZOtu0zjs6POW052tGl2FCieuC8B5yHajlwnFihuFaCriTiggM3rHM0CM2fdgWJOBndGKmuYK7ehh3KvHbLi-YCCWq2R1Zju5tq5CX8TcPZEssdYQcIX5qup4TmIEIgl7mqDZifIb8gLg_PhIP_yJBEaSvcZVYScK6bcdn1xQcIcM0cgCT3yI7FXRxNBYAHplq17rh6ji99__MaXEqdRSHB7ztkGEE627w5g-1VekCrmXiX9Dwax1rHAq9DuSP4c7tqyUNVhrlQobv-Hgb3lrFVUJfA3MvZ16gqjcyUHep1SICvfJR5uQletQ367a1MUbnFKv9BBuRl0W7NhkAoqn5PB68oRfZBSkIdqSPHKhwuu1nat8Q1h8CVcIUHmavLznLST2VcyY388kL8bkiArnmKde39N4q7zDRcBV3oneZdmr5zZg8o4KqrSUXxPLJhOjOMTZ7REdlnXY7bcLgt7AWj3bNGfQjbwWfQRREGzZYGeL9oVSDc-UtrlZh2dCUVDZt5e0tcb8X-c6MrdANelEEpnyPc5b1I6L1HNsxLF8136P1sPw5RRm2JYpzVslj64Mm7hMgOEFvTvWmV7tyhPtDqdkob_3YLYa1f7kQVV1mfsAnVoF9uqy7NagtnD0p_AIDfpaNYF9eMaUKJAw7UETDQyVbiWxPtADarOZpcWg5rQ4QU_Nmhp8QDa1U1tWitWA9SLhecPCk2bXdkD9HQEp7oFK6lGl6fsKolPdvj-2lZCzvMu4FkAo8gTBdueRy_0AeBFiouoh32K8pfxZ3hnVxzuvu-9gfI2yPxnOrbNOgbRoCcUDvdfZ6YmX6RSL8Ustaqxvgw7EoKI9aVDTcM-YS3yCgH69FUMFXT2GboerDN-SvphIW5v7MX-okLQjq9YvH2JE8rxDB-5zVUuZPa9c2oNezVRhpDY85WP4M1ViIrBfs8EmAPh-DLQUP2a4mrMY7N8gQKApZ2VS0eQR5_fWyTbuS0jS7M64yd8vhV5gpf9TaCuIJ5mvJwLV__O1dGb66WxKAVDUqGmvm2xbsql21ZTGN_fY74sCKJC7NQJRlifTSrnWlRkpJC_uRdtJGQnI0zHyjtRghwI5R2QgMM00Ppc3TdwWnwKgnUYgi4a7QBQoB3qBNzP_j_D56rjbvTZxuZfR-Ltu-8rNoLv6WKZ1CbKUKeH_hERmxApmIuILWx5EuvdzR76altV4fa_aOCQ3CdGjk3c122mPM7Zx7XNc34kyBYc2WWubdOno7ktTSqolGA3lp1J8Fb_R6TjVSgfRVL1SnCuzsbuGdEZqbJh19wfuPtxBiurf8a_F5jyx-5zYMMgv0iaAfiyl_GB3NIPS2JaaSWeWar2aSq-Gx5V3lAGMwLLjQT-izl7336qZg-eBQERh2sfeqY6x8Q3fa2uE3148TgU9y0SUsqcMunUbMtVhwWXraOvzPDsbNWwJwEOTOw-aL6vyk1wIm-TE2ULtLTAofbCrb55-2Aaq8paSe-W0A8f1NDdJlG-vB6F_I0Rw_OPOIitUbbSpK8_7ee9LQ0VdghjSEKA4woIIrm47KFDpuwJh9ekoNnBMXta2fMz1GtU5sjOi4LxMKSEVZR8YlMd57gH6_maCNAJ3E2FBUMWLFEtd6yfZHrkNxns4caBeUDw3k4svZVnLhaT1xiSo0i7GzyI-XyZYZq5OucsoxDq8Y9tWXj5egFAq4FrKY7Z5RAoXd9Ipk89FLHNreh1f-3baMdByryOFnYNmn4Zgmcdd5pKDPTNA1dnG2hOk4-uxyj3aVhjFlO3fDt5PuUb5fOHjImmzQLEUG4fXi4WT3LkhC0ngZBhUxI4eD09QGHqXp4eCiC6XGkfD-BgM30A0nPJueT0Fga2MDE3HWyNYALj3GUGquBm3R1NsqtO3-WdagFQYGkYaQn-c3_IejNc9ICn-5YyHgBYfaPYktUTrpFyRRtni_d5tYNtkooBhWWOrEnDmGEIVWauZz6YDIFUAQtKBqiS0ky8jTpEOHqB67Q3pzp-xEZuJszJeeS8YLoPSm0BfXeX08Fj8PFHmtCpFuCaHeu5YNkIts0gll4r8vX4-iKmFF8vxPehWq23w51ZSZKTQTuWH-wp-dcJsCtCZzvSGy0WY_ljE9S6zoZLRdoInt_2_ujr6wgKBndYLFRbs7ul-RM12HBKGpIsoJ1A_0p4ygvswFE1QmMAiBCSQGxmOmrSvaRaoONT_q72WigDwPfnm_8Gb3Lc_Ens6ed_2uz_riGqQxlfLsjBdjdAsbtgiBZmr2HzPy9B1oLEp0b2PTSS051JvBKEiNta2ZZC1Do-7kwnfG5AcbLxLTLccAHPL7TXhdnuP_4L3fpGS7W_gXwvocYTMmrF7LWZTnx9_1WOVCbrIPKPKehEU_olKSX1uWDCuAv_Q&opi=122715837)

This document describes access control on the content of message headers and message body lines; it is implemented by the Postfix **[cleanup](https://linux.die.net/man/8/cleanup)** (8) server before mail is queued. See **[access](https://linux.die.net/man/5/access)** (5) for access control on remote SMTP client information.

Each message header or message body line is compared against a list of patterns. When a match is found the corresponding action is executed, and the matching process is repeated for the next message header or message body line.

For examples, see the EXAMPLES section at the end of this manual page.

Postfix header or body_checks are designed to stop a flood of mail from worms or viruses; they do not decode attachments, and they do not unzip archives. See the documents referenced below in the README FILES section if you need more sophisticated content analysis.

Postfix supports four built-in content inspection classes:

**header_checks**
: These are applied to initial message headers (except for the headers that are processed with **mime_header_checks** ).

**mime_header_checks** (default: **$header_checks** )
: 
  These are applied to MIME related message headers only.
  
  This feature is available in Postfix 2.0 and later.

**nested_header_checks** (default: **$header_checks** )
: 
  These are applied to message headers of attached email messages (except for the headers that are processed with **mime_header_checks** ).
  
  This feature is available in Postfix 2.0 and later.

**body_checks**
: 
  These are applied to all other content, including multi-part message boundaries.
  
  With Postfix versions before 2.0, all content after the initial message headers is treated as body content.

Note: message headers are examined one logical header at a time, even when a message header spans multiple lines. Body lines are always examined one line at a time.

## Compatibility

With Postfix version 2.2 and earlier specify " **postmap -fq** " to query a table that contains case sensitive patterns. By default, regexp: and pcre: patterns are case insensitive.

## Table Format

This document assumes that header and body_checks rules are specified in the form of Postfix regular expression lookup tables. Usually the best performance is obtained with **pcre** (Perl Compatible Regular Expression) tables, but the slower **regexp** (POSIX regular expressions) support is more widely available. Use the command " **postconf -m** " to find out what lookup table types your Postfix system supports.

The general format of Postfix regular expression tables is given below. For a discussion of specific pattern or flags syntax, see **[pcre_table](https://linux.die.net/man/5/pcre_table)** (5) or **[regexp_table](https://linux.die.net/man/5/regexp_table)** (5), respectively.

**/** *pattern* **/** *flags action*
: When / *pattern* / matches the input string, execute the corresponding *action* . See below for a list of possible actions.

**!/** *pattern* **/** *flags action*
: When / *pattern* / does **not** match the input string, execute the corresponding *action* .

**if /** *pattern* **/** *flags*
**endif**

Match the input string against the patterns between **if** and **endif** , if and only if the same input string also matches / *pattern* /. The **if** .. **endif** can nest.
Note: do not prepend whitespace to patterns inside **if** .. **endif** .
**if !/** *pattern* **/** *flags*
**endif**

Match the input string against the patterns between **if** and **endif** , if and only if the same input string does **not** match / *pattern* /. The **if** .. **endif** can nest.
blank lines and comments
: Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a '#'.

multi-line text
: A pattern/action line starts with non-whitespace text. A line that starts with whitespace continues a logical line.

## Table Search Order

For each line of message input, the patterns are applied in the order as specified in the table. When a pattern is found that matches the input line, the corresponding action is executed and then the next input line is inspected.

## Text Substitution

Substitution of substrings from the matched expression into the *action* string is possible using the conventional Perl syntax ( **$1** , **$2** , etc.). The macros in the result string may need to be written as **${n}** or **$(n)** if they aren't followed by whitespace.

Note: since negated patterns (those preceded by **!** ) return a result when the expression does not match, substitutions are not available for negated patterns.

## Actions

Action names are case insensitive. They are shown in upper case for consistency with other Postfix documentation.

**DISCARD** *optional text...*
: 
  Claim successful delivery and silently discard the message. Log the optional text if specified, otherwise log a generic message.
  
  Note: this action disables further header or body_checks inspection of the current message and affects all recipients. To discard only one recipient without discarding the entire message, use the **[transport](https://linux.die.net/man/5/transport)** (5) table to direct mail to the **[discard](https://linux.die.net/man/8/discard)** (8) service.
  
  This feature is available in Postfix 2.0 and later.

**DUNNO**

Pretend that the input line did not match any pattern, and inspect the next input line. This action can be used to shorten the table search.
For backwards compatibility reasons, Postfix also accepts **OK** but it is (and always has been) treated as **DUNNO** .

This feature is available in Postfix 2.1 and later.
**FILTER** *transport:destination*
: 
  Write a content filter request to the queue file, and inspect the next input line. After the complete message is received it will be sent through the specified external content filter. More information about external content filters is in the Postfix FILTER_README file.
  
  Note: this action overrides the **content_filter** setting, and affects all recipients of the message. In the case that multiple **FILTER** actions fire, only the last one is executed.
  
  This feature is available in Postfix 2.0 and later.

**HOLD** *optional text...*
: 
  Arrange for the message to be placed on the **hold** queue, and inspect the next input line. The message remains on **hold** until someone either deletes it or releases it for delivery. Log the optional text if specified, otherwise log a generic message.
  
  Mail that is placed on hold can be examined with the **[postcat](https://linux.die.net/man/1/postcat)** (1) command, and can be destroyed or released with the **[postsuper](https://linux.die.net/man/1/postsuper)** (1) command.
  
  Note: use " **postsuper -r** " to release mail that was kept on hold for a significant fraction of **$maximal_queue_lifetime** or **$bounce_queue_lifetime** , or longer. Use " **postsuper -H** " only for mail that will not expire within a few delivery attempts.
  
  Note: this action affects all recipients of the message.
  
  This feature is available in Postfix 2.0 and later.

**IGNORE**

Delete the current line from the input, and inspect the next input line.
**PREPEND** *text...*
: 
  Prepend one line with the specified text, and inspect the next input line.
  
  Notes:
: 
  • The prepended text is output on a separate line, immediately before the input that triggered the **PREPEND** action.
  
  • The prepended text is not considered part of the input stream: it is not subject to header/body checks or address rewriting, and it does not affect the way that Postfix adds missing message headers.
  
  • When prepending text before a message header line, the prepended text must begin with a valid message header label.
  
  • This action cannot be used to prepend multi-line text.
: This feature is available in Postfix 2.1 and later.

**REDIRECT** *user@domain*
: 
  Write a message redirection request to the queue file, and inspect the next input line. After the message is queued, it will be sent to the specified address instead of the intended **recipient** (s).
  
  Note: this action overrides the **FILTER** action, and affects all recipients of the message. If multiple **REDIRECT** actions fire, only the last one is executed.
  
  This feature is available in Postfix 2.1 and later.

**REPLACE** *text...*
: 
  Replace the current line with the specified text, and inspect the next input line.
  
  This feature is available in Postfix 2.2 and later. The description below applies to Postfix 2.2.2 and later.
  
  Notes:
: 
  • When replacing a message header line, the replacement text must begin with a valid header label.
  
  • The replaced text remains part of the input stream. Unlike the result from the **PREPEND** action, a replaced message header may be subject to address rewriting and may affect the way that Postfix adds missing message headers.

**REJECT** *optional text...*
: 
  Reject the entire message. Reply with *optional text...* when the optional text is specified, otherwise reply with a generic error message.
  
  Note: this action disables further header or body_checks inspection of the current message and affects all recipients.
  
  Postfix version 2.3 and later support enhanced status codes. When no code is specified at the beginning of *optional text...* , Postfix inserts a default enhanced status code of "5.7.1".

**WARN** *optional text...*
: Log a warning with the *optional text...* (or log a generic message), and inspect the next input line. This action is useful for debugging and for testing a pattern before applying more drastic actions.

## Bugs

Empty lines never match, because some map types mis-behave when given a zero-length search string. This limitation may be removed for regular expression tables in a future release.

Many people overlook the main limitations of header and body_checks rules.

• These rules operate on one logical message header or one body line at a time. A decision made for one line is not carried over to the next line.

• If text in the message body is encoded (RFC 2045) then the rules need to be specified for the encoded form.

• Likewise, when message headers are encoded (RFC 2047) then the rules need to be specified for the encoded form.
Message headers added by the **[cleanup](https://linux.die.net/man/8/cleanup)** (8) daemon itself are excluded from inspection. Examples of such message headers are **From:** , **To:** , **Message-ID:** , **Date:** .

Message headers deleted by the **[cleanup](https://linux.die.net/man/8/cleanup)** (8) daemon will be examined before they are deleted. Examples are: **Bcc:, Content-Length:** , **Return-Path:** .

## Configuration Parameters

**body_checks**

: Lookup tables with content filter rules for message body lines. These filters see one physical line at a time, in chunks of at most **$line_length_limit** bytes.

**body_checks_size_limit**
: The amount of content per message body segment (attachment) that is subjected to **$body_checks** filtering.

**header_checks**
**mime_header_checks** (default: **$header_checks** )
**nested_header_checks** (default: **$header_checks** )
: 
  Lookup tables with content filter rules for message header lines: respectively, these are applied to the initial message headers (not including MIME headers), to the MIME headers anywhere in the message, and to the initial headers of attached messages.
  
  Note: these filters see one logical message header at a time, even when a message header spans multiple lines. Message headers that are longer than **$header_size_limit** characters are truncated.

**disable_mime_input_processing**
: 
  While receiving mail, give no special treatment to MIME related message headers; all text after the initial message headers is considered to be part of the message body. This means that **header_checks** is applied to all the initial message headers, and that **body_checks** is applied to the remainder of the message.
  
  Note: when used in this manner, **body_checks** will process a multi-line message header one line at a time.

## Examples

Header pattern to block attachments with bad file name extensions. For convenience, the PCRE /x flag is specified, so that there is no need to collapse the pattern into a single line of text. The purpose of the [[:xdigit:]] sub-expressions is to recognize Windows CLSID strings.

```
/etc/postfix/main.cf:
    header_checks = pcre:/etc/postfix/header_checks.pcre

/etc/postfix/header_checks.pcre:
    /^Content-(Disposition|Type).*name\s*=\s*"?(.*(\.|=2E)(
      ade|adp|asp|bas|bat|chm|cmd|com|cpl|crt|dll|exe|
      hlp|ht[at]|
      inf|ins|isp|jse?|lnk|md[betw]|ms[cipt]|nws|
      \{[[:xdigit:]]{8}(?:-[[:xdigit:]]{4}){3}-[[:xdigit:]]{12}\}|
      ops|pcd|pif|prf|reg|sc[frt]|sh[bsm]|swf|
      vb[esx]?|vxd|ws[cfh]))(\?=)?"?\s*(;|$)/x
        REJECT Attachment name "$2" may not end with ".$4"
```

Body pattern to stop a specific HTML browser vulnerability exploit.

```
/etc/postfix/main.cf:
    body_checks = regexp:/etc/postfix/body_checks

/etc/postfix/body_checks:
    /^<iframe src=(3D)?cid:.* height=(3D)?0 width=(3D)?0>$/
        REJECT IFRAME vulnerability exploit
```

## See Also

```
cleanup (8), canonicalize and enqueue Postfix message
 pcre_table (5), format of PCRE lookup tables
 regexp_table (5), format of POSIX regular expression tables
 postconf (1), Postfix configuration utility
 postmap (1), Postfix lookup table management
 postsuper (1), Postfix janitor
 postcat (1), show Postfix queue file contents
RFC 2045, base64 and quoted-printable encoding rules
RFC 2047, message header encoding for non-ASCII text
```

## Readme Files

Use " **postconf readme_directory** " or " **postconf html_directory** " to locate this information.

```
DATABASE_README, Postfix lookup table overview
CONTENT_INSPECTION_README, Postfix content inspection overview
BUILTIN_FILTER_README, Postfix built-in content inspection
BACKSCATTER_README, blocking returned forged mail
```

## License

The Secure Mailer license must be distributed with this software.

## **AUTHOR** (S)

```
Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
```

## Referenced By

**[postconf](https://linux.die.net/man/5/postconf)** (5), **[postfix](https://linux.die.net/man/1/postfix)** (1), **[smtp](https://linux.die.net/man/8/smtp)** (8)
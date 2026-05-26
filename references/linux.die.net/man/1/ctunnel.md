---
title: ctunnel(1) - Linux man page
source: "https://linux.die.net/man/1/ctunnel"
---

# ctunnel(1) - Linux man page

## Name

ctunnel - Cryptographic tunnel for TCP and UDP protocols.

## Synopsis

**ctunnel [options]**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CPi5lRI4BaoTkOvKvtdEP8oPa6Qr90crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAtu4hTqBv4M-qAMByANIqgTkAU_Qwq3fXwS-3-K8xnITkDXUqoxtXt1k6OnbeArdvaNp8ZQfxw_bjP59qLtRDcrSioq8OJqt2cB9eUtpf5JNf4jDE9V9fb3sLRPrsyc6RXnPVJZcln6m0z071711S0H5TihUkC3T_wmyfGiNP3QPa97X23LZ0iiCGYF3G3Mgw7VciM6UDgSfA2AT1noBrwDcRJtS9eAJ9pfn6uFC6Hk_N2r5PhuqjibapS5ZaTRRxaW3PtMuU6InvP34o83821zL-Ac_uVk6t8gFlbHPe2nl1jAMrB0Rn0e6hQnln1fVfjowEEx9HcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNOm7OjjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCKGb7-jjsJQDFfJXLQQd8oE2rfANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE&num=1&cid=CAQS0gEABaugfZUp3y7YfCdtFDj-HI7btyXQuHM_YWbhcD5scztNNpUltEFhEzFXC2oU4T_2ZnfXOWxR5Zb5GYRrCA_brMrwDlsWhW_2fDzIwz4v2lRXy4XGCe03n6Y01nntYohkiKJhypcgUwp_hnkBBjD_s_5sUHfIKoECeqi0PUiS6Kl47l_cVVtL3xfqSuDrT0BL6UKarnjSARy51Hl2t_fVIXHtwrQuqYQx3keG4gvj30MyLnCpG5THTInhpiTUaXbfr8ux4U1NWp5Y6I5LGu-8zjAYAQ&sig=AOD64_0024d4HAtniQbQ7iEpZGyRXCsy5g&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[CDN加速包  
限时优惠](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CPi5lRI4BaoTkOvKvtdEP8oPa6Qr90crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAtu4hTqBv4M-qAMByANIqgTkAU_Qwq3fXwS-3-K8xnITkDXUqoxtXt1k6OnbeArdvaNp8ZQfxw_bjP59qLtRDcrSioq8OJqt2cB9eUtpf5JNf4jDE9V9fb3sLRPrsyc6RXnPVJZcln6m0z071711S0H5TihUkC3T_wmyfGiNP3QPa97X23LZ0iiCGYF3G3Mgw7VciM6UDgSfA2AT1noBrwDcRJtS9eAJ9pfn6uFC6Hk_N2r5PhuqjibapS5ZaTRRxaW3PtMuU6InvP34o83821zL-Ac_uVk6t8gFlbHPe2nl1jAMrB0Rn0e6hQnln1fVfjowEEx9HcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNOm7OjjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCKGb7-jjsJQDFfJXLQQd8oE2rfANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE&num=1&cid=CAQS0gEABaugfZUp3y7YfCdtFDj-HI7btyXQuHM_YWbhcD5scztNNpUltEFhEzFXC2oU4T_2ZnfXOWxR5Zb5GYRrCA_brMrwDlsWhW_2fDzIwz4v2lRXy4XGCe03n6Y01nntYohkiKJhypcgUwp_hnkBBjD_s_5sUHfIKoECeqi0PUiS6Kl47l_cVVtL3xfqSuDrT0BL6UKarnjSARy51Hl2t_fVIXHtwrQuqYQx3keG4gvj30MyLnCpG5THTInhpiTUaXbfr8ux4U1NWp5Y6I5LGu-8zjAYAQ&sig=AOD64_0024d4HAtniQbQ7iEpZGyRXCsy5g&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CPi5lRI4BaoTkOvKvtdEP8oPa6Qr90crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAtu4hTqBv4M-qAMByANIqgTkAU_Qwq3fXwS-3-K8xnITkDXUqoxtXt1k6OnbeArdvaNp8ZQfxw_bjP59qLtRDcrSioq8OJqt2cB9eUtpf5JNf4jDE9V9fb3sLRPrsyc6RXnPVJZcln6m0z071711S0H5TihUkC3T_wmyfGiNP3QPa97X23LZ0iiCGYF3G3Mgw7VciM6UDgSfA2AT1noBrwDcRJtS9eAJ9pfn6uFC6Hk_N2r5PhuqjibapS5ZaTRRxaW3PtMuU6InvP34o83821zL-Ac_uVk6t8gFlbHPe2nl1jAMrB0Rn0e6hQnln1fVfjowEEx9HcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNOm7OjjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCKGb7-jjsJQDFfJXLQQd8oE2rfANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE&num=1&cid=CAQS0gEABaugfZUp3y7YfCdtFDj-HI7btyXQuHM_YWbhcD5scztNNpUltEFhEzFXC2oU4T_2ZnfXOWxR5Zb5GYRrCA_brMrwDlsWhW_2fDzIwz4v2lRXy4XGCe03n6Y01nntYohkiKJhypcgUwp_hnkBBjD_s_5sUHfIKoECeqi0PUiS6Kl47l_cVVtL3xfqSuDrT0BL6UKarnjSARy51Hl2t_fVIXHtwrQuqYQx3keG4gvj30MyLnCpG5THTInhpiTUaXbfr8ux4U1NWp5Y6I5LGu-8zjAYAQ&sig=AOD64_0024d4HAtniQbQ7iEpZGyRXCsy5g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CPi5lRI4BaoTkOvKvtdEP8oPa6Qr90crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAtu4hTqBv4M-qAMByANIqgTkAU_Qwq3fXwS-3-K8xnITkDXUqoxtXt1k6OnbeArdvaNp8ZQfxw_bjP59qLtRDcrSioq8OJqt2cB9eUtpf5JNf4jDE9V9fb3sLRPrsyc6RXnPVJZcln6m0z071711S0H5TihUkC3T_wmyfGiNP3QPa97X23LZ0iiCGYF3G3Mgw7VciM6UDgSfA2AT1noBrwDcRJtS9eAJ9pfn6uFC6Hk_N2r5PhuqjibapS5ZaTRRxaW3PtMuU6InvP34o83821zL-Ac_uVk6t8gFlbHPe2nl1jAMrB0Rn0e6hQnln1fVfjowEEx9HcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNOm7OjjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCKGb7-jjsJQDFfJXLQQd8oE2rfANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE&num=1&cid=CAQS0gEABaugfZUp3y7YfCdtFDj-HI7btyXQuHM_YWbhcD5scztNNpUltEFhEzFXC2oU4T_2ZnfXOWxR5Zb5GYRrCA_brMrwDlsWhW_2fDzIwz4v2lRXy4XGCe03n6Y01nntYohkiKJhypcgUwp_hnkBBjD_s_5sUHfIKoECeqi0PUiS6Kl47l_cVVtL3xfqSuDrT0BL6UKarnjSARy51Hl2t_fVIXHtwrQuqYQx3keG4gvj30MyLnCpG5THTInhpiTUaXbfr8ux4U1NWp5Y6I5LGu-8zjAYAQ&sig=AOD64_0024d4HAtniQbQ7iEpZGyRXCsy5g&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[多种规格和加速区域，低延迟，  
高并发，稳定流畅网络体验，适  
配视频直播，境外加速等场景。](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CPi5lRI4BaoTkOvKvtdEP8oPa6Qr90crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAtu4hTqBv4M-qAMByANIqgTkAU_Qwq3fXwS-3-K8xnITkDXUqoxtXt1k6OnbeArdvaNp8ZQfxw_bjP59qLtRDcrSioq8OJqt2cB9eUtpf5JNf4jDE9V9fb3sLRPrsyc6RXnPVJZcln6m0z071711S0H5TihUkC3T_wmyfGiNP3QPa97X23LZ0iiCGYF3G3Mgw7VciM6UDgSfA2AT1noBrwDcRJtS9eAJ9pfn6uFC6Hk_N2r5PhuqjibapS5ZaTRRxaW3PtMuU6InvP34o83821zL-Ac_uVk6t8gFlbHPe2nl1jAMrB0Rn0e6hQnln1fVfjowEEx9HcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNOm7OjjsJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCKGb7-jjsJQDFfJXLQQd8oE2rfANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE&num=1&cid=CAQS0gEABaugfZUp3y7YfCdtFDj-HI7btyXQuHM_YWbhcD5scztNNpUltEFhEzFXC2oU4T_2ZnfXOWxR5Zb5GYRrCA_brMrwDlsWhW_2fDzIwz4v2lRXy4XGCe03n6Y01nntYohkiKJhypcgUwp_hnkBBjD_s_5sUHfIKoECeqi0PUiS6Kl47l_cVVtL3xfqSuDrT0BL6UKarnjSARy51Hl2t_fVIXHtwrQuqYQx3keG4gvj30MyLnCpG5THTInhpiTUaXbfr8ux4U1NWp5Y6I5LGu-8zjAYAQ&sig=AOD64_0024d4HAtniQbQ7iEpZGyRXCsy5g&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIhJbv6OOwlAMV8lctBB3ygTatEAEYASAAEgKvr_D_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU_l98Ts8k-SkqBAJLyZNKjuZKpJ_FJf1HCB8zv6H499hnwVPiJx2Wg3YZgJunVByKtEtVYJM_LUj-x4KNjgc0aVqeiKZIQlchZ3jg7R00qj_qmwX91YmvJPv3Ji82SI-O_OU9OvcEnsvHaDReSPtMroL9Al-NZ5yCX0CZL_mG602Fo_rjHVeRnf5usTzR3LhNbYQCoXECurV3-K7Hz-ZtWTwOCr640C2sfqFMt4d_OVcPSjFUiqMA2UqgABMTggD8jrcIAqyZNBm22olxNxR55WICt_cB9xXqhV08fViOGr6uNuQ8A2VCIb-PcmrsxzaakEDEqdWhHkbvJjaMYUPzE6f0TPdDbulTtL40SN9U5q8QMep3vUtXi3qKzDD_AS2JBYhKVbEIsw6yT59XLEn3lk0DuhaR1kogoCwBtagZ67HauylGPTXPC6OrV5lTwlITv5iH81ZXS8lK6thxNo43GI6lbFL1EGeNbfOsVSWmN5m7tnQ3jSRgPA2KJUG0uop35f39IWylmmkTx-DdV-hViI1ZwW6tlLsJUbvrOf3HiEltFJ2e4OKQklnpxqxGcbQ9Fa2Sth8ytA5Q0giXHt2JsSN9Gvrur-2V4j95-Wuh6rMb8FyoiiqIap4Mg-DJQqph8t6PM1_6DIzmJpoWcUv3YdmvYjrCmLzX1DNveMfX7QfdyAK2eW8Su-k4-IGopmsQgGLy1JaTXvsFytTLEtWIvCQUj3772R-bMF2zV03Xoz1fGEa8b9DIL0-nWvzBeh7INbS5rRBgSJIRfUkKpXfZSliXA21qEx1Rmb7NNcKoAxhjU6V17oxPYgexTNZdwvp6GLR4ubh5IlafBGuM1IYJAPVsq56U3hIVMuSXf3XlSlqQ6L39UqgBFOMk8UoVdER6KrFTQ-nZqVEy-0fH90KlzgUzHRk2RhXRwP-bRv5BFPdB__0F4oBX9a-3f9NvvJdMff8VA2tqu9HfAwZFp1dJBW4ODsiWV83zajRIqGNsyQIiDFwJcA6K2UvRq1WzOxWfsv-ool-AfUwzcq7f57-d6LbaGORU_i6F9ntA_fgwRe3BtWyE81XBQ4yVgbLHlKMW8NM2xv1KEdwTThIF_0GO9LDnB1npKw-gjX83Mlxq3RYHWLkGxSWpvWthoUmE8pR-MARG_wSGSOCFwZweMzYUAjLSwCnGzpuQ8mYffwKDCGhiufKu_1UBuCd1g3KjSS20ZotVH1Qs5MiEqt3IpRNd4tFy0mKxASIN6HnY-oXcFnpXHUoIeJmA0Co1yOOv8JtbMH4QmJGh0BHLEmnLjlvJZ1I_8e1yNfHAdnydUWtmhKFyMnrQRPFr00VFk5uiFM1wr7b-fG8RfbzMCsPrlAtAT_MnVnBYBcCL4hD1WJiYlPW4VRRVLwK0Er7_FeAL4xpHsJrjiF1B7QkSFepzPNx22GjbSi754PlS569RU4ZR-CLXzNFLc1DBbxfSXLAeK0TkCs7d-2fxVznN3Lq2y69qCqmLAg2gZPFpskFYObFQCXLpG-9u2W_CDkqQOcPPceIRrwI-tgxBK74OaIfiLIXyVubNf89KO9Mikqi9UMY1dseK_v_4eRv6dOjWFy2sCepAxBrsuZEqS0OCNg6U9YFuM5MBW-6mKEvXNCVsOCpGdUxGDwGSPGZt81pGTR5alqGzEJZMykS7TjJPCptWoZGtQ12FGuNkXsyjmSFWB9dRdPLlNgHWFaG5KLP8HShHnN6AmndauOWdnHUBRxDE2x4D2cO8ZG4LkEoj8tKKaF-t5UWP5KQrnCj22VNsuvJa-ZJo7HeQOxEl9rCMONTqfyhK0oDeuDE9uo4X4dFtxNbSs6_RXK4eWPYLUPBmFvEU6vSPrUR4rBCSpCXcy4JFJae4b60U38R9eQc0FZj7Bdq6v00O-vvwP4feUH9DuFgC8gXjqOM80bWNVlQ3s4saNCftdjU654qs2qoz7Do2m3FIVbv9DsyR27ER34JoB2o21c4duSHzEJlAkcF4urYQbvt5lcXsSNvKP8LGKkTtHP-sND1UOWl0hR4SamSsxQxzz5-CsIIsmZko3PE2z6dEAIllLtQpxFJmbgo1Wv-KeY9FGWJrpC941TSZ2TuJ1tp0Sjn_hP9IZYG7AqZUlBdD03dyrCcsE2tj5jWibBBY16lnc3h8HatxyzwbFaTVan5R6bvZzWRlzv92_HP9ygaXOAa2vMpzi7wdGptz9WhG5an083zaxMfVrXAv1R0m9BdZmPud0mx12LajJ9_w9hDMgMH8QJxuAUbTAWaepVbnh80A00ZfiLgQird4BZfZu_rJe-R1NQuDB6j0olDJV8bKAxiCIydEiwMNxPq8ANrIPhCPPnHW2LpqCdEJ4Bc9URwo7twurKr1MODavB2RppUi9apiAsreSoWvtH-j8gjygBo0LwyRkAjuye--6h8Dt4g&opi=122715837) This manual page documents briefly the **ctunnel** command.

**ctunnel** is a command line program for tunneling and/or proxying TCP or UDP connections via a cryptographic tunnel.

ctunnel can be used to secure any existing TCP or UDP based protocol, such as (but not limited to) HTTP, Telnet, FTP, RSH, MySQL, VNC, SSH, XDMCP and NFS.

ctunnel can also proxy connections, effectivly bouncing a cryptographic tunnel via any number of intermediary hosts (at a loss of speed of course).

## Options

**-U**
: Use the UDP Protocol (if not set, use TCP by default)

**-n**
: Stay in the foreground, do no daemonize.

**-p**
: Print Stored Key, IV, and Cipher then exit.

**-v**
: Print version iformation then exit.

**-h**
: Print usage syntax.

**-z #**
: Enable libz compression on the tunnel. Optionally supply a compression level (0-9), default is 5. Note: Good for slow connections, however this can actually slow down a fast connection.

**-b #**
: Packet buffer size in bytes. Default is 2048. Note: When using high compression ratios, increasing this number can help speed up latent connections.

**-c**
: (manditory) Operate in Client Mode. (do not use with -s)

**-s**
: (manditory) Operate in Server Mode. (do not use with -c)

**-l**
: (manditory) Listen for TCP/UDP connections on this port.

**-f**
: (manditory) Forward TCP/UDP from -l to this port.

**-H**
: (manditory) Forward TCP/UDP encrypted packets to this host.

**-C**
: (manditory) Encrypt TCP/UDP packets with this ciper. See CIPHERS below.

**-M**
: (manditory/libgcrypt only) Encryption mode for TCP/UDP. See CIPHERS below.

## Keys

On first invocation (or when then ~/.passkey file is missing), ctunnel will prompt via STDIN for a Key and IV.

After you input your Key and IV, ctunnel will automatically use the Key and IV it stores in ~/.passkey until this file is removed.

It is IMPERATIVE that this keyfile (~/.passkey) be protected with STRONG permissions. Anyone with access to this Key and IV can potentially decrypt your stream.

## Ciphers

In order for ctunnel to reliably encrypt traffic, it relies on a synchronous stream cipher, such as CFB or OFB. Other cipher modes might be supported.

If ctunnel was compiled with OpenSSL, ciphers may be specified with only the -C option, in the OpenSSL format. Example:

> -C aes-256-cfb

See ***ENC** (1SSL)* - SUPPORTED CIPHERS

If ctunnel was compiled with libgcrypt, ciphers must be specified with the -C and -M options, for example:

> -C aes256 -M cfb

## Example

### Mysql encrypted tunnel

Server (remote machine): ./ctunnel -s -l 2021 -f 3306 -H 127.0.0.1 -C aes256 -M cfb

Client (local): ./ctunnel -c -l 2020 -f 2021 -H <remote ip> -C aes256 -M cfb

Now simply connect with the Mysql Client to the local end of the encrypted tunnel: mysql -u root -p -h 127.0.0.1 -P 2020

### Mysql encrypted tunnel proxy

Server (remote machine); ./ctunnel -s -H 127.0.0.1 -l 2224 -f 3306 -C aes-256-cfb

Proxy (intermediary machine): ./ctunnel -s -H 127.0.0.1 -l 2222 -f 2223 -C aes-256-cfb  
./ctunnel -c -H 10.0.0.4 -l 2223 -f 2224 -C aes-256-cfb

Client (local): ./ctunnel -c -H 10.0.0.3 -l 2221 -f 2222 -C aes-256-cfb

This example provides an ecrypted tunnel from 10.0.0.3, via 10.0.0.4 to the remote machine.

## Author

Written by Jess Mahan.

## Reporting Bugs

Report bugs to ctunnel-'date +%s'@nardcore.org. Please include as much detail as possible.

## Copyright

Copyright © 2011 Jess Mahan. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.
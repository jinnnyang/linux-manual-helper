---
title: "lseek(3): move read/write file offset - Linux man page"
source: "https://linux.die.net/man/3/lseek"
---

# lseek(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

lseek - move the read/write file offset

## Synopsis

rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%7=73!9sqrm(&2004521;&>`dopb/%5bgipf+!3=21>0;:%9aihwc)!7251912?'9efotm(&2043112?&>5333737$&03211>:6*>ptpf/%72?7[解锁全球网络  
畅享自由](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cp6EDn4cEavSbHaqfodAPo9joiQ2Ev_CChwGvkY6R8RWm8YbjoAIQASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE3gFP0IkIVj_GqR7x44sfNUJqdoL3zAINjmp7Jx70ff0_jvF-N8dvnVX8cXDFSdqYcrhpL9Zl6sWbwulY0FAJ5mZJzDo_6KY6K7mA09bggfkIiqjlJELNopYtKY4nbcCd8flYpVMjEFvRAAWJmHdHN77LOv84dCqdQMDX2BPe7GMx6PMkq_x8hMpB0f2RDKivPZie41OfDDQSd6QP79KgsaYqBjeHs-Xh4EaMmqRKLgZN2lT8ypBA83nF6_j2aBxmH3Vv_U9FItF9n8RrykGtTm2Xy3j_79waPLrPS-6AnH7ABJ_rivvLBYgF-cqt8FeAB5iUgc4CqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljnxsTzubaUA7EJycOxGgTe0fCACgGYCwHICwGqDQJDTsgNAeoNEwia78TzubaUAxWqTwgEHSMsOtHwDQKIDgmwDvnshvAY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKB29UASCjE4NjI3Nzk2NDIYAbIYCRICu08YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItOfE87m2lAMVqk8IBB0jLDrREAEYASAAEgJwkfD_BwE&num=1&cid=CAQS0QEABaugfQIOfUNyjeEpoSPdV7LRF2xjn0AR8CM0wRh_QwWaowyzyBG_l_f1SDKg2LyFR6FzosrpTmkyeCpN1XGjmXyBYEqQeqmCdUKNcbrfejYz5MRmFWBhmXQJmZLNlbpv2Vpu4LtU0AH3LrGPOzkDyHZ3oOGrZl8P1S-bfpjPkEX2HBJlKgwfF8XpGOS3rLCnm2U9OGC84ANAjb-3FWkPje9eaIuVNZeDjxV_9_kog-95C0lfrGOKJ5CRlsNeRjBZeUPVKZTKDRizNKXONufazxgB&sig=AOD64_2svlc_lZ6PoiQ5KvzQfW0UdQJWmQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMItOfE87m2lAMVqk8IBB0jLDrREAEYASAAEgJwkfD_BwE)[我们的合作伙伴遍布全球,资深技术  
团队24/7实时服务,全球195个国家  
拥有超过3400万IP,](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cp6EDn4cEavSbHaqfodAPo9joiQ2Ev_CChwGvkY6R8RWm8YbjoAIQASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE3gFP0IkIVj_GqR7x44sfNUJqdoL3zAINjmp7Jx70ff0_jvF-N8dvnVX8cXDFSdqYcrhpL9Zl6sWbwulY0FAJ5mZJzDo_6KY6K7mA09bggfkIiqjlJELNopYtKY4nbcCd8flYpVMjEFvRAAWJmHdHN77LOv84dCqdQMDX2BPe7GMx6PMkq_x8hMpB0f2RDKivPZie41OfDDQSd6QP79KgsaYqBjeHs-Xh4EaMmqRKLgZN2lT8ypBA83nF6_j2aBxmH3Vv_U9FItF9n8RrykGtTm2Xy3j_79waPLrPS-6AnH7ABJ_rivvLBYgF-cqt8FeAB5iUgc4CqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljnxsTzubaUA7EJycOxGgTe0fCACgGYCwHICwGqDQJDTsgNAeoNEwia78TzubaUAxWqTwgEHSMsOtHwDQKIDgmwDvnshvAY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKB29UASCjE4NjI3Nzk2NDIYAbIYCRICu08YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItOfE87m2lAMVqk8IBB0jLDrREAEYASAAEgJwkfD_BwE&num=1&cid=CAQS0QEABaugfQIOfUNyjeEpoSPdV7LRF2xjn0AR8CM0wRh_QwWaowyzyBG_l_f1SDKg2LyFR6FzosrpTmkyeCpN1XGjmXyBYEqQeqmCdUKNcbrfejYz5MRmFWBhmXQJmZLNlbpv2Vpu4LtU0AH3LrGPOzkDyHZ3oOGrZl8P1S-bfpjPkEX2HBJlKgwfF8XpGOS3rLCnm2U9OGC84ANAjb-3FWkPje9eaIuVNZeDjxV_9_kog-95C0lfrGOKJ5CRlsNeRjBZeUPVKZTKDRizNKXONufazxgB&sig=AOD64_2svlc_lZ6PoiQ5KvzQfW0UdQJWmQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMItOfE87m2lAMVqk8IBB0jLDrREAEYASAAEgJwkfD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cp6EDn4cEavSbHaqfodAPo9joiQ2Ev_CChwGvkY6R8RWm8YbjoAIQASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE3gFP0IkIVj_GqR7x44sfNUJqdoL3zAINjmp7Jx70ff0_jvF-N8dvnVX8cXDFSdqYcrhpL9Zl6sWbwulY0FAJ5mZJzDo_6KY6K7mA09bggfkIiqjlJELNopYtKY4nbcCd8flYpVMjEFvRAAWJmHdHN77LOv84dCqdQMDX2BPe7GMx6PMkq_x8hMpB0f2RDKivPZie41OfDDQSd6QP79KgsaYqBjeHs-Xh4EaMmqRKLgZN2lT8ypBA83nF6_j2aBxmH3Vv_U9FItF9n8RrykGtTm2Xy3j_79waPLrPS-6AnH7ABJ_rivvLBYgF-cqt8FeAB5iUgc4CqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljnxsTzubaUA7EJycOxGgTe0fCACgGYCwHICwGqDQJDTsgNAeoNEwia78TzubaUAxWqTwgEHSMsOtHwDQKIDgmwDvnshvAY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKB29UASCjE4NjI3Nzk2NDIYAbIYCRICu08YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItOfE87m2lAMVqk8IBB0jLDrREAEYASAAEgJwkfD_BwE&num=1&cid=CAQS0QEABaugfQIOfUNyjeEpoSPdV7LRF2xjn0AR8CM0wRh_QwWaowyzyBG_l_f1SDKg2LyFR6FzosrpTmkyeCpN1XGjmXyBYEqQeqmCdUKNcbrfejYz5MRmFWBhmXQJmZLNlbpv2Vpu4LtU0AH3LrGPOzkDyHZ3oOGrZl8P1S-bfpjPkEX2HBJlKgwfF8XpGOS3rLCnm2U9OGC84ANAjb-3FWkPje9eaIuVNZeDjxV_9_kog-95C0lfrGOKJ5CRlsNeRjBZeUPVKZTKDRizNKXONufazxgB&sig=AOD64_2svlc_lZ6PoiQ5KvzQfW0UdQJWmQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMItOfE87m2lAMVqk8IBB0jLDrREAEYASAAEgJwkfD_BwE)[IPRoyal](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cp6EDn4cEavSbHaqfodAPo9joiQ2Ev_CChwGvkY6R8RWm8YbjoAIQASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE3gFP0IkIVj_GqR7x44sfNUJqdoL3zAINjmp7Jx70ff0_jvF-N8dvnVX8cXDFSdqYcrhpL9Zl6sWbwulY0FAJ5mZJzDo_6KY6K7mA09bggfkIiqjlJELNopYtKY4nbcCd8flYpVMjEFvRAAWJmHdHN77LOv84dCqdQMDX2BPe7GMx6PMkq_x8hMpB0f2RDKivPZie41OfDDQSd6QP79KgsaYqBjeHs-Xh4EaMmqRKLgZN2lT8ypBA83nF6_j2aBxmH3Vv_U9FItF9n8RrykGtTm2Xy3j_79waPLrPS-6AnH7ABJ_rivvLBYgF-cqt8FeAB5iUgc4CqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljnxsTzubaUA7EJycOxGgTe0fCACgGYCwHICwGqDQJDTsgNAeoNEwia78TzubaUAxWqTwgEHSMsOtHwDQKIDgmwDvnshvAY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAKB29UASCjE4NjI3Nzk2NDIYAbIYCRICu08YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMItOfE87m2lAMVqk8IBB0jLDrREAEYASAAEgJwkfD_BwE&num=1&cid=CAQS0QEABaugfQIOfUNyjeEpoSPdV7LRF2xjn0AR8CM0wRh_QwWaowyzyBG_l_f1SDKg2LyFR6FzosrpTmkyeCpN1XGjmXyBYEqQeqmCdUKNcbrfejYz5MRmFWBhmXQJmZLNlbpv2Vpu4LtU0AH3LrGPOzkDyHZ3oOGrZl8P1S-bfpjPkEX2HBJlKgwfF8XpGOS3rLCnm2U9OGC84ANAjb-3FWkPje9eaIuVNZeDjxV_9_kog-95C0lfrGOKJ5CRlsNeRjBZeUPVKZTKDRizNKXONufazxgB&sig=AOD64_2svlc_lZ6PoiQ5KvzQfW0UdQJWmQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMItOfE87m2lAMVqk8IBB0jLDrREAEYASAAEgJwkfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW3ARD9OsCrdlRyAqY5InR1aISBlvRSHv7OaKriPog9Y0uyOpKGiGHEQMabW3VyCFnegUVkM2ePbTEU2nteA9KykmLWh-gZfhGDbgsv1E24XBKmxROEbZQYusUdfI5021dGsc1PcmiWfXo7XNCTLy0SJx4UcL0zvuPf3jhSYojSGs2_6Khs75oJvNhXFAV7CAv6JuhjZTlgNoBA_RYEeZY8FiqN07ahAmQv0fS7-PsAwIVKhiLb9Yfhwqzz1TkL8heujMuzzjdjFC67-_lviJ5vOpbMoGBIRfYb6xmtX_ZCQpYbMg7q228EDIGZgJixKIzW3hfwOcHjLrtbCyCVag6P2hqVCEA6LOkhcyK0VXBU-RlhiBCwFS7XKntfV3g0YLnwq-N6d9We7hcmrsTv5DSNfQN9tZ8n7nhn7_NVuuNIneMh2ut439P0EFPqpn4wUdsjUHykU1tEJOqO-hETbJOgpq0oXPFJXy0VfBiINBvqbIlW4zX9xlXzKD8qg7zj88FxlYHTgjFrB5zWraCI8k3Cqx7jVKRJJCN_GdYhfhd1fwg56FuL4-VDerIR3tYrS4xYtItWCvupNZc9qmXf6OXtTsYy9-uo9DSybv2pZ9Y49K6MXmTEyXMYJZhUU4x6mVL4o_aesFJDe1ny3e45wwNlzwtNgK9zJFf5oE1XlKPidNOYzOoZDmOU2fiP76ufg_uuwi7L0SPAhwEz4uUMMZJFK4y0GPyhNHdjYKz3mUqWk9kaKpTtUq9ekQhvsiAVKukRGzpISsd_hZod92skQGtY80GZ5vz8s7TFO3XR4_TAwmEipQXzmYhLl4JydhJ6BKK51AEoCSaB5hVD6UmPa_dliHUfY5AkTT2iKoL7gS6bBJdGLOW3jsYLYBHLz3lN7W_JcgJoCJ3ScsX6N6cCJ1OcUNhk2kx8Dsfm0kCb37MR2E3Uv9lEJ68hZGZqnjyNlL-UnUoGVfJj-_Imut7iWi_9QLk34VtuooNPjGFSChOwTnFyXcJ5eG22dj7cORMbzIIR5GTo5Rhg1E13mQ_kY16r2DOeWF-4VByYLZGBzMkS664u7uf8khZwpZfRmDJE-rhBQuxGLhrLN2-oyYEZfgEoQGzOfsX_F9ipONFmm6gHo4-_Fr9VDubeUxSct1et3p4mpl7wUNe7qJW1RMq8KUWffIlF7DV1SonDK0eqqzXPuE6bpuA6ipn0kah5P2UuoGJbzNbLiU-RvLp8LTrGk27ziQsn_HwmL2y-YPQwQC-0XYYb2aE5pVvNl9iPz5ypB_o44hNkxwqd99LRUWmnLkc66nu2mcRA8_FC1qHti1ohjScmWXCqS9n-RqVMNnxYMref_OHKvUs5949CZz6NU86PqE7pPiYmG52X7NJ4g1xVzMfigkhdysp7yBgZ47ZY1A_vwWiG748x3o5fOcdbHZf5i7iJi7rvRM1GQvzAZ8fHoOrWgqSUgPRvb9FskWl5YIH3Q_xQ99Vd2OQzHUnHAIAomWHUvA3TPxLMu31IFT2hnkAASz3QDTLmaSX2sMoNNhsjXpuDPzaUvYyo_oOBgG2tf738EBRmvStxtYo3_qn8Va7qNwlFezCsewyBDBM2f3KseXarAw2gIo1JTHGslxwQEpeLvDs_J8Cp00zc70NPOK5LFv6lZCh6YiyFBWsHseDSAO_2SAoJ3Khpc7axz7uG7iI0s6YZ6hJhfoBGR94feyzCC1-9RBRYNNBrBx_bT56IO7QwgUcEEfvMGaAIbLmbaKuc_LLTBc9xpFgkuYQsqhK63jJmi16sB19ng0xj96xbGhLIH6VuEc2BhR_SvrqwYBla23fpigkmfCDterY1EYRxqZVaDHj0rIvJXVXMLQim6iHTqykDpwKf9WFZZPk1j4jO95kQEcUaJ8kDTGHQjvPtOb6QNn6Nh7BaGVYRBzcBVQdOav8I4x1e9QaoyL1iPmUO-WVunmrgHoEsLXIZXM3-cP3csqgV3S9gKCUzHTBDI0WnRIfOtdbBOh246Dndm7QRxecN0SkPFC7ylhq_lcWGJDRNh7qR-SAiya5MWBd6_wZITgCTt0wDUARD4UVhIWdB6_bqj2vBdbUd_ysDWenFuT4Zv9fp22ZnTQiWmekWHXHx98N7F_qfdLJZ9kvi29jNGRjaX-DR8vLeKrxS9EkrVGcNTlxRzHSCPE6Yfl3P2p3iDmxx4Q2oKDca0I0UMvM8_yY6SQ7IxzWV8wiv4-AHPAD7upRgkQpJiA88iWmlUOznhsBbJYqsxYE171ZHWJsSZAGFvXIfoG0GGJrtv4ULNctj5JHwH-KCPPwgSTvk8i8NXVqby9Sbw2clpdZBqUNyRSgUH4QAwsj5865sCUuuHlHOATO9jDFUjm7YJt-sEIzvI76gaLsQAn7eKbf7uveyVFJ4bk30IN3fD1XGRhh-ATD_oIGdkJJpSCcZmBL5GogE&opi=122715837)

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>  
**

off_t lseek(int *fildes* **, off_t** *offset* **, int** *whence* **);  
**

## Description

The *lseek* () function shall set the file offset for the open file description associated with the file descriptor *fildes,* as follows:

*
: If *whence* is SEEK_SET, the file offset shall be set to *offset* bytes.

*
: If *whence* is SEEK_CUR, the file offset shall be set to its current location plus *offset* .

*
: If *whence* is SEEK_END, the file offset shall be set to the size of the file plus *offset* .

The symbolic constants SEEK_SET, SEEK_CUR, and SEEK_END are defined in *<[unistd.h](https://linux.die.net/include/unistd.h)>* .

The behavior of *lseek* () on devices which are incapable of seeking is implementation-defined. The value of the file offset associated with such a device is undefined.

The *lseek* () function shall allow the file offset to be set beyond the end of the existing data in the file. If data is later written at this point, subsequent reads of data in the gap shall return bytes with the value 0 until data is actually written into the gap.

The *lseek* () function shall not, by itself, extend the size of a file.

If *fildes* refers to a shared memory object, the result of the *lseek* () function is unspecified.

If *fildes* refers to a typed memory object, the result of the *lseek* () function is unspecified.

## Return Value

Upon successful completion, the resulting offset, as measured in bytes from the beginning of the file, shall be returned. Otherwise, ( **off_t** )-1 shall be returned, *errno* shall be set to indicate the error, and the file offset shall remain unchanged.

## Errors

The *lseek* () function shall fail if:

**EBADF**
: The *fildes* argument is not an open file descriptor.

**EINVAL**
: The *whence* argument is not a proper value, or the resulting file offset would be negative for a regular file, block special file, or directory.

**EOVERFLOW**
: The resulting file offset would be a value which cannot be represented correctly in an object of type **off_t** .

**ESPIPE**
: The *fildes* argument is associated with a pipe, FIFO, or socket.

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

The ISO C standard includes the functions *fgetpos* () and *fsetpos* (), which work on very large files by use of a special positioning type.

Although *lseek* () may position the file offset beyond the end of the file, this function does not itself extend the size of the file. While the only function in IEEE Std 1003.1-2001 that may directly extend the size of the file is *write* (), *truncate* (), and *ftruncate* (), several functions originally derived from the ISO C standard, such as *fwrite* (), *fprintf* (), and so on, may do so (by causing calls on *write* ()).

An invalid file offset that would cause [EINVAL] to be returned may be both implementation-defined and device-dependent (for example, memory may have few invalid values). A negative file offset may be valid for some devices in some implementations.

The POSIX.1-1990 standard did not specifically prohibit *lseek* () from returning a negative offset. Therefore, an application was required to clear *errno* prior to the call and check *errno* upon return to determine whether a return value of ( **off_t** )-1 is a negative offset or an indication of an error condition. The standard developers did not wish to require this action on the part of a conforming application, and chose to require that *errno* be set to [EINVAL] when the resulting file offset would be negative for a regular file, block special file, or directory.

## Future Directions

None.

## See Also

*open* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* , *<[unistd.h](https://linux.die.net/include/unistd.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .
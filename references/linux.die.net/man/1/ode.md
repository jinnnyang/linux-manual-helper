---
title: ode(1) - Linux man page
source: "https://linux.die.net/man/1/ode"
---

# ode(1) - Linux man page

## Name

ode - numerical solution of ordinary differential equations

## Synopsis

**ode** [ *options* ] [ *file* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CXR9kS94BavqUBMqG_tMPwLO8sAue4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAphhLwYiv4M-qAMByANIqgTbAU_Qziy_KZbxd_0TvT-ACcWrEUJuRWTa6uFlViFrAAwuxxVzM6bY-2V6V1LuVGxpuHzxh1mrSGy65zGQkumP84qw8pGFauRMvs0KLcB0BFHQW3-cT023o_9wR_Xj8vWqoXc8DkOiIBP1zjSFYUM-osoGlV0TTscZbNTccIAE_8J7aF-XWeZ7pqBh_7WH5ljVGo-KbQH6_AMsv4-0aFRPVF3iJYyMmaoMCQYijwYRZkKhxvcWJpEPGSBD5yZpmqjM75f1YtfLleEEtUBKPwS_5vRZ5N_CnS_8yrFu9cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLLrr5GwsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOXss5GwsZQDFUqDfwQdwBkPtvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE&num=1&cid=CAQS0gEABaugfbPzYZRCEqFvdLZeXC98iiMNeysK01Ku6r4vw0FYuko6jQRDLsCC3HOj5EVbK0lqEp60Pg0PEAAjPkqTFFVBDwbvc43-Y4kPZLfE2YBDPwB5qJC1dRejoHCxUF62yAyAbG4QXa46IAWjyBONp2WOpleILx4AO_7R6n9k1VnsCMnQlW3xvDphWqtiyQYZdZn2Fwl8LKRfCFQbgnWbf030FaKmQjFtxooqitP5UIumbA6XGxGe0cBpMa3Zeib53TziZSA6EB3PnXIWmqH9_l0YAQ&sig=AOD64_0-Ed4AQERwLT-fLNlrxrlj5Ty_sA&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE)[OpenClaw  
一键部署，  
开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CXR9kS94BavqUBMqG_tMPwLO8sAue4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAphhLwYiv4M-qAMByANIqgTbAU_Qziy_KZbxd_0TvT-ACcWrEUJuRWTa6uFlViFrAAwuxxVzM6bY-2V6V1LuVGxpuHzxh1mrSGy65zGQkumP84qw8pGFauRMvs0KLcB0BFHQW3-cT023o_9wR_Xj8vWqoXc8DkOiIBP1zjSFYUM-osoGlV0TTscZbNTccIAE_8J7aF-XWeZ7pqBh_7WH5ljVGo-KbQH6_AMsv4-0aFRPVF3iJYyMmaoMCQYijwYRZkKhxvcWJpEPGSBD5yZpmqjM75f1YtfLleEEtUBKPwS_5vRZ5N_CnS_8yrFu9cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLLrr5GwsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOXss5GwsZQDFUqDfwQdwBkPtvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE&num=1&cid=CAQS0gEABaugfbPzYZRCEqFvdLZeXC98iiMNeysK01Ku6r4vw0FYuko6jQRDLsCC3HOj5EVbK0lqEp60Pg0PEAAjPkqTFFVBDwbvc43-Y4kPZLfE2YBDPwB5qJC1dRejoHCxUF62yAyAbG4QXa46IAWjyBONp2WOpleILx4AO_7R6n9k1VnsCMnQlW3xvDphWqtiyQYZdZn2Fwl8LKRfCFQbgnWbf030FaKmQjFtxooqitP5UIumbA6XGxGe0cBpMa3Zeib53TziZSA6EB3PnXIWmqH9_l0YAQ&sig=AOD64_0-Ed4AQERwLT-fLNlrxrlj5Ty_sA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CXR9kS94BavqUBMqG_tMPwLO8sAue4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAphhLwYiv4M-qAMByANIqgTbAU_Qziy_KZbxd_0TvT-ACcWrEUJuRWTa6uFlViFrAAwuxxVzM6bY-2V6V1LuVGxpuHzxh1mrSGy65zGQkumP84qw8pGFauRMvs0KLcB0BFHQW3-cT023o_9wR_Xj8vWqoXc8DkOiIBP1zjSFYUM-osoGlV0TTscZbNTccIAE_8J7aF-XWeZ7pqBh_7WH5ljVGo-KbQH6_AMsv4-0aFRPVF3iJYyMmaoMCQYijwYRZkKhxvcWJpEPGSBD5yZpmqjM75f1YtfLleEEtUBKPwS_5vRZ5N_CnS_8yrFu9cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLLrr5GwsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOXss5GwsZQDFUqDfwQdwBkPtvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE&num=1&cid=CAQS0gEABaugfbPzYZRCEqFvdLZeXC98iiMNeysK01Ku6r4vw0FYuko6jQRDLsCC3HOj5EVbK0lqEp60Pg0PEAAjPkqTFFVBDwbvc43-Y4kPZLfE2YBDPwB5qJC1dRejoHCxUF62yAyAbG4QXa46IAWjyBONp2WOpleILx4AO_7R6n9k1VnsCMnQlW3xvDphWqtiyQYZdZn2Fwl8LKRfCFQbgnWbf030FaKmQjFtxooqitP5UIumbA6XGxGe0cBpMa3Zeib53TziZSA6EB3PnXIWmqH9_l0YAQ&sig=AOD64_0-Ed4AQERwLT-fLNlrxrlj5Ty_sA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CXR9kS94BavqUBMqG_tMPwLO8sAue4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAphhLwYiv4M-qAMByANIqgTbAU_Qziy_KZbxd_0TvT-ACcWrEUJuRWTa6uFlViFrAAwuxxVzM6bY-2V6V1LuVGxpuHzxh1mrSGy65zGQkumP84qw8pGFauRMvs0KLcB0BFHQW3-cT023o_9wR_Xj8vWqoXc8DkOiIBP1zjSFYUM-osoGlV0TTscZbNTccIAE_8J7aF-XWeZ7pqBh_7WH5ljVGo-KbQH6_AMsv4-0aFRPVF3iJYyMmaoMCQYijwYRZkKhxvcWJpEPGSBD5yZpmqjM75f1YtfLleEEtUBKPwS_5vRZ5N_CnS_8yrFu9cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLLrr5GwsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOXss5GwsZQDFUqDfwQdwBkPtvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE&num=1&cid=CAQS0gEABaugfbPzYZRCEqFvdLZeXC98iiMNeysK01Ku6r4vw0FYuko6jQRDLsCC3HOj5EVbK0lqEp60Pg0PEAAjPkqTFFVBDwbvc43-Y4kPZLfE2YBDPwB5qJC1dRejoHCxUF62yAyAbG4QXa46IAWjyBONp2WOpleILx4AO_7R6n9k1VnsCMnQlW3xvDphWqtiyQYZdZn2Fwl8LKRfCFQbgnWbf030FaKmQjFtxooqitP5UIumbA6XGxGe0cBpMa3Zeib53TziZSA6EB3PnXIWmqH9_l0YAQ&sig=AOD64_0-Ed4AQERwLT-fLNlrxrlj5Ty_sA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE)[天翼云-安全隔离版  
OpenClaw部署服务,低至8.8  
元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CXR9kS94BavqUBMqG_tMPwLO8sAue4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAphhLwYiv4M-qAMByANIqgTbAU_Qziy_KZbxd_0TvT-ACcWrEUJuRWTa6uFlViFrAAwuxxVzM6bY-2V6V1LuVGxpuHzxh1mrSGy65zGQkumP84qw8pGFauRMvs0KLcB0BFHQW3-cT023o_9wR_Xj8vWqoXc8DkOiIBP1zjSFYUM-osoGlV0TTscZbNTccIAE_8J7aF-XWeZ7pqBh_7WH5ljVGo-KbQH6_AMsv4-0aFRPVF3iJYyMmaoMCQYijwYRZkKhxvcWJpEPGSBD5yZpmqjM75f1YtfLleEEtUBKPwS_5vRZ5N_CnS_8yrFu9cAE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLLrr5GwsZQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOXss5GwsZQDFUqDfwQdwBkPtvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE&num=1&cid=CAQS0gEABaugfbPzYZRCEqFvdLZeXC98iiMNeysK01Ku6r4vw0FYuko6jQRDLsCC3HOj5EVbK0lqEp60Pg0PEAAjPkqTFFVBDwbvc43-Y4kPZLfE2YBDPwB5qJC1dRejoHCxUF62yAyAbG4QXa46IAWjyBONp2WOpleILx4AO_7R6n9k1VnsCMnQlW3xvDphWqtiyQYZdZn2Fwl8LKRfCFQbgnWbf030FaKmQjFtxooqitP5UIumbA6XGxGe0cBpMa3Zeib53TziZSA6EB3PnXIWmqH9_l0YAQ&sig=AOD64_0-Ed4AQERwLT-fLNlrxrlj5Ty_sA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuuazkbCxlAMVSoN_BB3AGQ-2EAEYASAAEgJb-_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWvbWchCDF35XEVQjA0JGAnxhQfOkedRRlcBgTK9iO4IEcb5t82O0ahB0XQ8XSUlMqiwfO5y_4pyZ5HHFW1521CAfHG9FTDXa7TZf_excSArdj0RwQnUMUSFMXrGw9cL6nlAd2vbGbBH1DulYZWA7phLi9c-m3_-OkKyNYMKn-WK8hMaRe0Xfw3DMm_eA8kZAi4qK-PLbbujHdInGWfW3II7vq6M44Lpt1SihPZ3IoKWokwqvB-YtKPjwoUAWhF-tcchWYy8ydSIPaZbDmZAhozFeydjBF4wkg_BNsfJLf0t7QDAoXVdhFEVuIJHGf8ziuHhtAacbOqALXo1iNmh6J9zWUqw396WO0EuMTk5w2O1HaOaJYv2h5UZYJskR-6M7AyTGaKEy32_i2duAeN_SJNqeKK7UUHU-nMKDvNRz8jGNBBMfJRVsfSUt0rB9o-xOE_8T6O6dShgUqwBJg1NxXg5vPopTGtkuU9Jikti6VWWNVQjmVNCLsSFjLU0-BgSqzhNmDS27dtxTiiyXrdkQGesW2rpAvnGRRTDhL0S_YPbA4G4WZd7xoPP5K5RzeB4jFCR8dydDIsbGIojb5xYXwONxChA4A00mx6xgPrUGrMhH-w2IPECsmq_lBSqFUfl0uZH4GzcrHewKupREH4WJutYY3eFOQ6QC-m7zs_vkD7wcK9KUFEvSGYV08ylMk7BFrgSHeY-gEF8kSr6Pa_W3q1y3CHysaGc0B0s0fusEh5JENL-o9igSbU681ac0qIMGjC2KHFqC6HrrNI6yA-K_M6hA0gxARTRMktbf-iUFetBKdmrc1VKUxVzLgc9NKVbeMHrvi4lC6575_uZ8jWGSNzcLQf8_OcrMVo1JhfLWgkvSmJiW7ziyg4lhsfXgmG7cNnvgVmh_1IbNrF8OJSsL7HP2BA8L8KVbTkPvxcsqf7BZWR2-IZes2uxKY9P3iab53gkUER8bUsGnZymk0EVlgSbt_27uQ4vfMgAae47AaY5Xoyy6XY7YafRpc0EYwwKykw4vkbLo_ULb_wBcLScIiCSejHWhb37tY1vT5liEFesnG_9AWiYWOWVtGHsWSLB3-YAPqaixU1Zcfe0NI7xIthSe-v3Ymqv-dTxsg5Ew-fJZWpni6rPPwJjAZY-c5EtyP3RXH0PJ70p2m0Dk9-bekbTPWR9vAvBd3x5KahpyK_3HX3cYg1UTYH4C5r06aDl2jKePpnWL9DvCIIghbj8gbmZ11zsh6tt5cnLDRQItHMRsCxLlaF4MrGDhoBGUVUex9ZWuodCTseCS71TzHNDpn_8J7yO-uekHZog1HwH_OGQQFTrAALgDKIaR1_vuhULGa4HOsU4hj80r568XP34Ku_LuR-inH4IwXsUBJGBDk2OgTjZZq-LAEWvH86hufRqEf8qKp1S2U3G-vos1vVNWklySZY6LGTNzcdnQb9CmR_EM86glFG7s4JsmGrRgdq-NBHudLxkwwTUm7xtdCDvzDpckyYt0KthszosV6fhnWzxcSb3aT0s47m0vYWwzP-moOgRBcva8D2YD4ozRpxchV-JoQCSwbwnDKZq17EpLSv1jHAxstJ4o9IXvy1N5rPgI-fhQR2L_H2qOkbLSmpNVY29igNWHnA1F-lGcnGPQw79DM0JKzmNTjIo1l-gP-2nMyXbP3tK5dCWm13OTJkOgTRZtVVrOHs0FESx6B6TbfmCOmX5RfMCXrlMBrjdwpS_A__LjGgEYGxXY2N8sZjVWGrbnP_4whFjf2dKE_k-KykZFdFzaVa4EsJq_lZ9ijV4RBaC5ffQogxqEHaLoz7nOwuP1WoMATOWdQddN3vucIPs8Rsr8ALFI64JhDaO4mkNw7ZxCGN-NWVC8Vub4Osy7mz3-AYXEwBOL0FXcdeGRuqDcoQUbZ6yql_MdrtsrZXnHytbPDws1Ftql55PkmTnlBfDJyGfxSNzXoWBuNcNRFLH3hHXziFYc58cnldxIhXOCiiLJ9R9Y_8nvjZpPCEHoyhwDrxSiDYEvwtgHwAaqi1WYjURUFaFumgk6rNTupWMgcV8_XsROiCxVeB5h4TMkt2zNcHvMNkNHzrDqXi0MBLi_A9dMgPJt9bWN1lfeXtKjn3zA2H9l6t17RJBEP1FG8ws4rSMJ0_MVeocPZidHvS2KT-SuYSIODbY13c6SMxBOgwTo0ie2WHM7MAc6pwRk2cszytTWG-0XkZQQ13XRuD55lX9sgmfRnZCeRoGSkX5veBGWx71-Fjekcs1rtJQsBsuyfYdMeuIuPN2JUTEbeKFxOouZ5ggnfLcrVwQbamkTxavWA_MVOztfyG-pl7CwzTRna_-RAc1Heyh7qxFk5kyBlpYcZgJT4-Yq0TfxqvBGACPb6s87ZxQyCv4QXC4smX9MGEqKdeQJozh35rq6rO&opi=122715837)

**ode** is a tool that solves, by numerical integration, the initial value problem for a specified system of first-order ordinary differential equations. Three distinct numerical integration schemes are available: Runge-Kutta-Fehlberg (the default), Adams-Moulton, and Euler. The Adams-Moulton and Runge-Kutta schemes are available with adaptive step size.

The operation of **ode** is specified by a program, written in its input language. The program is simply a list of expressions for the derivatives of the variables to be integrated, together with some control statements. Some examples are given in the **EXAMPLES** section.

**ode** reads the program from the specified file, or from standard input if no file name is given. If reading from standard input, **ode** will stop reading and exit when it sees a single period on a line by itself.

At each time step, the values of variables specified in the program are written to standard output. So a table of values will be produced, with each column showing the evolution of a variable. If there are only two columns, the output can be piped to **graph** (1) or a similar plotting program.

## Options

**Input Options**

**-f** *file*
**--input-file** *file*
: Read input from *file* before reading from standard input. This option makes it possible to work interactively, after reading a program fragment that defines the system of differential equations.

**Output Options**

**-p** *prec*
**--precision** *prec*
: When printing numerical results, use *prec* significant digits (the default is 6). If this option is given, the print format will be scientific notation.

**-t**
**--title**
: Print a title line at the head of the output, naming the variables in each column. If this option is given, the print format will be scientific notation.

**Integration Scheme Options**

The following options specify the numerical integration scheme. Only one of the three basic options **-R** , **-A** , **-E** may be specified. The default is **-R** (Runge-Kutta-Fehlberg).
**-R** *[stepsize]*
**--runge-kutta** *[stepsize]*
: Use a fifth-order Runge-Kutta-Fehlberg algorithm, with an adaptive stepsize unless a constant stepsize is specified. When a constant stepsize is specified and no error analysis is requested, then a classical fourth-order Runge-Kutta scheme is used.

**-A** *[stepsize]*
**--adams-moulton** *[stepsize]*
: Use a fourth-order Adams-Moulton predictor-corrector scheme, with an adaptive stepsize unless a constant stepsize, *stepsize* , is specified. The Runge-Kutta-Fehlberg algorithm is used to get past 'bad' points (if any).

**-E** *[stepsize]*
**--euler** *[stepsize]*
: Use a 'quick and dirty' Euler scheme, with a constant stepsize. The default value of *stepsize* is 0.1. Not recommended for serious applications.
: The error bound options **-r** and **-e** (see below) may not be used if **-E** is specified.

**-h** *hmin [hmax]*
**--step-size-bound** *hmin [hmax]*
: Use a lower bound *hmin* on the stepsize. The numerical scheme will not let the stepsize go below *hmin* . The default is to allow the stepsize to shrink to the machine limit, i.e., the minimum nonzero double-precision floating point number.
: The optional argument *hmax* , if included, specifies a maximum value for the stepsize. It is useful in preventing the numerical routine from skipping quickly over an interesting region.

**Error Bound Options**

**-r** *rmax [rmin]*
**--relative-error-bound** *rmax [rmin]*
: The **-r** option sets an upper bound on the relative single-step error. If the **-r** option is used, the relative single-step error in any dependent variable will never exceed *rmax* (the default for which is 10^-9). If this should occur, the solution will be abandoned and an error message will be printed. If the stepsize is not constant, the stepsize will be decreased 'adaptively', so that the upper bound on the single-step error is not violated. Thus, choosing a smaller upper bound on the single-step error will cause smaller stepsizes to be chosen. A lower bound *rmin* may optionally be specified, to suggest when the stepsize should be increased (the default for *rmin* is *rmax* /1000).

**-e** *emax [emin]*
**--absolute-error-bound** *emax [emin]*
: Similar to **-r** , but bounds the absolute rather than the relative single-step error.

**-s**
**--suppress-error-bound**
: Suppress the ceiling on single-step error, allowing **ode** to continue even if this ceiling is exceeded. This may result in large numerical errors.

**Informational Options**

**--help**

Print a list of command-line options, and exit.
**--version**
: Print the version number of **ode** and the plotting utilities package, and exit.

## Diagnostics

Mostly self-explanatory. The biggest exception is 'syntax error', meaning there is a grammatical error. Language error messages are of the form

: **ode: nnn: message...**

where 'nnn' is the number of the input line containing the error. If the **-f** option is used, the phrase "(file)" follows the 'nnn' for errors encountered inside the file. Subsequently, when **ode** begins reading the standard input, line numbers start over from 1.

No effort is made to recover successfully from syntactic errors in the input. However, there is a meager effort to resynchronize so more than one error can be found in one scan.

Run-time errors elicit a message describing the problem, and the solution is abandoned.

## Examples

The program

: **y' = y  
  y = 1  
  print t, y  
  step 0, 1**

solves an initial value problem whose solution is *y=e^t* . When **ode** runs this program, it will write two columns of numbers to standard output. Each line will show the value of the independent variable *t* , and the variable *y* , as *t* is stepped from 0 to 1.

A more sophisticated example would be
: **sine' = cosine  
  cosine' = -sine  
  sine = 0  
  cosine = 1  
  print t, sine  
  step 0, 2*PI**

This program solves an initial value problem for a system of two differential equations. The initial value problem turns out to define the sine and cosine functions. The program steps the system over a full period.

## Authors

**ode** was written by Nicholas B. Tufillaro ( **[nbt@reed.edu](mailto:nbt@reed.edu)** ), and slightly enhanced by Robert S. Maier ( **[rsm@math.arizona.edu](mailto:rsm@math.arizona.edu)** ) to merge it into the GNU plotting utilities.

## See Also

"The GNU Plotting Utilities Manual".

## Bugs

Email bug reports to **[bug-gnu-utils@gnu.org](mailto:bug-gnu-utils@gnu.org)** .
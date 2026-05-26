---
title: "cvsgraph(1): CVS/RCS repository grapher - Linux man page"
source: "https://linux.die.net/man/1/cvsgraph"
---

# cvsgraph(1) - Linux man page

## Name

cvsgraph - A CVS/RCS repository grapher

## Synopsis

**cvsgraph** [ *options* ] [ *file* ]

## Description

**CvsGraph** generates images and image maps from CVS/RCS repository files.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUvnRnY4BaqzSIPSb_tMPueO5gQie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTkAU_QcA2CT-yzr3GOzkeuO9c6X1E0AU5x8EAIM7L7PvPYXpK8n2QWPA9g0PWrOV-z0QlTPN7wEg5-5seejfvtgX8HN4NrXkezyh0U03ZvXeJ7RLVJwKWgPcLx_H7iFm6XT-DXlaRoakfklNvFPMbKpLO7QSNEIVRbwXwgJfdS1WSy-jNnUf54knYen6RPDrR_LS3-_NJlQFftCzWJarPXgkruKZDhGncyxFRIYNPpubzDgeUKlkif_ekmLi5DBwqNO7gCcdUOXqRdDDTQ1oJ0DsSLogIj3rkHuuwfjkvkwHbsf3fiw8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKWcipPksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCM6cjZPksJQDFfSNfwQduXEugPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE&num=1&cid=CAQS0gEABaugfZfHCjwbSCLUImJ74Bt2lRfI_P_31hjU7MB84NnIShZH-OcD-fyxjY_nqsVERD6cJoHHAC9rXv9qH-2LWpV2sUYlvBZaiy5GEgTRq918rPqw9BZYjlIU0BOoJX2ec_o2-4logAXaSMIEOD1EdwncLP3a5XDto9Z0cSoWSSwxv-kSlrHtieVt2_sx_stzHKmYXKjxG1s0PGlUhTSnzckkBnaOOI2erx1NfqYekkFQQ_hI8FMe0g1LJEnZG7rOxU-kPuPcEbhaQ7vopxzpFwgYAQ&sig=AOD64_1xaHpgeGToIgAv6RQELzChZTISoQ&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE)[OpenClaw  
一键部署，  
开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUvnRnY4BaqzSIPSb_tMPueO5gQie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTkAU_QcA2CT-yzr3GOzkeuO9c6X1E0AU5x8EAIM7L7PvPYXpK8n2QWPA9g0PWrOV-z0QlTPN7wEg5-5seejfvtgX8HN4NrXkezyh0U03ZvXeJ7RLVJwKWgPcLx_H7iFm6XT-DXlaRoakfklNvFPMbKpLO7QSNEIVRbwXwgJfdS1WSy-jNnUf54knYen6RPDrR_LS3-_NJlQFftCzWJarPXgkruKZDhGncyxFRIYNPpubzDgeUKlkif_ekmLi5DBwqNO7gCcdUOXqRdDDTQ1oJ0DsSLogIj3rkHuuwfjkvkwHbsf3fiw8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKWcipPksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCM6cjZPksJQDFfSNfwQduXEugPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE&num=1&cid=CAQS0gEABaugfZfHCjwbSCLUImJ74Bt2lRfI_P_31hjU7MB84NnIShZH-OcD-fyxjY_nqsVERD6cJoHHAC9rXv9qH-2LWpV2sUYlvBZaiy5GEgTRq918rPqw9BZYjlIU0BOoJX2ec_o2-4logAXaSMIEOD1EdwncLP3a5XDto9Z0cSoWSSwxv-kSlrHtieVt2_sx_stzHKmYXKjxG1s0PGlUhTSnzckkBnaOOI2erx1NfqYekkFQQ_hI8FMe0g1LJEnZG7rOxU-kPuPcEbhaQ7vopxzpFwgYAQ&sig=AOD64_1xaHpgeGToIgAv6RQELzChZTISoQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUvnRnY4BaqzSIPSb_tMPueO5gQie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTkAU_QcA2CT-yzr3GOzkeuO9c6X1E0AU5x8EAIM7L7PvPYXpK8n2QWPA9g0PWrOV-z0QlTPN7wEg5-5seejfvtgX8HN4NrXkezyh0U03ZvXeJ7RLVJwKWgPcLx_H7iFm6XT-DXlaRoakfklNvFPMbKpLO7QSNEIVRbwXwgJfdS1WSy-jNnUf54knYen6RPDrR_LS3-_NJlQFftCzWJarPXgkruKZDhGncyxFRIYNPpubzDgeUKlkif_ekmLi5DBwqNO7gCcdUOXqRdDDTQ1oJ0DsSLogIj3rkHuuwfjkvkwHbsf3fiw8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKWcipPksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCM6cjZPksJQDFfSNfwQduXEugPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE&num=1&cid=CAQS0gEABaugfZfHCjwbSCLUImJ74Bt2lRfI_P_31hjU7MB84NnIShZH-OcD-fyxjY_nqsVERD6cJoHHAC9rXv9qH-2LWpV2sUYlvBZaiy5GEgTRq918rPqw9BZYjlIU0BOoJX2ec_o2-4logAXaSMIEOD1EdwncLP3a5XDto9Z0cSoWSSwxv-kSlrHtieVt2_sx_stzHKmYXKjxG1s0PGlUhTSnzckkBnaOOI2erx1NfqYekkFQQ_hI8FMe0g1LJEnZG7rOxU-kPuPcEbhaQ7vopxzpFwgYAQ&sig=AOD64_1xaHpgeGToIgAv6RQELzChZTISoQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUvnRnY4BaqzSIPSb_tMPueO5gQie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTkAU_QcA2CT-yzr3GOzkeuO9c6X1E0AU5x8EAIM7L7PvPYXpK8n2QWPA9g0PWrOV-z0QlTPN7wEg5-5seejfvtgX8HN4NrXkezyh0U03ZvXeJ7RLVJwKWgPcLx_H7iFm6XT-DXlaRoakfklNvFPMbKpLO7QSNEIVRbwXwgJfdS1WSy-jNnUf54knYen6RPDrR_LS3-_NJlQFftCzWJarPXgkruKZDhGncyxFRIYNPpubzDgeUKlkif_ekmLi5DBwqNO7gCcdUOXqRdDDTQ1oJ0DsSLogIj3rkHuuwfjkvkwHbsf3fiw8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKWcipPksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCM6cjZPksJQDFfSNfwQduXEugPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE&num=1&cid=CAQS0gEABaugfZfHCjwbSCLUImJ74Bt2lRfI_P_31hjU7MB84NnIShZH-OcD-fyxjY_nqsVERD6cJoHHAC9rXv9qH-2LWpV2sUYlvBZaiy5GEgTRq918rPqw9BZYjlIU0BOoJX2ec_o2-4logAXaSMIEOD1EdwncLP3a5XDto9Z0cSoWSSwxv-kSlrHtieVt2_sx_stzHKmYXKjxG1s0PGlUhTSnzckkBnaOOI2erx1NfqYekkFQQ_hI8FMe0g1LJEnZG7rOxU-kPuPcEbhaQ7vopxzpFwgYAQ&sig=AOD64_1xaHpgeGToIgAv6RQELzChZTISoQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE)[天翼云-安全隔离版  
OpenClaw部署服务,低至8.8  
元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUvnRnY4BaqzSIPSb_tMPueO5gQie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTkAU_QcA2CT-yzr3GOzkeuO9c6X1E0AU5x8EAIM7L7PvPYXpK8n2QWPA9g0PWrOV-z0QlTPN7wEg5-5seejfvtgX8HN4NrXkezyh0U03ZvXeJ7RLVJwKWgPcLx_H7iFm6XT-DXlaRoakfklNvFPMbKpLO7QSNEIVRbwXwgJfdS1WSy-jNnUf54knYen6RPDrR_LS3-_NJlQFftCzWJarPXgkruKZDhGncyxFRIYNPpubzDgeUKlkif_ekmLi5DBwqNO7gCcdUOXqRdDDTQ1oJ0DsSLogIj3rkHuuwfjkvkwHbsf3fiw8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKWcipPksJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCM6cjZPksJQDFfSNfwQduXEugPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA5_hAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE&num=1&cid=CAQS0gEABaugfZfHCjwbSCLUImJ74Bt2lRfI_P_31hjU7MB84NnIShZH-OcD-fyxjY_nqsVERD6cJoHHAC9rXv9qH-2LWpV2sUYlvBZaiy5GEgTRq918rPqw9BZYjlIU0BOoJX2ec_o2-4logAXaSMIEOD1EdwncLP3a5XDto9Z0cSoWSSwxv-kSlrHtieVt2_sx_stzHKmYXKjxG1s0PGlUhTSnzckkBnaOOI2erx1NfqYekkFQQ_hI8FMe0g1LJEnZG7rOxU-kPuPcEbhaQ7vopxzpFwgYAQ&sig=AOD64_1xaHpgeGToIgAv6RQELzChZTISoQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI7JSNk-SwlAMV9I1_BB25cS6AEAEYASAAEgL3pfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWlB9cObUVvutOGtUZzSbAvPVOOVH-NB8efoI4zPUsGnSWyLPt1v3z59Y7YjrF5PvpGPO9y_L8DYmNE0IqUQpa1PB1ERQbCEQo4ohteymWYEbWukAs_4DaUmmbQAvXkH-1iFRdzZZ3dHx0nDbz13f5ryJxIOb1Hkz7gxUO85L6ubA51LXBYO29oTVGGkMF_TRuGedGZwPiKvWtoBmnW7YzVMGKTEbfV1h5yTNR4Of2QGouIdoTqs-wwIg3mpXHiZzKswGdtcYeJ3nDcpYDYLgE4fB6uKFlSQ_gcEPNSTi5VpFddA00wNCuooW-GoEee0TguTtONbV0TFiv0lDYZOVJXPZvU6GSKvGGzocjGLWxrV27wyTQeBEwkORdempvLaTJfAKVZvWjOLfzT45tCtFyV1opgjUHZv982ISZvtFYahbFOSSWZ81cf0umLBGEI2hA49n0F07EMo5fj8vUSHCO52e_tPk3Wgb14LXBeGe8tRNaxmlrAr7LOwAaLD8o92q6RGAfrtQoGeFd9OuqHnVa3U0P_mR7KD4MByqUWhQpZwKHVD2saHxXjj-SdIUfWtS-KmfwOhCFPQBlu6FimMSAm58gWY2QryqC2UpbD407rv1UekJI2M5lly48-vG8JZZJdU4djIl3jUX0T1R5hOZhtWRGfSrj7k-fd-BHvgyCMcpklLPJLCwvQrn_n_LOFOC3BHBDRy_ZaOUpp2YzKQzetvJzQJZWW8qbTwMnr1Dm_ZMrbguKhdOFwyfYB_qkrYxcV85eh5jgAkB81PehR092Y6vhharO6vyLqPWtOF9rgo-33xWZEgo_8C88zds8RC87PrDcc2i8R7HbBgkX5BXjqhYpAWiGZHzT3Ew1N-0d5_C6TOzY5Tvuw9Hbm3puhQalB31Dti8y78hE9NCymUn63PJZf-1wzOc10N0b7vWiDJVYzWOOKI9s-4zk83twDvyy8zxmbUvdxpxCp1djMsaqAYqjnbwb5flfeHFcvkDryMX6-uBNLbeg9F4__-Y3C_fGvsxl4ZhsnwtZOHh0IvVmsIsSTZlII-_T5L-8MHdBTXlRokFFgW8j3NeNHBXKYr5FJZsMYGjYBEp-ZVyEzHZ0D9jbNmRvMsiThGt9bPbe27iuOwLLlmEvbA_1Gn8vRlHvTbyI2QbNz3IM1AyilPCxIoPOZLdFZpEVvRCkApT7nWr7Y_ny8kQf137YOx3n56fFf9gu5AKfKKw1TJoPl7TmuKji-cp7Dhu5E8bqQV-2yV-ClR6J2nTanLqeTQ1v8ljX15JSoGeyt5JipzlW73HS4Xp5KQkLMr-VSlFYbU6tiXqpx64L1rL3a135qB3JSt4CrvFsWfce0mKKLM1LILcfL8RbNKemWn63MWz9DIB97KbZ5mT2vla3HP6qhmGXJZg_NX3RYKYd_EZcUssKtoKWU8j5CleUOjp2bAS9uEVXZRTXk0PRcjpbp63Hb59pnePAhAzJVCvUNisUc1YfMco0veZKHelDqL_FZ0WKbUklO78g_QfAtv7_A-1yC9HTRv_l79Lr1IYtR3X1KWp4XlUh-P1xNt-0B8i5nVpxxpqnEtWZJV_g_togDtWRrmnD5-j11U6hq3DnW6G3dzhn9pwCemzzlQar443YbbKNdTK5b5gwIou3KotvvbJnUzrH8rr4aCqHdPh3TGes1vg0xQLXHM5hc12SUAatuf1XzB2rQj56bFlw1g25NOdY-Bi9Bw1AZHfEFtJGKTRMFYnJRG8LijQZ2lPGqpgjBe5Bbc40SyvJzDRI-QgcgoTmHcnlIkoWk2ANVaYltw2wAbud-uTcT_629QUfQujlyRDl8Yef_GeyI_qU6reuheDYKpvj1-Ph4BolQtf_Clx3QCt9kzCQbo_XT0MGymR0SjERsFn59iSmlIuDHk0h_yMp1QXHcduv5x2d13_4FWZRg9w74mfSgOFu7da5yLtw3Xb1427GV6_FoQ0lLzPG2QcnErbczii5PdjRzjEJSvk07Vl3KYdizCkL_KTJOpLc6xxUz-5w2725QN11Q-DZAoHbp5uDRpU-AzinxzRffe_Zrt05yeiuvh8tbbPQSg4PJIbbLN9LQ1cWlo9jyfyW6L9HVKL8rf_3kyCehzMN7bz-1aAzauqxjOfopE8KTC2xhM7tRA5u9sND5ZFWHLLWn6ZJo_TW6_VZiuKeaX3OcJRZknEvRzPVCrzBX3DPxa9BDW-fw1rHRqk3lUmJrdaBeikGnVLShO3xBtvwfI7hD1DQbrOGBAFgL1I_dK7LNbKYfRC9xzEX7EYoDjaesSP0EH9dAc_DgVFR1qY3mKCzEvXoZ7rdJUgYhlwh5vWWnjKvLFtV7W8jup54kGTYTatdpY8-i0SRE2KyiVLI2VfdwXTxwPI8mdeXW8xLVG992Q6cz3YFOBH6lnrsxwrxcvJfhdK1c&opi=122715837)

**-b**
: Deprecated, use -O'branch_dupbox=-1' for same functionality.

**-c** *file*
: Read alternate config from *file* .

**-d** *level*
: Enable debug mode at *level* . The amount of information is determined by a bitwise or of the following: 1=config lexer, 2=config parser, 4=rcsfile lexer, 8=rcsfile parser, 16=rcsfile structure. The *level* argument may be in decimal, octal or hexadecimal format.

**-h**
: A brief description of possible options.

**-i**
: Generate an image map instead of an image.

**-I** *file*
: Also write an image map to *file* . This can be useful if you want to generate both image and image map simultaneously. This halves the total time spent on accessing the repository file because it is parsed only once.  
  However, keeping track of auto-generated files can be a bit of a hack if used in HTTP requests (unless you pass both image and HTML file in one HTTP stream).  
  Note 1: most time is used for the image-drawing routines (actually libgd), so you might want to think twice in CGI apps.  
  Note 2: you can still use ' **-o** ' to specify an output file for the image. And, if you also specify ' **-i** ', then you'll get two image maps, for whatever purpose that might be.

**-k**
: Deprecated, use -O'auto_stretch=-1' for same functionality.  
  This function is **not** stable.

**-M** *name*
: Deprecated, use -O'map_name="AMapName"' for same functionality.

**-m** *mod*
: Use *mod* as the CVS module. This option overrides **cvsmodule** in the configuration file.

**-O** *cfg_option=value[;opt=val[...]]*
: Set *cfg_option* to *value* . Multiple **-O** are allowed as well as multiple options can be set simultaneously by separating them with ';'. See *****[cvsgraph.conf](https://linux.die.net/man/5/cvsgraph.conf)** (5)*** for a detailed list of options. See also **CONFIGURATION** below.

**-o** *file*
: Output to *file* . Otherwise, output is written to standard output.

**-q**
: Be quiet (i.e. no warnings)

**-r** *path*
: Use *path* as the CVS root. This option overrides **cvsroot** in the configuration file.

**-s**
: Deprecated, use -O'strip_untagged=-1' for same functionality.

**-S**
: Deprecated, use -O'strip_first_rev=-1' for same functionality.

**-u**
: Deprecated, use -O'upside_down=-1' for same functionality.

**-V**
: Print version and exit.

**-x** *{3,4,x}*
: Set the HTML level of compliance for image maps. Use *3* for HTML 3.x, *4* for HTML 4.x and *x* for XHTML. Default is HTML 3.x compatibility.

**-[0-9]** *txt*
: Use *txt* for expansion

## Configuration

**CvsGraph** starts with reading a configuration file. If the ' **-c** ' option is given on the command line, then it is read. Otherwise, **cvsgraph** first looks for a configuration file in the current directory using *./cvsgraph.conf* and, if not found, tries to open */etc/cvsgraph.conf* . Defaults and command line overrides will be used if no configuration file can be opened. The format of the configuration file is described in *****[cvsgraph.conf](https://linux.die.net/man/5/cvsgraph.conf)** (5)*** . Configuration parameters entered on the command line have always precedence over the configuration file. Configuration options are processed in the following order:  
- configuration file  
- ' **-O** ' command line options  
- other command line overrides ( **-bkMmrSsu** )  
If you do not want to process any configuration file, then you can set option ' **-c /dev/null** ', which will read an empty configuration file.

The location of a repository file is determined by the configuration parameters **cvsroot** and **cvsmodule** and the respective command line options ' **-r** ' and ' **-m** '. The **cvsroot** , **cvsmodule** and *file* are concatenated with separating '/' path-separators forming the final location:  
<cvsroot>/<cvsmodule>/ *file*  
No path-separator is appended if **cvsroot** and **cvsmodule** are empty strings. An error message is issued if the resulting path cannot be opened. Note that **cvsgraph** does not attempt to check any validity of the path components. This enables a user to open any file on the file-system by setting **cvsroot** and **cvsmodule** to empty strings.  
For example, *cvsgraph -r '' -m '' ../myfile,v* would try to open the file *../myfile,v* . Note that a variety of possibilities yield the same file and all have their advantages and drawbacks, which are mostly related to the possible use of the parameters in text expansions.

If no *file* is given on the command line, then input is read from standard input. This can make expansion strings somewhat strange looking, but they are composed with the information available. If no input file was given, then the input filename for expansion is set to **<stdin>** .

## Output

The output generated by **cvsgraph** can be either an image (default) or and HTML image map (' **-i** ' and ' **-I** ' options).  
Images can have several formats, depending on the capabilities of the gd library on which the drawing is built. The configuration allows for GIF, PNG or JPEG type images. Some recent versions of gd do no longer support GIF and PNG will be used instead. GIF support in gd was added again after the lzw patent expired.  
Generation of image maps conforms to the HTML standard and maps rectangular regions of the image where revisions and branches are drawn. Additionally, an extra rectangular region is generated between revisions to support diff generation.

## Files

*/etc/cvsgraph.conf*
: Configuration file read for default layout parameters.

## Author

**CvsGraph** is written and maintained by B. Stultiens.  
Send comments and bug reports to *[cvsgraph@akhphd.au.dk](mailto:cvsgraph@akhphd.au.dk)* (read the mailnote in the README file first) and visit the homepage at:  
[http://www.akhphd.au.dk/~bertho/cvsgraph/](http://www.akhphd.au.dk/~bertho/cvsgraph/).

## See Also

*****[cvsgraph.conf](https://linux.die.net/man/5/cvsgraph.conf)** (5)***
---
title: clusvcadm(8) - Linux man page
source: "https://linux.die.net/man/8/clusvcadm"
---

# clusvcadm(8) - Linux man page

## Name

clusvcadm - Cluster User Service Administration Utility

## Synopsis

**clusvcadm [-d** *<service>* **] [-e** *<service>* **[-F] ] [-l] [-u] [-S] [-m** *<member>* **] [-r** *<service>* **] [-R** *<service>* **] [-M** *<service>* **] [-Z** *<service>* **] [-U** *<service>* **] [-s** *<service>* **] [-c** *<service>* **] [-v]**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CKKcB1bYCau7hI_eeodAP3IeT2Qef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE4AFP0AxM7ymMR_EaIixQmSniIc_dgi_3cHAyjMdOk4Qip9WFU2iuXq0H5nRLj7uaxEEjdQo_PbjqqEpe3gu0Dqu9JJgHAwVI7AoguB-LqYYZnO1LfvTRWDnGwv_aukISPjSHMMeboBdPyN4rusvQo3gbs0gcmLUI_xlhgxSnVW2K89W0yFP-6ltvfXVmasgZTZ5t3JUwkR4AIMLyty-M_xA1_8qEQbVeEOoSMnqfVxf0aJUwUZOURllLKWNmkEdEiQz-x7ydG33nd1wE6lyK2_13tPDofH7RfVnJFQd0s-IbfsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLGI0tL-spQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCPak0tL-spQDFXdPCAQd3MMke_ANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE&num=1&cid=CAQS0gEABaugfU_1yjW50e8riZyjVuCpoZpoQjdpWDEd6O2Sa8y6p2s6mPKTtLuOTZYx8_6kXiGiit76GGSma4Qv1F_K32wSqnFLwOF9gpQWsd50YrAEDSA2uJQ8VNrcCFnMAMoGhi7iyBaegliBYGlVB8HmRNcevKqYd8pzRsbIB0euNxkT89RGdxujfHzgAfoySorJR032MqWucC6byC0Zcvv5DQx5GDudfM3GeRSijBjKozB-7GIId5-7c-gmYYZ0yKHX7NB1sVZsdlmXd8QSuEFwHVgYAQ&sig=AOD64_0gHYCz8ZuYGMZCwuxjxiocex5-vQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE)[9.9元囤算力，  
Token一站式  
调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CKKcB1bYCau7hI_eeodAP3IeT2Qef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE4AFP0AxM7ymMR_EaIixQmSniIc_dgi_3cHAyjMdOk4Qip9WFU2iuXq0H5nRLj7uaxEEjdQo_PbjqqEpe3gu0Dqu9JJgHAwVI7AoguB-LqYYZnO1LfvTRWDnGwv_aukISPjSHMMeboBdPyN4rusvQo3gbs0gcmLUI_xlhgxSnVW2K89W0yFP-6ltvfXVmasgZTZ5t3JUwkR4AIMLyty-M_xA1_8qEQbVeEOoSMnqfVxf0aJUwUZOURllLKWNmkEdEiQz-x7ydG33nd1wE6lyK2_13tPDofH7RfVnJFQd0s-IbfsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLGI0tL-spQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCPak0tL-spQDFXdPCAQd3MMke_ANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE&num=1&cid=CAQS0gEABaugfU_1yjW50e8riZyjVuCpoZpoQjdpWDEd6O2Sa8y6p2s6mPKTtLuOTZYx8_6kXiGiit76GGSma4Qv1F_K32wSqnFLwOF9gpQWsd50YrAEDSA2uJQ8VNrcCFnMAMoGhi7iyBaegliBYGlVB8HmRNcevKqYd8pzRsbIB0euNxkT89RGdxujfHzgAfoySorJR032MqWucC6byC0Zcvv5DQx5GDudfM3GeRSijBjKozB-7GIId5-7c-gmYYZ0yKHX7NB1sVZsdlmXd8QSuEFwHVgYAQ&sig=AOD64_0gHYCz8ZuYGMZCwuxjxiocex5-vQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CKKcB1bYCau7hI_eeodAP3IeT2Qef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE4AFP0AxM7ymMR_EaIixQmSniIc_dgi_3cHAyjMdOk4Qip9WFU2iuXq0H5nRLj7uaxEEjdQo_PbjqqEpe3gu0Dqu9JJgHAwVI7AoguB-LqYYZnO1LfvTRWDnGwv_aukISPjSHMMeboBdPyN4rusvQo3gbs0gcmLUI_xlhgxSnVW2K89W0yFP-6ltvfXVmasgZTZ5t3JUwkR4AIMLyty-M_xA1_8qEQbVeEOoSMnqfVxf0aJUwUZOURllLKWNmkEdEiQz-x7ydG33nd1wE6lyK2_13tPDofH7RfVnJFQd0s-IbfsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLGI0tL-spQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCPak0tL-spQDFXdPCAQd3MMke_ANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE&num=1&cid=CAQS0gEABaugfU_1yjW50e8riZyjVuCpoZpoQjdpWDEd6O2Sa8y6p2s6mPKTtLuOTZYx8_6kXiGiit76GGSma4Qv1F_K32wSqnFLwOF9gpQWsd50YrAEDSA2uJQ8VNrcCFnMAMoGhi7iyBaegliBYGlVB8HmRNcevKqYd8pzRsbIB0euNxkT89RGdxujfHzgAfoySorJR032MqWucC6byC0Zcvv5DQx5GDudfM3GeRSijBjKozB-7GIId5-7c-gmYYZ0yKHX7NB1sVZsdlmXd8QSuEFwHVgYAQ&sig=AOD64_0gHYCz8ZuYGMZCwuxjxiocex5-vQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CKKcB1bYCau7hI_eeodAP3IeT2Qef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE4AFP0AxM7ymMR_EaIixQmSniIc_dgi_3cHAyjMdOk4Qip9WFU2iuXq0H5nRLj7uaxEEjdQo_PbjqqEpe3gu0Dqu9JJgHAwVI7AoguB-LqYYZnO1LfvTRWDnGwv_aukISPjSHMMeboBdPyN4rusvQo3gbs0gcmLUI_xlhgxSnVW2K89W0yFP-6ltvfXVmasgZTZ5t3JUwkR4AIMLyty-M_xA1_8qEQbVeEOoSMnqfVxf0aJUwUZOURllLKWNmkEdEiQz-x7ydG33nd1wE6lyK2_13tPDofH7RfVnJFQd0s-IbfsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLGI0tL-spQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCPak0tL-spQDFXdPCAQd3MMke_ANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE&num=1&cid=CAQS0gEABaugfU_1yjW50e8riZyjVuCpoZpoQjdpWDEd6O2Sa8y6p2s6mPKTtLuOTZYx8_6kXiGiit76GGSma4Qv1F_K32wSqnFLwOF9gpQWsd50YrAEDSA2uJQ8VNrcCFnMAMoGhi7iyBaegliBYGlVB8HmRNcevKqYd8pzRsbIB0euNxkT89RGdxujfHzgAfoySorJR032MqWucC6byC0Zcvv5DQx5GDudfM3GeRSijBjKozB-7GIId5-7c-gmYYZ0yKHX7NB1sVZsdlmXd8QSuEFwHVgYAQ&sig=AOD64_0gHYCz8ZuYGMZCwuxjxiocex5-vQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CKKcB1bYCau7hI_eeodAP3IeT2Qef5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE4AFP0AxM7ymMR_EaIixQmSniIc_dgi_3cHAyjMdOk4Qip9WFU2iuXq0H5nRLj7uaxEEjdQo_PbjqqEpe3gu0Dqu9JJgHAwVI7AoguB-LqYYZnO1LfvTRWDnGwv_aukISPjSHMMeboBdPyN4rusvQo3gbs0gcmLUI_xlhgxSnVW2K89W0yFP-6ltvfXVmasgZTZ5t3JUwkR4AIMLyty-M_xA1_8qEQbVeEOoSMnqfVxf0aJUwUZOURllLKWNmkEdEiQz-x7ydG33nd1wE6lyK2_13tPDofH7RfVnJFQd0s-IbfsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLGI0tL-spQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCPak0tL-spQDFXdPCAQd3MMke_ANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE&num=1&cid=CAQS0gEABaugfU_1yjW50e8riZyjVuCpoZpoQjdpWDEd6O2Sa8y6p2s6mPKTtLuOTZYx8_6kXiGiit76GGSma4Qv1F_K32wSqnFLwOF9gpQWsd50YrAEDSA2uJQ8VNrcCFnMAMoGhi7iyBaegliBYGlVB8HmRNcevKqYd8pzRsbIB0euNxkT89RGdxujfHzgAfoySorJR032MqWucC6byC0Zcvv5DQx5GDudfM3GeRSijBjKozB-7GIId5-7c-gmYYZ0yKHX7NB1sVZsdlmXd8QSuEFwHVgYAQ&sig=AOD64_0gHYCz8ZuYGMZCwuxjxiocex5-vQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIrqDS0v6ylAMVd08IBB3cwyR7EAEYASAAEgKKefD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVUymthkX2YVtfRTbM_KAvTfpjI5hykCCRlcqsLTu1Q88uUjVnSWu5GLLriEbsRF5pdL1PSC2BPpVL6vh3e7OaDlt8UdqYn-g4QuCb1uD9Xsw2tMnPGX0pPWISmc5h6peqxZsuIihohrZTVtTZ5UMI98sFzo3myeQPGOJD9kicH1O0HmlWPEfxeMTTHOboNr_W7gTWynxo4hK32HdJPNibpYtghfl-ABhufWW9X5W9-t27aUvMzA2H_VGKsBgYzM9fsNGnAygHnu7MXJbFOp2IRqI7n8yCyzivzfJoWrUhU_dLToHY1Pz_o57V6HrebVI_ysO9LhvIjKU3xafcQyx2fCYxyDtgtQhBfu9NkBE6UeUpKYSzwtMsnOfHKPrhGF0rGmEAWhRtcwZBBxwhQqNDlfBf18tvpYrwZFDPhiQ18bcfod-mYRIrB2ADUZYqbTcFLwXQrfMwp2XW969vMDMm11a399SKIXv9sh5c5h-D0rHBV2HtHPjsp2OtaDnPwd0hQHDtd9DAR6lIXR-kXruOYtcpKoQxjntsfbHseHRBmz6eCUIapV1joCaGP9Bw-xgrk0t3b8NPRkGB87b01yN6BBhV8Si9dQZ6rddMqoVCYoYdlVkI_Fkr6XvYuqSUxQR9UjomXlQEPjjfFJ6kIA6YfSwW5vJlUUMO3nQSLsQWZ74jBOMDLe3jV7e-aO7RJ6WXXZeIgiDi4wrlSCB1wryTTldBgxwHpMPZtJl5xNdux0lWqSAqNObytexLTW18zQrdXdn6aoPxVrQ6Gjh9oZW29RA8C98fLf22ljmqqQtlI9NYHIYtbgZ2cv-ipXnEzxYRzr-uMIywEAcrrQFM7MXC-7PjI2Izxqg0EQWH_MuwtAVX4OBCFIBot5gk7U11FwdW-aBeK4U1tBC6VPw54wSowBhFHCJSIGdvn2KuwVpjQkSo5K6vdXmGlfFDbXkEuW5zMVQULAg4UIbQQzg9yYprz70eybVdq6KYWXG0MVcLQDNj2pHV5cBREfHgto_zyZUIjU25fzVddk1VGdEigu7Os1b-jOmI3GUtb_3NINEf9J-L55jJTNvqrBmkTjQ0sAYJHV2XAM6y5rYSjdaMSkjrH81U3_4bxoHaC6H9T-rz5iyXpACTg1VxB8jteC9W9RygiTFANpMX4blBT_dGoMWxLJITOk8hjy4SQ5TrNJY26oZqw5cnpOAzZhGTAT68a95S3QBGlo9CWSnwqNQGzbpe8NgnbPAmULy9u4QnJaLzFY0noPtR7y4Lhfb5eAAwbHg7_r1CpoB9cipLqgcPV83227Z6OGNSiYlxrfWHTNTYygmvUum6lpx3iaSgRrY-_-kY1JaGt6j0BrfhUS6845RoYXFSF59foxFOGV4qzEggNpOy7-xLjzRCtmmX3SPHljuIblguXyp5ImcJpMTuZbQU0Osw65-KswDuv__FW7X_bpNVmMk_PE4R5r5bl-_h4G779HITlL1Iq_EAe577FSNMUCZEyv5w7mDETGKRL49jFMuDyY9shQcW1ALkr4GL3C5AEG_TmXAm_UFnqaxdOKQoOWRl6pfTJ3iWZSFIO5_PKZeDiLHmk1Y1FPsgJjU2t_su3T_cLeweFXSgzsFZnegrkeeZiNzAVYYXyEBrtnDBMbtwJMS2QfiikL_cGDKMfhE1DRJfWwL3tALb2_qWs2ZCC_QLQuhgZiy_hgxGtQcG6ANyDACfYOyoBzA35gLZKhhZz7O6ptIEtBCb357CRMqWMUCc1xf10nOPbrdOwvetxEVWcz2LiyaqaZD4ZEBzudc4QSDgprVfsE3sNlHEsW3MWdZWIO2ckKiLFAkc-dkzv-M1XOtbUQ2nOmsLHmH4trDylQxBhaBDVCTN2hBDofBd319NUjwnlNuOcxrgcEt1SIJ60x8V0ThCoSHFZJHrmgFstpltMasQCJ-oCtznhrEZ4A3ZpC6vHJlVjvk9AOSs7RC2dci6d8gtznoc9qzOi2QBmGv-cPoerVUFu-hP8rpY6hoOg3GEkfjl_nh98pMjee3z0QcX4eL02MlZlGk-Pnb8V3VXJGXSdGsnS7XS_maiHTnyxMrTH6UMLTO2lki9RgX2Fmu89ATN9ih_0_eAdW3wliKwu1wWDcVPQ62FDQbKFGvVWfSE62ufmrOfcLP1q9A5Wl-sCBX1Vpk1F1-gi05z7n0dkFNlerQdcnrIxskVdEuPzJfv_5J7Iko8o3q63ztG5Kr7sFslqOsrkBmdMSa4PhBhdP71E7vjyBW-1m791tBU5gNAKg2Jdp4PiN-jubX1oo8AEF87aZOz1AgcMCC3pbK2JNR0dtiLXKGaNcio3KkULIcouwjX2N_ptJyoYoLOyi146jb6rxEc97ryfaOJ1Qk60HCZAOxyOGNvA0mIk8qd5UZTM06Iesp8gDBJl&opi=122715837)

The **clusvcadm** command allows an administrator to enable, disable, relocate, and restart user services in a cluster. In order to perform cluster service operations, the cluster daemons must be running (and have quorum) on the member system on which the command is invoked.

## Options

-d <service>
: Stops and disables the user service named service

-e <service> [-F]
: 
  Enables and starts the user service named service
  
  Normally, rgmanager starts the service locally (i.e. on the host where clusvcadm was run). However, if the **-F** option is specified, rgmanager will use the assigned failover domain rules as hints on where to start the service.

-l
: Lock services in preparation for cluster shutdown. This should only be used if the administrator intends to perform a global, cluster wide shutdown. This prevents services from starting (but not stopping, like **-Z** does). Once the cluster quorum is dissolved, this state is reset. If a new instance of rgmanager boots while others are locked, the behavior is undefined.

-u
: Unlock resource group managers. This allows services to start again.

-S
: Display whether the resource group managers are locked or not. This can be used to verify the correct operation of the **-l** and **-u** options, but is only useful for debugging.

-m <member>
: When used in conjunction with either the -e or -r options, this specifies the preferred target member on which to start the service.

-r <service>
: Relocates the user service named service to another cluster member.

-R <service>
: Restarts the user service named service on the cluster member on which it is currently running.

-M <service>
: Use a special "migration" operation to move the user service named service to another cluster member. Currently, this is only useful for virtual machines. Use of migration usually requires special configuration of the local virtual machine manager in order to work correctly.

-Z <service>
: Freezes the service named service on the cluster member on which it is currently running. This will prevent status checks of the service as well as failover in the event the node fails or rgmanager is stopped.

-U <service>
: Unfreezes the user service named service on the cluster member on which it is currently running. This will re-enable status checks.

-s <service>
: Stops the service named service until a member transition or until it is enabled again.

-c <service>
: Attempt to convalesce the named service by restarting failed, non-critical components.

-v
: Display version information and exit.

## Notes

Executing *-U* (unfreeze) on a service which was frozen in the **started** state while the service owner is offline results in an undefined (and possibly dangerous) condition. Manually ensure all resources are clear before doing this.

## See Also

***[clustat](https://linux.die.net/man/8/clustat)** (8)*

## Referenced By

**[rgmanager](https://linux.die.net/man/8/rgmanager)** (8)
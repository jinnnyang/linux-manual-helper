---
title: sssd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/sssd_selinux"
---

# sssd_selinux(8) - Linux man page

## Name

sssd_selinux - Security Enhanced Linux Policy for the sssd processes

## Description

Security-Enhanced Linux secures the sssd processes via flexible mandatory access control.

The sssd processes execute with the sssd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep sssd_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CU4JjXLkCatzdPPnwkPIP4qT9uAaf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE2gFP0JIq-x8iyxP6T8gd5lNMh-fBIjXk6Z-aHJfUgGIswubYNlLx_uTDFoYHi5Q1OJJWcZB0PKHUoTfCwSEeM5iCJUUCCMsjz7CTNdy2Tqfq7Ma2zfgumCgztI3x1NcHCaMVIStNWyU5E58yYS_68Xu_uiLPYZfLJ5y5qdgJwqRAluDQaBZa7GQIFpJ4YVPTleqt6a-_ttXf4MvMYI6PBCNwZhsokWquWXt7Jwqs74YoE1GyckpoRcAFWogRwxRBbWBDg3KxCfe-x--ZVpx6HmukPDpK2kn6A9cetsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPHgrIeBs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI34Cth4GzlAMVeThECB1iUh9n8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE&num=1&cid=CAQS9QEABaugfTw6D8DVPlnZB-ERztqi7ig-2mxGxF6QhelaThlIUVE9_jABPMjQOM6vzkwB3F6aoFnF5_AckZpkNROvQ0WOIDkBM7vvmNCG9aWGczn6q98ljVp4EDgRqvg8i6cIH5OsAlXSr5PwiZ-j_r1IlRWG5Q_HoJ-IKh8QxuD-gISTeRRb0OsGDQ9MXGCiuVfxFjDznOIHGjiEO11NIrLEK5zO9zwxX6dolnhlQNuoYH6waIyODmr1AqQWXV9WNbBP__VP35G-Lx7lM0IJjG5vUid4h44Skj94Qw0ohw3gsNz3blfdTxeA64kGQaERL9Wd7JcrLBgB&sig=AOD64_1wudLTYlWl-1YH3dU-cKgSNrgQnw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE)[9.9元囤算力，  
Token一站式  
调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CU4JjXLkCatzdPPnwkPIP4qT9uAaf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE2gFP0JIq-x8iyxP6T8gd5lNMh-fBIjXk6Z-aHJfUgGIswubYNlLx_uTDFoYHi5Q1OJJWcZB0PKHUoTfCwSEeM5iCJUUCCMsjz7CTNdy2Tqfq7Ma2zfgumCgztI3x1NcHCaMVIStNWyU5E58yYS_68Xu_uiLPYZfLJ5y5qdgJwqRAluDQaBZa7GQIFpJ4YVPTleqt6a-_ttXf4MvMYI6PBCNwZhsokWquWXt7Jwqs74YoE1GyckpoRcAFWogRwxRBbWBDg3KxCfe-x--ZVpx6HmukPDpK2kn6A9cetsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPHgrIeBs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI34Cth4GzlAMVeThECB1iUh9n8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE&num=1&cid=CAQS9QEABaugfTw6D8DVPlnZB-ERztqi7ig-2mxGxF6QhelaThlIUVE9_jABPMjQOM6vzkwB3F6aoFnF5_AckZpkNROvQ0WOIDkBM7vvmNCG9aWGczn6q98ljVp4EDgRqvg8i6cIH5OsAlXSr5PwiZ-j_r1IlRWG5Q_HoJ-IKh8QxuD-gISTeRRb0OsGDQ9MXGCiuVfxFjDznOIHGjiEO11NIrLEK5zO9zwxX6dolnhlQNuoYH6waIyODmr1AqQWXV9WNbBP__VP35G-Lx7lM0IJjG5vUid4h44Skj94Qw0ohw3gsNz3blfdTxeA64kGQaERL9Wd7JcrLBgB&sig=AOD64_1wudLTYlWl-1YH3dU-cKgSNrgQnw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CU4JjXLkCatzdPPnwkPIP4qT9uAaf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE2gFP0JIq-x8iyxP6T8gd5lNMh-fBIjXk6Z-aHJfUgGIswubYNlLx_uTDFoYHi5Q1OJJWcZB0PKHUoTfCwSEeM5iCJUUCCMsjz7CTNdy2Tqfq7Ma2zfgumCgztI3x1NcHCaMVIStNWyU5E58yYS_68Xu_uiLPYZfLJ5y5qdgJwqRAluDQaBZa7GQIFpJ4YVPTleqt6a-_ttXf4MvMYI6PBCNwZhsokWquWXt7Jwqs74YoE1GyckpoRcAFWogRwxRBbWBDg3KxCfe-x--ZVpx6HmukPDpK2kn6A9cetsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPHgrIeBs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI34Cth4GzlAMVeThECB1iUh9n8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE&num=1&cid=CAQS9QEABaugfTw6D8DVPlnZB-ERztqi7ig-2mxGxF6QhelaThlIUVE9_jABPMjQOM6vzkwB3F6aoFnF5_AckZpkNROvQ0WOIDkBM7vvmNCG9aWGczn6q98ljVp4EDgRqvg8i6cIH5OsAlXSr5PwiZ-j_r1IlRWG5Q_HoJ-IKh8QxuD-gISTeRRb0OsGDQ9MXGCiuVfxFjDznOIHGjiEO11NIrLEK5zO9zwxX6dolnhlQNuoYH6waIyODmr1AqQWXV9WNbBP__VP35G-Lx7lM0IJjG5vUid4h44Skj94Qw0ohw3gsNz3blfdTxeA64kGQaERL9Wd7JcrLBgB&sig=AOD64_1wudLTYlWl-1YH3dU-cKgSNrgQnw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CU4JjXLkCatzdPPnwkPIP4qT9uAaf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE2gFP0JIq-x8iyxP6T8gd5lNMh-fBIjXk6Z-aHJfUgGIswubYNlLx_uTDFoYHi5Q1OJJWcZB0PKHUoTfCwSEeM5iCJUUCCMsjz7CTNdy2Tqfq7Ma2zfgumCgztI3x1NcHCaMVIStNWyU5E58yYS_68Xu_uiLPYZfLJ5y5qdgJwqRAluDQaBZa7GQIFpJ4YVPTleqt6a-_ttXf4MvMYI6PBCNwZhsokWquWXt7Jwqs74YoE1GyckpoRcAFWogRwxRBbWBDg3KxCfe-x--ZVpx6HmukPDpK2kn6A9cetsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPHgrIeBs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI34Cth4GzlAMVeThECB1iUh9n8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE&num=1&cid=CAQS9QEABaugfTw6D8DVPlnZB-ERztqi7ig-2mxGxF6QhelaThlIUVE9_jABPMjQOM6vzkwB3F6aoFnF5_AckZpkNROvQ0WOIDkBM7vvmNCG9aWGczn6q98ljVp4EDgRqvg8i6cIH5OsAlXSr5PwiZ-j_r1IlRWG5Q_HoJ-IKh8QxuD-gISTeRRb0OsGDQ9MXGCiuVfxFjDznOIHGjiEO11NIrLEK5zO9zwxX6dolnhlQNuoYH6waIyODmr1AqQWXV9WNbBP__VP35G-Lx7lM0IJjG5vUid4h44Skj94Qw0ohw3gsNz3blfdTxeA64kGQaERL9Wd7JcrLBgB&sig=AOD64_1wudLTYlWl-1YH3dU-cKgSNrgQnw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CU4JjXLkCatzdPPnwkPIP4qT9uAaf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAjR4PPjpv4M-qAMByAPLBKoE2gFP0JIq-x8iyxP6T8gd5lNMh-fBIjXk6Z-aHJfUgGIswubYNlLx_uTDFoYHi5Q1OJJWcZB0PKHUoTfCwSEeM5iCJUUCCMsjz7CTNdy2Tqfq7Ma2zfgumCgztI3x1NcHCaMVIStNWyU5E58yYS_68Xu_uiLPYZfLJ5y5qdgJwqRAluDQaBZa7GQIFpJ4YVPTleqt6a-_ttXf4MvMYI6PBCNwZhsokWquWXt7Jwqs74YoE1GyckpoRcAFWogRwxRBbWBDg3KxCfe-x--ZVpx6HmukPDpK2kn6A9cetsAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPHgrIeBs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMI34Cth4GzlAMVeThECB1iUh9n8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE&num=1&cid=CAQS9QEABaugfTw6D8DVPlnZB-ERztqi7ig-2mxGxF6QhelaThlIUVE9_jABPMjQOM6vzkwB3F6aoFnF5_AckZpkNROvQ0WOIDkBM7vvmNCG9aWGczn6q98ljVp4EDgRqvg8i6cIH5OsAlXSr5PwiZ-j_r1IlRWG5Q_HoJ-IKh8QxuD-gISTeRRb0OsGDQ9MXGCiuVfxFjDznOIHGjiEO11NIrLEK5zO9zwxX6dolnhlQNuoYH6waIyODmr1AqQWXV9WNbBP__VP35G-Lx7lM0IJjG5vUid4h44Skj94Qw0ohw3gsNz3blfdTxeA64kGQaERL9Wd7JcrLBgB&sig=AOD64_1wudLTYlWl-1YH3dU-cKgSNrgQnw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI3Push4GzlAMVeThECB1iUh9nEAEYASAAEgKqefD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX9PZrM3erXRgJrTyVBBfJL1U_WXAkL4GLTpIRAjwaeT6zIdY_amcBpbza-ykH-Q2sWQocFbpQLQu94Q6tE7zeIORN0BxEhDQBsMC31e50JeSLT8Cysy92nl3ZErXK4RWhGeY12kDBfsvAA9K-hEozrPWEiZa5vKF9SorYudmNyU21fGDKNFG1KPl7U0OxbZ0uDZu2mLkPbG3Jn-4fMVPUvvvfBA4qGgl8D_0A1T42tbpZDSMTITSMqvjDnjT4CGmPpnfi9XK8qwbNtyoQISMzz1-wQeySIA5Ag-QxP7GdY2txz3rQCO8MNuUTNTOeUAp2gQlVJywO_xCXRWIjkR7uds4EkCZjEgSA9tRhDm2c27_wdBNSya5xxYbfZKtM4Q845T5BTB1dp_dJilM7ifCr7dRJMUUgvrOJxdHSzVfOHcb2R--nUfjj4D8lKha5MXpTCSUEgVQzVzg-phyHpuEV3Ohg6m5GGjv5UPeqgcBeVxiBSnZzqHl7-gOEPemz1h6iO4UlTgLxn_7G5iK0_Ak_31z8GYwPwqibx9tRYtKcJR-FiZuflSGLkKWUqnCbhLLBo6k-PC6f4uilg1j8xbxy3qPkMQ5oBDwypxgsBv2naI1eqyxe6dEBkt197_AEVpN6TlaZu9HtEQhpwy9O8Pm-vdgFA16xICYgmHNFXcQxwl5cAwxgSU63cSMw4Eg5flKTZOOYkfFEuo8eK1KA7TQ2XSn0itfVAzFnjC-GPi88H0pscoqQdYUfs6m_lA1rZb0ojsFIYzZ2VItWoAARwNkj3tXez9q_kw_hwdJnZEEqGeNtbwK5fQw46oT9DDDAJ4Gy261-I3F81CNibjRs6oealV4Su4lFFwbBReIzu0mbaBeajf2lssiT8PYzXAudsfubffVq9a9fM_T9whnpb-AYbrXCq2qbL2KWQfSHGNWoQ_WKZFWOMtMqWgcQ8Yo96jOTpiYE108wk4fNQA9FNdu0x9WVewH4PhikFrJhT1oY9zfUqze24weYJtHa-4B0o1iad0ZwiBmMrO2Y1aCJmS3gEkc_JYckTXj546Jk5iZ91vezaMzd8-zV4RsEVLWDbfR5Qf43EHJQbPx-JRyJbCZlSVNA7vedIXDprfzvT1YMpu6dn48iQEmbleCjF-Qw5uIOBTafJa6taleqH1MUxIPMSdebh1zrqNyum19XhSzmdY2CEtatk0vzlCbF94TQBDPap7esisJQDzH5OqXxDTALDSrIvkXIBbKE-QSjWc435M0JNH-l9BF-WA5mLuIkYib-cWazc10apFcysQin0onQsnnk_cD7kV-ypxhVd3dVo9caII5g14iNJONKqN3DEH5ROgOcgNv3q3d2vpR_1PmZ7m1WJpLJ6kIzN3jEJ0Lhkg1la2fBqyYiIi0XWVKCL-YuC08ow5RZkK_ha4Vl49BNDMGS5Tzjk_EoXkC_4_jlhJsbG9Sgj9eJ0YMeD-5hdDT4xIGZfTB4zCaT6xoXNjl-YFpgU1sK9d-6ExvvTEdS83otxQXnEr7ifc8VulhvKwvJOzBdP3jGQ2pOU9XKsU7G9Vudc-EIaF1OezMYAUSH6Do7lyQ2VrYZMPHEbjfb2UmJzAGwVgNKEQdkvLSnA18bI8cB-WV8-9CBLSFrvIsX8cLiqQK4fJem1ukWIIF8DYszvhn7qMUfEedCy4tiv9vEW_AOpbYCxFI5i2KSF1bWMi8RToDY1FfrTrJ_85y-7bFDp77QQhzzKqjep9vRtkb_Jz79Pal882cJ53wjYqkzcttjU77bwZeKhecjwh4IZSFt-s6IMk_sjLGhFyRknpzuv2jMfCBoQfdAsAC7CJ3_5CP7umsPxBXnRO0_FBW48uVcmFYlKk2VY8rMBYw5QjJdaC2w3DmDFwhS5pRz8VduOAaQ3CFI3DHUH-fULUbIjMDpYhk-9M3oDZJjPutilh3JQrQPrQgyg3OkKWZQTIquXTHxjJDzxGmIXvWQ33CchfZmTZzPk9RuC2BbfYYUdhXxjJ3jURpgBH8jM5Sfgr1NBOt_lg6yVntwBLy5IUisyCY-0KFNxmDZaxEFRB2YDzLCmmUcwuccftIC4cRPhI18rTx-5DLYAj0Jn8SEJzT12nieMjNduyy1uFKJ7i2nA4kAr4DgsMlt0kkhFbrv9ZmO4VJNgtSTI-a7jA8cTFbWJLD3ijJoGRRuB05AHShVv_hVDCbEu5daD1-o-l4RF2LXtvOP-_XrR-erjiBunSy7mAsMUr75gowqmDXSmEUA6wZp_ik7wHDES5Fhoige-XZkNlNqmUFFeuRG3e7pvHGxOJHYKlBTPr9BI9-bhhCPByIQS5FGGmTCTEYegSiIy0NBad-LMcH5MBxQlxb8gct1Y1GuQWObX2EJJfC64Q6LtyEzfZhjhBu3F5jBHPheuu_xKvOFc6ky-vYU5zLrr3yRHin75-NWZoJKp6wWJwJDrrWK3zrMQUE0ZC3HuVE1g0_ZNYaYWWDQ&opi=122715837)

The sssd_t SELinux type can be entered via the "sssd_exec_t" file type. The default entrypoint paths for the sssd_t domain are the following:"

/usr/sbin/sssd

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux sssd policy is very flexible allowing users to setup their sssd processes in as secure a method as possible.

The following process types are defined for sssd:

**sssd_t**

Note: **semanage permissive -a sssd_t**

can be used to make the process type sssd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux sssd policy is very flexible allowing users to setup their sssd processes in as secure a method as possible.

The following file types are defined for sssd:

**sssd_exec_t**

- Set files with the sssd_exec_t type, if you want to transition an executable to the sssd_t domain.

**sssd_initrc_exec_t**

- Set files with the sssd_initrc_exec_t type, if you want to transition an executable to the sssd_initrc_t domain.

**sssd_public_t**

- Set files with the sssd_public_t type, if you want to treat the files as sssd public data.

**sssd_var_lib_t**

- Set files with the sssd_var_lib_t type, if you want to store the sssd files under the /var/lib directory.

**sssd_var_log_t**

- Set files with the sssd_var_log_t type, if you want to treat the data as sssd var log data, usually stored under the /var/log directory.

**sssd_var_run_t**

- Set files with the sssd_var_run_t type, if you want to store the sssd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type sssd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

**initrc_tmp_t**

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

**selinux_login_config_t**

/etc/selinux/([^/]*/)?logins(/.*)?

**sssd_public_t**

/var/lib/sss/mc(/.*)?

/var/lib/sss/pubconf(/.*)?

**sssd_var_lib_t**

/var/lib/sss(/.*)?

**sssd_var_log_t**

/var/log/sssd(/.*)?

**sssd_var_run_t**

/var/run/sssd.pid

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**user_tmp_t**

/tmp/gconfd-.*

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[sssd](https://linux.die.net/man/8/sssd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)
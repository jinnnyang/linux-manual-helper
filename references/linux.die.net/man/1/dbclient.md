---
title: "dbclient(1): lightweight SSH2 client - Linux man page"
source: "https://linux.die.net/man/1/dbclient"
---

# dbclient(1) - Linux man page

## Name

dbclient - lightweight SSH2 client

## Synopsis

**dbclient** [-Tt] [-p *port]* [-i *id]* [-L *l:* h: *r* ] [-R *l:* h: *r* ] [-l *user* ] *host* [ *command* ]

**dbclient** [ *args* ] *[user1]@host1[/port1],[user2]@host2[/port2],...*

## Description

**dbclient** is a SSH 2 client designed to be small enough to be used in small memory environments, while still being functional and secure enough for general use.

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[CDN加  
速包 限  
时优惠](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0HeWbY8BavKhLKqE0PEP0ZvOgQ390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTeAU_QkAR5CDZYpJsa0juafv-Dglg5v0Jd-evuoSQQ6_dt4xFcK5oEKcQD3urDIZagPRtwlNAbXiRPk41xj6DnCMBPHpW7GQj00dXYUMUdRPlv1B0nA_OU5MUfdxegzoiA7t3JA3ifhxP82-rtMb56snDQsZWYtWrtFVJrff9YKr1EJ6xrm9mEHq8VoNTMQ2qPnv5whhVUuTmD0VzC1bJFc3errjqo0V_LtuZtVgE-jnGFihDI0ImC30tVlAFRB6lAMkVEB6ERRh4iGeu31UCvG-1leDrwnviXPahUcxZavcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMSTrPbksJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCOySsPbksJQDFSoCNAgd0Y0z0PANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE&num=1&cid=CAQS0gEABaugfW6UJzJRqsOCXf4LK4QO7OD3R3ucY-QSKcgccB-xswTsHUlHC3Rhkmb-ckmJoyKhDmPFJS76Wh3d1RGS4lSvnWZ-OaHGflfKmyojly5NvPXbGkM3Wg-XsTR-XTtZRgiulDD7rlQ7wEmgZ3t2pbnnKQY54e4yjjXNGL00oRwVnhfsBcf3ZE4hbnDPMx1eKh62JGUcv5z109lVru2AYZm4vOQwG1z098cgUF1HUDM51fFS6orBnB_J7cIuhdzpkUWpjiO9E9Nmy8Tty4NlEnEYAQ&sig=AOD64_24K4mOob-jywpjJ5VdPhZJJEm_sQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0HeWbY8BavKhLKqE0PEP0ZvOgQ390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTeAU_QkAR5CDZYpJsa0juafv-Dglg5v0Jd-evuoSQQ6_dt4xFcK5oEKcQD3urDIZagPRtwlNAbXiRPk41xj6DnCMBPHpW7GQj00dXYUMUdRPlv1B0nA_OU5MUfdxegzoiA7t3JA3ifhxP82-rtMb56snDQsZWYtWrtFVJrff9YKr1EJ6xrm9mEHq8VoNTMQ2qPnv5whhVUuTmD0VzC1bJFc3errjqo0V_LtuZtVgE-jnGFihDI0ImC30tVlAFRB6lAMkVEB6ERRh4iGeu31UCvG-1leDrwnviXPahUcxZavcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMSTrPbksJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCOySsPbksJQDFSoCNAgd0Y0z0PANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE&num=1&cid=CAQS0gEABaugfW6UJzJRqsOCXf4LK4QO7OD3R3ucY-QSKcgccB-xswTsHUlHC3Rhkmb-ckmJoyKhDmPFJS76Wh3d1RGS4lSvnWZ-OaHGflfKmyojly5NvPXbGkM3Wg-XsTR-XTtZRgiulDD7rlQ7wEmgZ3t2pbnnKQY54e4yjjXNGL00oRwVnhfsBcf3ZE4hbnDPMx1eKh62JGUcv5z109lVru2AYZm4vOQwG1z098cgUF1HUDM51fFS6orBnB_J7cIuhdzpkUWpjiO9E9Nmy8Tty4NlEnEYAQ&sig=AOD64_24K4mOob-jywpjJ5VdPhZJJEm_sQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0HeWbY8BavKhLKqE0PEP0ZvOgQ390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTeAU_QkAR5CDZYpJsa0juafv-Dglg5v0Jd-evuoSQQ6_dt4xFcK5oEKcQD3urDIZagPRtwlNAbXiRPk41xj6DnCMBPHpW7GQj00dXYUMUdRPlv1B0nA_OU5MUfdxegzoiA7t3JA3ifhxP82-rtMb56snDQsZWYtWrtFVJrff9YKr1EJ6xrm9mEHq8VoNTMQ2qPnv5whhVUuTmD0VzC1bJFc3errjqo0V_LtuZtVgE-jnGFihDI0ImC30tVlAFRB6lAMkVEB6ERRh4iGeu31UCvG-1leDrwnviXPahUcxZavcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMSTrPbksJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCOySsPbksJQDFSoCNAgd0Y0z0PANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE&num=1&cid=CAQS0gEABaugfW6UJzJRqsOCXf4LK4QO7OD3R3ucY-QSKcgccB-xswTsHUlHC3Rhkmb-ckmJoyKhDmPFJS76Wh3d1RGS4lSvnWZ-OaHGflfKmyojly5NvPXbGkM3Wg-XsTR-XTtZRgiulDD7rlQ7wEmgZ3t2pbnnKQY54e4yjjXNGL00oRwVnhfsBcf3ZE4hbnDPMx1eKh62JGUcv5z109lVru2AYZm4vOQwG1z098cgUF1HUDM51fFS6orBnB_J7cIuhdzpkUWpjiO9E9Nmy8Tty4NlEnEYAQ&sig=AOD64_24K4mOob-jywpjJ5VdPhZJJEm_sQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0HeWbY8BavKhLKqE0PEP0ZvOgQ390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTeAU_QkAR5CDZYpJsa0juafv-Dglg5v0Jd-evuoSQQ6_dt4xFcK5oEKcQD3urDIZagPRtwlNAbXiRPk41xj6DnCMBPHpW7GQj00dXYUMUdRPlv1B0nA_OU5MUfdxegzoiA7t3JA3ifhxP82-rtMb56snDQsZWYtWrtFVJrff9YKr1EJ6xrm9mEHq8VoNTMQ2qPnv5whhVUuTmD0VzC1bJFc3errjqo0V_LtuZtVgE-jnGFihDI0ImC30tVlAFRB6lAMkVEB6ERRh4iGeu31UCvG-1leDrwnviXPahUcxZavcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMSTrPbksJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCOySsPbksJQDFSoCNAgd0Y0z0PANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE&num=1&cid=CAQS0gEABaugfW6UJzJRqsOCXf4LK4QO7OD3R3ucY-QSKcgccB-xswTsHUlHC3Rhkmb-ckmJoyKhDmPFJS76Wh3d1RGS4lSvnWZ-OaHGflfKmyojly5NvPXbGkM3Wg-XsTR-XTtZRgiulDD7rlQ7wEmgZ3t2pbnnKQY54e4yjjXNGL00oRwVnhfsBcf3ZE4hbnDPMx1eKh62JGUcv5z109lVru2AYZm4vOQwG1z098cgUF1HUDM51fFS6orBnB_J7cIuhdzpkUWpjiO9E9Nmy8Tty4NlEnEYAQ&sig=AOD64_24K4mOob-jywpjJ5VdPhZJJEm_sQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[多种规格和加速  
区域，低延迟，  
高并发，稳定  
流畅网络体验，  
适配视频直播…](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0HeWbY8BavKhLKqE0PEP0ZvOgQ390crOhgGmv-XJshXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByANIqgTeAU_QkAR5CDZYpJsa0juafv-Dglg5v0Jd-evuoSQQ6_dt4xFcK5oEKcQD3urDIZagPRtwlNAbXiRPk41xj6DnCMBPHpW7GQj00dXYUMUdRPlv1B0nA_OU5MUfdxegzoiA7t3JA3ifhxP82-rtMb56snDQsZWYtWrtFVJrff9YKr1EJ6xrm9mEHq8VoNTMQ2qPnv5whhVUuTmD0VzC1bJFc3errjqo0V_LtuZtVgE-jnGFihDI0ImC30tVlAFRB6lAMkVEB6ERRh4iGeu31UCvG-1leDrwnviXPahUcxZavcAE-dX4w9MFiAWNrevHV6AGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMSTrPbksJQDsQl1BWJ2o-__jIAKAZgLAcgLAaoNAkNOyA0B6g0TCOySsPbksJQDFSoCNAgd0Y0z0PANAogOCdgTA4gUCtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAAPvdAEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE&num=1&cid=CAQS0gEABaugfW6UJzJRqsOCXf4LK4QO7OD3R3ucY-QSKcgccB-xswTsHUlHC3Rhkmb-ckmJoyKhDmPFJS76Wh3d1RGS4lSvnWZ-OaHGflfKmyojly5NvPXbGkM3Wg-XsTR-XTtZRgiulDD7rlQ7wEmgZ3t2pbnnKQY54e4yjjXNGL00oRwVnhfsBcf3ZE4hbnDPMx1eKh62JGUcv5z109lVru2AYZm4vOQwG1z098cgUF1HUDM51fFS6orBnB_J7cIuhdzpkUWpjiO9E9Nmy8Tty4NlEnEYAQ&sig=AOD64_24K4mOob-jywpjJ5VdPhZJJEm_sQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/solutions/goglobal%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1513712%26gad_source%3D5%26gad_campaignid%3D23504541325%26gclid%3DEAIaIQobChMIsoyw9uSwlAMVKgI0CB3RjTPQEAEYASAAEgJxRfD_BwE%2371F3D315D1970A8EAC1CAA95FF2584D8)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXbobOoVucF73AmYNAUr7_bPhTbHYY1c3gk_vytoz-3Z7c24Kw8wDUV03c4sHbAXD1sv9gEEA7oSWclH2_9T3s3UkSHEy9wATKEUjjmXrmLmGG6wFkZIbKUHJ6LlWD5SkVN1wOKZq0D59twsiUH9z4w2sk0jt1qUzGehSLL57Stlq9Q6Z009emBQu-4PRaeC-VGWO63W1Bm82eh20FqaFpJNXZWGX27lC98eU3OkeXzGKV9irDnZE-zcqKQHy12vMhvHajb8_JINGIRkmJbWktB8P-5dT2_gAhX4crIDqYnf2HrKPgXZXn3NiwSIlxKuiP4ONcCTdn8L5-kViYfc8LHcSiekFLWD9MVKlwPre8eheR0nQWpc0OWh8ghYp7ABpXYk0a64H4IeJIlK-ERYh8HWJDYgUTb0cwZSupkBq2MAwLAHjo_UX6VjTtHf_l0vsMYMP2PTkmS3y8ttKRz0Td3EFKm4Q0U-G1s8xm7gfy_Uhs_Coq2_YZYXj08tBLpp430K-VBWZH7aNGuGPjvEGK8VQWHBU9sUFFYEOT9sUJus3du-L6dtLpNXNZg4Fvp0D7MU1UuO12P2S7NgKf0un63k8eCpHYjsPTL_WbXX-XmMLKqV_TrfwT52EC6Z9Vyo9-Xm8QttnrmNiqWRWDvVCjws5t4Dvhy0ujFTWrqX_-M3l1ytdbPwqulS-UuX6HHM4opmiPBzx0BOO0-Q-cIkSCC_xpjz58IatNlQD0b7CmAiK80qZaRSmxvWVsURmljcNbZskuFFKd8YVM_iZscbA2f9FFbMaPEuLsvung1Ns3beaz_ewB1s9wAF6IyLsb-7ftltZxv1GRWKwYks1_lINvGy2tqFEtuoJYQfUG2tuWcPqpgqUgGB23DFL6P4OSBCJ9ynN3NNafhFy5bLyHAlSJtlaB52OvWO-pD65b3M764OR3r68V8uFm78qB5IzQf71KxbGEKBqkbbZnHjXMx2VMtw0V-ibDVirYps3Z8DxgGjwsg0Jvp77luD_sNJrXdLxQ9rVbrNbprekyMx6JdL-rqeYCeyEIjdUL5byOtJGETdKE3ZdeeZTNk5NLp-6MybWx9bbLI0q6lDDrBl8MFzIT01shF36NmBF_SBBKquyXafpY7vQHp5qJezg0S0ynAV-CP_t5BkiI4p9Nb_bhLSiEEkb2LZ-6YEQDkAodQvUFPBm76rZrIJMx-0i76NIia1suRffryyuOS54nhFPox6HhGdmBW8cQFcYVxa8RrHlCRMG-TmRw_zxDJBTEfOB3jo9uruta683DqE8pO0tJ1Hs29KMc7EWjBnve2a7YENz6Kbgd0GAPD3SuC8bpal9d5L52N-t5bhqnIhx92zZh2Km9k-Q-ufsXpS-lKnWg-uIpNOJ9XK4QV-ZW_TtpfKEVu0tNSe6SuAoJyucM0mCeytrOcPdD_kT8OMYlfEi8Sa9M6DW90sf3Tkb4guBmDyzbPDUi6iJZDtAFpKIU2z9V2QKv7ZBTLVQ9kGLN_-BYuDljyUYB9803EuGWx1CMnrajs8gpoyaqej3NsA7j1S1wMdeFDvCVh5y1pMOJQR1er2VRTZm2lFNtnyWyDLGzRYtumqMxZoskVOCgT7fvI6n972tKpuWHPiz0tSE9EpM_xp9g7IhMS9ywHwI4JtoyXIYpBJZQPYi49PqUmU3iLo6LjQxGWqHnCJca9PGWTG1PqAUjZ0weV7X9OkTQLzkMt6RfXA176thOFEV6BtOiJUdg465tnwopoTO5RytJyK7zNrmNHJVkkWz-69KwGdKFc36zQlaAVov57xduYDgIFlzeysXsqdTAzo6S735Tv4VrBI7vAzFPatt7BvpgQ9cU-uRIionnQryFnVap1O_OEv4iu1hHK0EDjJ_b6APdJwpW_12ET2CquDFHbYxtxjKhq-StQwkcL_xs92JcHGc7uMlQfkGQkrrPieJkyL7bOAOJNRyzxEtLSa7n5oZnHYQjKboRgIIKo44LtNBIy_yTOi9d3xcki5cWc_eU6tSSl4vSK1y8dWsBan_Y0UqU9BTMRjW02-DI5eJLzOLVQFj-TkGUy8ntrYQbNPxRYMPdJ8GU9ePfsrcUIVZx8g0uS1G0BdG5jZ8u5aRE2oTgkQ4ZnPqLtaWuBndrYXvKEQoNaZAxaOkWfqpcWSCWiOSrv4geA3dalDFr-hUMfxTJtTM5wNwK59HIw-d9iS9-HZaCT_zr1LvN5X4rliQAJ9qBj93Zrro2kV6U7SCkESlBbUfElreFN1Zzvy2DdviyfxOYj8T_FyBzFf90eK0uIXwmCArg0xgXqExSO4EH1ffIH0JE6FPA8IU3uLHh4iNBqKD9Y4i43iBvdDnLmV73t9_BT6wcp8eNAhnJr20RAcZbx8vriGgF8pFQYjEcqgE3UMGG-dcBUEziciYnXX_U&opi=122715837)

**-p *port***
: Remote port. Connect to port *port* on the remote host. Default is 22.

**-i *idfile***
: Identity file. Read the identity from file *idfile* (multiple allowed).

**-L [ *listenaddress* ]: *listenport* : *host* : *port***
: Local port forwarding. Forward the port *listenport* on the local host through the SSH connection to port *port* on the host *host* .

**-R [ *listenaddress* ]: *listenport* : *host* : *port***
: Remote port forwarding. Forward the port *listenport* on the remote host through the SSH connection to port *port* on the host *host* .

**-l *user***
: Username. Login as *user* on the remote host.

**-t**
: Allocate a pty.

**-T**
: Don't allocate a pty.

**-N**
: Don't request a remote shell or run any commands. Any command arguments are ignored.

**-f**
: Fork into the background after authentication. A command argument (or -N) is required. This is useful when using password authentication.

**-g**
: Allow non-local hosts to connect to forwarded ports. Applies to -L and -R forwarded ports, though remote connections to -R forwarded ports may be limited by the ssh server.

**-y**
: Always accept hostkeys if they are unknown. If a hostkey mismatch occurs the connection will abort as normal.

**-A**
: Forward agent connections to the remote host. dbclient will use any OpenSSH-style agent program if available ($SSH_AUTH_SOCK will be set) for public key authentication. Forwarding is only enabled if -A is specified.

**-W *windowsize***
: Specify the per-channel receive window buffer size. Increasing this may improve network performance at the expense of memory use. Use -h to see the default buffer size.

**-K *timeout_seconds***
: Ensure that traffic is transmitted at a certain interval in seconds. This is useful for working around firewalls or routers that drop connections after a certain period of inactivity. The trade-off is that a session may be closed if there is a temporary lapse of network connectivity. A setting if 0 disables keepalives.

**-I *idle_timeout***
: Disconnect the session if no traffic is transmitted or received for *idle_timeout* seconds.

**-J *proxy_command***
: Use the standard input/output of the program *proxy_command* rather than using a normal TCP connection. A hostname should be still be provided, as this is used for comparing saved hostkeys.

**-B *endhost:endport***
: 
  "Netcat-alike" mode, where Dropbear will connect to the given host, then create a forwarded connection to *endhost* . This will then be presented as dbclient's standard input/output.
  
  Dropbear will also allow multiple "hops" to be specified, separated by commas. In this case a connection will be made to the first host, then a TCP forwarded connection will be made through that to the second host, and so on. Hosts other than the final destination will not see anything other than the encrypted SSH stream. A port for a host can be specified with a slash (eg matt@martello/44 ). This syntax can also be used with scp or rsync (specifying dbclient as the ssh/rsh command). A file can be "bounced" through multiple SSH hops, eg
  
  scp -S dbclient matt@martello,root@wrt,canyons:/tmp/dump .
  
  Note that hostnames are resolved by the prior hop (so "canyons" would be resolved by the host "wrt") in the example above, the same way as other -L TCP forwarded hosts are. Host keys are checked locally based on the given hostname.

## Environment

**DROPBEAR_PASSWORD**
: A password to use for remote authentication can be specified in the environment variable DROPBEAR_PASSWORD. Care should be taken that the password is not exposed to other users on a multi-user system, or stored in accessible files.

**SSH_ASKPASS**
: dbclient can use an external program to request a password from a user. SSH_ASKPASS should be set to the path of a program that will return a password on standard output. This program will only be used if either DISPLAY is set and standard input is not a TTY, or the environment variable SSH_ASKPASS_ALWAYS is set.

## Author

Matt Johnston ([matt@ucc.asn.au](mailto:matt@ucc.asn.au)).  
Mihnea Stoenescu wrote initial Dropbear client support  
Gerrit Pape ([pape@smarden.org](mailto:pape@smarden.org)) wrote this manual page.

## See Also

***[dropbear](https://linux.die.net/man/8/dropbear)** (8)* , ***[dropbearkey](https://linux.die.net/man/8/dropbearkey)** (8)*

[http://matt.ucc.asn.au/dropbear/dropbear.html](http://matt.ucc.asn.au/dropbear/dropbear.html)
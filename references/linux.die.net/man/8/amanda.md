---
title: "amanda(8): Open Source Backup Platform - Linux man page"
source: "https://linux.die.net/man/8/amanda"
---

# amanda(8) - Linux man page

## Name

amanda - The Open Source Backup Platform

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUbrjObkCauLoLtOL998P0LyWkQGf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3QFP0H9GmAOLMm_KUPWW8s5_naczcJz-jhLUaljoeVmDQeU7shFk56zBpBVrzUEhZd7PJbGq51IjDtftvNPivjViOwRKAPv5MVy7YxY-bGpRTJn2iHIQ1ZyfCxPMD7SLohzkBgWvkZMr-rAxbfRGADCamj8s57khkqhIhg3XH1SCfOWbs2vD6VtiFc0XgQ-rXjH5f5rIglr33jt4hh_s_kf422izEKLbkiyFe8HA0MmngkhCL2H_WGyXnMxPH79jylW842k-lQj6dtY_1xDxTRWTpSOxkcpG3FZPbF8E9cAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrQxvaAs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMIrO7G9oCzlAMV08X9BR1QniUS8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE&num=1&cid=CAQS0gEABaugfW3NCnyjfbEZxDxdsCLzXZJD1Y4BcCtENsUPoJSeFcKst0UtNDXUgS4ynq7HWOzG3BacdHg8MchPwRLJaMn5v8UXyQUi-X1VjyCqXfHAEEl0fXXgRoXwLpjDa3dnvjFVz2diJf0Lk-3WAaw10S8z_lbWfsqvsc19IM7ynw5RXop6jVu18XMo1lGDfOvwep4uTLMPJo6w1vKiw5_JZu3btVUaqK6TRNQ1R91Jk7TU7AZFl-tGAZxFiwanE_FKLuxwEUz39X3rNGkNjm-XJYMYAQ&sig=AOD64_3KO-rnT3Jbx_NmOkM-JDPktSSiSw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE)[9.9元囤算力，  
Token一站式  
调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUbrjObkCauLoLtOL998P0LyWkQGf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3QFP0H9GmAOLMm_KUPWW8s5_naczcJz-jhLUaljoeVmDQeU7shFk56zBpBVrzUEhZd7PJbGq51IjDtftvNPivjViOwRKAPv5MVy7YxY-bGpRTJn2iHIQ1ZyfCxPMD7SLohzkBgWvkZMr-rAxbfRGADCamj8s57khkqhIhg3XH1SCfOWbs2vD6VtiFc0XgQ-rXjH5f5rIglr33jt4hh_s_kf422izEKLbkiyFe8HA0MmngkhCL2H_WGyXnMxPH79jylW842k-lQj6dtY_1xDxTRWTpSOxkcpG3FZPbF8E9cAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrQxvaAs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMIrO7G9oCzlAMV08X9BR1QniUS8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE&num=1&cid=CAQS0gEABaugfW3NCnyjfbEZxDxdsCLzXZJD1Y4BcCtENsUPoJSeFcKst0UtNDXUgS4ynq7HWOzG3BacdHg8MchPwRLJaMn5v8UXyQUi-X1VjyCqXfHAEEl0fXXgRoXwLpjDa3dnvjFVz2diJf0Lk-3WAaw10S8z_lbWfsqvsc19IM7ynw5RXop6jVu18XMo1lGDfOvwep4uTLMPJo6w1vKiw5_JZu3btVUaqK6TRNQ1R91Jk7TU7AZFl-tGAZxFiwanE_FKLuxwEUz39X3rNGkNjm-XJYMYAQ&sig=AOD64_3KO-rnT3Jbx_NmOkM-JDPktSSiSw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUbrjObkCauLoLtOL998P0LyWkQGf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3QFP0H9GmAOLMm_KUPWW8s5_naczcJz-jhLUaljoeVmDQeU7shFk56zBpBVrzUEhZd7PJbGq51IjDtftvNPivjViOwRKAPv5MVy7YxY-bGpRTJn2iHIQ1ZyfCxPMD7SLohzkBgWvkZMr-rAxbfRGADCamj8s57khkqhIhg3XH1SCfOWbs2vD6VtiFc0XgQ-rXjH5f5rIglr33jt4hh_s_kf422izEKLbkiyFe8HA0MmngkhCL2H_WGyXnMxPH79jylW842k-lQj6dtY_1xDxTRWTpSOxkcpG3FZPbF8E9cAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrQxvaAs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMIrO7G9oCzlAMV08X9BR1QniUS8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE&num=1&cid=CAQS0gEABaugfW3NCnyjfbEZxDxdsCLzXZJD1Y4BcCtENsUPoJSeFcKst0UtNDXUgS4ynq7HWOzG3BacdHg8MchPwRLJaMn5v8UXyQUi-X1VjyCqXfHAEEl0fXXgRoXwLpjDa3dnvjFVz2diJf0Lk-3WAaw10S8z_lbWfsqvsc19IM7ynw5RXop6jVu18XMo1lGDfOvwep4uTLMPJo6w1vKiw5_JZu3btVUaqK6TRNQ1R91Jk7TU7AZFl-tGAZxFiwanE_FKLuxwEUz39X3rNGkNjm-XJYMYAQ&sig=AOD64_3KO-rnT3Jbx_NmOkM-JDPktSSiSw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUbrjObkCauLoLtOL998P0LyWkQGf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3QFP0H9GmAOLMm_KUPWW8s5_naczcJz-jhLUaljoeVmDQeU7shFk56zBpBVrzUEhZd7PJbGq51IjDtftvNPivjViOwRKAPv5MVy7YxY-bGpRTJn2iHIQ1ZyfCxPMD7SLohzkBgWvkZMr-rAxbfRGADCamj8s57khkqhIhg3XH1SCfOWbs2vD6VtiFc0XgQ-rXjH5f5rIglr33jt4hh_s_kf422izEKLbkiyFe8HA0MmngkhCL2H_WGyXnMxPH79jylW842k-lQj6dtY_1xDxTRWTpSOxkcpG3FZPbF8E9cAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrQxvaAs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMIrO7G9oCzlAMV08X9BR1QniUS8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE&num=1&cid=CAQS0gEABaugfW3NCnyjfbEZxDxdsCLzXZJD1Y4BcCtENsUPoJSeFcKst0UtNDXUgS4ynq7HWOzG3BacdHg8MchPwRLJaMn5v8UXyQUi-X1VjyCqXfHAEEl0fXXgRoXwLpjDa3dnvjFVz2diJf0Lk-3WAaw10S8z_lbWfsqvsc19IM7ynw5RXop6jVu18XMo1lGDfOvwep4uTLMPJo6w1vKiw5_JZu3btVUaqK6TRNQ1R91Jk7TU7AZFl-tGAZxFiwanE_FKLuxwEUz39X3rNGkNjm-XJYMYAQ&sig=AOD64_3KO-rnT3Jbx_NmOkM-JDPktSSiSw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CUbrjObkCauLoLtOL998P0LyWkQGf5qD-hgHUhZby7xXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE3QFP0H9GmAOLMm_KUPWW8s5_naczcJz-jhLUaljoeVmDQeU7shFk56zBpBVrzUEhZd7PJbGq51IjDtftvNPivjViOwRKAPv5MVy7YxY-bGpRTJn2iHIQ1ZyfCxPMD7SLohzkBgWvkZMr-rAxbfRGADCamj8s57khkqhIhg3XH1SCfOWbs2vD6VtiFc0XgQ-rXjH5f5rIglr33jt4hh_s_kf422izEKLbkiyFe8HA0MmngkhCL2H_WGyXnMxPH79jylW842k-lQj6dtY_1xDxTRWTpSOxkcpG3FZPbF8E9cAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNrQxvaAs5QDsQkLBSAkFXOj_4AKAZgLAcgLAaIMCCoGCgSW4rECqg0CQ07IDQHqDRMIrO7G9oCzlAMV08X9BR1QniUS8A0CiA4J2BMD0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE&num=1&cid=CAQS0gEABaugfW3NCnyjfbEZxDxdsCLzXZJD1Y4BcCtENsUPoJSeFcKst0UtNDXUgS4ynq7HWOzG3BacdHg8MchPwRLJaMn5v8UXyQUi-X1VjyCqXfHAEEl0fXXgRoXwLpjDa3dnvjFVz2diJf0Lk-3WAaw10S8z_lbWfsqvsc19IM7ynw5RXop6jVu18XMo1lGDfOvwep4uTLMPJo6w1vKiw5_JZu3btVUaqK6TRNQ1R91Jk7TU7AZFl-tGAZxFiwanE_FKLuxwEUz39X3rNGkNjm-XJYMYAQ&sig=AOD64_3KO-rnT3Jbx_NmOkM-JDPktSSiSw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMIounG9oCzlAMV08X9BR1QniUSEAEYASAAEgKeDPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUwJGcrrHIOg-x6F-lj4pPFdVuSXuqgbrpdm53_LXZ_vKU82tjPda-RvPOhzP9HnQwcLah0hoIRrxVkiGcrl-DkqZn50KXtPjRRBzEqI04YOYu-ssFVp_bc7gVUBSYgoBohIYpd63_FKCJpzRO4xYpOdyghCjbQjnksSUrPjpO4k8gB_fSJU02-cVuz4Yko8CT5sZbqAvZfedHN_v0e9nMeIWIvBCHd7ZXNpv3COEW3mM2TQa1Y_xLyYIjEnQlTs43Dh7QSgcifOXRv-nWk00pNh5nqo1i91ssTT3GhJS1NuHgJXx68fOiyacHL9DpKs5FA_cC9BLbSuag-pioceT3n_cCBH-yht4l26VV6CDj66lNLgcYVePmT6c3OToPOhEqvr3XFsD_HnZt35jT1Nqk42Y9ss9kPFuUAAtIvgnUQeqFUs0lojy3yEh7RJ9brL6cqruUvUCu_3v1yt86UhxOAUdjgLwAzRnIewl9GrC3FBbf24Renzg06Hkb1UGeZ11o93LqLYXGTBelPMuyLNANG6vkxcjIqw7sUj8v4amEmEjoIjiQkF9md8wrkxVP7evimvUoVrqK5v92j4UGYBSnfIq760v9nOoj1Lf7Hscm5D4vGa8D4LsTZvPsCo4Y5yAQXTlj5BZwxJS2V0jkKnWYx535TeQpSmD7ZP1NEj3a03pusHdgmqI03CEiOXcxzxzFuT5W1fCrXa3BVIRh-0x_X5wjFLaIpT6Rmg20b0g0c8v_7Dmsg3AcI-mAbJrNKxhB3s3YfVvuHWqRsQpJ3hfLwH7AOsg0yTD-KmHGPNqJscWCQo4dWtArIk4VfVYDyyRXIRc-8P7sodx490M91FNv3L_t3sPorBxLkR0BTzksWt2LSp9yPzZLB3guZkEz3FWIaUJp5VMq0EYZ2uAj0uyW722KfoqWQcIpd0wSimK3y5GKquoU65uAxChEeOVIZ7WESrJePHbxS22netza-Gyp9GYB2G2QRUlHRS0Ij31dX7iqSktkNJJUdpDzbTEjnCn4vK2zWh3Mtq0-ahKYKAsiscjjpA7kYxtVy-bNFtdZ7pJ8yymCbNMEMfFgy3EGfDEdiVvuDxXxFeQGMuwFVs4R9nd6m38N2wCPRE1i9UgvYzmlrai1BwKU9RVpzkpikWgpjt5k1nxAZRLzJ85Q3tFscj5UpO02JnUlD4IGlbG7pQjKWBJz85dB_GzCH_kYXnLiBk1o_RVJPJan7wDWqpVXYXvMUxZg156DSSTjohtAPfM1iff93b5QaBMdKyUGGu51Y5yj88OTVDWyAez920HmnZHqTTVJ4dk9I7PFe70Whh8xCbL1QHT63FQoEcn2PK2tIctcoova8zmTn4az4R-xlSnO2dNFcIJ5tx2XQ5lGIikBq84ABy79w_QyzYG4bLhNODH6wTs1_WPAO3hQNHJ4fV-fsLsV7dj0TXR2Rlc8Z_I_r9CPJlSAG2qQj6KGugncQ23FX4ydKYpy1yWYZu6Lk9_0tHXNBk9I4ie1MEU-bgfMmnNFdBgqgpQ7nmZ08sSmTolAenvz-a_bzslSlKgRCn2WSnxtxuQcBIQ1AgleebYOyxeVjEZWNEU5r0y_zMLsjR_cRVr5kFEmwZDg_Ew3EvIsiQqshFTdEqFdGs8wccqFZcI7c_aD03KMxbN1BLrzn9WtPJc02Co83JeX_VUQPcaR5gLsyMbGVYr9opRwyA5VwE2dngVPUOqTmj6gDf2sb2iQaKFXGqhhVi0-zee-S1rjgEgBHyCVxxOlYdHw4KjObi937FmfLNCD0LU7Zzi1oEhMTdh_ykRhoyYK6x9-80o4Cyskj4WpAPT2K6av64WFqpt2YPPEW1udhEzcD5GGhfFsmhbKgxN4UMDPFF2uMutwNevnDs6vwAL53n7yJyBHu12Spp4M_2U3W0o-4pDeEV5QSuhWYUF-MWxqKd5zD3HHR-te4fO83vpGwBfv3vtcZIYvh7fNhEbI0D7c_XzRSeh2TGxkSYhKMkp7zuyZVZa8yq6QfeAflbPtPaEh99g9tC_Lyb1czpRRjCJPMSg-cuGm5Sp5qbdGU0qnAikSWhtrXZBRWMRmFrGRiWtCBcetyxY5kzmCOZy12w-xTgwxYQtPYuVZDGC8J03pdxvG4X0NPFoyHZkeMT716cGVdrCxU6HZjlpPrmdezgMmw1Nanw5kW1XJYHyTckaLxVAB7FE26-ZC1PqR2fd55scbk4UL_Azo9b9UN4ls1ylo8SVPYq9YLQa2skmNXmUjrnuC8FzI7bgRdkk675KJh3InVzLfwPnaDdWpe6Eux72EAQ-6duk-E-wkmz35hOscAkvbQ4JApjLJAUT212xE-_9_fyRVWmWrQ9sqIKrzM3IqR4NUXoiU93kYI5NpjlrEWIjKCu2r8iCM4u1YSeisPT4dfSElex8IHNAdRdQ&opi=122715837)

This manual page gives an overview of the *Amanda* commands and configuration files for quick reference.

**COMMANDS**

Here are all the *Amanda* commands. Each one has its own manual page. See them for all the gory details.
: • **[amaddclient](https://linux.die.net/man/8/amaddclient)** (8),
: • **[amadmin](https://linux.die.net/man/8/amadmin)** (8),
: • **[amaespipe](https://linux.die.net/man/8/amaespipe)** (8),
: • **[amcheck](https://linux.die.net/man/8/amcheck)** (8),
: • **[amcheckdb](https://linux.die.net/man/8/amcheckdb)** (8),
: • **[amcheckdump](https://linux.die.net/man/8/amcheckdump)** (8),
: • **[amcleanup](https://linux.die.net/man/8/amcleanup)** (8),
: • **[amcrypt-ossl-asym](https://linux.die.net/man/8/amcrypt-ossl-asym)** (8),
: • **[amcrypt-ossl](https://linux.die.net/man/8/amcrypt-ossl)** (8),
: • **[amcrypt](https://linux.die.net/man/8/amcrypt)** (8),
: • **[amcryptsimple](https://linux.die.net/man/8/amcryptsimple)** (8),
: • **[amdd](https://linux.die.net/man/8/amdd)** (8),
: • **[amdevcheck](https://linux.die.net/man/8/amdevcheck)** (8),
: • **[amdump](https://linux.die.net/man/8/amdump)** (8),
: • **[amfetchdump](https://linux.die.net/man/8/amfetchdump)** (8),
: • **[amflush](https://linux.die.net/man/8/amflush)** (8),
: • **[amgetconf](https://linux.die.net/man/8/amgetconf)** (8),
: • **[amgpgcrypt](https://linux.die.net/man/8/amgpgcrypt)** (8),
: • **[amgtar](https://linux.die.net/man/8/amgtar)** (8),
: • **[amlabel](https://linux.die.net/man/8/amlabel)** (8),
: • **[ammt](https://linux.die.net/man/8/ammt)** (8),
: • **[amoverview](https://linux.die.net/man/8/amoverview)** (8),
: • **[amplot](https://linux.die.net/man/8/amplot)** (8),
: • **[amrecover](https://linux.die.net/man/8/amrecover)** (8),
: • **[amreport](https://linux.die.net/man/8/amreport)** (8),
: • **[amrestore](https://linux.die.net/man/8/amrestore)** (8),
: • **[amrmtape](https://linux.die.net/man/8/amrmtape)** (8),
: • **[amsamba](https://linux.die.net/man/8/amsamba)** (8),
: • **[amserverconfig](https://linux.die.net/man/8/amserverconfig)** (8),
: • **[amservice](https://linux.die.net/man/8/amservice)** (8),
: • **[amstar](https://linux.die.net/man/8/amstar)** (8),
: • **[amstatus](https://linux.die.net/man/8/amstatus)** (8),
: • **[amtape](https://linux.die.net/man/8/amtape)** (8),
: • **[amtapetype](https://linux.die.net/man/8/amtapetype)** (8),
: • **[amtoc](https://linux.die.net/man/8/amtoc)** (8),
: • **[amvault](https://linux.die.net/man/8/amvault)** (8),
: • **[amzfs-sendrecv](https://linux.die.net/man/8/amzfs-sendrecv)** (8),
: • **[amzfs-snapshot](https://linux.die.net/man/8/amzfs-snapshot)** (8),
: • **[script-email](https://linux.die.net/man/8/script-email)** (8),

**CONFIGURATION FILES**

: • **[amanda.conf](https://linux.die.net/man/5/amanda.conf)** (5),
: • **[amanda-client.conf](https://linux.die.net/man/5/amanda-client.conf)** (5),
: • **[disklist](https://linux.die.net/man/5/disklist)** (5),
: • **[tapelist](https://linux.die.net/man/5/tapelist)** (5),

**DATA FORMATS**

: • **[amanda-archive-format](https://linux.die.net/man/5/amanda-archive-format)** (5),

**CONCEPTS**

: • **[amanda-applications](https://linux.die.net/man/7/amanda-applications)** (7),
: • **[amanda-auth](https://linux.die.net/man/7/amanda-auth)** (7),
: • **[amanda-changers](https://linux.die.net/man/7/amanda-changers)** (7),
: • **[amanda-devices](https://linux.die.net/man/7/amanda-devices)** (7),
: • **[amanda-scripts](https://linux.die.net/man/7/amanda-scripts)** (7),

## Configuration

There are four user-editable files that control the behavior of *Amanda* .

The first two are **[amanda.conf](https://linux.die.net/man/5/amanda.conf)** (5) and **[amanda-client.conf](https://linux.die.net/man/5/amanda-client.conf)** (5), the main configuration files for the server and client, respectively. They contain parameters to customize *Amanda* for the site.

Next is the **[disklist](https://linux.die.net/man/5/disklist)** (5) file, which lists hosts and disk partitions to back up.

Last is the seldom-edited **[tapelist](https://linux.die.net/man/5/tapelist)** (5) file, which lists tapes that are currently active. These files are described in more detail in the following sections.

All files are stored in individual configuration directories, usually under /etc/amanda/. A site will often have more than one configuration. For example, it might have a *normal* configuration for everyday backups and an *archive* configuration for infrequent full archival backups. The configuration files would be stored under directories /etc/amanda/normal/ and /etc/amanda/archive/, respectively. Part of the job of an *Amanda* administrator is to create, populate and maintain these directories.

## Log Files

All log and database files generated by *Amanda* go in corresponding directories somewhere. The exact location is controlled by entries in **[amanda.conf](https://linux.die.net/man/5/amanda.conf)** (5). A typical location would be under /var/adm/amanda. For the above example, the files might go in /var/adm/amanda/normal/ and /var/adm/amanda/archive/.

As log files are no longer needed (no longer contain relevant information), *Amanda* cycles them out in various ways, depending on the type of file.

Detailed information about **amdump** runs are stored in dump logs -- files named **amdump.** *NN* where *NN* is a sequence number, with 1 being the most recent file. **Amdump** rotates these files each run, keeping roughly the last **tapecycle** (see below) worth of them.

The file used by **amreport** to generate the mail summary is the trace log. This file constitutes the "catalog" describing the data on the tapes written in a run. It is named **log.** *YYYYMMDDHHMMSS.NN* where *YYYYMMDDHHMMSS* is the datestamp of the start of the **amdump** or **amflush** run and *NN* is a sequence number started at 0. At the end of each **amdump** run, log files for runs whose tapes have been reused are renamed into a subdirectory of the main log directory (see the **logdir** parameter below) named **oldlog** . It is up to the *Amanda* administrator to remove them from this directory when desired.

Index (backup image catalogue) files older than the full dump matching the oldest backup image for a given client and disk are removed by **amdump** at the end of each run.

## Using Samba

For Samba access, *Amanda* needs a file on the Samba server (which may or may not also be the tape server) named /etc/amandapass with share names, (clear text) passwords and (optional) domain names, in that order, one per line, whitespace separated. By default, the user used to connect to the PC is the same for all PC's and is compiled into *Amanda* . It may be changed on a host by host basis by listing it first in the password field followed by a percent sign and then the password. For instance:

```
//some-pc/home normalpw
//another-pc/disk otheruser%otherpw
```

With clear text passwords, this file should obviously be tightly protected. It only needs to be readable by the *Amanda* -user on the Samba server.

## HOST & DISK EXPRESSION

All host and disk arguments to programs are special expressions. The command applies to all disks that match your arguments. This section describes the matcher.

The matcher matches by word, each word is a glob expression, words are separated by the separator '.' for host and '/' for disk. You can anchor the expression at left with a '^'. You can anchor the expression at right with a '$'. The matcher is case insensitive for host but is case sensitive for disk. A match succeeds if all words in your expression match contiguous words in the host or disk.

dot (.)

: word separator for a host

/
: word separator for a disk

^
: anchor at left

$
: anchor at right

?
: match exactly one character except the separator

*
: match zero or more characters except the separator

**
: match zero or more characters including the separator

Some examples:

hosta
: Will match hosta, foo.hosta.org, and hoSTA.dOMAIna.ORG but not hostb.

host
: Will match host but not hosta.

host?
: Will match hosta and hostb, but not host.

ho*na
: Will match hoina but not ho.aina.org.

ho**na
: Will match hoina and ho.aina.org.

^hosta
: Will match hosta but not foo.hosta.org.

sda*
: Will match /dev/sda1 and /dev/sda12.

/opt
: Will match the disk opt but not the host opt.

(note dots:) .opt.
: Will match the host opt but not the disk opt.

/
: Will match the disk / but no other disk.

/usr
: Will match the disks /usr and /usr/local.

/usr$
: Will match the disks /usr but not /usr/local.

## Datestamp Expression

A *datestamp* expression is a range expression where we only match the prefix. Leading ^ is removed. Trailing $ forces an exact match.

20001212-14

: match all dates beginning with 20001212, 20001213 or 20001214

20001212-4
: same as previous

20001212-24
: match all dates between 20001212 and 20001224

2000121
: match all dates that start with 2000121 (20001210-20001219)

2
: match all dates that start with 2 (20000101-29991231)

2000-10
: match all dates between 20000101-20101231

200010$
: match only 200010

## Dump Specifications

A dump specification selects one or more dumps. It has the form *[host][:disk][@datestamp]* , where each component is a pattern as described above. If a component is missing, it is treated as a wildcard. The characters ':', '@', and '\' may be escaped within any component by preceding them with a '\'.

Some examples:

client17

: all dumps of client17

@20080615
: All dumps on with datestamps matching 20080615

webserver:/var/www
: All dumps of /var/www on host webserver

webserver:/var/www@200806150317
: The dump of webserver with datestamp 200806150317

:/var/www
: All dumps of /var/www on any host

## Configuration Override

Most commands allow the override of specific configuration options on the command line, using the -o option. This option has the form -o *name* = *value* . An optional space is allowed after the -o. Each configuration option should be specified in a separate command-line option.

For global options, *name* is simply the name of the option, e.g.,

```
amdump -oruntapes=2
```

For options in a named section of the configuration, *name* has the form *SECTION* : *section_name* : *name* , where *SECTION* is one of TAPETYPE, DUMPTYPE, HOLDINGDISK, or INTERFACE, and *section_name* is the name of the tapetype, dumptype, holdingdisk, or interface. Examples:

```
amdump -o TAPETYPE:HP-DAT:length=2000m
amdump -o DUMPTYPE:no-compress:compress="server fast"
amdump -o HOLDINGDISK:hd1:use="-100 mb"
amdump -o INTERFACE:local:use="2000 kbps"
```

When overriding device properties, one must carefully quote the command line to simulate the syntax of real configuration files. The following example should serve as a guide:

```
amdump -o 'device-property="PROPERTY_MAX_VOLUME_USAGE" "100000"'
```

Note that configuration overrides are not effective for tape changers, which supply a tapedev based on their own configuration. In order to override *tapedev* , you must also disable any changer:

```
amdump -otapedev=/dev/nst1 -otpchanger=''
```

## Authors

**James da Silva** <[jds@amanda.org](mailto:jds@amanda.org)>

**Stefan G. Weichinger** <[sgw@amanda.org](mailto:sgw@amanda.org)>

## Referenced By

**[amanda_selinux](https://linux.die.net/man/8/amanda_selinux)** (8), **[amarchiver](https://linux.die.net/man/8/amarchiver)** (8), **[amverify](https://linux.die.net/man/8/amverify)** (8), **[amverifyrun](https://linux.die.net/man/8/amverifyrun)** (8), **[killpgrp](https://linux.die.net/man/8/killpgrp)** (8)
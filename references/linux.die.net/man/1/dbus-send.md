---
title: "dbus-send(1): Send message to message bus - Linux man page"
source: "https://linux.die.net/man/1/dbus-send"
---

# dbus-send(1) - Linux man page

## Name

dbus-send - Send a message to a message bus

## Synopsis

**dbus-send** [--system | --session] [--dest=NAME] [--print-reply] [--type=TYPE] <destination object path> <message name> [contents ...]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CSRo_3I8BarqYM7e40PEPtMHiqAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakC27iFOoG_gz6oAwHIA8sEqgTbAU_QBoUsNgYzSvNEr-51c4HhzGsYvWrVHVt2x5s7s5JjaT6ElVqOpFlZ07DqZBPkt-R2gRtMHeod7G55QX74KhrAGSUYI89cceAjgoEOHejxfsamNMpW6ORAZPznKivvRSd-EKyUPDCVzrRqUwYd9R7gN8LrpfCOGbJKvsD3SWKS3IL81ogToaqfsn4SSudc7hDz32gODgs6a_9Ixn-7X-wTXHRkY8hbHTLBB2OgoMVUHaWknYwfLvw5Bqc9U68c4VDg6oh2JvVSK8BXZVsabqGw9B-J5t3FUWM4xMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJTuqavlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCI7_ravlsJQDFTccNAgdtKAYdfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE&num=1&cid=CAQS0gEABaugfdbRZUkSpWow_8oq32Xad-JvH64k2T9CwxxfdztGll74PB2GcK7oIbOthaUwyTBB-7gSAkFVwkywg5US-ye-riKyGE8iKhsen7eaie5Pe0qct6-hqz4xYfkoaOnkd0m8zccphPQOMYV52qFfWo1uBecTJDlfdPZvm3w7bh6sgZ3PlgJS3X2HHcxI6eDHDgHNL1Xhy-ijLPrVCSixnNzqIl3CJMYgxxRBrIhMDx4vbG7TqVRrd0CtrdJbE-dzmGAHbo6fMTu3AWhAPTEbdSoYAQ&sig=AOD64_0hXojKIpPOSeFOfLVD0SUsRUcaWw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CSRo_3I8BarqYM7e40PEPtMHiqAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakC27iFOoG_gz6oAwHIA8sEqgTbAU_QBoUsNgYzSvNEr-51c4HhzGsYvWrVHVt2x5s7s5JjaT6ElVqOpFlZ07DqZBPkt-R2gRtMHeod7G55QX74KhrAGSUYI89cceAjgoEOHejxfsamNMpW6ORAZPznKivvRSd-EKyUPDCVzrRqUwYd9R7gN8LrpfCOGbJKvsD3SWKS3IL81ogToaqfsn4SSudc7hDz32gODgs6a_9Ixn-7X-wTXHRkY8hbHTLBB2OgoMVUHaWknYwfLvw5Bqc9U68c4VDg6oh2JvVSK8BXZVsabqGw9B-J5t3FUWM4xMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJTuqavlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCI7_ravlsJQDFTccNAgdtKAYdfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE&num=1&cid=CAQS0gEABaugfdbRZUkSpWow_8oq32Xad-JvH64k2T9CwxxfdztGll74PB2GcK7oIbOthaUwyTBB-7gSAkFVwkywg5US-ye-riKyGE8iKhsen7eaie5Pe0qct6-hqz4xYfkoaOnkd0m8zccphPQOMYV52qFfWo1uBecTJDlfdPZvm3w7bh6sgZ3PlgJS3X2HHcxI6eDHDgHNL1Xhy-ijLPrVCSixnNzqIl3CJMYgxxRBrIhMDx4vbG7TqVRrd0CtrdJbE-dzmGAHbo6fMTu3AWhAPTEbdSoYAQ&sig=AOD64_0hXojKIpPOSeFOfLVD0SUsRUcaWw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CSRo_3I8BarqYM7e40PEPtMHiqAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakC27iFOoG_gz6oAwHIA8sEqgTbAU_QBoUsNgYzSvNEr-51c4HhzGsYvWrVHVt2x5s7s5JjaT6ElVqOpFlZ07DqZBPkt-R2gRtMHeod7G55QX74KhrAGSUYI89cceAjgoEOHejxfsamNMpW6ORAZPznKivvRSd-EKyUPDCVzrRqUwYd9R7gN8LrpfCOGbJKvsD3SWKS3IL81ogToaqfsn4SSudc7hDz32gODgs6a_9Ixn-7X-wTXHRkY8hbHTLBB2OgoMVUHaWknYwfLvw5Bqc9U68c4VDg6oh2JvVSK8BXZVsabqGw9B-J5t3FUWM4xMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJTuqavlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCI7_ravlsJQDFTccNAgdtKAYdfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE&num=1&cid=CAQS0gEABaugfdbRZUkSpWow_8oq32Xad-JvH64k2T9CwxxfdztGll74PB2GcK7oIbOthaUwyTBB-7gSAkFVwkywg5US-ye-riKyGE8iKhsen7eaie5Pe0qct6-hqz4xYfkoaOnkd0m8zccphPQOMYV52qFfWo1uBecTJDlfdPZvm3w7bh6sgZ3PlgJS3X2HHcxI6eDHDgHNL1Xhy-ijLPrVCSixnNzqIl3CJMYgxxRBrIhMDx4vbG7TqVRrd0CtrdJbE-dzmGAHbo6fMTu3AWhAPTEbdSoYAQ&sig=AOD64_0hXojKIpPOSeFOfLVD0SUsRUcaWw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CSRo_3I8BarqYM7e40PEPtMHiqAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakC27iFOoG_gz6oAwHIA8sEqgTbAU_QBoUsNgYzSvNEr-51c4HhzGsYvWrVHVt2x5s7s5JjaT6ElVqOpFlZ07DqZBPkt-R2gRtMHeod7G55QX74KhrAGSUYI89cceAjgoEOHejxfsamNMpW6ORAZPznKivvRSd-EKyUPDCVzrRqUwYd9R7gN8LrpfCOGbJKvsD3SWKS3IL81ogToaqfsn4SSudc7hDz32gODgs6a_9Ixn-7X-wTXHRkY8hbHTLBB2OgoMVUHaWknYwfLvw5Bqc9U68c4VDg6oh2JvVSK8BXZVsabqGw9B-J5t3FUWM4xMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJTuqavlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCI7_ravlsJQDFTccNAgdtKAYdfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE&num=1&cid=CAQS0gEABaugfdbRZUkSpWow_8oq32Xad-JvH64k2T9CwxxfdztGll74PB2GcK7oIbOthaUwyTBB-7gSAkFVwkywg5US-ye-riKyGE8iKhsen7eaie5Pe0qct6-hqz4xYfkoaOnkd0m8zccphPQOMYV52qFfWo1uBecTJDlfdPZvm3w7bh6sgZ3PlgJS3X2HHcxI6eDHDgHNL1Xhy-ijLPrVCSixnNzqIl3CJMYgxxRBrIhMDx4vbG7TqVRrd0CtrdJbE-dzmGAHbo6fMTu3AWhAPTEbdSoYAQ&sig=AOD64_0hXojKIpPOSeFOfLVD0SUsRUcaWw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CSRo_3I8BarqYM7e40PEPtMHiqAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakC27iFOoG_gz6oAwHIA8sEqgTbAU_QBoUsNgYzSvNEr-51c4HhzGsYvWrVHVt2x5s7s5JjaT6ElVqOpFlZ07DqZBPkt-R2gRtMHeod7G55QX74KhrAGSUYI89cceAjgoEOHejxfsamNMpW6ORAZPznKivvRSd-EKyUPDCVzrRqUwYd9R7gN8LrpfCOGbJKvsD3SWKS3IL81ogToaqfsn4SSudc7hDz32gODgs6a_9Ixn-7X-wTXHRkY8hbHTLBB2OgoMVUHaWknYwfLvw5Bqc9U68c4VDg6oh2JvVSK8BXZVsabqGw9B-J5t3FUWM4xMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJTuqavlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCI7_ravlsJQDFTccNAgdtKAYdfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE&num=1&cid=CAQS0gEABaugfdbRZUkSpWow_8oq32Xad-JvH64k2T9CwxxfdztGll74PB2GcK7oIbOthaUwyTBB-7gSAkFVwkywg5US-ye-riKyGE8iKhsen7eaie5Pe0qct6-hqz4xYfkoaOnkd0m8zccphPQOMYV52qFfWo1uBecTJDlfdPZvm3w7bh6sgZ3PlgJS3X2HHcxI6eDHDgHNL1Xhy-ijLPrVCSixnNzqIl3CJMYgxxRBrIhMDx4vbG7TqVRrd0CtrdJbE-dzmGAHbo6fMTu3AWhAPTEbdSoYAQ&sig=AOD64_0hXojKIpPOSeFOfLVD0SUsRUcaWw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CSRo_3I8BarqYM7e40PEPtMHiqAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakC27iFOoG_gz6oAwHIA8sEqgTbAU_QBoUsNgYzSvNEr-51c4HhzGsYvWrVHVt2x5s7s5JjaT6ElVqOpFlZ07DqZBPkt-R2gRtMHeod7G55QX74KhrAGSUYI89cceAjgoEOHejxfsamNMpW6ORAZPznKivvRSd-EKyUPDCVzrRqUwYd9R7gN8LrpfCOGbJKvsD3SWKS3IL81ogToaqfsn4SSudc7hDz32gODgs6a_9Ixn-7X-wTXHRkY8hbHTLBB2OgoMVUHaWknYwfLvw5Bqc9U68c4VDg6oh2JvVSK8BXZVsabqGw9B-J5t3FUWM4xMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJTuqavlsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCI7_ravlsJQDFTccNAgdtKAYdfANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE&num=1&cid=CAQS0gEABaugfdbRZUkSpWow_8oq32Xad-JvH64k2T9CwxxfdztGll74PB2GcK7oIbOthaUwyTBB-7gSAkFVwkywg5US-ye-riKyGE8iKhsen7eaie5Pe0qct6-hqz4xYfkoaOnkd0m8zccphPQOMYV52qFfWo1uBecTJDlfdPZvm3w7bh6sgZ3PlgJS3X2HHcxI6eDHDgHNL1Xhy-ijLPrVCSixnNzqIl3CJMYgxxRBrIhMDx4vbG7TqVRrd0CtrdJbE-dzmGAHbo6fMTu3AWhAPTEbdSoYAQ&sig=AOD64_0hXojKIpPOSeFOfLVD0SUsRUcaWw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuvatq-WwlAMVNxw0CB20oBh1EAEYASAAEgLaBvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXlJnh_szZcsH6Wt8-BYO2HS3lMjvkAykeHGzClIbSq9MbwhFMUvLTDvPyWknWXGfdLuZPn6ktzfSqD6btG6dR3y_yNzCps_FFLtvXL89bCroFLYNpHr_a42uiRFiJ-KImtjBrivKsZFcGrHcRm-Lcn9jnA5Qm8InGpExNz2thbLpPbx1sUtts154ns_NcpV_YIj8SLImF93sITQ-TwhAE2tuxsAMD7cf39_s3_8ibS3rWPeJS9ztDnnAnqe5FWG7Twg2Lmlw_6htD5J0g6OsgHoJai-0La9DfxmHK6m_CBcFnfMwJ0JZxzL1T5NT0ELBB3aFvN3cKpV28IZYY0eeu5ELNHndgPasf1lwDn4Yle_3cz95pnobkvkK4NkMfV2tugRhuuAxee32NSJ8ZR3c7mtazijyw8rrlKKRvgazQxn5R3lpXDNrj_prdIaGtgAxidR_SKTfVLHJI0xFsowZmRBDZvDndlft55CGS6V4Rr9Tl6SnTKLmhPRvqX3iARMDG78peRIwCQZijMYrsg2g5MpkWpZrQJHVykqxb9T_TaLLi028QfajPl7p6cGXiEkN6V3VXYT3TOe7cNjAr9Rg4aRwHp_dioo5MIFXJTNUgY1Ntxs74vYtDYx8ox-SyWf-OSWFfrqkjFt4Dat4FxmlFO6l-uGGsoIKckUOB9pVXonPC2zarS12WN3qluNuAOJtkfE1Kq4H3ct2FWyKgxUj99_RVq4lyt5euBQbo0Gf2p5_uqeJPTG5IcCtoNzh7QThcus1L0RIPGxe-WFy3VBc8esLX_tWIkTnv2SlWI6NHNe7zI5w0q_CiSInk290S2a0B0blKQ5Q-4yfpWwrCzyNcnpfUEJyewVSB-XXBJLd2TtZd8pFHpJyTL3F63V5r07NbK4qTqm426vRiFFSiu29rAKpUtaBBamiFUKqnq7-dU0jTomBpU0mUbPtzm6Qgbe_9V4QVRvuhXXhi3Mh3WtvRYyB93yZNEFV6AgdrCaIJAV1BdnoFtyEM4A7BehBbwAsnOsJE8tho-mosIiPt6NZRDQBwGECt3LiQvxdz5_VNNwRq1zCWrK4hoskju_f5x9sd_PXR3OY5CQ77rYM3gjsJSoDNKUPu1I_kJ8_A6VtDwvkdZq7SqLk8DCQsJ1M4zkjPmUHm9ArJgg1UH6mj8EFUUZyNR5Q6ESevw4zSWmSoYegWKJx0lY3enoxZxvTB0_RIyxmbA6gND9uC5HP9-eNG5QxYAVKMWxXwxDBPlShUe0H5fQ_Ax1lsfcZNW_Plj6oRTFjSigiHbwI2PoftTV5BFKyA8nPalaEjkiyUhJnNOmjNjkIzxdjzK6i-OzdFYooIptx6TeXYYD1wyM3QGJB1GDpO4d61FeH8sXRyB4RpP4T66jsqpNOfnp1qCzkvwV75QiupRmGaLh95SO9wXtqQcEzUv8OwiXKJy4lvqkDQzwJhhyP2IT_SPkmLfdOhuot7caHyVZ_hNJgeVoR8Emd1q0ZnSwIHTQ-5URgJO-6yhDoouf-0dDTN-5gnNG9JR5Gdan9Rh9txI9GiI5FbOtxBxK72fe-uxoGyAU8ZtHPjK0t-JO1ae5HHD4sbtpYcmZkykSjU7f78lOK9tuczAvSe0u8GiDe1no5lpDhxuq_DNaAsfqUkHU9wgv7-RyvC6TWHtOYlLMhRjAJ9QoeLL5CLXNMtsEfM442b9vSHCCftEuVyIGoW5W-7x9mCbk9hl1xW_c-x8Vp-DwEADRkSkfGpyb1AChmxiJT2g5ACSXPFtQreFDNZivi9aYNwzaPLQHO4ymXdsAJx9t6r_vBByBDlCQOUVS4xhlY96-1zTPfvDbvMEJfq8LNOUeRwq-iZWJpMut5yp-K7ykSpB6W7g1IHizcDlE4v_FS71yOTUHLKkicHcgNBv6fm8c9RU2PJe5mg-JOH9IDq0baoTpUk4On5IIZYcohND5UrkYNJb8cAvTsmt9OgaNev4SS8A_cTgOjUL8NSLK6iB-quQBFxHbKi0Sy-SIpyPVHDUk6O42XZ5sC-hgqsS5yV9Rkg0YEQPr133jMQUWrqDfwgTtkDzlv9xPkd9LgZQppFx-hPRDt7UAoMMPgWwK366OvfXpRxuyYEzI9NCh44Kz07uyXVpZjGdib8alA3UhDypQPJBJ--_S6Ruqk86Glx1bWT60rknotp30l0SVA2ZrR93deYT5HLoiTHFSBveQVdTGw4DSC_ATsWYkDj084-k7bV1lesUeP0L3h8FER2_5V8EU3WoQY5SypsZOUNudcnU2D3vBAOeKAAMm4zr0KUlRBOoc7gKf8JNXH4cxcs9vmpE_hMxnZA7i8lOuobfJ71WQ0DGx16GutbeYkfJMDbwTGkolJR7aWRB8tmGm-4_N_YHi1EikIY1BwYTqsB-Vgyz8xMDP43I&opi=122715837)

The *dbus-send* command is used to send a message to a D-Bus message bus. See [http://www.freedesktop.org/software/dbus/](http://www.freedesktop.org/software/dbus/) for more information about the big picture.

There are two well-known message buses: the systemwide message bus (installed on many systems as the "messagebus" service) and the per-user-login-session message bus (started each time a user logs in). The --system and --session options direct *dbus-send* to send messages to the system or session buses respectively. If neither is specified, *dbus-send* sends to the session bus.

Nearly all uses of *dbus-send* must provide the --dest argument which is the name of a connection on the bus to send the message to. If --dest is omitted, no destination is set.

The object path and the name of the message to send must always be specified. Following arguments, if any, are the message contents (message arguments). These are given as type-specified values and may include containers (arrays, dicts, and variants) as described below.

```
<contents>   ::= <item> | <container> [ <item> | <container>...]
<item>       ::= <type>:<value>
<container>  ::= <array> | <dict> | <variant>
<array>      ::= array:<type>:<value>[,<value>...]
<dict>       ::= dict:<type>:<type>:<key>,<value>[,<key>,<value>...]
<variant>    ::= variant:<type>:<value>
<type>       ::= string | int16 | uint 16 | int32 | uint32 | int64 | uint64 | double
| byte | boolean | objpath
```

D-Bus supports more types than these, but *dbus-send* currently does not. Also, *dbus-send* does not permit empty containers or nested containers (e.g. arrays of variants).

Here is an example invocation:

```
dbus-send --dest=org.freedesktop.ExampleName               \
          /org/freedesktop/sample/object/name              \
          org.freedesktop.ExampleInterface.ExampleMethod   \
          int32:47 string:'hello world' double:65.32       \
          array:string:"1st item","next item","last item"  \
          dict:string:int32:"one",1,"two",2,"three",3      \
          variant:int32:-8                                 \
          objpath:/org/freedesktop/sample/object/name
```

Note that the interface is separated from a method or signal name by a dot, though in the actual protocol the interface and the interface member are separate fields.

## Options

The following options are supported:

*--dest=NAME*
: Specify the name of the connection to receive the message.

*--print-reply*
: Block for a reply to the message sent, and print any reply received.

*--system*
: Send to the system message bus.

*--session*
: Send to the session message bus. (This is the default.)

*--type=TYPE*
: Specify "method_call" or "signal" (defaults to "signal").

## Author

dbus-send was written by Philip Blundell.

## Bugs

Please send bug reports to the D-Bus mailing list or bug tracker, see [http://www.freedesktop.org/software/dbus/](http://www.freedesktop.org/software/dbus/)

## Referenced By

**[dbus-binding-tool](https://linux.die.net/man/1/dbus-binding-tool)** (1), **[eggdbus-binding-tool](https://linux.die.net/man/1/eggdbus-binding-tool)** (1), **[hal-find-by-capability](https://linux.die.net/man/1/hal-find-by-capability)** (1), **[hal-find-by-property](https://linux.die.net/man/1/hal-find-by-property)** (1)
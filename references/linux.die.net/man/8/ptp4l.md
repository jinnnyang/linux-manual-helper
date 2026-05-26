---
title: "ptp4l(8): PTP Boundary/Ordinary Clock - Linux man page"
source: "https://linux.die.net/man/8/ptp4l"
---

# ptp4l(8) - Linux man page

## Name

ptp4l - PTP Boundary/Ordinary Clock

## Synopsis

**ptp4l** [ **-A** | **-E** | **-P** ] [ **-2** | **-4** | **-6** ] [ **-H** | **-S** | **-L** ] [ **-f** *config* ] [ **-p** *phc-device* ] [ **-s** ] [ **-l** *print-level* ] [ **-q** ] [ **-v** ] [ **-i** *interface* ] *...*

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMdVF0SmlxdHBRREZZdzhSQWdkclhndlZBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES6RAK2hBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0bllWZXowNEVvSWlhRWFDbkVZaTFhMTVydVgyQU1DSEM4ZlFHeXcyTzFNT2tIcnFPcmVIQmFJQy1zRXpMYnVDQkxCZXEtckJ1WFY4UXJQNURZMnpkdUZuTXBBSXE3TXI5VzlUNTViVUxMLXd5SDd1MUxWTjZDRDNCdUtSVTlFTzIxbW5kM2txejlwMHZVTEVxa3VGSHZFa2F2SXFUcHpPU09Nb1pCaVJseVRoZjV3UFdkTFB3Tlp5TTBDb3VJUEZoRHBQSE1FLVlXRTFHbWlSbTY3YjUybWtwb1JVdDAyRDdMNjJya0dLby1pRDIzb0dUUjZwdHB5SDQ1TV8xZW15VnRSUHQ1MDNSSDFRa0Y5MlBvbHFhS1pWSXVnYjVvZk1RWkMtZ25fTU95TVgyWUZ4WHZrU1U5TFNTdVRFWGRIUDJZWi1QcFRWUW1WeHlScG1jQ2dfUVFBSGdodGkwUHBuTW9tRzQzUDUtVmJBM1ZtVUtLdjEzYVNMNlVveUxsQ3VxZUQxb0FiTG9WSnpuVGt4U3ZoeTJVSHpnTHhfUUg3Q2w0bW1SUHZOTTZzNEhCVnFFVno2bVFqZmdzQ3BjbDlOT1pISDYxNHFldHFzYk9LUldrczhhQ29qT0JxbEc3OS1ldUZ4Z2J0cEtXYXBCQ2lsbUFjbXVwNUdmb0NFNE15VC02UG5sdmZmSzJNaHlocFptZ3hsLXZfVUplaVBUUzZCMzBnT29OdHNvbk9KRUVlellBWWNhdVBZejc3UFVFVENvUTFjUk85QzJ1WG5TeFhveVNGRzd2cWFGc19IT0IwRVVFLWtsN2tTZmlEY21SX3Z5cnJmY09SdzB1WklZSjk4a2s0T0NTSzFCSUF2cGpWRk1BRmx0LUJKQy1SUThkZEc0blp2TUZ1aWxza3ZlR2tUYjZqSjRXc2xSeExGc1J6OTBDM09EeU5NSmhHY3BhMzQ3bWxObjNJcVczTjFDNktuMjFQdTQ3UVR6aHlJX21jWThqS3ZCcWRBazduVnVsd0duSWwyLWRra0EwWEhhaDdBYU5ZRUpZV3dVMXcxX2t3QW1abFJYVk5WbjJfM1Izd1lPWmE5Q2tlemk3bjZvenRmRndqbGlneGdSSkU0LU5NQWFSQU9XUmpjT0dSR2FzTkphMlkxcGFCZUFtanVVZTRZdVVramYxYWU3a2pGUXBMMGtvWGZMZnFyZWt6T2dhQ180ZEEzUE9sS01EUnpOcHJFLXc0RUFEd1BGMU5uRnM3ZGhtOEJ0NFJpV2l1UmVrNlp1X29PSkFRaE5ucjNyY1NHUUJpY2k3UlFySktPclhQdi1CZFY5dkFTbWtwdUIwUUQ0VThzQVMtLWtUcjhkamQ3QzZVRkxONkRXaHRGU0VmdzAxUmt0T3lwV0NudURYZXBZUVF5UW4xWTJ1c19wMVVLWnZ5M2VEZmdCOElFeW5TWXE1dkVpVmVLVDRmVkpsZEZUVC13WHVfc2tmakNQSGJWNHNXNGp4UnE1YllNX1ZEcmZxN1NsS2NMaThOTU11Q0J3X0JUYW5zcEVCdzBkQjU1MXcwYXNNODhFWVk0Z0s2eUJ6ODVMOXVETnhySkZDSDB1dWRwQVQxWXpDMVpsSjd0NlpFZHJ6cjJoVVFLVzlSMjFid2FKUDFvWVB0U3pMQk85YlNuVXBPWDJncV9qWFE1ZEJGU1RFM05NemNGeUJaRGpDV3VnNkpFZVVqcnNlUmxvQnVQNVRmYTAwSHFGV3lpc1JRM0sweEhBbFk0R0hjSE0xQkJXOGhWakg0S0tYOXRoYUhJcHpWOXhOTUFxN0pXVElra1puSWxvYnNrelJBV0o3QTY4ME1YU3F5bWI0SWh4UFB3JnNhaT1BTWZsLVlUMlZRRU1lY1pTX3lsbVp1NkZIaDZ4cXI4VG1yWjA4TlF4eVZSazAydGtfOXRCTkNWY2Nhc1NWMDFaTGF3d00wOG11MUJZS3ZpanRwQ245SzgwVk8tRWtSTjBOazFBOUp0T3lHUzk3dkdYV2lvWTNyajg4LVhLMWZkTkFlRFRHeUEybkgxSF9rbzI0NUYzXzJiMHhNdVIwN3RzTFFyNjRIVWRreGtCSWNYMGl2TkpzSGoyYVVxNzNQbmxpc1UwbVRKZE1Fd04wU3RzbE4tUTAwWFNYclJxSjlkTUJVZVpHNXJGNnhadGJpTE55UHNsWnp4YmRfdm5uakZSM2JzU2kwNWVSU2VqTVZMa2FKa2xpYWlTRlRlR1Z2Nm9VZklqTVlNR3ZJdERkVjVkMnRqWHJ2dVhLUHJrRjdVY01lSy1hcm5ERTV0OG9Pc3M2WnU4R18zVHQxX3lKY1kmc2lnPUNnMEFyS0pTelBEMEpQeFc2a3VxRUFFJmNpZD1DQVFTMGdFQUJhdWdmWWNKWVJDSDYxZVlycTU2VzhJNzFvaklzWDRLMWV6eHUtVjQ5b21nSTVTVUlHZThfWDYyZW11emZ3bHk0aUlZVXNDQk1RZUt5a25fVkg1UkJ1VnRnY0NQOXpPRldfNWZZLTQ5azB1eHhKQmdOemF1TF9MNHpyclVqMjdzNl96UHJJRTFfUW1uamg4UGpRYzllSDA2ajV4V3ZRa2F0UmR1MmlCTU1OeEdkZTVya211R2hDLXk3TXlfNTMxbThqeEVTTW1PRVBtZzNKSmwxV3p4RzZReXB2MXdVdW1vbk9jT0NkaFktZU5GVDRiTHIwQ0RSenB5cnA0ZFYtbDlQM05oZmJWS0xDek9LMlRjTjBGT044c1lBURIAGgAgASgAMAQ4ABoeChpDTHVRdEppcXRwUURGWXc4UkFnZHJYZ3ZWQRAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPz7wJXcEavvpMoz5kPIPrfG9oQWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgThAU_Qs4pyxZIlkoriwreOuqhBm1W7e8mCgYCiRNnD45lK7F1JX9LiqIBznfyOFvIBHMySiiDcmGJw7yuWOiN9-ohtdUMlanJEvI-AqER1zXbVNu7UVYTKBBz98dT7Ub2XW_lOXRzeLyp27rtfu-n4UyfAW-AaffIm0Tx23jStUxWJG9cKvefTuIsUqQOS9RoISt40dZMafndHyXhqS9tSVM3pQfsjxS2zvi4wHudndLUgw9NRxekQjCuBOt_Opj3j63rUgwDK1vIqsEKw_i2cIDaohtdD5IFYpaFoaFvoc0EWf8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPrms5iqtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOSXtJiqtpQDFYw8RAgdrXgvVPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADgqOZAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE&num=1&cid=CAQS0gEABaugfYcJYRCH61eYrq56W8I71ojIsX4K1ezxu-V49omgI5SUIGe8_X62emuzfwly4iIYUsCBMQeKykn_VH5RBuVtgcCP9zOFW_5fY-49k0uxxJBgNzauL_L4zrrUj27s6_zPrIE1_Qmnjh8PjQc9eH06j5xWvQkatRdu2iBMMNxGde5rkmuGhC-y7My_531m8jxESMmOEPmg3JJl1WzxG6Qypv1wUumonOcOCdhY-eNFT4bLr0CDRzpyrp4dV-l9P3NhfbVKLCzOK2TcN0FON8sYAQ&sig=AOD64_160Uu8ySvLs0mw_-oX3Y9qVfXSCA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPz7wJXcEavvpMoz5kPIPrfG9oQWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgThAU_Qs4pyxZIlkoriwreOuqhBm1W7e8mCgYCiRNnD45lK7F1JX9LiqIBznfyOFvIBHMySiiDcmGJw7yuWOiN9-ohtdUMlanJEvI-AqER1zXbVNu7UVYTKBBz98dT7Ub2XW_lOXRzeLyp27rtfu-n4UyfAW-AaffIm0Tx23jStUxWJG9cKvefTuIsUqQOS9RoISt40dZMafndHyXhqS9tSVM3pQfsjxS2zvi4wHudndLUgw9NRxekQjCuBOt_Opj3j63rUgwDK1vIqsEKw_i2cIDaohtdD5IFYpaFoaFvoc0EWf8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPrms5iqtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOSXtJiqtpQDFYw8RAgdrXgvVPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADgqOZAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE&num=1&cid=CAQS0gEABaugfYcJYRCH61eYrq56W8I71ojIsX4K1ezxu-V49omgI5SUIGe8_X62emuzfwly4iIYUsCBMQeKykn_VH5RBuVtgcCP9zOFW_5fY-49k0uxxJBgNzauL_L4zrrUj27s6_zPrIE1_Qmnjh8PjQc9eH06j5xWvQkatRdu2iBMMNxGde5rkmuGhC-y7My_531m8jxESMmOEPmg3JJl1WzxG6Qypv1wUumonOcOCdhY-eNFT4bLr0CDRzpyrp4dV-l9P3NhfbVKLCzOK2TcN0FON8sYAQ&sig=AOD64_160Uu8ySvLs0mw_-oX3Y9qVfXSCA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPz7wJXcEavvpMoz5kPIPrfG9oQWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgThAU_Qs4pyxZIlkoriwreOuqhBm1W7e8mCgYCiRNnD45lK7F1JX9LiqIBznfyOFvIBHMySiiDcmGJw7yuWOiN9-ohtdUMlanJEvI-AqER1zXbVNu7UVYTKBBz98dT7Ub2XW_lOXRzeLyp27rtfu-n4UyfAW-AaffIm0Tx23jStUxWJG9cKvefTuIsUqQOS9RoISt40dZMafndHyXhqS9tSVM3pQfsjxS2zvi4wHudndLUgw9NRxekQjCuBOt_Opj3j63rUgwDK1vIqsEKw_i2cIDaohtdD5IFYpaFoaFvoc0EWf8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPrms5iqtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOSXtJiqtpQDFYw8RAgdrXgvVPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADgqOZAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE&num=1&cid=CAQS0gEABaugfYcJYRCH61eYrq56W8I71ojIsX4K1ezxu-V49omgI5SUIGe8_X62emuzfwly4iIYUsCBMQeKykn_VH5RBuVtgcCP9zOFW_5fY-49k0uxxJBgNzauL_L4zrrUj27s6_zPrIE1_Qmnjh8PjQc9eH06j5xWvQkatRdu2iBMMNxGde5rkmuGhC-y7My_531m8jxESMmOEPmg3JJl1WzxG6Qypv1wUumonOcOCdhY-eNFT4bLr0CDRzpyrp4dV-l9P3NhfbVKLCzOK2TcN0FON8sYAQ&sig=AOD64_160Uu8ySvLs0mw_-oX3Y9qVfXSCA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPz7wJXcEavvpMoz5kPIPrfG9oQWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgThAU_Qs4pyxZIlkoriwreOuqhBm1W7e8mCgYCiRNnD45lK7F1JX9LiqIBznfyOFvIBHMySiiDcmGJw7yuWOiN9-ohtdUMlanJEvI-AqER1zXbVNu7UVYTKBBz98dT7Ub2XW_lOXRzeLyp27rtfu-n4UyfAW-AaffIm0Tx23jStUxWJG9cKvefTuIsUqQOS9RoISt40dZMafndHyXhqS9tSVM3pQfsjxS2zvi4wHudndLUgw9NRxekQjCuBOt_Opj3j63rUgwDK1vIqsEKw_i2cIDaohtdD5IFYpaFoaFvoc0EWf8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPrms5iqtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOSXtJiqtpQDFYw8RAgdrXgvVPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADgqOZAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE&num=1&cid=CAQS0gEABaugfYcJYRCH61eYrq56W8I71ojIsX4K1ezxu-V49omgI5SUIGe8_X62emuzfwly4iIYUsCBMQeKykn_VH5RBuVtgcCP9zOFW_5fY-49k0uxxJBgNzauL_L4zrrUj27s6_zPrIE1_Qmnjh8PjQc9eH06j5xWvQkatRdu2iBMMNxGde5rkmuGhC-y7My_531m8jxESMmOEPmg3JJl1WzxG6Qypv1wUumonOcOCdhY-eNFT4bLr0CDRzpyrp4dV-l9P3NhfbVKLCzOK2TcN0FON8sYAQ&sig=AOD64_160Uu8ySvLs0mw_-oX3Y9qVfXSCA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPz7wJXcEavvpMoz5kPIPrfG9oQWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgThAU_Qs4pyxZIlkoriwreOuqhBm1W7e8mCgYCiRNnD45lK7F1JX9LiqIBznfyOFvIBHMySiiDcmGJw7yuWOiN9-ohtdUMlanJEvI-AqER1zXbVNu7UVYTKBBz98dT7Ub2XW_lOXRzeLyp27rtfu-n4UyfAW-AaffIm0Tx23jStUxWJG9cKvefTuIsUqQOS9RoISt40dZMafndHyXhqS9tSVM3pQfsjxS2zvi4wHudndLUgw9NRxekQjCuBOt_Opj3j63rUgwDK1vIqsEKw_i2cIDaohtdD5IFYpaFoaFvoc0EWf8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPrms5iqtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOSXtJiqtpQDFYw8RAgdrXgvVPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADgqOZAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE&num=1&cid=CAQS0gEABaugfYcJYRCH61eYrq56W8I71ojIsX4K1ezxu-V49omgI5SUIGe8_X62emuzfwly4iIYUsCBMQeKykn_VH5RBuVtgcCP9zOFW_5fY-49k0uxxJBgNzauL_L4zrrUj27s6_zPrIE1_Qmnjh8PjQc9eH06j5xWvQkatRdu2iBMMNxGde5rkmuGhC-y7My_531m8jxESMmOEPmg3JJl1WzxG6Qypv1wUumonOcOCdhY-eNFT4bLr0CDRzpyrp4dV-l9P3NhfbVKLCzOK2TcN0FON8sYAQ&sig=AOD64_160Uu8ySvLs0mw_-oX3Y9qVfXSCA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPz7wJXcEavvpMoz5kPIPrfG9oQWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgThAU_Qs4pyxZIlkoriwreOuqhBm1W7e8mCgYCiRNnD45lK7F1JX9LiqIBznfyOFvIBHMySiiDcmGJw7yuWOiN9-ohtdUMlanJEvI-AqER1zXbVNu7UVYTKBBz98dT7Ub2XW_lOXRzeLyp27rtfu-n4UyfAW-AaffIm0Tx23jStUxWJG9cKvefTuIsUqQOS9RoISt40dZMafndHyXhqS9tSVM3pQfsjxS2zvi4wHudndLUgw9NRxekQjCuBOt_Opj3j63rUgwDK1vIqsEKw_i2cIDaohtdD5IFYpaFoaFvoc0EWf8AE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WPrms5iqtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCOSXtJiqtpQDFYw8RAgdrXgvVPANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADgqOZAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE&num=1&cid=CAQS0gEABaugfYcJYRCH61eYrq56W8I71ojIsX4K1ezxu-V49omgI5SUIGe8_X62emuzfwly4iIYUsCBMQeKykn_VH5RBuVtgcCP9zOFW_5fY-49k0uxxJBgNzauL_L4zrrUj27s6_zPrIE1_Qmnjh8PjQc9eH06j5xWvQkatRdu2iBMMNxGde5rkmuGhC-y7My_531m8jxESMmOEPmg3JJl1WzxG6Qypv1wUumonOcOCdhY-eNFT4bLr0CDRzpyrp4dV-l9P3NhfbVKLCzOK2TcN0FON8sYAQ&sig=AOD64_160Uu8ySvLs0mw_-oX3Y9qVfXSCA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIu5C0mKq2lAMVjDxECB2teC9UEAEYASAAEgKu6vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXvYa56ES3cxbswAND0LL5KZ2yxQNq3PH0CaIwDHKmv_ENQ25BIMUw6y38TqpjmO1bRVYC0cZFcXM0V0yKoAid6wohMEZlvSAYNjr2GMYhAxKM9UyaZwu0XnL0niRhANR40AniCzHEpqfHhdLscxxQrvOY7I11CefdzOiGgse5dypG818T0GbKb0vL8EP31Kj1SvLTU12VSSArIW7m9gdA9vZpwGou_j-QOssz6xaejkxwPzXhVaqLdiBSJLpo69KibRWFk76GZmXm-x6ivGTRjTd5eITMYklu6xAlPReABKdMJOJCylZQJ-KTvoGEXB9--arSxw8kRVdSzx_QiKgHKQbhTJohvthFTOIa384eaIGluQqD7gWREwnqlKytJbXcaBUDY8wX3B5ueWxsOFX8yx9gzcL8CEx-iUBnImwfJqKQMUoypvxpVJKwCKADxiBB6VkqsUYEsJgsxvjB9jsq79MvPQnIGnCYjlfaAeV0o770OcSilqeIbcJ05lCa9CY0c-c68R08X35SEWpCupP_t_tFK2Z6SytT_17bNpKPhWgaFdxCcwP3iQU_3C3ovf8CF_AlRDQrWp_8c2E8soSYHECLkBAfgyG0sJ9wpyijD8m_BAii3-cwQ-wTxnUHfr2iAu-XpA2mLjsA5nbXMEcw-twIU8OcwmiVDz_MnNf2BBXglstn3OslPFrGBiFoEK1KTgQ7Rgx0Tf6X_FKXhPJWCCJTlTHdY26YGRx-A0XBYGxw6j2AVqhneNCSetYWqXbdZIzDXdY70FxcNkz7jnA2SOplHacF0JpUoypbeUIAXFC4j7T6288Y5bpYG747LH1Mo9LlWFVChcI-8BDnFS8Ort42f8TOJoiDDayH3geBqvT1GrDGQNfWwGdNDT430G4C0mmyv3xvf3lK716gGu4lJC7Pio3B4H8-ohziVB1uuBeYVUFE7HnIRQAzEkJiWn_WECDIhE6n_LGm-fCmM_7X9A88Q34mtPx4X5HJBpomp1h9wJsdUYfRW4kahKH6E4LvKE6QbMR9bKK6nVdDyNFtZeDZlyUmRnPurDTZe0K43TyRfA76XO9nkZPXAKQ-q5DnvYIXVIYm7ftvcDWH3cssxxonD5EmYfILdid-6dySmBTiotyRBDKmk_ksqJ5E-E9lLobNovYSjgWiXrxsaL3pEGbbbf51bCUGBXARGdngc3yQ02Li9x-IDCPLuON14HjroyshLf-sIPcje2xQhXTDnh5Camh6U1Zp9AjuKr-EEnXbwXQkYck2-ahf1MCR3aDg65dx_mfYKG9LQhs-Z9TYm4u_3fQQBpOT8shLDXbsJzY031sTcNvWMIwrmsaraMCy09cH3CYssc2qFduPZUAgm4E3_nAw1kT_V-jD6RfxhnVBtKZ9yJOWD60vMiM8Woap4CNu1Ff9-E-25NMYnbDIFKCptMASBfB7-yxDy-roLtCTTgVd_0ijJyDDJ2jbkt9orBB14Eqrtyalhes7gyAmYa4RkRtUriz7SzESr0QBeTejE8ztclmqgVDaxlXhGdP1OwY-bsFEmcf-XrEEl5hF7dVSQKdxtRAbYJ3A3jsgner0wEXAk2AvQrvSs7hdpKxxBcyndT3D3nUx42M49HC8LFlOo_wCRaECVR0vpFhe18ivMsJJ3op7R2ld9h21OPHlsdbkjBrl90nyfQOxg4l7VCiKy16eVl71vNf6VHLeSM09K0uqKLj8fCoTPc6NwcT4E-n_xi63lgXysSZxMUiMSDgaAsvl4yv9_zoswhgEvdoLlzXR78pmiiic8YrwrkjVj9nTm2jpJu88OuUngjtcHl3X4Tj7JfqSGgdbVGYiZazsHpmtEJTy85EQhOZTWEWB41efH1w53VIP54YfGaJ80OcyKIimdFD3Ls3S0ZsWT3yB2s8D2h-IWX79gpTSsuMfcHhTs6INo1Yauq0HLyYaGD43-Arz3Gz128PoIK8NyA9RVUO4WYTiXa1QUJJ2SR02BVQ0hojgekxPpT2mkT8rUk0lE2Lr5nnYmshcFPun6bMzmCBVKrskPVfv55DWyIzX64459VWhGDx9p2xchZjs0kmb-KNLj4gR7TmqjhNd8fhAAXcm-WBxQn-Jty6bnsn2FRMrB1uDKF2TuL7Iy-gFnzjgZE3VhV7IZlcpyOFOB1mHTSNhen0pcPe2jv9_gA9Gd3TOnYggmCxZqgbUa3FCU7rP7cqCOoWBMl2WUoFSduXqMJY_zUKfxdwuSWtSnsmgZf_Qear1qrczeCTG51pzfMT_gwEE03Utfe8wHKp43rfT4OH6eIy1-9A4AFedF5pLCNO9MqePZD5_uu83LJWfIYFlu3hjg3tN1Ra5yxQBtwhIoliG-O5tdTrM2DctM-vPTgYjXGyOs-fY2-gP5aQ5N5ZBbJQK06I7_lKQKFdFLzO434vA_TLs&opi=122715837) **ptp4l** is an implementation of the Precision Time Protocol (PTP) according to IEEE standard 1588 for Linux. It implements Boundary Clock (BC) and Ordinary Clock (OC).

## Options

**-A**
: Select the delay mechanism automatically. Start with E2E and switch to P2P when a peer delay request is received.

**-E**
: Select the delay request-response (E2E) mechanism. This is the default mechanism.

**-P**
: Select the peer delay (P2P) mechanism.

**-2**
: Select the IEEE 802.3 network transport.

**-4**
: Select the UDP IPv4 network transport. This is the default transport.

**-6**
: Select the UDP IPv6 network transport.

**-H**
: Select the hardware time stamping. All ports specified by the **-i** option and in the configuration file must be attached to the same PTP hardware clock (PHC). This is the default time stamping.

**-S**
: Select the software time stamping.

**-L**
: Select the legacy hardware time stamping.

**-f** *config*
: Read configuration from the specified file. No configuration file is read by default.

**-p** *phc-device*
: With hardware time stamping, force which PHC device (e.g. /dev/ptp0) should be used.

**-s**
: Enable the slaveOnly mode.

**-l** *print-level*
: Set the maximum syslog level of messages which should be printed or sent to the system logger. The default is 6 (LOG_INFO).

**-q**
: Don't send messages to the system logger.

**-v**
: Print messages to the standard output.

**-i** *interface*
: Specify a PTP port, it may be used multiple times. At least one port must be specified by this option or in the configuration file.

**-h**
: Display a help message.

## Configuration File

The configuration file is divided into sections. Each section starts with a line containing its name enclosed in brackets and it follows with settings. Each setting is placed on a separate line, it contains the name of the option and the value separated by whitespace characters. Empty lines and lines starting with # are ignored.

The global section (indicated as **[global]** ) sets the program options, clock options and default port options. Other sections are port specific sections and they override the default port options. The name of the section is the name of the configured port (e.g. **[eth0]** ). Ports specified in the configuration file don't need to be specified by the **-i** option. An empty port section can be used to replace the command line option.

## Port Options

**logAnnounceInterval**
: The mean time interval between Announce messages. A shorter interval makes ptp4l react faster to the changes in the master-slave hierarchy. The interval should be the same in the whole domain. It's specified as a power of two in seconds. The default is 1 (2 seconds).

**logSyncInterval**
: The mean time interval between Sync messages. A shorter interval may improve accuracy of the local clock. It's specified as a power of two in seconds. The default is 0 (1 second).

**logMinDelayReqInterval**
: The minimum permitted mean time interval between Delay_Req messages. A shorter interval makes ptp4l react faster to the changes in the path delay. It's specified as a power of two in seconds. The default is 0 (1 second).

**logMinPdelayReqInterval**
: The minimum permitted mean time interval between Pdelay_Req messages. It's specified as a power of two in seconds. The default is 0 (1 second).

**announceReceiptTimeout**
: The number of missed Announce messages before the last Announce messages expires. The default is 3.

**transportSpecific**
: The transport specific field. Must be in the range 0 to 255. The default is 0.

**path_trace_enabled**
: Enable the mechanism used to trace the route of the Announce messages. The default is 0 (disabled).

**follow_up_info**
: Include the 802.1AS data in the Follow_Up messages if enabled. The default is 0 (disabled).

**delay_mechanism**
: Select the delay mechanism. Possible values are E2E, P2P and Auto. The default is E2E.

**network_transport**
: Select the network transport. Possible values are UDPv4, UDPv6 and L2. The default is UDPv4.

## Program and Clock Options

**twoStepFlag**
: The local clock is a two-step clock if enabled. One-step clocks are not supported yet. The default is 1 (enabled).

**slaveOnly**
: The local clock is a slave-only clock if enabled. The default is 0 (disabled).

**priority1**
: The priority1 attribute of the local clock. It is used in the best master selection algorithm, lower values take precedence. Must be in the range 0 to 255. The default is 128.

**priority2**
: The priority2 attribute of the local clock. It is used in the best master selection algorithm, lower values take precedence. Must be in the range 0 to 255. The default is 128.

**clockClass**
: The clockClass attribute of the local clock. It denotes the traceability of the time distributed by the grandmaster clock. The default is 248.

**clockAccuracy**
: The clockAccuracy attribute of the local clock. It is used in the best master selection algorithm. The default is 0xFE.

**offsetScaledLogVariance**
: The offsetScaledLogVariance attribute of the local clock. It characterizes the stability of the clock. The default is 0xFFFF.

**domainNumber**
: The domain attribute of the local clock. The default is 0.

**free_running**
: Don't adjust the local clock if enabled. The default is 0 (disabled).

**freq_est_interval**
: The time interval over which is estimated the ratio of the local and peer clock frequencies. It is specified as a power of two in seconds. The default is 1 (2 seconds).

**assume_two_step**
: Treat one-step responses as two-step if enabled. It is used to work around buggy 802.1AS switches. The default is 0 (disabled).

**tx_timestamp_retries**
: The number of retries to fetch the tx time stamp from the kernel when a message is sent. The default is 100.

**clock_servo**
: The servo which is used to synchronize the local clock. Currently only one servo is implemented, a PI controller. The default is pi.

**pi_proportional_const**
: The proportional constant of the PI controller. When set to 0.0, the value will be selected from 0.7 and 0.1 for the hardware and software time stamping respectively. The default is 0.0.

**pi_integral_const**
: The integral constant of the PI controller. When set to 0.0, the value will be selected from 0.3 and 0.001 for the hardware and software time stamping respectively. The default is 0.0.

**pi_offset_const**
: The maximum offset the PI controller will correct by changing the clock frequency instead of stepping the clock. When set to 0.0, the controller will never step the clock. The default is 0.0.

**ptp_dst_mac**
: The MAC address where should be PTP messages sent. Relevant only with L2 transport. The default is 01:1B:19:00:00:00.

**p2p_dst_mac**
: The MAC address where should be peer delay messages the PTP peer. Relevant only with L2 transport. The default is 01:80:C2:00:00:0E.

**logging_level**
: The maximum logging level of messages which should be printed. The default is 6 (LOG_INFO).

**verbose**
: Print messages to the standard output if enabled. The default is 0 (disabled).

**use_syslog**
: Print messages to the system log if enabled. The default is 1 (enabled).

**time_stamping**
: The time stamping method. The allowed values are hardware, software and legacy. The default is hardware.

## See Also

***[pmc](https://linux.die.net/man/8/pmc)** (8)* , ***[phc2sys](https://linux.die.net/man/8/phc2sys)** (8)*

## Referenced By

**[hwstamp_ctl](https://linux.die.net/man/8/hwstamp_ctl)** (8)
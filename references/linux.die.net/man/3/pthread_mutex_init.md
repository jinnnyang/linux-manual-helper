---
title: "pthread_mutex_init(3): destroy/initialize mutex - Linux man page"
source: "https://linux.die.net/man/3/pthread_mutex_init"
---

# pthread_mutex_init(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

pthread_mutex_destroy, pthread_mutex_init - destroy and initialize a mutex

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPU2pwWVhtdFpRREZlOUxMUVFkU3BnTGl3GAEiJAjsEBDDnQEYxp49IIWJqQQoAjACOAFdmpkZPuoBBghfGBQgFCiWtP71-_____8BMJa0_vUDOAFAAUgAUAES8RAK4hBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1N0ZpeXZablJmeXNLSkI0aVI2bkY0NllXemdNZWVxRTR0NTJZaGFsa0xnMDR0SDZyMEJfSXV0N2FyQzJWVUR5QUxvV0xzeHN4RHhXSzloajBYWjZnMjhIX2pvUnNENDZFb21sWmgwc1Vya1VNdGJ3MXViVVJKUDRIZXJ6QVRaUXVKMkQtSXc3VDM3eXdjVS1LLXJDVjhLcUNwVzJfWkJtMkxMdFh0amRSYnVybHhqRU5ycDVWYV92M2p4RWs0MUtoRGhaUEVweldocjRVV1BQT2VMak5uOWpMUGNaMHZuQy02bEVaWFBHR25Yc2l1SzJYMkJwWmV5U190MTloWkhXNENqZnBreU5iemQ0blZCeFk4Z012N1ZkQjUtbTJWWVBnZUtOSThBSU1JQWxVeThGN2VRY2ZoUkdyOEtCS3ZhTFB4akUwUFdjWHNfbGlLS21Rc25uekVVQWtNbzFQenRDM01oRk5Ba3UyM3EzWG1PQUdTcUN1R3pWWG1RWWo3UDA1MDJiSC1wZVFQOFFGQ0FURTJzOWNBV0FFS1E5TzFaT1RsMnA3OXo3WjRHNDFMU1hTYndOcmdock5WYS1ZM2lCUkdCT2labFJMZUdtb2ZIbkVUUy1YOG05T0pFZDBRc3VyMUdxYS1rUDRwY1FsRGRuN2ZDN0hUQ0o2N08xak96NGRqeGtYZm85N3ZEU09tWldVMm0wU0tNeDZSSjFwdlFqSE5HVzN6LUJvdWNONGZOeDdYV1VHRjI4ZFhRYmtqYm9IYWdVN1FEVWFNNUZZa2NIRjdYTzVOSTBtZXl5MWdJWXhmemx4TWtaQ2JBYzZQLTF2SjQ3dnBWQkI1c241a09VdXd5R3U2QXZxZFljRXE0SFE1SDU3UGowc2tPNGYxZFRKWnRXNVc4dVplVEpmOTRZNTE3UGlWSUd2SUNRU1kyenNsZldqNFRrNWN6bVRKYmhmSWJVOXdfOW92NDA3TFM4UEtEcUZIZmZ4V3RJeWlvTWFJU3llbUJrcnFVZ0hJNXFkUlRsOGlJVWMxWDZJOFRPdHlFTjA2VldxSk9oMmJlUWFTaEdtQ290d0FyZ0VfV2VTNVkzVmlSLTE3VzEwUUY5NHFoWTRHSWNraUxwTkNmX1c5N0lwdUpRWmJwMTE0eDVYaTVnaUdKTGlVdndfNmxvcVVzcEdlLXNLUkZGcTVpT1llU2ZabXB5eTFmeXd2VFFzanJQSmprWUdXaEdBaWVIdUNpZFluVWcxc3BGRWpKd2xwLTJZeFF6ZnpTT1BFSjZrWm9nQ3hNdEJCUWZNZ1ZzOXA5QmppaTRZdTVvSW9pdllLRzRhWDQ5R0JfcnFDblhrUWZYYnZNUHJDZ3ZIZHB0a2JEdUhJOXBFTWJsSjJWcUdIcFNpSVo2M2lqT1o3ZUhYOTFkcVNKckFob2ZqbzJFQWFqdHAtMDZWQ3RLaFM2Y1BXc0ZMRGI2UHJkZzFmLWZNSXFWekJBZG5fTmNZTnNxWUUxRWpvX0lJek1XTEdhLTRhbi1WTFlDWWtCQ2Q0cndQMW11dU5Nc1A2MkVTd01VeEx4QkFjcDlYaVd2TjlEMG1aZnRLeVB5V1FoTUs4OUNYdUdJZ0tXZjdkajVPYWpvaUtWNlVnZElEWG5tTXlsS0NaNjRSS01sd2dkSGcya3l2VHNvU2hIOUQ4aFlrWmxKUEhKeDY1SzRSaFVSQkZuejRzTlJFeFdzOUZXOWR3SG9pNzVCTTJaSEFUbENaNm1BQjcwdUVBWUJuTkxQakRjM2pvY29yZDRNcHpJNERWengzUE1uRkxvcmU2QjVwRUNTUXVBaERMZVQyUnBkSWtHb2FTRWJsNnZwV1FGSHYzRzJYdklrVWZLUUFjOVEmc2FpPUFNZmwtWVIwaFllTnNuaHFDSHRKMzFZRGRvTTlmTWxKSE1xT0RqNnZEYV9LVzFlc3BuM2RnUTFseHh2Q3lNZ1VwekpJd19sY0lnclMyZENISExONTlLZmF5bGt2bGc3SEhKemk5bzUxZXFYdnVRU0NxR0lFZTRzWFZpR1E3MmF5VjRVNnlnZUtQSG1tSElTcW1mT3g2TFltd1dIVl94X1VRQk0wMThBa0Y4b19kWEhsQy0xY2ZreDJHaHBpSHZGamo1LUkxcjVwbGQ4RU9XYS1TVmg4bVJ1ZUNFNjI5dUozTlhoNDF4ZW1FdlBqWV9OVEk3aWV3WVRLenc4aGljUjJHTi1tXzN3TEZOZFRCU09aZ1hxWkc2TXRNSWtld1cxaDhhU3VhX08wMG1tNUtnZEZXQVdXNDFOc19NbXNRcmhIY2ZMNHFBdllkSnI1anp5MndOU3htRUtPWTlNTFM3dyZzaWc9Q2cwQXJLSlN6STZUb25SU1NoalZFQUUmY2lkPUNBUVMwZ0VBQmF1Z2Zhdk9Mdi1NcFRtZG1OMFdIR0s3WEpNZXNNRnFfRk52RU84TlVLeENydnVpZGt6MTQ2allpRmVoQ1F5Q0VQY1ZZS0ZmUnBFTFRDZnlMbFI5OVFCR0hKcUdfc0hlZnpVRzY1eXdFQjJmcjJKSEItTER1eEpYbkhoNDdWaFkyTlVNSlIyVWw4X2djNmY3Z0lWYkhTZHUxQU5ndXVzNWpjUE55MWdRUngzV05IcVlQbEJwbm1QbTM1STJJV2V0RXYyTnNSLUVOYVZrRXJEM2xDU0Uzb2RaR25PSW1XTWhiOU1rYlVMdGxDbG5jazQyNEZaNWpzWFVsdWp5Zk9BNjdJOGhGSmpaOWVKTGphMU9JNUpvY3pBWUFREgAaACABKAAwBDgAGh4KGkNPU2pwWVhtdFpRREZlOUxMUVFkU3BnTGl3EAU" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4eYvsC8EauSLCO-XtdEPyrCu2Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ250IGQBaABnPyY1kLIAQmpArdUSaU4woM-qAMByAPLBKoE5AFP0Pk5t7oe0xhG6oruT7jkAYBJN9F4wTKWG8K8vPOLjiECV57npNgfXfsqHlkasf5-z1gBPePzoQVTgsM0Cv6vKhzkxPUepXVye96us64l7oBT5fitJtwx_f7aAIMzfYj4XA3oYRiVVA_svx007kLatg503HcUsI-Krockv8hpgTaYrH2zBAQCzXl-f9vByAEupEotNnAo6TQ39CFCbMyBzwAyoHva9axXebiJ97dnJJsDkQ1UAth_JYazYadTp2VpSeV0CJ8LF83zMp5hK8a0myzYRYoWE0RTnuOeA2poGxa4JPXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj6qqGF5rWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiaqqWF5rWUAxXvSy0EHUqYC4vwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE&num=1&cid=CAQS0gEABaugfavOLv-MpTmdmN0WHGK7XJMesMFq_FNvEO8NUKxCrvuidkz146jYiFehCQyCEPcVYKFfRpELTCfyLlR99QBGHJqG_sHefzUG65ywEB2fr2JHB-LDuxJXnHh47VhY2NUMJR2Ul8_gc6f7gIVbHSdu1ANguus5jcPNy1gQRx3WNHqYPlBpnmPm35I2IWetEv2NsR-ENaVkErD3lCSE3odZGnOImWMhb9MkbULtlClnck424FZ5jsXUlujyfOA67I8hFJjZ9eJLja1OI5JoczAYAQ&sig=AOD64_2Dy39PTTVY8MNehP4NWPf1CrXy7g&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4eYvsC8EauSLCO-XtdEPyrCu2Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ250IGQBaABnPyY1kLIAQmpArdUSaU4woM-qAMByAPLBKoE5AFP0Pk5t7oe0xhG6oruT7jkAYBJN9F4wTKWG8K8vPOLjiECV57npNgfXfsqHlkasf5-z1gBPePzoQVTgsM0Cv6vKhzkxPUepXVye96us64l7oBT5fitJtwx_f7aAIMzfYj4XA3oYRiVVA_svx007kLatg503HcUsI-Krockv8hpgTaYrH2zBAQCzXl-f9vByAEupEotNnAo6TQ39CFCbMyBzwAyoHva9axXebiJ97dnJJsDkQ1UAth_JYazYadTp2VpSeV0CJ8LF83zMp5hK8a0myzYRYoWE0RTnuOeA2poGxa4JPXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj6qqGF5rWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiaqqWF5rWUAxXvSy0EHUqYC4vwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE&num=1&cid=CAQS0gEABaugfavOLv-MpTmdmN0WHGK7XJMesMFq_FNvEO8NUKxCrvuidkz146jYiFehCQyCEPcVYKFfRpELTCfyLlR99QBGHJqG_sHefzUG65ywEB2fr2JHB-LDuxJXnHh47VhY2NUMJR2Ul8_gc6f7gIVbHSdu1ANguus5jcPNy1gQRx3WNHqYPlBpnmPm35I2IWetEv2NsR-ENaVkErD3lCSE3odZGnOImWMhb9MkbULtlClnck424FZ5jsXUlujyfOA67I8hFJjZ9eJLja1OI5JoczAYAQ&sig=AOD64_2Dy39PTTVY8MNehP4NWPf1CrXy7g&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4eYvsC8EauSLCO-XtdEPyrCu2Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ250IGQBaABnPyY1kLIAQmpArdUSaU4woM-qAMByAPLBKoE5AFP0Pk5t7oe0xhG6oruT7jkAYBJN9F4wTKWG8K8vPOLjiECV57npNgfXfsqHlkasf5-z1gBPePzoQVTgsM0Cv6vKhzkxPUepXVye96us64l7oBT5fitJtwx_f7aAIMzfYj4XA3oYRiVVA_svx007kLatg503HcUsI-Krockv8hpgTaYrH2zBAQCzXl-f9vByAEupEotNnAo6TQ39CFCbMyBzwAyoHva9axXebiJ97dnJJsDkQ1UAth_JYazYadTp2VpSeV0CJ8LF83zMp5hK8a0myzYRYoWE0RTnuOeA2poGxa4JPXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj6qqGF5rWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiaqqWF5rWUAxXvSy0EHUqYC4vwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE&num=1&cid=CAQS0gEABaugfavOLv-MpTmdmN0WHGK7XJMesMFq_FNvEO8NUKxCrvuidkz146jYiFehCQyCEPcVYKFfRpELTCfyLlR99QBGHJqG_sHefzUG65ywEB2fr2JHB-LDuxJXnHh47VhY2NUMJR2Ul8_gc6f7gIVbHSdu1ANguus5jcPNy1gQRx3WNHqYPlBpnmPm35I2IWetEv2NsR-ENaVkErD3lCSE3odZGnOImWMhb9MkbULtlClnck424FZ5jsXUlujyfOA67I8hFJjZ9eJLja1OI5JoczAYAQ&sig=AOD64_2Dy39PTTVY8MNehP4NWPf1CrXy7g&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4eYvsC8EauSLCO-XtdEPyrCu2Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ250IGQBaABnPyY1kLIAQmpArdUSaU4woM-qAMByAPLBKoE5AFP0Pk5t7oe0xhG6oruT7jkAYBJN9F4wTKWG8K8vPOLjiECV57npNgfXfsqHlkasf5-z1gBPePzoQVTgsM0Cv6vKhzkxPUepXVye96us64l7oBT5fitJtwx_f7aAIMzfYj4XA3oYRiVVA_svx007kLatg503HcUsI-Krockv8hpgTaYrH2zBAQCzXl-f9vByAEupEotNnAo6TQ39CFCbMyBzwAyoHva9axXebiJ97dnJJsDkQ1UAth_JYazYadTp2VpSeV0CJ8LF83zMp5hK8a0myzYRYoWE0RTnuOeA2poGxa4JPXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj6qqGF5rWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiaqqWF5rWUAxXvSy0EHUqYC4vwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE&num=1&cid=CAQS0gEABaugfavOLv-MpTmdmN0WHGK7XJMesMFq_FNvEO8NUKxCrvuidkz146jYiFehCQyCEPcVYKFfRpELTCfyLlR99QBGHJqG_sHefzUG65ywEB2fr2JHB-LDuxJXnHh47VhY2NUMJR2Ul8_gc6f7gIVbHSdu1ANguus5jcPNy1gQRx3WNHqYPlBpnmPm35I2IWetEv2NsR-ENaVkErD3lCSE3odZGnOImWMhb9MkbULtlClnck424FZ5jsXUlujyfOA67I8hFJjZ9eJLja1OI5JoczAYAQ&sig=AOD64_2Dy39PTTVY8MNehP4NWPf1CrXy7g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4eYvsC8EauSLCO-XtdEPyrCu2Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ250IGQBaABnPyY1kLIAQmpArdUSaU4woM-qAMByAPLBKoE5AFP0Pk5t7oe0xhG6oruT7jkAYBJN9F4wTKWG8K8vPOLjiECV57npNgfXfsqHlkasf5-z1gBPePzoQVTgsM0Cv6vKhzkxPUepXVye96us64l7oBT5fitJtwx_f7aAIMzfYj4XA3oYRiVVA_svx007kLatg503HcUsI-Krockv8hpgTaYrH2zBAQCzXl-f9vByAEupEotNnAo6TQ39CFCbMyBzwAyoHva9axXebiJ97dnJJsDkQ1UAth_JYazYadTp2VpSeV0CJ8LF83zMp5hK8a0myzYRYoWE0RTnuOeA2poGxa4JPXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj6qqGF5rWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiaqqWF5rWUAxXvSy0EHUqYC4vwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE&num=1&cid=CAQS0gEABaugfavOLv-MpTmdmN0WHGK7XJMesMFq_FNvEO8NUKxCrvuidkz146jYiFehCQyCEPcVYKFfRpELTCfyLlR99QBGHJqG_sHefzUG65ywEB2fr2JHB-LDuxJXnHh47VhY2NUMJR2Ul8_gc6f7gIVbHSdu1ANguus5jcPNy1gQRx3WNHqYPlBpnmPm35I2IWetEv2NsR-ENaVkErD3lCSE3odZGnOImWMhb9MkbULtlClnck424FZ5jsXUlujyfOA67I8hFJjZ9eJLja1OI5JoczAYAQ&sig=AOD64_2Dy39PTTVY8MNehP4NWPf1CrXy7g&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4eYvsC8EauSLCO-XtdEPyrCu2Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ250IGQBaABnPyY1kLIAQmpArdUSaU4woM-qAMByAPLBKoE5AFP0Pk5t7oe0xhG6oruT7jkAYBJN9F4wTKWG8K8vPOLjiECV57npNgfXfsqHlkasf5-z1gBPePzoQVTgsM0Cv6vKhzkxPUepXVye96us64l7oBT5fitJtwx_f7aAIMzfYj4XA3oYRiVVA_svx007kLatg503HcUsI-Krockv8hpgTaYrH2zBAQCzXl-f9vByAEupEotNnAo6TQ39CFCbMyBzwAyoHva9axXebiJ97dnJJsDkQ1UAth_JYazYadTp2VpSeV0CJ8LF83zMp5hK8a0myzYRYoWE0RTnuOeA2poGxa4JPXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj6qqGF5rWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiaqqWF5rWUAxXvSy0EHUqYC4vwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE&num=1&cid=CAQS0gEABaugfavOLv-MpTmdmN0WHGK7XJMesMFq_FNvEO8NUKxCrvuidkz146jYiFehCQyCEPcVYKFfRpELTCfyLlR99QBGHJqG_sHefzUG65ywEB2fr2JHB-LDuxJXnHh47VhY2NUMJR2Ul8_gc6f7gIVbHSdu1ANguus5jcPNy1gQRx3WNHqYPlBpnmPm35I2IWetEv2NsR-ENaVkErD3lCSE3odZGnOImWMhb9MkbULtlClnck424FZ5jsXUlujyfOA67I8hFJjZ9eJLja1OI5JoczAYAQ&sig=AOD64_2Dy39PTTVY8MNehP4NWPf1CrXy7g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4eYvsC8EauSLCO-XtdEPyrCu2Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ250IGQBaABnPyY1kLIAQmpArdUSaU4woM-qAMByAPLBKoE5AFP0Pk5t7oe0xhG6oruT7jkAYBJN9F4wTKWG8K8vPOLjiECV57npNgfXfsqHlkasf5-z1gBPePzoQVTgsM0Cv6vKhzkxPUepXVye96us64l7oBT5fitJtwx_f7aAIMzfYj4XA3oYRiVVA_svx007kLatg503HcUsI-Krockv8hpgTaYrH2zBAQCzXl-f9vByAEupEotNnAo6TQ39CFCbMyBzwAyoHva9axXebiJ97dnJJsDkQ1UAth_JYazYadTp2VpSeV0CJ8LF83zMp5hK8a0myzYRYoWE0RTnuOeA2poGxa4JPXABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj6qqGF5rWUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwiaqqWF5rWUAxXvSy0EHUqYC4vwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE&num=1&cid=CAQS0gEABaugfavOLv-MpTmdmN0WHGK7XJMesMFq_FNvEO8NUKxCrvuidkz146jYiFehCQyCEPcVYKFfRpELTCfyLlR99QBGHJqG_sHefzUG65ywEB2fr2JHB-LDuxJXnHh47VhY2NUMJR2Ul8_gc6f7gIVbHSdu1ANguus5jcPNy1gQRx3WNHqYPlBpnmPm35I2IWetEv2NsR-ENaVkErD3lCSE3odZGnOImWMhb9MkbULtlClnck424FZ5jsXUlujyfOA67I8hFJjZ9eJLja1OI5JoczAYAQ&sig=AOD64_2Dy39PTTVY8MNehP4NWPf1CrXy7g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KOlhea1lAMV70stBB1KmAuLEAEYASAAEgJdbPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUd59arLXzSuvKNwCnFRXA0bhIkko612YIPvu0UDPPV7bfdA5ohuUSTGA2OqtbPQLv9V7mRKjWaLj6AFGDZIhpJnuDyYfKrK9YOdAPvqfjnaiZ_VL_AiDJGyST1ZvI32PQtJi6ORXISNsOLli_eNsdjTB6eB5ZbZfop8wbxdZK41_RLACasxxMMsui6wTwbWFjpo4i5OY1QeKhsV3vsDELHTS59ia1YhgdfgYi1XM7OJjnI8U2zxtSxrs0QZoMTYHaZvxOfPw8XEEEcQCzNZv1V7kTNmXG3NplOL43HZsoA30ltq5htGSeQRgSMdJIQeZY6pyU0HnYFn3piD5G8oDuOqsXlIYch9u4Ficgp-UEXH-udyK1xcq3SP6Dh_Llli9psrlbJtrcDL2MpArB4LN9X6ne61n25bkD92oOuUmvy4pN0pSy6z-unD9Go9vHgwyVwfbmafRYXVLHDwSTOyWGOzPqVjS40pd8YP9uY1--UNFxalR3xoV5XZvV5petkL8rwEfwjujcaFb66UbQ_uES2L3MVAv4moSJ9P3UPChUEjY-AppXGmtXapnCtw54y-zBGFeobRsV_cNTjEzAAYKGP1ce7ofPrlYe3v_jbtqLGGlGo1y5C9JiWwuxQhvT0DzA9pPSWecypiWpoK9esEcWVpoRvVYaGWlaZJqN3BN1PEsoMU-Y-s5u8-HwT6x7rgUmHxXYn047MLwHAHnMOy_4vOaUBGI65Y-4kbuAZEJ_iP_b6c0Jj7Qe4EG8ah6pOFhsPvPvXGxEZZ6OPrqEI6i8ZLI2jvXTeLDcXCqbnDOxyOCj93BMugCqL9DTP8rg0WQAhVhpYadxnbJ2rY6UI_jnnlkHr0Fk-cCJEFvO222RIVaJM1oRvr0X-eNyx4P4cu6n1ZmoH_fP6fWG-u1ksr201NJakluyoHDAntX4wNbeQNw-GwExQvTtDNZFmHtYEQfPOeFphvUxnk7UHg-QIUmfL3880SBYFKcgMyWAchUHunaVmw76_KFaYXgR_sRiQX6HAUir5s5gE-l2tqvaQREyGvlwlPX107qUt5q31JDgekiIDKkcC-zRRUR3GVLOVIxkx9ytT9Mr6md9Mdlie_FZt806leBe1oQOkX8r49j1EfXSado6vNKBp__TU4yYd8Cr1YdLnhC3tTWDUjiKnhMjHQXBBNeUj_ZRURFO2ZjWXvHqDgTpKVf-u3DXLRnz-YWl14_bUE9Ml6NWSfdRt3P5NCklOIxSNmQ_37Iway2mDTvbVivVDnn9TtOL2PdiyaHhoV7sKvjp_GAIjOfU2ykrgw4d1gcO1rvJjJ9S4o-aty6AKLm0sK7jI-sJPgtEKF3vKXUC6WQswBLOzbNO1huYeRccRzl2Z5jIMkeea5hEyxuJQ8u-XwVaroUIcNnxCuIO4N9v9cZQ9IPPwPam03mujppXGEuQsd86mF9cLuzO7WNwg9KE8t-j-XggiIMZ0V9rYQmI2BkxsnGa2MlQSt6_SCe1qck_wpEOrWncMfO636YUB2zvdqIfB47jM8fdwxaZEddY6d_VGx__HOQJL2z5SDfPgd3loDajTNWENyptf59tamafum6aH45DDTPTMMSIaVASNjS96IaQdrzkUblbJdY8HLfbDcZb4mqcczZfbr2aU__9U0wlqeA1QeGEaPcatTu0vbQ4LwMu3b2pmTf8EuB4QN9D2cg6hbHeO2HJMKDbtZqj33scLBW65zEGU3ED1zd8kZSWVlmfra_9oDATDK75rdC97lcujXowvHaqA5edTrZ8ZZmMnOip_bM5_-AcRLHSO-5pJhbaeIcO56gpxHr50krD3tz7_NEzGpF-LqnFnYhGIiTJ4bMFs6KiarutBz9M5kGExiN4acCKO0Bts9F_iD_I8IbVRCOtis-YLlbHeZ1F6dMklW2032WWmYsW_d8BK38uxVvyw3iIeaHOlJfDUNLkTBqqtunWG9DQEXerwMtcK9WGxLn3gsY27enNzCSie3-Wci_DYj69b2ZPhqyo1yiiUzQFYXXBOg53yZZXq_MrTsxfVBaIsJpmSjHTOT1hIB96QInH4Nko_V6cuR9dx2qPKy_pdzXLS2NDfLPy8EvRbDmFyRIrDmIt7yvjVNL0WpXiKPyKLloswX-N2zinoGkp8Dv-A6yAJn2kaj7NFqURsW7DL1hv7LHNZV9iHcMwBDv1zjwAGz9JMjK6WJUh-Mq9wd1KKlgI7UohMgAONbYTLfRhBP4_qXWv6F8wmUG_k7xhaxqLBij5RCFCHVdLyMiAjFFj9zS4p7k3bbWmQHx4SpjZfhjeqBB2yX3oTsWm03qO4ZxdZr8g5Ios9nJPQPJq_-jm-CBUZkzMTb9BTZY5X4JUd8ueYj-tv4V73F60P0ej3oZM2dNNKcZb_EITLEPom4rCI2h0KO-DYeNNhmPPZvFEe-Y5m0XIW-QI&opi=122715837)

**#include <[pthread.h](https://linux.die.net/include/pthread.h)>  
**

int pthread_mutex_destroy(pthread_mutex_t * *mutex* **);  
** int pthread_mutex_init(pthread_mutex_t *restrict *mutex* **,  
** const pthread_mutexattr_t *restrict *attr* **);  
** pthread_mutex_t *mutex* **= PTHREAD_MUTEX_INITIALIZER;  
**

## Description

The *pthread_mutex_destroy* () function shall destroy the mutex object referenced by *mutex* ; the mutex object becomes, in effect, uninitialized. An implementation may cause *pthread_mutex_destroy* () to set the object referenced by *mutex* to an invalid value. A destroyed mutex object can be reinitialized using *pthread_mutex_init* (); the results of otherwise referencing the object after it has been destroyed are undefined.

It shall be safe to destroy an initialized mutex that is unlocked. Attempting to destroy a locked mutex results in undefined behavior.

The *pthread_mutex_init* () function shall initialize the mutex referenced by *mutex* with attributes specified by *attr* . If *attr* is NULL, the default mutex attributes are used; the effect shall be the same as passing the address of a default mutex attributes object. Upon successful initialization, the state of the mutex becomes initialized and unlocked.

Only *mutex* itself may be used for performing synchronization. The result of referring to copies of *mutex* in calls to *pthread_mutex_lock* (), *pthread_mutex_trylock* (), *pthread_mutex_unlock* (), and *pthread_mutex_destroy* () is undefined.

Attempting to initialize an already initialized mutex results in undefined behavior.

In cases where default mutex attributes are appropriate, the macro PTHREAD_MUTEX_INITIALIZER can be used to initialize mutexes that are statically allocated. The effect shall be equivalent to dynamic initialization by a call to *pthread_mutex_init* () with parameter *attr* specified as NULL, except that no error checks are performed.

## Return Value

If successful, the *pthread_mutex_destroy* () and *pthread_mutex_init* () functions shall return zero; otherwise, an error number shall be returned to indicate the error.

The [EBUSY] and [EINVAL] error checks, if implemented, act as if they were performed immediately at the beginning of processing for the function and shall cause an error return prior to modifying the state of the mutex specified by *mutex* .

## Errors

The *pthread_mutex_destroy* () function may fail if:

**EBUSY**
: The implementation has detected an attempt to destroy the object referenced by *mutex* while it is locked or referenced (for example, while being used in a *pthread_cond_timedwait* () or *pthread_cond_wait* ()) by another thread.

**EINVAL**
: The value specified by *mutex* is invalid.

The *pthread_mutex_init* () function shall fail if:

**EAGAIN**
: The system lacked the necessary resources (other than memory) to initialize another mutex.

**ENOMEM**
: Insufficient memory exists to initialize the mutex.

**EPERM**
: The caller does not have the privilege to perform the operation.

The *pthread_mutex_init* () function may fail if:

**EBUSY**
: The implementation has detected an attempt to reinitialize the object referenced by *mutex* , a previously initialized, but not yet destroyed, mutex.

**EINVAL**
: The value specified by *attr* is invalid.

These functions shall not return an error code of [EINTR].

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

### Alternate Implementations Possible

This volume of IEEE Std 1003.1-2001 supports several alternative implementations of mutexes. An implementation may store the lock directly in the object of type **pthread_mutex_t** . Alternatively, an implementation may store the lock in the heap and merely store a pointer, handle, or unique ID in the mutex object. Either implementation has advantages or may be required on certain hardware configurations. So that portable code can be written that is invariant to this choice, this volume of IEEE Std 1003.1-2001 does not define assignment or equality for this type, and it uses the term "initialize" to reinforce the (more restrictive) notion that the lock may actually reside in the mutex object itself.

Note that this precludes an over-specification of the type of the mutex or condition variable and motivates the opaqueness of the type.

An implementation is permitted, but not required, to have *pthread_mutex_destroy* () store an illegal value into the mutex. This may help detect erroneous programs that try to lock (or otherwise reference) a mutex that has already been destroyed.

### Tradeoff Between Error Checks and Performance Supported

Many of the error checks were made optional in order to let implementations trade off performance *versus* degree of error checking according to the needs of their specific applications and execution environment. As a general rule, errors or conditions caused by the system (such as insufficient memory) always need to be reported, but errors due to an erroneously coded application (such as failing to provide adequate synchronization to prevent a mutex from being deleted while in use) are made optional.

A wide range of implementations is thus made possible. For example, an implementation intended for application debugging may implement all of the error checks, but an implementation running a single, provably correct application under very tight performance constraints in an embedded computer might implement minimal checks. An implementation might even be provided in two versions, similar to the options that compilers provide: a full-checking, but slower version; and a limited-checking, but faster version. To forbid this optionality would be a disservice to users.

By carefully limiting the use of "undefined behavior" only to things that an erroneous (badly coded) application might do, and by defining that resource-not-available errors are mandatory, this volume of IEEE Std 1003.1-2001 ensures that a fully-conforming application is portable across the full range of implementations, while not forcing all implementations to add overhead to check for numerous things that a correct program never does.

### Why No Limits are Defined

Defining symbols for the maximum number of mutexes and condition variables was considered but rejected because the number of these objects may change dynamically. Furthermore, many implementations place these objects into application memory; thus, there is no explicit maximum.

### Static Initializers for Mutexes and Condition Variables

Providing for static initialization of statically allocated synchronization objects allows modules with private static synchronization variables to avoid runtime initialization tests and overhead. Furthermore, it simplifies the coding of self-initializing modules. Such modules are common in C libraries, where for various reasons the design calls for self-initialization instead of requiring an explicit module initialization function to be called. An example use of static initialization follows.

Without static initialization, a self-initializing routine *foo* () might look as follows:

> ```
> static pthread_once_t foo_once = PTHREAD_ONCE_INIT;
> static pthread_mutex_t foo_mutex;
> 
> void foo_init()
> {
>     pthread_mutex_init(&foo_mutex, NULL);
> }
> 
> void foo()
> {
>     pthread_once(&foo_once, foo_init);
>     pthread_mutex_lock(&foo_mutex);
>    /* Do work. */
>     pthread_mutex_unlock(&foo_mutex);
> }
> ```

With static initialization, the same routine could be coded as follows:

> ```
> static pthread_mutex_t foo_mutex = PTHREAD_MUTEX_INITIALIZER;
> 
> void foo()
> {
>     pthread_mutex_lock(&foo_mutex);
>    /* Do work. */
>     pthread_mutex_unlock(&foo_mutex);
> }
> ```

Note that the static initialization both eliminates the need for the initialization test inside *pthread_once* () and the fetch of & *foo_mutex* to learn the address to be passed to *pthread_mutex_lock* () or *pthread_mutex_unlock* ().

Thus, the C code written to initialize static objects is simpler on all systems and is also faster on a large class of systems; those where the (entire) synchronization object can be stored in application memory.

Yet the locking performance question is likely to be raised for machines that require mutexes to be allocated out of special memory. Such machines actually have to have mutexes and possibly condition variables contain pointers to the actual hardware locks. For static initialization to work on such machines, *pthread_mutex_lock* () also has to test whether or not the pointer to the actual lock has been allocated. If it has not, *pthread_mutex_lock* () has to initialize it before use. The reservation of such resources can be made when the program is loaded, and hence return codes have not been added to mutex locking and condition variable waiting to indicate failure to complete initialization.

This runtime test in *pthread_mutex_lock* () would at first seem to be extra work; an extra test is required to see whether the pointer has been initialized. On most machines this would actually be implemented as a fetch of the pointer, testing the pointer against zero, and then using the pointer if it has already been initialized. While the test might seem to add extra work, the extra effort of testing a register is usually negligible since no extra memory references are actually done. As more and more machines provide caches, the real expenses are memory references, not instructions executed.

Alternatively, depending on the machine architecture, there are often ways to eliminate *all* overhead in the most important case: on the lock operations that occur *after* the lock has been initialized. This can be done by shifting more overhead to the less frequent operation: initialization. Since out-of-line mutex allocation also means that an address has to be dereferenced to find the actual lock, one technique that is widely applicable is to have static initialization store a bogus value for that address; in particular, an address that causes a machine fault to occur. When such a fault occurs upon the first attempt to lock such a mutex, validity checks can be done, and then the correct address for the actual lock can be filled in. Subsequent lock operations incur no extra overhead since they do not "fault". This is merely one technique that can be used to support static initialization, while not adversely affecting the performance of lock acquisition. No doubt there are other techniques that are highly machine-dependent.

The locking overhead for machines doing out-of-line mutex allocation is thus similar for modules being implicitly initialized, where it is improved for those doing mutex allocation entirely inline. The inline case is thus made much faster, and the out-of-line case is not significantly worse.

Besides the issue of locking performance for such machines, a concern is raised that it is possible that threads would serialize contending for initialization locks when attempting to finish initializing statically allocated mutexes. (Such finishing would typically involve taking an internal lock, allocating a structure, storing a pointer to the structure in the mutex, and releasing the internal lock.) First, many implementations would reduce such serialization by hashing on the mutex address. Second, such serialization can only occur a bounded number of times. In particular, it can happen at most as many times as there are statically allocated synchronization objects. Dynamically allocated objects would still be initialized via *pthread_mutex_init* () or *pthread_cond_init* ().

Finally, if none of the above optimization techniques for out-of-line allocation yields sufficient performance for an application on some implementation, the application can avoid static initialization altogether by explicitly initializing all synchronization objects with the corresponding *pthread_*_init* () functions, which are supported by all implementations. An implementation can also document the tradeoffs and advise which initialization technique is more efficient for that particular implementation.

### Destroying Mutexes

A mutex can be destroyed immediately after it is unlocked. For example, consider the following code:

> ```
> struct obj {
> pthread_mutex_t om;
>     int refcnt;
>     ...
> };
> 
> obj_done(struct obj *op)
> {
>     pthread_mutex_lock(&op->om);
>     if (--op->refcnt == 0) {
>         pthread_mutex_unlock(&op->om);
> (A)     pthread_mutex_destroy(&op->om);
> (B)     free(op);
>     } else
> (C)     pthread_mutex_unlock(&op->om);
> }
> ```

In this case *obj* is reference counted and *obj_done* () is called whenever a reference to the object is dropped. Implementations are required to allow an object to be destroyed and freed and potentially unmapped (for example, lines A and B) immediately after the object is unlocked (line C).

## Future Directions

None.

## See Also

*pthread_mutex_getprioceiling* (), *pthread_mutex_lock* (), *pthread_mutex_timedlock* (), *pthread_mutexattr_getpshared* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[pthread.h](https://linux.die.net/include/pthread.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .
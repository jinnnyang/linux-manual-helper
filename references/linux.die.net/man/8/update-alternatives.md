---
title: update-alternatives(8) - Linux man page
source: "https://linux.die.net/man/8/update-alternatives"
---

# update-alternatives(8) - Linux man page

## Name

alternatives - maintain symbolic links determining default commands

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJdi15OWpDdHBRREZRQXRSQWdkU2VZczJ3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiazszw-v____8BMJrOzPACOAFAAUgAUAESkwgKhAhodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzcHNfWk9LWC1tblZOdms0a1ZLdVBaMVJac1FRUlUzWDBfTjJWaV8wdzZLYjRyaGJHV1pvV3VzM1BLMGw1clg5Vmk3U2tMb3M4WlpkX2ZlZUZpZ2Z6MERLRVNYOE9YVm1nVWNDTk81ZUxyMnF0V0szZmpSQ21wNkE1WWhsVEExN194SGwtclFlMDhLVEU3TmlLeVp2VnlKNGpGX0NtSWhaeDFsOXluM3NlNERMcDFKU1JXeUF3R1ZjWTlCYmZ0TjZkY1M0RXlHaFFmdnZKVVFtZDlmem8mc2FpPUFNZmwtWVR5YXpkT1dzb2p2Y0NYRFRCWHVmbjFlelpzM3N6S3dFUGoxS2lKMHZtbGFscXMxdnY5dzQyN1kwaGhzUWZUUlVLM3lyOGR5SW1fUl9INTZwVTJ3eGNnRjluM2txSnh5aXdTUy1rTFdXT1dwMDVBeE8zckZUZDNYT0RoRjdQSjM3cFdJSmp5V1BtblFDTjFqbWJwQlBpR2NTQWloQjV1YXNhUloxNjdfTkV5RjRNeERJVnpsV19hMi1SODBkcG9yNlBZWk5RRHZFQnBNOU9oSnA3eURFVzF1NW9zMVZmbWtoLVNBX0hrNDR3cXd1SFJrN2VSV0sydnNBLTlMdDFoUTBKc1UyZG42Z0ZuZGIxUUpueXNKR0ZQX09DbllQMXdScHVxYi0xV2NndUp2Rk5MVmRIajVibWlXZFRZZWFENURENVk3eDZIeXI2MjhZNXNDY0ZyV1ltQ09GTWZ2cTloOF9mR3k3Sm00TVRzbVRTZTZyOVZRblUmc2lnPUNnMEFyS0pTekNWVmpvV21NcnFNRUFFJmNpZD1DQVFTOUFFQUJhdWdmWUp4ejJlQktPVE5LX2p0Z2VQTmFHMW5CY0t4a29GbER0WFB0c1QweUU5ckF0YWJCbTZxc1ZONjlVamV5QjNYNzZPbk1sZl9hZ1gzdlJ6TnNWRDQ1SG16bHB0STgxRVcwcG5mcFc3ZzMtRjV4cDRFTWV5VGc5aVluWWhBN1ZHZTJlUkhDbkJDQlFxWHZVZU1qNGpvZXdIeUFVRElZUjZodFNWSUxCT2dUZnFLSzJBV2tzT0xnbFJlQ0FnQ0Y1S0UyZHRrRDNESDhRZi1haUlpcXhNcC1KOVVoQ3NfY3RjRURxbmw3YTAzSmszQW0wa05qWmsta04zZU9tbWVwYktMamhaYnA5cVFXVHJHbm1ESjZ0a1dCNnRfSGJDOVVxQ0hvakhQampvQUpVTV9qcmN0MXF0ZXZTUXRVX1dYTmZRT0dBRRIAGgAgASgAMAQ4ABoeChpDSXYteTlqQ3RwUURGUUF0UkFnZFNlWXMydxAF" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[解锁全球网络 畅享自由](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIskc1pAEaou7NoDakPIPycyz2Q2Ev_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5gFP0F9txQTYiOTOguNZU0czwOD7tnf30MZeQ2kBF6fPG248XrGf-3kvW-E1tSnhik4XscPiSaNZu3LtR0HkTqmeVZwDXWHSum6uJKD8MEV3PlrZ8zy3_aPevOLNhMm9ynProe19nhv51bfv6XtC9dt5ZE10Crb79kLTCMn3Q3Vcn_Lhp5c8cyoH8Co530uDegyHB1Cs6EoavjFvkuw1s7kOI8iNNnC0ZGOBv71-TeIc4zgUogLdkF6wXN8MpfWuCSYMi64C0-9KGlFiQJbSA4dGcd_wjV-M2M3BXmn8QOjNdR61IzcLMMAEn-uK-8sFiAX5yq3wV6AGLoAHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJDby9jCtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaoNAkNOyA0B6g0TCN-HzNjCtpQDFQAtRAgdSeYs2_ANAogOCbAO-eyG8BjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgELFQBIKMTg2Mjc3OTY0MhgBshgJEgK7TxguIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE&num=1&cid=CAQS9AEABaugfYJxz2eBKOTNK_jtgePNaG1nBcKxkoFlDtXPtsT0yE9rAtabBm6qsVN69UjeyB3X76OnMlf_agX3vRzNsVD45HmzlptI81EW0pnfpW7g3-F5xp4EMeyTg9iYnYhA7VGe2eRHCnBCBQqXvUeMj4joewHyAUDIYR6htSVILBOgTfqKK2AWksOLglReCAgCF5KE2dtkD3DH8Qf-aiIiqxMp-J9UhCs_ctcEDqnl7a03Jk3Am0kNjZk-kN3eOmmepbKLjhZbp9qQWTrGnmDJ6tkWB6t_HbC9UqCHojHPjjoAJUM_jrct1qtevSQtU_WXNfQOGAE&sig=AOD64_1O8FxBdPnJ5nMyB_4TARo_Le69Kw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE)[解锁全球网络 畅享自由](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIskc1pAEaou7NoDakPIPycyz2Q2Ev_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5gFP0F9txQTYiOTOguNZU0czwOD7tnf30MZeQ2kBF6fPG248XrGf-3kvW-E1tSnhik4XscPiSaNZu3LtR0HkTqmeVZwDXWHSum6uJKD8MEV3PlrZ8zy3_aPevOLNhMm9ynProe19nhv51bfv6XtC9dt5ZE10Crb79kLTCMn3Q3Vcn_Lhp5c8cyoH8Co530uDegyHB1Cs6EoavjFvkuw1s7kOI8iNNnC0ZGOBv71-TeIc4zgUogLdkF6wXN8MpfWuCSYMi64C0-9KGlFiQJbSA4dGcd_wjV-M2M3BXmn8QOjNdR61IzcLMMAEn-uK-8sFiAX5yq3wV6AGLoAHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJDby9jCtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaoNAkNOyA0B6g0TCN-HzNjCtpQDFQAtRAgdSeYs2_ANAogOCbAO-eyG8BjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgELFQBIKMTg2Mjc3OTY0MhgBshgJEgK7TxguIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE&num=1&cid=CAQS9AEABaugfYJxz2eBKOTNK_jtgePNaG1nBcKxkoFlDtXPtsT0yE9rAtabBm6qsVN69UjeyB3X76OnMlf_agX3vRzNsVD45HmzlptI81EW0pnfpW7g3-F5xp4EMeyTg9iYnYhA7VGe2eRHCnBCBQqXvUeMj4joewHyAUDIYR6htSVILBOgTfqKK2AWksOLglReCAgCF5KE2dtkD3DH8Qf-aiIiqxMp-J9UhCs_ctcEDqnl7a03Jk3Am0kNjZk-kN3eOmmepbKLjhZbp9qQWTrGnmDJ6tkWB6t_HbC9UqCHojHPjjoAJUM_jrct1qtevSQtU_WXNfQOGAE&sig=AOD64_1O8FxBdPnJ5nMyB_4TARo_Le69Kw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIskc1pAEaou7NoDakPIPycyz2Q2Ev_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5gFP0F9txQTYiOTOguNZU0czwOD7tnf30MZeQ2kBF6fPG248XrGf-3kvW-E1tSnhik4XscPiSaNZu3LtR0HkTqmeVZwDXWHSum6uJKD8MEV3PlrZ8zy3_aPevOLNhMm9ynProe19nhv51bfv6XtC9dt5ZE10Crb79kLTCMn3Q3Vcn_Lhp5c8cyoH8Co530uDegyHB1Cs6EoavjFvkuw1s7kOI8iNNnC0ZGOBv71-TeIc4zgUogLdkF6wXN8MpfWuCSYMi64C0-9KGlFiQJbSA4dGcd_wjV-M2M3BXmn8QOjNdR61IzcLMMAEn-uK-8sFiAX5yq3wV6AGLoAHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJDby9jCtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaoNAkNOyA0B6g0TCN-HzNjCtpQDFQAtRAgdSeYs2_ANAogOCbAO-eyG8BjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgELFQBIKMTg2Mjc3OTY0MhgBshgJEgK7TxguIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE&num=1&cid=CAQS9AEABaugfYJxz2eBKOTNK_jtgePNaG1nBcKxkoFlDtXPtsT0yE9rAtabBm6qsVN69UjeyB3X76OnMlf_agX3vRzNsVD45HmzlptI81EW0pnfpW7g3-F5xp4EMeyTg9iYnYhA7VGe2eRHCnBCBQqXvUeMj4joewHyAUDIYR6htSVILBOgTfqKK2AWksOLglReCAgCF5KE2dtkD3DH8Qf-aiIiqxMp-J9UhCs_ctcEDqnl7a03Jk3Am0kNjZk-kN3eOmmepbKLjhZbp9qQWTrGnmDJ6tkWB6t_HbC9UqCHojHPjjoAJUM_jrct1qtevSQtU_WXNfQOGAE&sig=AOD64_1O8FxBdPnJ5nMyB_4TARo_Le69Kw&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIskc1pAEaou7NoDakPIPycyz2Q2Ev_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5gFP0F9txQTYiOTOguNZU0czwOD7tnf30MZeQ2kBF6fPG248XrGf-3kvW-E1tSnhik4XscPiSaNZu3LtR0HkTqmeVZwDXWHSum6uJKD8MEV3PlrZ8zy3_aPevOLNhMm9ynProe19nhv51bfv6XtC9dt5ZE10Crb79kLTCMn3Q3Vcn_Lhp5c8cyoH8Co530uDegyHB1Cs6EoavjFvkuw1s7kOI8iNNnC0ZGOBv71-TeIc4zgUogLdkF6wXN8MpfWuCSYMi64C0-9KGlFiQJbSA4dGcd_wjV-M2M3BXmn8QOjNdR61IzcLMMAEn-uK-8sFiAX5yq3wV6AGLoAHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJDby9jCtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaoNAkNOyA0B6g0TCN-HzNjCtpQDFQAtRAgdSeYs2_ANAogOCbAO-eyG8BjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgELFQBIKMTg2Mjc3OTY0MhgBshgJEgK7TxguIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE&num=1&cid=CAQS9AEABaugfYJxz2eBKOTNK_jtgePNaG1nBcKxkoFlDtXPtsT0yE9rAtabBm6qsVN69UjeyB3X76OnMlf_agX3vRzNsVD45HmzlptI81EW0pnfpW7g3-F5xp4EMeyTg9iYnYhA7VGe2eRHCnBCBQqXvUeMj4joewHyAUDIYR6htSVILBOgTfqKK2AWksOLglReCAgCF5KE2dtkD3DH8Qf-aiIiqxMp-J9UhCs_ctcEDqnl7a03Jk3Am0kNjZk-kN3eOmmepbKLjhZbp9qQWTrGnmDJ6tkWB6t_HbC9UqCHojHPjjoAJUM_jrct1qtevSQtU_WXNfQOGAE&sig=AOD64_1O8FxBdPnJ5nMyB_4TARo_Le69Kw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CIskc1pAEaou7NoDakPIPycyz2Q2Ev_CChwGvkY6R8RXL8evh2g4QASCHifUBYJ3B3oHYBaAB0Ov-sQHIAQGpAgwFqlm1prM-qAMByAPLBKoE5gFP0F9txQTYiOTOguNZU0czwOD7tnf30MZeQ2kBF6fPG248XrGf-3kvW-E1tSnhik4XscPiSaNZu3LtR0HkTqmeVZwDXWHSum6uJKD8MEV3PlrZ8zy3_aPevOLNhMm9ynProe19nhv51bfv6XtC9dt5ZE10Crb79kLTCMn3Q3Vcn_Lhp5c8cyoH8Co530uDegyHB1Cs6EoavjFvkuw1s7kOI8iNNnC0ZGOBv71-TeIc4zgUogLdkF6wXN8MpfWuCSYMi64C0-9KGlFiQJbSA4dGcd_wjV-M2M3BXmn8QOjNdR61IzcLMMAEn-uK-8sFiAX5yq3wV6AGLoAHmJSBzgKoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJDby9jCtpQDsQnJw7EaBN7R8IAKAZgLAcgLAaoNAkNOyA0B6g0TCN-HzNjCtpQDFQAtRAgdSeYs2_ANAogOCbAO-eyG8BjYEwvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgELFQBIKMTg2Mjc3OTY0MhgBshgJEgK7TxguIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE&num=1&cid=CAQS9AEABaugfYJxz2eBKOTNK_jtgePNaG1nBcKxkoFlDtXPtsT0yE9rAtabBm6qsVN69UjeyB3X76OnMlf_agX3vRzNsVD45HmzlptI81EW0pnfpW7g3-F5xp4EMeyTg9iYnYhA7VGe2eRHCnBCBQqXvUeMj4joewHyAUDIYR6htSVILBOgTfqKK2AWksOLglReCAgCF5KE2dtkD3DH8Qf-aiIiqxMp-J9UhCs_ctcEDqnl7a03Jk3Am0kNjZk-kN3eOmmepbKLjhZbp9qQWTrGnmDJ6tkWB6t_HbC9UqCHojHPjjoAJUM_jrct1qtevSQtU_WXNfQOGAE&sig=AOD64_1O8FxBdPnJ5nMyB_4TARo_Le69Kw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://iproyal.cn/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3Dpmax_ch%26utm_term%3Dall_pages%26utm_device%3Ddesk%26utm_term%3D%26utm_campaign%3D%255BCo:WW%255D%255B%255BT:1%255D%255BLN:CH%255D%255BCT:Pmax%255D%26utm_source%3Dadwords%26utm_medium%3Dppc%26hsa_acc%3D3719166282%26hsa_cam%3D23589484732%26hsa_grp%3D%26hsa_ad%3D%26hsa_src%3Dx%26hsa_tgt%3D%26hsa_kw%3D%26hsa_mt%3D%26hsa_net%3Dadwords%26hsa_ver%3D3%26gad_source%3D5%26gad_campaignid%3D23589512569%26gclid%3DEAIaIQobChMIi_7L2MK2lAMVAC1ECB1J5izbEAEYASAAEgJ0DvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVKM4gxn-ZD4lxMT_dIjSwVNolOGvWDYnVG6SzJiRiRIHiXwB86hZ_IPgL-QndBqAfrTscrvxnsbB176GuqycSeMaMbWiSkNPgfFWNPIOtwX_kvc5cpmh6MmrQU7CI7P22lOC7RBvLSiubZJZFQZHK_xGeJbEvFp8Ug3oKF9INl8kJLqGRhbGHuv3XRKRwXa_Z4oZW7tQUGmTQLnYwGjspFju_5hpU_qBqZVfP4LG6l_98ID-Xgv_tFuyXAIVixsqxzJPyV0H5fSsEgDqr1PDf_ld4POFybzXG3BjIBFrjh1PGIRBOlrZrNX8G6-5gCaJ31jjJgsHP0jLjU3F2JjOXnFw2N2-zXqxZ80Ehyix00Qmtu0OQ8Y_mgKHfQoU81ZlOK7Z5AonkoxM3Pz132mfM7c9lVMhHJfRWsI9-WapBTBBDuTul_lblm_S8n6xA8JdVPbNYfwzoGeZJfj1tnmgR52dMCJMAF9EvnmdeSp1AjZpeLedB9rsF2WX2631dl9uWinp7LAxJSiMNtHgPniXmHKHZapErYWFEpWOJVW1IV95vl0ulVNftop7I6pn3sNSuDdx-WrgXxwH_4ikqhLauJ_q7gHNtdCIq-N7Xxyt5784SbPaojna-6Fsm2eCThIMuZsV0Y8-mdqViSRkS7Ys43TDvaGlAZVpSmurImo_HULacPTfgLioJJto-7a3qHkCFY7qfdZahJY9oKCBCz07o5cP60lDF0x42E7a6PBsCxhkeRiE2Abd2tLyEbovnVZsu8-YOjcSA_R6nrYVhWkrCNv7g6GL1JtOkM4G4Fg4z3PSN3FuDqtybRy83eLkTm7Lwm0nPD7rsjh0jIEtkwozXWcVolBEQmypYBlUxsL-umnhVMKQN2xMEDrN7bAj93JhmJArckcMdlfw5U214R4xr0xY-3_3V129UeGJMEUmY37T-0rhLLB6Vrgz_ICNsCK554UvE2W2gAG_YtsTzqmjxp3sNdmddhlhD1p21eIfWx8LDTTCMuisBI8_VhHddS9-41sl7ljaa_TOP-FsbblU5FcDh0mZ1mc_gPtWP2ijZbmdP8-gTTihKWjLSv7BIu2GX9_tmYTQE3W3WHjUu4pnELuOaxSj8MJwq21H_Cel4MgOXNKROhNgsgYK3JR_uDHWl9-Hl8bWqClFRsyHDrQpkpkqqhwoFI90ObQE1YlsSz1rrvy7dT57j7i7Ain2IR9bizwivNkLQfHkRotemsC9VA_ZOXdEXynPCSVukZAoAJM11kMIRbTwUvkOSPZTs76aqMNwfcpHEgiMgpCM92j6BxM1Y6E4aFtUNnG5LwIFyjIAh1FUOp6YgSldjEVEvijeYQPhURehySzUtUwgJW3LFgz1MjAx8mUQq9VeOb5tuaIVhsreGKG6LVV_Em_hj7CRkqNlitqNQ4dmh5IEqqAhWG0bzimosgZl7g-nXURRqPc3989GGJ5COydfq6Ve2uqmE23pt6EfI9xbSEBrpTfaCODzdYbfvTF6mowJWx56My1WPA4Tr_o7zCK0kfERxx-ZnRVPylOydRyS4ArJRyKEx2ONF8ytLFw1hwsSJwoSPJMbLURDr2ajf9zElmoRcxOI05-R0x_Eiqt-Faqu9kdsU6aUE0yOY86dVClqR-D_DU4CFsTbbno8olzGSPCQJHJjo3oSlhbws3YqMktToYzRB0Vh8ZNjAH9LcI2MiPI5psxuQjwdwYpflP7Epb5aIKXQte4IiAbsh7wq6Z4p7j8H1yk1MB4zSEoMIvd0-9yhI7gqoDfEHncQVjldm0UosGg5IQUTl4YTeJGtKQOvhFrcNVKsvqoLwvUqoymeTy2AihX8Rs5sX10Q4u-E1DF4ybKaLUAPpelnTjovM7AQHqN-KuF_lHeWBHLljnnVjk6e9AWMa1j29nX6CcuXVrMcvOujOjazKoq8ragwBVPjLtJal3bIZG77XifOsQWeSyuA_7nvGxMzMUEJIb8YUbUe-6Og_oyYcejo72M5hDcMXhmY6CC5EpPMNb07dPTHvN4mOqOYu2_cL80RJnnO1dcoM7VjBHweCYmUOp3aWdWQvanejBhvaK_tW4jBze6XnpiGwWScRzCwLRXqFQ7IPxYG_4uJL11hK0ny_-6sXS-0MZYIsJ5KM6GkozRrZoTc7Rjc7sc4b91gGS2qtax2BsHiKUhBMBcu9bXVsr5SBwNf3cUAe7reUPCfXnFM4f3QT6BYp5p39I-VCX7VxYRAZhmusy53k7X8Aa8K_tkB-PcubxEtY0ivPU7yKb-e40-F3fyDNAo0WGxJl3_wp4z4OHK99jNo5D3DLjKhZ5fpiy_xL4rti6W1KOkZYp_G7FJbcGlC-sE1PxcY8zlbqGOroBFhDGlWyPjS2x5-D4QuT8Mkj__Mo8cpZshRqYWjk_w67a57AWZwYWeJsuYE3z385BoBu4NnRG9HFGIiH459TTk1TLX1YRikxiCPP8yRfCudI1U9DGCamV19JkSrbmz7eAEicOjx-xHKNwZCFxQcIiEq9CuTTAMw&opi=122715837) **alternatives** [ *options* ] **--install** *link* name path priority [ **--slave** *link* name *path* ]... [ **--initscript** *service* ]

**alternatives** [ *options* ] **--remove** *name* path

**alternatives** [ *options* ] **--set** *name* path

**alternatives** [ *options* ] **--auto** *name*

**alternatives** [ *options* ] **--display** *name*

**alternatives** [ *options* ] **--config** *name*

## Description

**alternatives** creates, removes, maintains and displays information about the symbolic links comprising the alternatives system. The alternatives system is a reimplementation of the Debian alternatives system. It was rewritten primarily to remove the dependence on perl; it is intended to be a drop in replacement for Debian's **update-dependencies** script. This man page is a slightly modified version of the man page from the Debian project.

It is possible for several programs fulfilling the same or similar functions to be installed on a single system at the same time. For example, many systems have several text editors installed at once. This gives choice to the users of a system, allowing each to use a different editor, if desired, but makes it difficult for a program to make a good choice of editor to invoke if the user has not specified a particular preference.

The alternatives system aims to solve this problem. A generic name in the filesystem is shared by all files providing interchangeable functionality. The alternatives system and the system administrator together determine which actual file is referenced by this generic name. For example, if the text editors ***[ed](https://linux.die.net/man/1/ed)** (1)* and ***[nvi](https://linux.die.net/man/1/nvi)** (1)* are both installed on the system, the alternatives system will cause the generic name */usr/bin/editor* to refer to */usr/bin/nvi* by default. The system administrator can override this and cause it to refer to */usr/bin/ed* instead, and the alternatives system will not alter this setting until explicitly requested to do so.

The generic name is not a direct symbolic link to the selected alternative. Instead, it is a symbolic link to a name in the *alternatives directory* , which in turn is a symbolic link to the actual file referenced. This is done so that the system administrator's changes can be confined within the */etc* directory: the FHS (q.v.) gives reasons why this is a Good Thing.

When each package providing a file with a particular functionality is installed, changed or removed, **alternatives** is called to update information about that file in the alternatives system. **alternatives** is usually called from the **%post** or **%pre** scripts in RPM packages.

It is often useful for a number of alternatives to be synchronised, so that they are changed as a group; for example, when several versions of the ***[vi](https://linux.die.net/man/1/vi)** (1)* editor are installed, the man page referenced by */usr/share/man/man1/vi.1* should correspond to the executable referenced by */usr/bin/vi* . **alternatives** handles this by means of *master* and *slave* links; when the master is changed, any associated slaves are changed too. A master link and its associated slaves make up a *link group* .

Each link group is, at any given time, in one of two modes: automatic or manual. When a group is in automatic mode, the alternatives system will automatically decide, as packages are installed and removed, whether and how to update the links. In manual mode, the alternatives system will not change the links; it will leave all the decisions to the system administrator.

Link groups are in automatic mode when they are first introduced to the system. If the system administrator makes changes to the system's automatic settings, this will be noticed the next time **alternatives** is run on the changed link's group, and the group will automatically be switched to manual mode.

Each alternative has a *priority* associated with it. When a link group is in automatic mode, the alternatives pointed to by members of the group will be those which have the highest priority.

When using the *--config* option, **alternatives** will list all of the choices for the link group of which given *name* is the master link. You will then be prompted for which of the choices to use for the link group. Once you make a change, the link group will no longer be in *auto* mode. You will need to use the *--auto* option in order to return to the automatic state.

## Terminology

Since the activities of **alternatives** are quite involved, some specific terms will help to explain its operation.

generic name
: A name, like */usr/bin/editor* , which refers, via the alternatives system, to one of a number of files of similar function.

symlink
: Without any further qualification, this means a symbolic link in the alternatives directory: one which the system administrator is expected to adjust.

alternative
: The name of a specific file in the filesystem, which may be made accessible via a generic name using the alternatives system.

alternatives directory
: A directory, by default */etc/alternatives* , containing the symlinks.

administrative directory
: A directory, by default */var/lib/alternatives* , containing **alternatives** ' state information.

link group
: A set of related symlinks, intended to be updated as a group.

master link
: The link in a link group which determines how the other links in the group are configured.

slave link
: A link in a link group which is controlled by the setting of the master link.

automatic mode
: When a link group is in automatic mode, the alternatives system ensures that the links in the group point to the highest priority alternatives appropriate for the group.

manual mode
: When a link group is in manual mode, the alternatives system will not make any changes to the system administrator's settings.

## Options

Exactly one action must be specified if **alternatives** is to perform any meaningful task. Any number of the common options may be specified together with any action.

### Common Options

**--verbose**
: Generate more comments about what **alternatives** is doing.

**--quiet**
: Don't generate any comments unless errors occur. This option is not yet implemented.

**--test**
: Don't actually do anything, just say what would be done. This option is not yet implemented.

**--help**
: Give some usage information (and say which version of **alternatives** this is).

**--version**
: Tell which version of **alternatives** this is (and give some usage information).

**--altdir** *directory*
: Specifies the alternatives directory, when this is to be different from the default.

**--admindir** *directory*
: Specifies the administrative directory, when this is to be different from the default.

### Actions

**--install** *link name path priority* [ **--slave** *slink sname spath* ] [ **--initscript** *service* ]...
: Add a group of alternatives to the system. *name* is the generic name for the master link, *link* is the name of its symlink, *path* is the alternative being introduced for the master link, and *priority* is the priority of the alternatives group. Higher priorities take precendence if no alternative is manually selected. *sname* , *slink* and *spath* are the generic name, symlink name and alternative for a slave link, and *service* is the name of any associated initscript for the alternative. **NOTE: --initscript** is a Red Hat Linux specific option. Zero or more **--slave** options, each followed by three arguments, may be specified.

If the master symlink specified exists already
: 
  in the alternatives system's records, the information supplied will be added as a new set of alternatives for the group. Otherwise, a new group, set to automatic mode, will be added with this information. If the group is in automatic mode, and the newly added alternatives' priority is higher than any other installed alternatives for this group, the symlinks will be updated to point to the newly added alternatives.
  
  If **--initscript** is used, the alternatives system will manage the initscript associated with the alternative via **chkconfig,** registering and unregistering the init script depending on which alternative is active.
  
  **NOTE: --initscript** is a Red Hat Linux specific option.

**--remove** *name path*
: Remove an alternative and all of its associated slave links. *name* is a name in the alternatives directory, and *path* is an absolute filename to which *name* could be linked. If *name* is indeed linked to *path* , *name* will be updated to point to another appropriate alternative, or removed if there is no such alternative left. Associated slave links will be updated or removed, correspondingly. If the link is not currently pointing to *path* , no links are changed; only the information about the alternative is removed.

**--set** *name path*
: The symbolic link and slaves for link group *name* set to those configured for *path* , and the link group is set to manual mode. This option is not in the original Debian implementation.

**--config** *name*
: Present the user with a configuration menu for choosing the master link and slaves for link group *name* . Once chosen, the link group is set to manual mode.

**--auto** *name*
: Switch the master symlink *name* to automatic mode. In the process, this symlink and its slaves are updated to point to the highest priority installed alternatives.

**--display** *name*
: Display information about the link group of which *name* is the master link. Information displayed includes the group's mode (auto or manual), which alternative the symlink currently points to, what other alternatives are available (and their corresponding slave alternatives), and the highest priority alternative currently installed.

## Files

*/etc/alternatives/*
: The default alternatives directory. Can be overridden by the **--altdir** option.

*/var/lib/alternatives/*
: The default administration directory. Can be overridden by the **--admindir** option.

## Exit Status

0
: The requested action was successfully performed.

2
: Problems were encountered whilst parsing the command line or performing the action.

## Diagnostics

**alternatives** chatters incessantly about its activities on its standard output channel. If problems occur, **alternatives** outputs error messages on its standard error channel and returns an exit status of 2. These diagnostics should be self-explanatory; if you do not find them so, please report this as a bug.

## Bugs

If you find a bug, please report it using the Red Hat bug tracking system at ***[http://bugzilla.redhat.com](http://bugzilla.redhat.com/)** .*

If you find any discrepancy between the operation of **alternatives** and this manual page, it is a bug, either in the implementation or the documentation; please report it. Any significant differences between this implementation and Debian's is also a bug and should be reported, unless otherwise noted in this man page.

## Author

alternatives is copyright 2002 Red Hat, Inc.. It is free software; see the GNU General Public Licence version 2 or later for copying conditions. There is NO warranty.

This manual page is copyright 1997/98 Charles Briscoe-Smith and 2002 Red Hat, Inc. This is free documentation; see the GNU General Public Licence version 2 or later for copying conditions. There is NO WARRANTY.

## See Also

***[ln](https://linux.die.net/man/1/ln)** (1)* , FHS, the Filesystem Hierarchy Standard. alternatives.c chkconfig.c COPYING leveldb.c leveldb.h Makefile ntsysv.c ook

## Referenced By

**[gsi](https://linux.die.net/man/1/gsi)** (1)
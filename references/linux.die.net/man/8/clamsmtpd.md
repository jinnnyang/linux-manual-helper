---
title: clamsmtpd(8) - Linux man page
source: "https://linux.die.net/man/8/clamsmtpd"
---

# clamsmtpd(8) - Linux man page

## Name

**clamsmtpd** - an SMTP server for scanning viruses via clamd

## Synopsis

**clamsmtpd** [ **-d** *level* ] [ **-f** *configfile* ] [ **-p** *pidfile* ]

**clamsmtpd -v**

: 
  ## Description

**clamsmtpd** is an SMTP filter that allows you to check for viruses using the ClamAV anti-virus software. It accepts SMTP connections and forwards the SMTP commands and responses to another SMTP server.

The DATA email body is intercepted and scanned before forwarding. By default email with viruses are dropped silently and logged without any additional action taken.

**clamsmtpd** aims to be lightweight and simple rather than have a myriad of options. The options it does have are configured by editing the **[clamsmtpd.conf](https://linux.die.net/man/5/clamsmtpd.conf)** (5) file. See the man page for **[clamsmtpd.conf](https://linux.die.net/man/5/clamsmtpd.conf)** (5) for more info on the default location of the configuration file.

## Options

Previous versions had more options. These still work for now but have equivalents in **[clamsmtpd.conf](https://linux.die.net/man/5/clamsmtpd.conf)** (5) and are not documented here. The options are as follows.

```
-d '            Don't detach from the console and run as a daemon. Inaddition the  level  argument specifies what level of errormessages to display. 0 being the least, 4 the most.
```

: 
  **-f** ' *configfile* specifies an alternate location for the **clamsmtpd** configuration file. See **[clamsmtpd.conf](https://linux.die.net/man/5/clamsmtpd.conf)** (5) for more details on where the configuration file is located by default.
  
  **-p** ' *pidfile* specifies a location for the a process id file to be written to. This file contains the process id of **clamsmtpd** and can be used to stop the daemon.
  
  **-v** ' Prints the clamsmtp version number and exits.
  
  ## Logging
  
  '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPX1NpX0RNdFpRREZlbGxDQVFkN01VeXZRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCii38vH1-_____8BMLfy8fUDOAFAAUgAUAES4xAK1BBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1dWRBNEtlQllOMnRZLXEzQzVZVldZLTZGS1B1QVFUTUxHYkE0QVhLVDJ4ZnRGZTh5eGJMS0lrUDRDUjBKUVc0QmlmUUNVQTlKZjdoUDdtbkt1SWE4Rkk1SFJSMFJkUlVyRl82ZUVlUWxLcjBKQ29zanU1TnVoeVVMRFQyQlRMNEJWZkdBLUxaVDNNTEMtODIycGVreTlXSTBIeV9pWTlLaXBYS2h0WkFsNHB0R0RDZFdfdGItYkloZU9rSld3eG5KOF9tTWU1V1JmU0VvN0otYUZGTUZoQjBLQzVKU19IeTBLLW5VSDRWT3g0ZFZldW4xdGh4amlsT2x5SU9taEtENFdCbC1BQW82R3lONUl2N3Y4YkJCRWI4WlpOdk9iRnF1RkJMTEEzXy1idHdGVlZCOWNzd0tva29HVUotVENtWXhfV2E5b2FKNElVa3M1aVFjR0gyeG04ajNqc1hQY2pBNm01ZF9FSG81dEhxUUxzRlBVeHJLdV9fQm9ROWFGOVZpM21LbTVRcWVmTlNNclNzWGh0MjZrbG1RbTNkVm10UHg1MWFLbThwRW16cTRWdFlSRENkZm02N3h4aG5BcUtFS2ZzdkF0NkNnN1hvaTcteldQUDc2WHQ1YXhKMjVyR1RjTzRqM3JmM3dpY2NfYWhVTFVEdmlzcXpXc1N3OXl4Vm5RdGtEenhJQzNOTHZ4RkFQc3VQeDh5ZnNkSzI1a2M1dHNRTFpYRFpVaEY2X0tHYzZiMDhBNUtISjQ5ZlNhZmRJRGVEODB1SHZmMEtrYkxsMENYYUc5ODZEYU9SdEtLTHlibUNxaU45WEtVRHFabmRDSm1KSVlQU2F0YjhVS0ZzV2JjZTNvNV9NSTIyOWxWWTFuQ3N5VjlQdjQwQ3Z4Ym5PbEpCX3NpV1lGNFFucG10OWlPbWF2MTN4VHJyQzA2WXhRaGN0cDBfOXFyZW1vWkIzam03QjZUT0hPa25EWk5GY0Y5OG9QSEIwSFFMd2owdnpRSHBGMmJQQ1FUQ0N2c3d2eWpfaUNEa3VjelZ1LWwyYzg2M1hDQXF5d0M1ZEN1cWJaclYyNnFaQ2EydkRrMnBIcDFzUVJKWkxXdUFmZWQ1S1ZkNlJUdl81VEZEWExMdzdISHlVRl83TktyZFpoUjctTWRMZ2VNRFhfM1lIWjJ6RFdKc09BTkdBZzJIaGY1UnNWdjNGQ3ZvODk0OHdfSnV1QVpGOFFJMnZCNHZvOXFKX2FicWRPNGw3ZktpaGNXcFJSNWZic2NJc1E2cFBQVzNNODFwaE01SzBGRFV5UC1CRVNyUm1RUEI5eXJYYTB3VFhuOFZBcW5CcjRWOVVzdnAyRUFodGVxdHZ0TWd5U2lXTWlRTnYteGpBWHFNUExXWjdkRU84RjVSV2F2STI2NW9BcWMydGp1Wm9NQi03NzNfcEp3b3U3d1oteEt0TEdmQm5lSi0xWm1TLVp3QmE1TWIyZlZHQjVnWWhETTctMWtuS3F1ZEdyTlZYdkV6bnJxdDhNcXYwY1JVSkFNZWlTZ1ZBRXB3WEVQckFBQ2pDUGMzcnBsVXhSZGVHUVZfelZUSlJoV1VMNEhrNHlWZjVrRlNoemxXMG04YVM2MnFwem0zcmJzSUZDd3p6N2wxNVdGUUQyVnpTWEZjbWxvX2ttVFpxYnRZQTRjbDR1cE8tMHIzZE1HYmR1MlVRY1BuM3JUMjlKczBiLWdLZ1cxcThYSjJvemZLeEVmUjU3cFBVQnRteUtxQ0tOY29BcjVNNk5xcTJmM1V5V1E0bnpqRUdwQjRXcERDQnc2T0ZjYTJYdDVVWkNLaW9Hamc5MXpGY2ZVVlU5WWtEYTNPVjNFMGpjUS1oSEFnJnNhaT1BTWZsLVlRN0dLVkV5SUZOVWIyNU5BbzVZcWtIRXdzVFZyNFM5Y2hZSlk0OE9yc1hmcjNGY1FXeG9uYmZxSFFuM0h1aUJaaDR6bU8zUmVtSm9kVHhQY0s1UWV5U0gzNFlsX0kycE5ZeVdJWllLeHV6NzU2Nm5HcEJTZ3RfRTdCcXZPcUI4dTExNGNDX0JGRnFXeGxYREtuS0s0M2ZDMUFDWXZlUlJwZnhPYlNHSDJjbFA3bzBVTDdKcjJNU1lmOTZ1MTZtZ0FmVTZ0THcxRjh2b0VTTFowelIxS2R6T3YwUzluLXRWNVJXVm5nNWdJbTljRlBveW5KdkJaWHljc1hzT1F2VThZZUtDWXpEWENFanhRSEE2cFpjTHVPU3FUYjVvZmVLcS1ES2NhN0JOS2dDUDRIanNzYmgxYk9xYV83QUZZVU1nN1FUNm1acXhuVXVtUTEzYll4akRGd1omc2lnPUNnMEFyS0pTekowcWVTeGVRUDlQRUFFJmNpZD1DQVFTMEFFQUJhdWdmVmpNaWFDVUJjQl9Fay1DSUltM1o2YjhjQWRCbmhpcmNoeUktRG1XVXBvT3FwbklhS1ZjT244V3NVcGVVQVgzZE1WYzZHa3ZhR2plOVpBQUdkSXIxbUNINU1tOFg2cUhGcU8yTUpPT2g4dm85RVlVZE1md0Y2N2g5VUtwb0lBX2RfcDR3bGhoZ2ZnZXFuZmlLc0FhbjluZGJIanRCRXdxR0hFSGZhdTk2T2RTcDFBc2tWWEZhUy1mS1lkQ2hGUDMxZ0dOMXZBTjhBRmVlWllRcV9iOTR2MXpwVE5rbUt1TUdDODR6VVZoZTNoS0V0TzRSMlh4c2JPdzJwOHNodXY0dEwxUTAzd1JMcXUtQjVGakdBRRIAGgAgASgAMAQ4ABoeChpDT19TaV9ETXRaUURGZWxsQ0FRZDdNVXl2URAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CuVZZTBUEau_8L-nLodAP7IvL6Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAp2Ykf0IwoM-qAMByAPLBKoE5gFP0NCYI7veiqsQQPgnAs_MLRr2hIDRQq7zAK8piOV8REyJoyOGr3wXH1aAKhz1hYAA0yByUKU_vOd4i3wHwBf22JMoezomUnVNcfIeqr5VRI-Tx70lKghOI8WD_bpShxLUoPERNu9kAb6wZbPTdBP5efrAVQmUWL0PME-48bZqeIAOACwKRTjLK1b7acb82dp3uaiBdJUp0AHrT_tRXWOIin2v8SY4Ba2ACJlwKeBug1moRsoBjCrfUToqoQc4ShWicpK4Ir_98xBiSGYn5fscwBYGRsJJQT88vBXe4TCMjLbmlnWWkMAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKu4i_DMtZQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCL3Yi_DMtZQDFellCAQd7MUyvfANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE&num=1&cid=CAQS0AEABaugfVjMiaCUBcB_Ek-CIIm3Z6b8cAdBnhirchyI-DmWUpoOqpnIaKVcOn8WsUpeUAX3dMVc6GkvaGje9ZAAGdIr1mCH5Mm8X6qHFqO2MJOOh8vo9EYUdMfwF67h9UKpoIA_d_p4wlhhgfgeqnfiKsAan9ndbHjtBEwqGHEHfau96OdSp1AskVXFaS-fKYdChFP31gGN1vAN8AFeeZYQq_b94v1zpTNkmKuMGC84zUVhe3hKEtO4R2XxsbOw2p8shuv4tL1Q03wRLqu-B5FjGAE&sig=AOD64_1CbtAJyeELXb0btliICw5zWC43kQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE)[9.9元囤算力，  
  Token一站式  
  调用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CuVZZTBUEau_8L-nLodAP7IvL6Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAp2Ykf0IwoM-qAMByAPLBKoE5gFP0NCYI7veiqsQQPgnAs_MLRr2hIDRQq7zAK8piOV8REyJoyOGr3wXH1aAKhz1hYAA0yByUKU_vOd4i3wHwBf22JMoezomUnVNcfIeqr5VRI-Tx70lKghOI8WD_bpShxLUoPERNu9kAb6wZbPTdBP5efrAVQmUWL0PME-48bZqeIAOACwKRTjLK1b7acb82dp3uaiBdJUp0AHrT_tRXWOIin2v8SY4Ba2ACJlwKeBug1moRsoBjCrfUToqoQc4ShWicpK4Ir_98xBiSGYn5fscwBYGRsJJQT88vBXe4TCMjLbmlnWWkMAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKu4i_DMtZQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCL3Yi_DMtZQDFellCAQd7MUyvfANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE&num=1&cid=CAQS0AEABaugfVjMiaCUBcB_Ek-CIIm3Z6b8cAdBnhirchyI-DmWUpoOqpnIaKVcOn8WsUpeUAX3dMVc6GkvaGje9ZAAGdIr1mCH5Mm8X6qHFqO2MJOOh8vo9EYUdMfwF67h9UKpoIA_d_p4wlhhgfgeqnfiKsAan9ndbHjtBEwqGHEHfau96OdSp1AskVXFaS-fKYdChFP31gGN1vAN8AFeeZYQq_b94v1zpTNkmKuMGC84zUVhe3hKEtO4R2XxsbOw2p8shuv4tL1Q03wRLqu-B5FjGAE&sig=AOD64_1CbtAJyeELXb0btliICw5zWC43kQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CuVZZTBUEau_8L-nLodAP7IvL6Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAp2Ykf0IwoM-qAMByAPLBKoE5gFP0NCYI7veiqsQQPgnAs_MLRr2hIDRQq7zAK8piOV8REyJoyOGr3wXH1aAKhz1hYAA0yByUKU_vOd4i3wHwBf22JMoezomUnVNcfIeqr5VRI-Tx70lKghOI8WD_bpShxLUoPERNu9kAb6wZbPTdBP5efrAVQmUWL0PME-48bZqeIAOACwKRTjLK1b7acb82dp3uaiBdJUp0AHrT_tRXWOIin2v8SY4Ba2ACJlwKeBug1moRsoBjCrfUToqoQc4ShWicpK4Ir_98xBiSGYn5fscwBYGRsJJQT88vBXe4TCMjLbmlnWWkMAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKu4i_DMtZQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCL3Yi_DMtZQDFellCAQd7MUyvfANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE&num=1&cid=CAQS0AEABaugfVjMiaCUBcB_Ek-CIIm3Z6b8cAdBnhirchyI-DmWUpoOqpnIaKVcOn8WsUpeUAX3dMVc6GkvaGje9ZAAGdIr1mCH5Mm8X6qHFqO2MJOOh8vo9EYUdMfwF67h9UKpoIA_d_p4wlhhgfgeqnfiKsAan9ndbHjtBEwqGHEHfau96OdSp1AskVXFaS-fKYdChFP31gGN1vAN8AFeeZYQq_b94v1zpTNkmKuMGC84zUVhe3hKEtO4R2XxsbOw2p8shuv4tL1Q03wRLqu-B5FjGAE&sig=AOD64_1CbtAJyeELXb0btliICw5zWC43kQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CuVZZTBUEau_8L-nLodAP7IvL6Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAp2Ykf0IwoM-qAMByAPLBKoE5gFP0NCYI7veiqsQQPgnAs_MLRr2hIDRQq7zAK8piOV8REyJoyOGr3wXH1aAKhz1hYAA0yByUKU_vOd4i3wHwBf22JMoezomUnVNcfIeqr5VRI-Tx70lKghOI8WD_bpShxLUoPERNu9kAb6wZbPTdBP5efrAVQmUWL0PME-48bZqeIAOACwKRTjLK1b7acb82dp3uaiBdJUp0AHrT_tRXWOIin2v8SY4Ba2ACJlwKeBug1moRsoBjCrfUToqoQc4ShWicpK4Ir_98xBiSGYn5fscwBYGRsJJQT88vBXe4TCMjLbmlnWWkMAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKu4i_DMtZQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCL3Yi_DMtZQDFellCAQd7MUyvfANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE&num=1&cid=CAQS0AEABaugfVjMiaCUBcB_Ek-CIIm3Z6b8cAdBnhirchyI-DmWUpoOqpnIaKVcOn8WsUpeUAX3dMVc6GkvaGje9ZAAGdIr1mCH5Mm8X6qHFqO2MJOOh8vo9EYUdMfwF67h9UKpoIA_d_p4wlhhgfgeqnfiKsAan9ndbHjtBEwqGHEHfau96OdSp1AskVXFaS-fKYdChFP31gGN1vAN8AFeeZYQq_b94v1zpTNkmKuMGC84zUVhe3hKEtO4R2XxsbOw2p8shuv4tL1Q03wRLqu-B5FjGAE&sig=AOD64_1CbtAJyeELXb0btliICw5zWC43kQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CuVZZTBUEau_8L-nLodAP7IvL6Quf5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAp2Ykf0IwoM-qAMByAPLBKoE5gFP0NCYI7veiqsQQPgnAs_MLRr2hIDRQq7zAK8piOV8REyJoyOGr3wXH1aAKhz1hYAA0yByUKU_vOd4i3wHwBf22JMoezomUnVNcfIeqr5VRI-Tx70lKghOI8WD_bpShxLUoPERNu9kAb6wZbPTdBP5efrAVQmUWL0PME-48bZqeIAOACwKRTjLK1b7acb82dp3uaiBdJUp0AHrT_tRXWOIin2v8SY4Ba2ACJlwKeBug1moRsoBjCrfUToqoQc4ShWicpK4Ir_98xBiSGYn5fscwBYGRsJJQT88vBXe4TCMjLbmlnWWkMAEwfSlx-UFiAW6zMvhWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKu4i_DMtZQDsQkLBSAkFXOj_4AKAZgLAcgLAaoNAkNOyA0B6g0TCL3Yi_DMtZQDFellCAQd7MUyvfANAogOCdgTA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE&num=1&cid=CAQS0AEABaugfVjMiaCUBcB_Ek-CIIm3Z6b8cAdBnhirchyI-DmWUpoOqpnIaKVcOn8WsUpeUAX3dMVc6GkvaGje9ZAAGdIr1mCH5Mm8X6qHFqO2MJOOh8vo9EYUdMfwF67h9UKpoIA_d_p4wlhhgfgeqnfiKsAan9ndbHjtBEwqGHEHfau96OdSp1AskVXFaS-fKYdChFP31gGN1vAN8AFeeZYQq_b94v1zpTNkmKuMGC84zUVhe3hKEtO4R2XxsbOw2p8shuv4tL1Q03wRLqu-B5FjGAE&sig=AOD64_1CbtAJyeELXb0btliICw5zWC43kQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI79KL8My1lAMV6WUIBB3sxTK9EAEYASAAEgJuI_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUVhOFPyb1Z1U6h7H4yLCGSMkKon10guGn4BoUTHti9rSZjRTYMoRcSScBbrSx_TyewtE6YsSEY2Gw1jLhvZOSQygLA0v8kIHWjmTHflc07x4FsSzFhnmWZCXH7i8NZPwrgJzV5y0cmSB97AsIIgpEzF2ZquUEus1FpTALUnLgjQWHhLTWAZqvpL3e-kfKjKliMA80YBOhbMfxsU2M51JP86OGgK5Z3DNF2csxb3QeIFAfv1xndcp4Gvw_PPmP6Dw0HX4VbAf0LPowNhXo4cJpcOUl30TXQ3BJFzS_gUZfR2rc0Nh2BWr7oeUH6R3GIpiiImAQa2Rd5DaoCo2pN3AafPC_cawgUCaCaXmzSlr1SWDOZOeg40WCVXcyQYeOl6PvnUk5SYfFgidtKgTKTlouwdtHZSInAOvdE4gVooPede-Oas8ArNmTRSuQf3RnUIv6L_9qUpOoNUVu18lqQdoyKNfK_ypJYky-hAibaI8vl-8XOyuWYUdKQ9vk8LeBziMCyGa8ULvkPDUT90ohn58Ibx8MrHotE1dQfGtXmK0LgYiccg_PWBMAKEBa2V2w6RH8BPjjnu-6lkZvYsUV0_sLp3IackKV0_WDhQmgqAVQppgE7gKQLoNhed8s-Ld7evluL_ACc69acUgVswD2JALyrvA_Fj5qMx8nOwMEGuE-g7vpyTiiHPFbhwX3oYlhZnAmnHTR3udNdITuuAPhoYVFu575L9m4Pj_5HSS_u2ued8epBlUbQyexL630oI1bo04vyOCv61LOrIQ3_TggrLj_0nHl4fJ4I5H5bd8szdBTQRKjk4xqeeMpNkWj0xMJGaQhofRwPS-0GIwrpbWqNxxcrRLZsHL9IEl-WPtcbqDeIhoyimFGu0X-GV6jd7Ff3KF5P0zpGX6STkGTVsCu0AAxO7GBAC4LnWEP0QCxJXHQpaRHJRn58pEZY9LFieZIcq256DuydRENlvzdqO7Igu_bBoDtX6dA_xazTzVkzfsR1j8ioJRHdGVRRxh_vvGXwDlHStRi6dSm8hfMELf8AJjU95LnCHC7mf-lEKRyo78qlD-re_v9wi_UO1Lf2N1CIW9OccgqymcP3-IqYnW3miPbG2aPnsmWGraJ8MM4Yw7i1nXn0BIstv_Ab_0_LQm-xJSF3mFbxdXDcinnui6EAcVcmkTLn2rk9XBVOuM_uJ9PuH9PAh2casI4jnD2kg1j7-4vhAaurWSlJyzDj3hPhUGuWyowuy2UOfaDIIEvsQxRL7ia2v6gevuNEZ7Yhxn4-jetOYIqPSnMk7Kxc_dx0VYHbBnB3FP9FbNX4zMwToWHANb-5tuf7mh0IqLSlwDhgcgPUW8Lt58E-JQoiJA05BIzc2miAxLIPACLD3Wr1by96i_-xu28JeHijOFbu1XVA5pSoxWmIJ73VH-_iJZ2RZ6NYFaOCiywSD7Kn-c1VxyXLvqPw9SaI2ZJ4VdxNbRxCR8ppmKrmI0ewdoMVIk1DR6LTP11B6LRJ4mbd04bYXoMFyFSrd9Z5MIaHvd6V4c-0LUBnUzEgbvraoHba9dVB-seil--ao_8kgKoRTBz-u5do_Iq3m3IfPSdHCJS4tgytLwkNLbWwUjVauDHg_0jEFeOXkHZT5B71fOZUl4PuUBFlx3sWu5BdCEo5Sk1WecF83Tc6QKYZet5WA91AT2jCvnpKQ7afhqPLEuRn9RU7Rzk2A89P2Y815x9BBh1JAQXNRc3j-6Jqc7BFt39IDSB-xUkyZZ2aIjt9F9z8u7Qwp_PxkLZL3eJaiVSzxsLGPIab5OYm242DlYoeUMNeKMi2c37JlGRYmUhT1YIo7yqd7Hpz65NaQY5RnPQMUUMK-tqm4SFWfkUih-zmUCMjrwu2moS0RAGvn-5W87ZOx0DfQbHcRJH0F8KWxJ9N6IPCpqzeKULQLnI8LpKtAj3lSJ0wvO7AQ9TjfqJ53YwvICPKTUxOFd9jxePCtOx9y2sNfcMeNUSCankcqchucpgCdQTROcH6Jc6PXKoDsIPY0Id0W9JHjoEK3XYLFH-eU5oLldM2jvKVrVX8-fVs9DNN0N0SldkwtKhD23UgslzOreKaY_R5cUBH0HRRSDYt-7ptWk1bOZ1kjHVIXuyoYrO937aDD2FoGtPezgo_pGZcIlkYynZgEeslLetGUvHsIMLiVnjlQ-Y4o0jDWbtGibVBCJ2yNV9x8ZP_1JY4CDH_GkqSUn69ljsWnz3cilL0vJVaff7joV0SN2VCEbt7FO9ITP4w0_ssScJO46_vIjPQpQBOtyHr8N_Elq0Hqa43i17BZtpmTbDcf_tOuQBs0e1w-i-OEJvtxqh9MEtSJ93Ny3mHOozXRVv1n-_gw-QJI-K7JOSflOEs5qd1t2jvj0AefhFrO3de11cJkEvIDHB2cgRh1OWHc7ax28k&opi=122715837)

**clamsmtpd** logs to syslogd by default under the 'mail' facility. You can also output logs to the console using the **-d** option.

## Loopback Feature

In some cases it's advantageous to consolidate the virus scanning and filtering for several mail servers on one machine. **clamsmtpd** allows this by providing a loopback feature to connect back to the IP that an SMTP connection comes in from.

To use this feature specify only a port number (no IP address) for the *OutAddress* setting in the configuration file. This will cause **clamsmtpd** to pass the email back to the said port on the incoming IP address.

Make sure the *MaxConnections* setting is set high enough to handle the mail from all the servers without refusing connections.

## Transparent Proxy Feature

A transparent proxy is a configuration on a gateway that routes certain types of traffic through a proxy server without any changes on the client computers. **clamsmtpd** has support for transparent proxying of SMTP traffic by enabling the *TransparentProxy* setting. This type of setup usually involves firewall rules which redirect traffic to **clamsmtpd** and the setup varies from OS to OS. The SMTP traffic will be forwarded to it's original destination after being scanned.

When doing transparent proxying for outgoing email it's probably a good idea to turn on bounce notifications using the *Action: bounce* setting. Also note that some features (such as SSL/TLS) will not be available when going through the transparent proxy.

Make sure that the *MaxConnections* setting is set high enough for your transparent proxying. Because **clamsmtpd** is not being used as a filter inside a queue, which usually throttles the amount of email going through, this setting may need to be higher than usual.

## Virus Actions

Using the *VirusAction* option you can run a script or program whenever a virus is found. This may be handy in certain circumstances but it has several drawbacks. For one, the performance of the virus filtering will take a hit, perhaps DOS'ing your machine under heavy load. Secondly as with running any program there are security implications to be considered.

Please consider the above carefully before implementing a virus action.

The script is run without its output being logged, or return value being checked. Because of this you should test it thoroughly. Make sure it runs without problems under the user that **clamsmtpd** (8) is being run as.

Various environment variables will be present when your script is run. You may need to escape them properly before use in your favorite scripting language. Failure to do this could lead to a REMOTE COMPROMISE of your machine.

```
CLIENT '            The network address of the SMTP client connected.
```

: 
  *EMAIL* ' When the *Quarantine* option is enabled, this specifies the file that the virus was saved to.
  
  *RECIPIENTS*  
  The email addresses of the email recipients. These are specified one per line, in standard address format.
  
  *REMOTE* ' If **clamsmtpd** is being used to filter email between SMTP servers, then this is the IP address of the original client. In order for this information to be present (a) the SMTP client (sending server) must an send an XFORWARD command and (b) the SMTP server (receiving server) must accept that XFORWARD command without error.
  
  *REMOTE_HELO*  
  If **clamsmtpd** is being used to filter email between SMTP servers, then this is the HELO/EHLO banner of the original client. In order for this information to be present (a) the SMTP client (sending server) must an send an XFORWARD command and (b) the SMTP server (receiving server) must accept that XFORWARD command without error.
  
  *SENDER* ' The email address for the sender of the email.
  
  *SERVER* ' The network address of the SMTP server we're connected to.
  
  *TMPDIR* ' The path to the temp directory in use. This is the same as the *TempDirectory* option.
  
  *VIRUS* ' The name of the virus found.
  
  ## Security

There's no reason to run this daemon as root. It is meant as a filter and should listen on a high TCP port. It's probably a good idea to run it using the same user as the **[clamd](https://linux.die.net/man/8/clamd)** (8) daemon. This way the temporary files it writes are accessible to **[clamd](https://linux.die.net/man/8/clamd)** (8)

Care should be taken with the directory that **clamsmtpd** writes its temporary files to. In order to be secure, it should not be a world writeable location. Specify the directory using the *TempDirectory* setting.

When using the *VirusAction* option make sure you understand the security issues involved. Unescaped environment variables can lead to execution of arbitrary shell commands on your machine.

If running **clamsmtpd** on a publicly accessible IP address or without a firewall please be sure to understand all the possible security issues. This is especially true if the loopback feature is used (see above).

## See Also

**[clamsmtpd.conf](https://linux.die.net/man/5/clamsmtpd.conf)** (5) **[clamd](https://linux.die.net/man/8/clamd)** (8), **[clamdscan](https://linux.die.net/man/1/clamdscan)** (1)

## Author

Stef Walter <[stef@memberwebs.com](mailto:stef@memberwebs.com)>

clamsmtp April 14, 2013 clamsmtp
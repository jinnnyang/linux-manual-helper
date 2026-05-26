---
title: bmc-watchdog(8) - Linux man page
source: "https://linux.die.net/man/8/bmc-watchdog"
---

# bmc-watchdog(8) - Linux man page

## Name

bmc-watchdog - BMC watchdog timer daemon and control utility

## Synopsis

**bmc-watchdog** command [ *OPTION* ...] [ *COMMAND_OPTIONS* ...]

## Description

**bmc-watchdog** controls a Baseboard Management Controller (BMC) watchdog timer. The **bmc-watchdog** tool typically executes as a cronjob or daemon to manage the watchdog timer. A user must be root in order to run **bmc-watchdog.**

## Bmc Watchdog Details

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPWDB5NFNqdHBRREZXczZSQWdkQllRUHpBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES_hAK7xBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1cFBWV1dMcjVZUDdXWmVYdndxcUVWa2VwRzYwSFdmLVh3SXlEaXpFT3hxd2xIY1M0ZDdDSlJTMXNyMk8zeWtwTTdsOXhqcUpPUFA4OWJzYktnNlpNV0ZwdUcwNVA2MldaTHQyNlE4LTh2UVJQaUx6VkRhcGtKdThZSWd2TUFUalB3WlJzVl96TG5WTGxBX2JTby1pMGJZQXNOWFVXWlZ2SFVYQXptdFhjMUVfekpVVGRMQjVVZmdkbzBKUHA5UndrSnJyR1VLN2ZUcjY2TXRRcUp1QmNmV1ltUTlHVjZHUnJybENWZkh4OFdyQkJGLTFsSVN2U3lqUm5jbGdQNDdGTXBfdzViUU9BNkxvY0wyblUxOWhpR1Z3Q0k0Z0J2bXRick1zeVpmUWVSaVRBQ0p4VFlCN0p4RG1WNkdYSkpIUzRDbi1SN0RjMVQ1Y3BvazNtRGswbGZJQ015SnhyZ3FkQWpaRDhzcEIwNEZiZUZwc0lnWVI4OU1RdjZpZGpSMEFCbm51VU5La285LU4zS1ROTDJCQWU0Nk1DdXM5NWRxb1NZdzJ0ZFNTcUNPSEpJdU5XOWFoOGRqWE1jaUN5cjViaFZrbGJZUDZnTHBpUE14b2dmQlphSlhsNi1yNllGMm1YZEJmZnhYb1ZVZDd6VzJNQUFGdUNjcGpVTWI1cENqRDI4djRIWS1kWUpvaTM1ZDRkRktFem1CYVFUdFE4RTE1ZHFHVzZ0VWRTMVBxcXo3bWtmaU9UZFo5SVRLX3k0cDRHZHRPYmY1VFB5Slp2UkNYQjJwVFQ3aldncmZBX0txZWFSb0NhMDFydlAxRktweF9wM2FadUh6VndGLWhXbDFhMGxsdnpWNjI0WElsbVZHZXlnM2JlRWRMT1NSMDFxRFh3MVJzbTh4RzFnd3JRSkdzV1dVcmVvYmlUT09ycVo1MkhUSERYN05wdkFnQkRLdVc4Uzg3ZGJWcFlxRE1VRC01aE15OUVSZDBjLXQxeEdKYXVIY1k3UkpBVmZVaVNGalVRckVtNGtPbTBOWi1LQnRjQW81NExPTncySFdCNEZJcmN6R0Fsc21WUGlYbkVJVDExTGYtR3N6ZVlZd3Fpb0FVWDZuV0RBZTBzNkNHNEpqbWs3UF94eVRKQXRpVlc1Z0JMU19ybFc1ZUZWYzJ4MVhKZDZyVWZfVE50WEdjbFYyOWVuX1d0MDEyUXJiZ01fbEZKT3ZoVTdxc3dOcmh2NUR1WlNkNmpXR3ZySmZqZkxUc3FvWHVrYk1uTG1uVU1aSUZFeWhjYWxabk1vQ0lvTjRSaFNuY3ZxSzRfb09FeDZwSTNyMzlHcXhzVHNINEtVYXNDLXQySzd5bEhaV0xzTTdHcVMzSWdsX0h2ejNFdG5aZFZ4dFdjXzcyVmQxVjBRclV0RW1Bb0cyS0VOVGFmVnFkZy10eGZPX0pMQUpFZ3Y5RzM4VGItOWt2UmtWQ25QMWhQR0M2cURpcWF1ZVpOMFlra051M0lpSFdSVHJFYnFjTmZMWWtlWUFfTlgxd3ZzTzlQWmo3U1gwWnc0TThWdXBQRjVfZF9wVk8tZ3lFX2hIRDJNTGhYekxESnFFNmY4VnFrVzJxRklKUVItbzRaVWFEMC00ZjVnN0tCaXZZT01SUU9hQlFLWlN1UXlfdFMtWWdVZ2lYclZRYUJFTTkwV3dYaHhiVndOWGJyU3ZYYUNDV2Y3VzJZcFgxN0hfcXNPa05TQ0Z6LTN5NVowcXBrQTl2dzFPel9fdVNIUWlHSDlZdG81NXhhbTJ3LU5CbVZhZG5tRmY5NUhtajJWM0FMVkpkamY4b2RaWE9ERGFxeHlMMVlCZkdhNFNpOUlpeTM3cnJjdTFjODY4YUIwYzFJRDVIaTdUd1Q1TUFac0t3JnNhaT1BTWZsLVlRQ3dPejdIMlhNNlZPWGtkT0ZHNFJ1VGNOS0N5WUVlSTB1c2o4WmZJUnBHbkp4d3piWFJwYWw5ejNRR1dfcW1maFZMNDYyZ252ZGdTZ3NHenprcjJaU3NtR2NMQWZyaVllYXQzcDRSaVFZOEI1dUxmYmQ4a0R4eW0yaWtTcVhMUURDYUFCUXRXSG0tWDFuZTdqNU1BRjZLR2JWTW1EWFlFYnlMaWdfZWZWX1NfUHhvQzJWNlpVUGVJM0M2U0VPTlVxUFViR29TWVlOOGVnYXdRN005RjE5QkMyTEJCR2RCNlhqY3hvSUluN0lGZDRiZ0RXVDhBWkQ1VGJEOThPaUdlZ180YjRndjlzM1VsWmNMWjFFVGVNSENiZTdtbU4zcElqRXBQYnM4NmZPcjRHWnF2R2h6R2FnUFBTTzYtTDhDdFlPSTh1czVrX3ROdmZaOGl3OFRhUkloZyZzaWc9Q2cwQXJLSlN6Q3VXeVdzeEN0ZVVFQUUmY2lkPUNBUVMwUUVBQmF1Z2ZWZXRGdjJyOVJVb1AwMDFoWlpRYm5EejE2d2UxVHJPYVNkc28tQXk1MmVJZU9ldmk5TUI0MmRNaGxkUU1aTEFzejJJYm1YRTM3bUFvOWlnWkk5UHNZZzJITk5fQnd5VldLM0hjM2xfRHZnbEV0REFSNlBuQTJ3QVBnRVpGV3dhMEFCUmxEU01fbnRaZ0lFNXl2d1VYN1pEZi1NTXpBYjEwdDhnT1FsemRFc19ZSnlTMjhHNjBEXzRfWFdkcHEwaFl2aHVLSG85MUJqU3Axb3F1UTlyNWo0eV9xR2N4T2hRRnVXLVgyYnM1Y2w1dnVkeENESXZlMW5MTk5sVTdJaHZZeXNoWHVtY0R6NkpteGItc0JnQhIAGgAgASgAMAQ4ABoeChpDT1gweTRTanRwUURGV3M2UkFnZEJZUVB6QRAF" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cn5bQpW8EaqWODuv0kPIPhYi-4Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0JOrTFdpCHRI1F8-STbLHvXskRubZRdtCs0e9yST5avT0vhaj7oBn2Hp59bTBYYIvJKAMfZfBsUf8E0FXQRxAzURo8gl1eSyPkPOAuGWOJ88RbwCX66yQVux7_sRHRwJcO-fKNDoNHBSvyihf7zqfMwK5aN5_TYEKjF1bx_X6BgX_CdBrTqkue7x4OSZ3VQwKgLRY9ZDOi1OHFunG5rPj7YeVG1weWjK8_dwJ2t-9xasHBpgY_St2fDKCk8UssJmkTXz7wBG90NKPhof4LZBrPwqegI5DC6GK_zY8P_ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljE1cuEo7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwj4-suEo7aUAxVrOkQIHQWED8zwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE&num=1&cid=CAQS0QEABaugfVetFv2r9RUoP001hZZQbnDz16we1TrOaSdso-Ay52eIeOevi9MB42dMhldQMZLAsz2IbmXE37mAo9igZI9PsYg2HNN_BwyVWK3Hc3l_DvglEtDAR6PnA2wAPgEZFWwa0ABRlDSM_ntZgIE5yvwUX7ZDf-MMzAb10t8gOQlzdEs_YJyS28G60D_4_XWdpq0hYvhuKHo91BjSp1oquQ9r5j4y_qGcxOhQFuW-X2bs5cl5vudxCDIve1nLNNlU7IhvYyshXumcDz6Jmxb-sBgB&sig=AOD64_2gOltBiW21bcsLs2ZGVoRtOwAhaA&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cn5bQpW8EaqWODuv0kPIPhYi-4Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0JOrTFdpCHRI1F8-STbLHvXskRubZRdtCs0e9yST5avT0vhaj7oBn2Hp59bTBYYIvJKAMfZfBsUf8E0FXQRxAzURo8gl1eSyPkPOAuGWOJ88RbwCX66yQVux7_sRHRwJcO-fKNDoNHBSvyihf7zqfMwK5aN5_TYEKjF1bx_X6BgX_CdBrTqkue7x4OSZ3VQwKgLRY9ZDOi1OHFunG5rPj7YeVG1weWjK8_dwJ2t-9xasHBpgY_St2fDKCk8UssJmkTXz7wBG90NKPhof4LZBrPwqegI5DC6GK_zY8P_ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljE1cuEo7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwj4-suEo7aUAxVrOkQIHQWED8zwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE&num=1&cid=CAQS0QEABaugfVetFv2r9RUoP001hZZQbnDz16we1TrOaSdso-Ay52eIeOevi9MB42dMhldQMZLAsz2IbmXE37mAo9igZI9PsYg2HNN_BwyVWK3Hc3l_DvglEtDAR6PnA2wAPgEZFWwa0ABRlDSM_ntZgIE5yvwUX7ZDf-MMzAb10t8gOQlzdEs_YJyS28G60D_4_XWdpq0hYvhuKHo91BjSp1oquQ9r5j4y_qGcxOhQFuW-X2bs5cl5vudxCDIve1nLNNlU7IhvYyshXumcDz6Jmxb-sBgB&sig=AOD64_2gOltBiW21bcsLs2ZGVoRtOwAhaA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cn5bQpW8EaqWODuv0kPIPhYi-4Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0JOrTFdpCHRI1F8-STbLHvXskRubZRdtCs0e9yST5avT0vhaj7oBn2Hp59bTBYYIvJKAMfZfBsUf8E0FXQRxAzURo8gl1eSyPkPOAuGWOJ88RbwCX66yQVux7_sRHRwJcO-fKNDoNHBSvyihf7zqfMwK5aN5_TYEKjF1bx_X6BgX_CdBrTqkue7x4OSZ3VQwKgLRY9ZDOi1OHFunG5rPj7YeVG1weWjK8_dwJ2t-9xasHBpgY_St2fDKCk8UssJmkTXz7wBG90NKPhof4LZBrPwqegI5DC6GK_zY8P_ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljE1cuEo7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwj4-suEo7aUAxVrOkQIHQWED8zwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE&num=1&cid=CAQS0QEABaugfVetFv2r9RUoP001hZZQbnDz16we1TrOaSdso-Ay52eIeOevi9MB42dMhldQMZLAsz2IbmXE37mAo9igZI9PsYg2HNN_BwyVWK3Hc3l_DvglEtDAR6PnA2wAPgEZFWwa0ABRlDSM_ntZgIE5yvwUX7ZDf-MMzAb10t8gOQlzdEs_YJyS28G60D_4_XWdpq0hYvhuKHo91BjSp1oquQ9r5j4y_qGcxOhQFuW-X2bs5cl5vudxCDIve1nLNNlU7IhvYyshXumcDz6Jmxb-sBgB&sig=AOD64_2gOltBiW21bcsLs2ZGVoRtOwAhaA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cn5bQpW8EaqWODuv0kPIPhYi-4Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0JOrTFdpCHRI1F8-STbLHvXskRubZRdtCs0e9yST5avT0vhaj7oBn2Hp59bTBYYIvJKAMfZfBsUf8E0FXQRxAzURo8gl1eSyPkPOAuGWOJ88RbwCX66yQVux7_sRHRwJcO-fKNDoNHBSvyihf7zqfMwK5aN5_TYEKjF1bx_X6BgX_CdBrTqkue7x4OSZ3VQwKgLRY9ZDOi1OHFunG5rPj7YeVG1weWjK8_dwJ2t-9xasHBpgY_St2fDKCk8UssJmkTXz7wBG90NKPhof4LZBrPwqegI5DC6GK_zY8P_ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljE1cuEo7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwj4-suEo7aUAxVrOkQIHQWED8zwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE&num=1&cid=CAQS0QEABaugfVetFv2r9RUoP001hZZQbnDz16we1TrOaSdso-Ay52eIeOevi9MB42dMhldQMZLAsz2IbmXE37mAo9igZI9PsYg2HNN_BwyVWK3Hc3l_DvglEtDAR6PnA2wAPgEZFWwa0ABRlDSM_ntZgIE5yvwUX7ZDf-MMzAb10t8gOQlzdEs_YJyS28G60D_4_XWdpq0hYvhuKHo91BjSp1oquQ9r5j4y_qGcxOhQFuW-X2bs5cl5vudxCDIve1nLNNlU7IhvYyshXumcDz6Jmxb-sBgB&sig=AOD64_2gOltBiW21bcsLs2ZGVoRtOwAhaA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cn5bQpW8EaqWODuv0kPIPhYi-4Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0JOrTFdpCHRI1F8-STbLHvXskRubZRdtCs0e9yST5avT0vhaj7oBn2Hp59bTBYYIvJKAMfZfBsUf8E0FXQRxAzURo8gl1eSyPkPOAuGWOJ88RbwCX66yQVux7_sRHRwJcO-fKNDoNHBSvyihf7zqfMwK5aN5_TYEKjF1bx_X6BgX_CdBrTqkue7x4OSZ3VQwKgLRY9ZDOi1OHFunG5rPj7YeVG1weWjK8_dwJ2t-9xasHBpgY_St2fDKCk8UssJmkTXz7wBG90NKPhof4LZBrPwqegI5DC6GK_zY8P_ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljE1cuEo7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwj4-suEo7aUAxVrOkQIHQWED8zwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE&num=1&cid=CAQS0QEABaugfVetFv2r9RUoP001hZZQbnDz16we1TrOaSdso-Ay52eIeOevi9MB42dMhldQMZLAsz2IbmXE37mAo9igZI9PsYg2HNN_BwyVWK3Hc3l_DvglEtDAR6PnA2wAPgEZFWwa0ABRlDSM_ntZgIE5yvwUX7ZDf-MMzAb10t8gOQlzdEs_YJyS28G60D_4_XWdpq0hYvhuKHo91BjSp1oquQ9r5j4y_qGcxOhQFuW-X2bs5cl5vudxCDIve1nLNNlU7IhvYyshXumcDz6Jmxb-sBgB&sig=AOD64_2gOltBiW21bcsLs2ZGVoRtOwAhaA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cn5bQpW8EaqWODuv0kPIPhYi-4Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0JOrTFdpCHRI1F8-STbLHvXskRubZRdtCs0e9yST5avT0vhaj7oBn2Hp59bTBYYIvJKAMfZfBsUf8E0FXQRxAzURo8gl1eSyPkPOAuGWOJ88RbwCX66yQVux7_sRHRwJcO-fKNDoNHBSvyihf7zqfMwK5aN5_TYEKjF1bx_X6BgX_CdBrTqkue7x4OSZ3VQwKgLRY9ZDOi1OHFunG5rPj7YeVG1weWjK8_dwJ2t-9xasHBpgY_St2fDKCk8UssJmkTXz7wBG90NKPhof4LZBrPwqegI5DC6GK_zY8P_ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljE1cuEo7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwj4-suEo7aUAxVrOkQIHQWED8zwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE&num=1&cid=CAQS0QEABaugfVetFv2r9RUoP001hZZQbnDz16we1TrOaSdso-Ay52eIeOevi9MB42dMhldQMZLAsz2IbmXE37mAo9igZI9PsYg2HNN_BwyVWK3Hc3l_DvglEtDAR6PnA2wAPgEZFWwa0ABRlDSM_ntZgIE5yvwUX7ZDf-MMzAb10t8gOQlzdEs_YJyS28G60D_4_XWdpq0hYvhuKHo91BjSp1oquQ9r5j4y_qGcxOhQFuW-X2bs5cl5vudxCDIve1nLNNlU7IhvYyshXumcDz6Jmxb-sBgB&sig=AOD64_2gOltBiW21bcsLs2ZGVoRtOwAhaA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cn5bQpW8EaqWODuv0kPIPhYi-4Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0JOrTFdpCHRI1F8-STbLHvXskRubZRdtCs0e9yST5avT0vhaj7oBn2Hp59bTBYYIvJKAMfZfBsUf8E0FXQRxAzURo8gl1eSyPkPOAuGWOJ88RbwCX66yQVux7_sRHRwJcO-fKNDoNHBSvyihf7zqfMwK5aN5_TYEKjF1bx_X6BgX_CdBrTqkue7x4OSZ3VQwKgLRY9ZDOi1OHFunG5rPj7YeVG1weWjK8_dwJ2t-9xasHBpgY_St2fDKCk8UssJmkTXz7wBG90NKPhof4LZBrPwqegI5DC6GK_zY8P_ABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljE1cuEo7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwj4-suEo7aUAxVrOkQIHQWED8zwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE&num=1&cid=CAQS0QEABaugfVetFv2r9RUoP001hZZQbnDz16we1TrOaSdso-Ay52eIeOevi9MB42dMhldQMZLAsz2IbmXE37mAo9igZI9PsYg2HNN_BwyVWK3Hc3l_DvglEtDAR6PnA2wAPgEZFWwa0ABRlDSM_ntZgIE5yvwUX7ZDf-MMzAb10t8gOQlzdEs_YJyS28G60D_4_XWdpq0hYvhuKHo91BjSp1oquQ9r5j4y_qGcxOhQFuW-X2bs5cl5vudxCDIve1nLNNlU7IhvYyshXumcDz6Jmxb-sBgB&sig=AOD64_2gOltBiW21bcsLs2ZGVoRtOwAhaA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5fTLhKO2lAMVazpECB0FhA_MEAEYASAAEgKH6PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXE9MuVQTmyJbXcuK57vs1Xhi2EcAlFdxMgaoeaFWKBOj6GMhLuq00I_WzPhrMAvPhdLNDhGSHKkZd2dQo3o1vqFwurjkJrxNcu5orHshSQ7OuJMDTJwyd_amm9UXJQe9Jv8g_CGTmi_00aZ-q_ILoiHUuoV4sDUFqw6CFd5Gvq8QUM1KmuJiXRxYfoyL37qW2I8XH__1DLY0c3W-V1CEMdJTdsSpQ-x9cTiQ4ll8WKGW8wwGFaxmhqkn2nGNC2BVHMmgjWhhWdgXPNg_Tek5FX4gPVLL4HsDSXsegkHfNhuwmEAJs95mD0OiDfcLt79blD1Q_n-1thqopZqyoPhyvF5sKfGPbZw3Zy-TPLvrJdS1Ze7-1Mh-OUkaV8YB2UG1ekLKjW6jgXGW86SLKu5CK1ZJMQbgVLSIUyJPmqsq2LMa4vTPH2FMmpFGx1A3ya-ru5Dw6drQDO9nDxMjHwWK-uA2Rlro9Bb4e8k__FZawfIT-Qat8lUPDd8TUXFQl3sQYdVmA2nxEZxcJLnBrgxJ47UYWYUguVKSXKTWfRJrC-ienO7AVnka4ADO2tWzEF0xQQjaABaN4mrGIpVHJXkXw_NrdDh079Gd898lN0NpzxF1uGcRHb6Oj_aZFNryKcxU83FiJwSu4NtDeb42B3nhVFBJJXKLH_sSKsjB_zV0zB61q8uMIYZPxJU7PrRdc4j361l5NRro5JmNYAyA-nGy1hORu4bO6j9DIaNZPAYH8CNgXNLownrAOsGWs-W4oXCliAMOnZc2GQL1VwH88iSFeeVEpHf3F-eVf9kvKIY3Stit8WBCwwNjNoWyxZGZELAbkV6nL625nSQfRa7Jy_0hFhddL53Mhlab9jgW0M1nERiyJqOtc7R11sggjlbeTa5zdaUaRZ91GetghsadZ1Qz1qbRxWdiOfYLnhzS2Z9eq8nV8Km8WO8PTyMHwYXV9nttVirSRRB6f8Tvj28gV-3FneNd35bnrtIWAy5TC_CIZYS7mY0eHlNGmzJKkJLivm7HCOBIESxloKKagRPTKCUVcGjgIdsqr3QyWMmHleUNvS7VZ5aEXwcmixiZVstaAsUUHtKUHkxoOZaysvcSWvsNYFtObU_aNoGjsCDx-iuw9f_HoiAPu3SqmYZ9BeATZcBGK8AaTrFoPqFeUUVU_my_6h8DUnDErLgyx-0EliyaWTpV1xxVCghbK12OQAWdyOjprj37DK-Mgp1bQFvlvsCRcH1p9gQ6QFExV0eT7_V0ihkYSWjgUnWQV8u8UXBBqI5h_jTy1PotrdDvXco-kgYKiTjRvcBzgk-ZdxuxJMaAvtl41birQz0ZLNUE_0_ksarh6qZFpbSrm3TX03cdjIlvzLwyAPQ_1XhA4lCJ8Cof_ySQPaGSFxWdpEedYjk1DYsmlUOLhG1B_2ebZ9bHNrZCDxHfNXtjupexv70OpgN_u9oHXUt-1xjtvF_OlyITw8rWNMWRu80TlJFdQ2FjypVUJgQna4fWzkx9HQVFIGq3p4A2SJnhsNRW_c2yKMFqlEC_g5XhnLUiP1sufpR08ryY-oPDrqQFuCaIPkthvsi0a8LsjYUSrfmxOEV2u97mRN1AKCisxcb6u-TIWuvQwAKapD5DE6HJAIWfFMw4WmY_HOHwGBx7KbmToaSMemlDsRyc5MX4_ryngkVpP9se74WUMhZzR8lLz8mkqzNFD3JIyyGQyxSi_gg4i6myaqsRTAv7rliTG_dpy8jTLF7UW1u2X-Os4inV2ZNVZTYjYt_PGy8zOKORkdMyUOONmkEWrZ28YwT6BnKbEWhSLOGAp98w9if_3VYuWRGJneaLN7LEVfiDfc7uN-ePVPzFZIJKOMDFrYFkmijy06HNiVEl7GwM5CDweq2UONRS75qRtuQW4FqEF8KmPXM-_Iwl-HN6YFZfTtORG6ppd3zeD_zP_Dt-jv7MLKTSnNL22kxL6kwP0nZudVTAc9mJtEh5LaOe1_r6Qr4gLLXK7QZdI2HS7hB4L0KV8-r4E8aMC6-TvIi1u15vQB_MnePhbF7OTYsTxBGcV2TDlsSgKyIbiA_CAiAwJO4F17HfNbCmKCQf1D9YOxpvP3XUiZNVoQUSPI0UM-RBr-RTKBd4qjr9jMFlCrfmty6wYuanvjkKGdxsAtIzJMdUEEqqiJ46-uENwBVhitr56zzrgY149zyoCjSASmilM1zQNVud5SfwYzuu0LdLHGHmvc6iSGMl7LmhWKSTHJtzL68OIw1etlL-HbbhcnVgPnbQZ-RTj11ayp0l7czq-o5_9wywqbYmtnVcocC43fOym4pkkji4g0iukn9xaD5BuHTE17Lt77-NKqXpCo2H2kTQFd6YIz0bbp1gjIX5NC_a_k5UA-GXHMYzfEUZnfOuns81XEPet-2T66YuXFgvvUXCKq0HlTGKpZa5ZqTNJxX_ovEocHUcah7vnCyw&opi=122715837)

A BMC watchdog timer is part of the Intelligent Platform Management Interface (IPMI) specification and is only available to BMCs that are compliant with IPMI. When a BMC watchdog timer is started, it begins counting down to zero from some positive number of seconds. When the timer hits zero, the timer will execute a pre-configured pre-timeout interrupt and/or timeout action.

In order to stop the pre-timeout interrupt or timeout action from being executed, the watchdog timer must be periodically reset back to its initial beginning value.

The BMC watchdog timer automatically stops itself when the machine is rebooted. Therefore, when a machine is brought up, the BMC watchdog timer must be setup again before it can be used.

Typically, a BMC watchdog timer is used to automatically reset a machine that has crashed. When the operating system first starts up, the BMC timer is set to its initial countdown value. At periodic intervals, when the operating system is functioning properly, the watchdog timer can be reset by the OS or a userspace program. Thus, the timer never counts down to zero. When the system crashes, the timer cannot be reset by the OS or userspace program. Eventually, the timer will countdown to zero and reset the machine.

See EXAMPLES below for examples of how bmc-watchdog is commonly used.

## Commands

The following commands are available to **bmc-watchdog.**

**-s** , **--set**
: Set BMC Watchdog Configuration. BMC watchdog timer configuration values can be set using the set command options listed below under SET OPTIONS. If a particular configuration parameter is not specified on the command line, the current configuration of that parameter will not be changed.

**-g** , **--get**
: Get BMC Watchdog Configuration and State. The current configuration and state is printed to standard output.

**-r** , **--reset**
: Reset BMC Watchdog Timer.

**-t** , **--start**
: Start BMC Watchdog Timer. Does nothing if the timer is currently running. Identical to **--reset command when the timer is stopped with the exception of the start command options listed below under START OPTIONS.**

**-y** , **--stop**
: Stop BMC Watchdog Timer. Stops the current timer.

**-c** , **--clear**
: Clear BMC Watchdog Configuration. Clears all configuration values for the watchdog timer, except for timer use, which is kept at its current value.

**-d** , **--daemon**
: Run **bmc-watchdog** as a daemon. Configurable BMC watchdog timer options are listed below under DAEMON OPTIONS. The configuration values are set once, then the daemon will reset the timer at specified periodic intervals. Everytime the BMC watchdog timer is reset, a log entry will be generated in the bmc-watchdog log. The default log is stored at /var/log/freeipmi/bmc-watchdog.log. The daemon can be stopped using the **--stop** command, **--clear** command, or by setting the stop_timer flag on the **--set** command.

## General Options

The following options are general options for configuring IPMI communication and executing general tool commands. These options are generic and can be used by any command.

**-D** , **--driver-type** = *IPMIDRIVER*
: Specify the driver type to use instead of doing an auto selection. The currently available inband drivers are KCS, SSIF, OPENIPMI, and SUNBMC (SUNBMC is currently experimental).

**--disable-auto-probe**
: Do not probe in-band IPMI devices for default settings.

**--driver-address** = *DRIVER-ADDRESS*
: Specify the in-band driver address to be used instead of the probed value. *DRIVER-ADDRESS* should be prefixed with "0x" for a hex value and '0' for an octal value.

**--driver-device** = *DEVICE*
: Specify the in-band driver device path to be used instead of the probed path.

**--register-spacing** =REGISTER-SPACING
: Specify the in-band driver register spacing instead of the probed value.

**-f STRING** , **--logfile=** *FILE*
: Specify an alternate logfile from the default of /var/log/freeipmi/bmc-watchdog.log.

**-n** , **--no-logging**
: Turns off all logging done by **bmc-watchdog.**

**--config-file** = *FILE*
: Specify an alternate configuration file.

**-W** , **--workaround-flags** = *WORKAROUNDS*
: Specify workarounds to vendor compliance issues. Multiple workarounds can be specified separated by commas. See WORKAROUNDS below for a list of available workarounds.

**--debug**
: Turn on debugging.

**-?** , **--help**
: Output a help list and exit.

**--usage**
: Output a usage message and exit.

**-V** , **--version**
: Output the program version and exit.

## Set Options

The following options can be used by the set command to set or clear various BMC watchdog configuration parameters.

**-u INT** , **--timer-use=** *INT*
: Set timer use. The timer use value can be set to one of the following: 1 = BIOS FRB2, 2 = BIOS POST, 3 = OS_LOAD, 4 = SMS OS, 5 = OEM.

**-m INT** , **--stop-timer=** *INT*
: Set Stop Timer Flag. A flag value of 0 stops the current BMC watchdog timer. A value of 1 doesn't turn off the current watchdog timer.

**-l INT** , **--log=INT**
: Set Log Flag. A flag value of 0 turns logging on. A value of 1 turns logging off.

**-a INT** , **--timeout-action=** *INT*
: Set timeout action. The timeout action can be set to one of the following: 0 = No action, 1 = Hard Reset, 2 = Power Down, 3 = Power Cycle.

**-p INT** , **--pre-timeout-interrupt=** *INT*
: Set pre-timeout interrupt. The pre timeout interrupt can be set to one of the following: 0 = None, 1 = SMI, 2 = NMI, 3 = Messaging Interrupt.

**-z SECS** , **--pre-timeout-interval=** *SECONDS*
: Set pre-timeout interval in seconds.

**-F** , **--clear-bios-frb2**
: Clear BIOS FRB2 Timer Use Flag.

**-P** , **--clear-bios-post**
: Clear BIOS POST Timer Use Flag.

**-L** , **--clear-os-load**
: Clear OS Load Timer Use Flag.

**-S** , **--clear-sms-os**
: Clear SMS/OS Timer Use Flag.

**-O** , **--clear-oem**
: Clear OEM Timer Use Flag.

**-i SECS** , **--initial-countdown=** *SECONDS*
: Set initial countdown in seconds.

**-w** , **--start-after-set**
: Start timer after set command if timer is stopped. This is typically used when **bmc-watchdog** is used as a cronjob. This can be used to automatically start the timer after it has been set the first time.

**-x** , **--reset-after-set**
: Reset timer after set command if timer is running.

**-j** , **--start-if-stopped**
: Don't execute set command if timer is stopped, just start timer.

**-k** , **--reset-if-running**
: Don't execute set command if timer is running, just reset timer. This is typically used when **bmc-watchdog** is used as a cronjob. This can be used to reset the timer after it has been initially started.

## Start Options

The following options can be used by the start command.

**-G INT** , **--gratuitous-arp=** *INT*
: Suspend or don't suspend gratuitous ARPs while the BMC timer is running. A flag value of 1 suspends gratuitous ARPs. A value of 0 will not suspend gratuitous ARPs. If this option is not specified, gratuitous ARPs will not be suspended.

**-A INT** , **--arp-response=** *INT*
: Suspend or don't suspend BMC-generated ARP responses while the BMC timer is running. A flag value of 1 suspends ARP responses. A value of 0 will not suspend ARP responses. If this option is not specified, ARP responses will not be suspended.

## Daemon Options

The following options can be used by the daemon command to set the initial BMC watchdog configuration parameters.

**-u INT** , **--timer-use=** *INT*
: Set timer use. The timer use value can be set to one of the following: 1 = BIOS FRB2, 2 = BIOS POST, 3 = OS_LOAD, 4 = SMS OS, 5 = OEM.

**-l INT** , **--log=** *INT*
: Set Log Flag. A flag value of 0 turns logging on. A value of 1 turns logging off.

**-a INT** , **--timeout-action=** *INT*
: Set timeout action. The timeout action can be set to one of the following: 0 = No action, 1 = Hard Reset, 2 = Power Down, 3 = Power Cycle.

**-p INT** , **--pre-timeout-interrupt=** *INT*
: Set pre-timeout interrupt. The pre timeout interrupt can be set to one of the following: 0 = None, 1 = SMI, 2 = NMI, 3 = Messaging Interrupt.

**-z SECS** , **--pre-timeout-interval=** *SECONDS*
: Set pre-timeout interval in seconds.

**-F** , **--clear-bios-frb2**
: Clear BIOS FRB2 Timer Use Flag.

**-P** , **--clear-bios-post**
: Clear BIOS POST Timer Use Flag.

**-L** , **--clear-os-load**
: Clear OS Load Timer Use Flag.

**-S** , **--clear-sms-os**
: Clear SMS/OS Timer Use Flag.

**-O** , **--clear-oem**
: Clear OEM Timer Use Flag.

**-i SECS** , **--initial-countdown=** *SECONDS*
: Set initial countdown in seconds.

**-G INT** , **--gratuitous-arp=** *INT*
: Suspend or don't suspend gratuitous ARPs while the BMC timer is running. A flag value of 1 suspends gratuitous ARPs. A value of 0 will not suspend gratuitous ARPs. If this option is not specified, gratuitous ARPs will not be suspended.

**-A INT** , **--arp-response=** *INT*
: Suspend or don't suspend BMC-generated ARP responses while the BMC timer is running. A flag value of 1 suspends ARP responses. A value of 0 will not suspend ARP responses. If this option is not specified, ARP responses will not be suspended.

**-e** , **--reset-period**
: Time interval to wait before resetting timer. The default is 60 seconds.

## Errors

Errors are logged to the bmc-watchdog log.

## Examples

Setup a bmc-watchdog daemon that resets the machine after 15 minutes (900 seconds) if the OS has crashed (see default bmc-watchdog rc script /etc/init.d/bmc-watchdog for a more complete example): bmc-watchdog -d -u 4 -p 0 -a 1 -i 900

## Known Issues

**Bmc-watchdog** may fail to reset the watchdog timer if it is not scheduled properly. It is always recommended that **bmc-watchdog** be executed with a high scheduling priority.

On some machines, the hardware based SMI Handler may disable a processor after a watchdog timer timeout if the timer use is set to something other than SMS/OS.

## Reporting Bugs

Report bugs to <[freeipmi-users@gnu.org](mailto:freeipmi-users@gnu.org)> or <[freeipmi-devel@gnu.org](mailto:freeipmi-devel@gnu.org)>.

## Copyright

Copyright © 2007-2008 Lawrence Livermore National Security, LLC.  
Copyright © 2004-2007 The Regents of the University of California.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## See Also

**[freeipmi](https://linux.die.net/man/7/freeipmi)** (7)

[http://www.gnu.org/software/freeipmi/](http://www.gnu.org/software/freeipmi/)

## Referenced By

**[bmc-config.conf](https://linux.die.net/man/5/bmc-config.conf)** (5), **[freeipmi.conf](https://linux.die.net/man/5/freeipmi.conf)** (5), **[libfreeipmi](https://linux.die.net/man/3/libfreeipmi)** (3)
---
title: tripwire(8) - Linux man page
source: "https://linux.die.net/man/8/tripwire"
---

# tripwire(8) - Linux man page

## Name

tripwire - a file integrity checker for UNIX systems

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNQcTFsS3VmdHBRREZTUEJfUVVkQ0ZFdW9nGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES5hAK1xBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1UmZETHVLR1NNVkIxV1EybG9IcWo3MU0zNGUzWFdlZkIyMHUyeGNqQjM5M1ZYaU83NmJRMXlRTG1udzRuTnZRMXBZenZLODBnZUxObkNlNGJFX0RUaUxZNGNsREpkRm1XbElsTTBtay0zNkFjSVlBUS04Ny1VVGN4RVFBYXc4S0lqZ181NWo1VnZxczgtcXJjNWpmQ2VZUFlNQ1NpYTN4RFFYUmpxeVFvR1hTN2NQZkR2OWVDMjdEMVVBWDNGRFhfUHpTNzB6OEVSVl9DSVBSWmVNbDk3bnV0eWU1VHZhenFYM01sRHdwTUljY25BUTdQRDl2dEFpbUVHT3AtUURGeWtsa2J5M0dxT2I1WkRkRjJITC1ORHo2VmlZSU01eDhUQ1YwTVRsT0JmT0VmbjdwZF80Z1kwVnYwcWdMNHU0MXZyYVBpaDdNRER2M3VCMVc1YWt0LW5TVDFEWXc5N3VzV0NIemdpbDBZejZTRk9Da3J1UXNqajFqVTJzMEt6X2NITmFTU2VHLVFsV2dhRksxeXk1WkFSdVdhb1BCY1NOVkphYXQ4Q1JNSXhEZjhsZkhyWm15aUtpNW1zNXlxUlVlbHVWS3RvYUE0dDVybDd2MTBzTzktVlJSZy0xNTJ1Z1JnMkdCWl9ZNkh4MGdDSUlTeDJJc1FCaDUwVEo0Nk9uQXRWaHZCVGxvUnR6N0prcWs3UWdTZEgzUFhGQ2pwYzI4TU9oLWtOcnkyTWVhQVcxN1h6aUV5c2dSazc4SFlLLUJWSWdVM0RVNkFwei1oRVAyWFQ2ZEZDaXFnMzRFVnI2MzVaVk11NWxNQnp5VzhvX0VtVm1mLV9FUnZaZUVLOU9YOUlBUnRyZmdhdVZxa3NkQXJsU3g1U0hFMjZQbW8xMDhqQUFGNDFfN0VlN1BQTHhUaTBHS1dFNURGZW56c2FoZ1djZmM1U0d4cUxKZjloaVlHQkQ0UGpjTUpXbF9DNlUtR2QteW9NdGxTMnJKU3lMemNVNW9COTZIcjhGZ2I4eHNUX015QWtUeUVkRWQzU2tSMERjdFhvdU8tM1FPR1pfT0VYSnZYV2NpYUE1OG42ajNiQ2doN0RtdGsxVEwyU2NMb010djc1ODllQWs5YnVIYmFQeWE3eE12T2dsU3I4NC12cHd0SkRTYk5jT0NYaUE0MHB2UEQ0N1d4M0Y1UFhOVy0wZTJIbGNmYWR0SHJiYUJNY2xYWUJla2g3ZGRJbElPclo1bmpMb1N5eGJjVG5yUmJWSWUzZm10YnFMbUY3VEs3Qlh6cEc4SEk4VFJ0LVh6LU9fTW5Gb181RXhyZ0xxb1A5b0s2VHktamJNeEFRQWpLdDlrVEIzQ2ZDM2s5UEdHb2hMTjF2TjFfZlhmeFpqcDZvQlN6WENnZDRiTDRkY2lVN1FScHY3WTQwTG9NZGkzMDlDNXFiRUhTeUhIdWc5MjNCQ01odkx4bnc0Y29tOTJ0OGllOTdhaHhWSlZLTWdCTk9wV21xY1BUaGlaYTR1VUxESUl0QTFsallGWm1meURsQXBYR1J6WWotVGZ5NzltM21YQkFyeEJXbzFCNHM3MlU4c3RvT29qQnhVeXhfWkR2aWg2bUVnd0JKTkpiZGlfUWJRZmExN0Nac0MxOFhaZlluR25nQll1V2ZwVDhMamNTZEZaRHVlMTZlUmVza2Vhd1V3VmxhV2tsZllBbGNTRk43QzZ6ZlpxOWx3bFdoZW9KdW45VldaYTE2bXZCTldpakFoRnZxM095RWxFUlQ4NEdNWWUweGY2TFBtN19SWERBMUpPUHltbER4N01zT0V3OTVxQlZYQ3YyNDdPNVA0dHBnOHVnRlFYWThuelowTzhnJnNhaT1BTWZsLVlUUEVjcDFJdTRseWt5RTdTT1pJRUJ1N0xBOU01R1RJZUptM2hQU21QSjBhc0tuYWJjNG1RX1BvNE1pVm9JZlB3RE9UQ3EtUlJha1k5Y01TQ3l0dDZvYi1LcjZadzZkVXRlRmxfSWloakM0YWttcHVhMm91aEVVREhDZkxnVUxOMDhxQkRsMFk2UmJkTTVvT1ZGM3Ayb2hESXJ3ZEc3OURIS3NidkdvUHFWRlljQm10VUI1bU9iOWFZTWMxazZZWDdGdGRqeGVjRjdoVktpcFRFazg2eWZPbFlCYVNHRERyVXpNaFp0eDdyMnNYSndFX1hZSVRZWEdFaTR0N2RBQ0hxd2tUTFlmY0hEaFFWQ1lWUFhNaGlHc3lqNzRIeEZ1MEM5QWo0cE95Tjd0b2o5ZG9TejgtYTJ3bE5wX2pWZ1l4S3JBTUNXRFkzZVlPRlhkZ091aUM5RGpnWTgmc2lnPUNnMEFyS0pTekwyREVOUGVvX242RUFFJmNpZD1DQVFTMGdFQUJhdWdmWTdQRDZfbFpFaXR1dm1WX1hxUE1kQURYNDRRY1FVTTR4OVZNQl9BejZySUNNZHBBOW9WU1FFdEY3WGZIVHVXWkxGTDBmSXpnRG1PYnpXQVpWdVoybFluNjJoRGF1UFFjQnhNbWpDZVVrVkFUWUptSEctQWxwRXp2dzhsdTk3bkZlOVhSNHlUeGdDWWxDbUlZSTlTZzZwLXU2MF9xQWE3dHI0ZG5Ld19WQURVNEZncW1IeXFFSEFDc2dEa0dzQ2EtWDMzVS1sWDVXUmV3aG5RN0pVSVU3b245cFA5Sm9zTzNjVmhIblgwT0p0czY2NENJd3FqcUY5R3FUWDlqd1VHcWR5MmtwbTAxWFFvV3JwRlpDVVlBURIAGgAgASgAMAQ4ABoeChpDUHExbEt1ZnRwUURGU1BCX1FVZENGRXVvZxAF" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJ6lnxGsEavrDFqOC998PiKK5kQqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0C4au6MIXBrSp8mqCXcj1tL8Bs3339rJ6r21jcCNkWF-rcOefte3VGAMXNQ9c4N_eGYr_fdLykM5yNvj4HhzI5qkOZIcfEmCgBrj5M3NAh7xXCt5ay1jJzjORm-D3fuVFMfxvLH7UtTngMBzb62bGUpyRFCmRGrNwpqz1T95bgnz5jc9z0dROUG8c18l-j-Sbi-6TZpn3OVDDTfaf2Lo7EbW95X-x6wijNJKIPCNZQ5Wdxi0LnC5TUzvuF919zG7vMHIKDi-tYgc_6vIb5npCing3vsoagvDcXAgicLABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibm5Srn7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjpu5Srn7aUAxUjwf0FHQhRLqLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE&num=1&cid=CAQS0gEABaugfY7PD6_lZEituvmV_XqPMdADX44QcQUM4x9VMB_Az6rICMdpA9oVSQEtF7XfHTuWZLFL0fIzgDmObzWAZVuZ2lYn62hDauPQcBxMmjCeUkVATYJmHG-AlpEzvw8lu97nFe9XR4yTxgCYlCmIYI9Sg6p-u60_qAa7tr4dnKw_VADU4FgqmHyqEHACsgDkGsCa-X33U-lX5WRewhnQ7JUIU7on9pP9JosO3cVhHnX0OJts664CIwqjqF9GqTX9jwUGqdy2kpm01XQoWrpFZCUYAQ&sig=AOD64_0PBsoQUIV3vV8uJBut6IOr9VJ3bg&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJ6lnxGsEavrDFqOC998PiKK5kQqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0C4au6MIXBrSp8mqCXcj1tL8Bs3339rJ6r21jcCNkWF-rcOefte3VGAMXNQ9c4N_eGYr_fdLykM5yNvj4HhzI5qkOZIcfEmCgBrj5M3NAh7xXCt5ay1jJzjORm-D3fuVFMfxvLH7UtTngMBzb62bGUpyRFCmRGrNwpqz1T95bgnz5jc9z0dROUG8c18l-j-Sbi-6TZpn3OVDDTfaf2Lo7EbW95X-x6wijNJKIPCNZQ5Wdxi0LnC5TUzvuF919zG7vMHIKDi-tYgc_6vIb5npCing3vsoagvDcXAgicLABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibm5Srn7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjpu5Srn7aUAxUjwf0FHQhRLqLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE&num=1&cid=CAQS0gEABaugfY7PD6_lZEituvmV_XqPMdADX44QcQUM4x9VMB_Az6rICMdpA9oVSQEtF7XfHTuWZLFL0fIzgDmObzWAZVuZ2lYn62hDauPQcBxMmjCeUkVATYJmHG-AlpEzvw8lu97nFe9XR4yTxgCYlCmIYI9Sg6p-u60_qAa7tr4dnKw_VADU4FgqmHyqEHACsgDkGsCa-X33U-lX5WRewhnQ7JUIU7on9pP9JosO3cVhHnX0OJts664CIwqjqF9GqTX9jwUGqdy2kpm01XQoWrpFZCUYAQ&sig=AOD64_0PBsoQUIV3vV8uJBut6IOr9VJ3bg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJ6lnxGsEavrDFqOC998PiKK5kQqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0C4au6MIXBrSp8mqCXcj1tL8Bs3339rJ6r21jcCNkWF-rcOefte3VGAMXNQ9c4N_eGYr_fdLykM5yNvj4HhzI5qkOZIcfEmCgBrj5M3NAh7xXCt5ay1jJzjORm-D3fuVFMfxvLH7UtTngMBzb62bGUpyRFCmRGrNwpqz1T95bgnz5jc9z0dROUG8c18l-j-Sbi-6TZpn3OVDDTfaf2Lo7EbW95X-x6wijNJKIPCNZQ5Wdxi0LnC5TUzvuF919zG7vMHIKDi-tYgc_6vIb5npCing3vsoagvDcXAgicLABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibm5Srn7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjpu5Srn7aUAxUjwf0FHQhRLqLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE&num=1&cid=CAQS0gEABaugfY7PD6_lZEituvmV_XqPMdADX44QcQUM4x9VMB_Az6rICMdpA9oVSQEtF7XfHTuWZLFL0fIzgDmObzWAZVuZ2lYn62hDauPQcBxMmjCeUkVATYJmHG-AlpEzvw8lu97nFe9XR4yTxgCYlCmIYI9Sg6p-u60_qAa7tr4dnKw_VADU4FgqmHyqEHACsgDkGsCa-X33U-lX5WRewhnQ7JUIU7on9pP9JosO3cVhHnX0OJts664CIwqjqF9GqTX9jwUGqdy2kpm01XQoWrpFZCUYAQ&sig=AOD64_0PBsoQUIV3vV8uJBut6IOr9VJ3bg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJ6lnxGsEavrDFqOC998PiKK5kQqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0C4au6MIXBrSp8mqCXcj1tL8Bs3339rJ6r21jcCNkWF-rcOefte3VGAMXNQ9c4N_eGYr_fdLykM5yNvj4HhzI5qkOZIcfEmCgBrj5M3NAh7xXCt5ay1jJzjORm-D3fuVFMfxvLH7UtTngMBzb62bGUpyRFCmRGrNwpqz1T95bgnz5jc9z0dROUG8c18l-j-Sbi-6TZpn3OVDDTfaf2Lo7EbW95X-x6wijNJKIPCNZQ5Wdxi0LnC5TUzvuF919zG7vMHIKDi-tYgc_6vIb5npCing3vsoagvDcXAgicLABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibm5Srn7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjpu5Srn7aUAxUjwf0FHQhRLqLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE&num=1&cid=CAQS0gEABaugfY7PD6_lZEituvmV_XqPMdADX44QcQUM4x9VMB_Az6rICMdpA9oVSQEtF7XfHTuWZLFL0fIzgDmObzWAZVuZ2lYn62hDauPQcBxMmjCeUkVATYJmHG-AlpEzvw8lu97nFe9XR4yTxgCYlCmIYI9Sg6p-u60_qAa7tr4dnKw_VADU4FgqmHyqEHACsgDkGsCa-X33U-lX5WRewhnQ7JUIU7on9pP9JosO3cVhHnX0OJts664CIwqjqF9GqTX9jwUGqdy2kpm01XQoWrpFZCUYAQ&sig=AOD64_0PBsoQUIV3vV8uJBut6IOr9VJ3bg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJ6lnxGsEavrDFqOC998PiKK5kQqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0C4au6MIXBrSp8mqCXcj1tL8Bs3339rJ6r21jcCNkWF-rcOefte3VGAMXNQ9c4N_eGYr_fdLykM5yNvj4HhzI5qkOZIcfEmCgBrj5M3NAh7xXCt5ay1jJzjORm-D3fuVFMfxvLH7UtTngMBzb62bGUpyRFCmRGrNwpqz1T95bgnz5jc9z0dROUG8c18l-j-Sbi-6TZpn3OVDDTfaf2Lo7EbW95X-x6wijNJKIPCNZQ5Wdxi0LnC5TUzvuF919zG7vMHIKDi-tYgc_6vIb5npCing3vsoagvDcXAgicLABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibm5Srn7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjpu5Srn7aUAxUjwf0FHQhRLqLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE&num=1&cid=CAQS0gEABaugfY7PD6_lZEituvmV_XqPMdADX44QcQUM4x9VMB_Az6rICMdpA9oVSQEtF7XfHTuWZLFL0fIzgDmObzWAZVuZ2lYn62hDauPQcBxMmjCeUkVATYJmHG-AlpEzvw8lu97nFe9XR4yTxgCYlCmIYI9Sg6p-u60_qAa7tr4dnKw_VADU4FgqmHyqEHACsgDkGsCa-X33U-lX5WRewhnQ7JUIU7on9pP9JosO3cVhHnX0OJts664CIwqjqF9GqTX9jwUGqdy2kpm01XQoWrpFZCUYAQ&sig=AOD64_0PBsoQUIV3vV8uJBut6IOr9VJ3bg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJ6lnxGsEavrDFqOC998PiKK5kQqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0C4au6MIXBrSp8mqCXcj1tL8Bs3339rJ6r21jcCNkWF-rcOefte3VGAMXNQ9c4N_eGYr_fdLykM5yNvj4HhzI5qkOZIcfEmCgBrj5M3NAh7xXCt5ay1jJzjORm-D3fuVFMfxvLH7UtTngMBzb62bGUpyRFCmRGrNwpqz1T95bgnz5jc9z0dROUG8c18l-j-Sbi-6TZpn3OVDDTfaf2Lo7EbW95X-x6wijNJKIPCNZQ5Wdxi0LnC5TUzvuF919zG7vMHIKDi-tYgc_6vIb5npCing3vsoagvDcXAgicLABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibm5Srn7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjpu5Srn7aUAxUjwf0FHQhRLqLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE&num=1&cid=CAQS0gEABaugfY7PD6_lZEituvmV_XqPMdADX44QcQUM4x9VMB_Az6rICMdpA9oVSQEtF7XfHTuWZLFL0fIzgDmObzWAZVuZ2lYn62hDauPQcBxMmjCeUkVATYJmHG-AlpEzvw8lu97nFe9XR4yTxgCYlCmIYI9Sg6p-u60_qAa7tr4dnKw_VADU4FgqmHyqEHACsgDkGsCa-X33U-lX5WRewhnQ7JUIU7on9pP9JosO3cVhHnX0OJts664CIwqjqF9GqTX9jwUGqdy2kpm01XQoWrpFZCUYAQ&sig=AOD64_0PBsoQUIV3vV8uJBut6IOr9VJ3bg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJ6lnxGsEavrDFqOC998PiKK5kQqe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAsMG6Hmsw4M-qAMByAPLBKoE3gFP0C4au6MIXBrSp8mqCXcj1tL8Bs3339rJ6r21jcCNkWF-rcOefte3VGAMXNQ9c4N_eGYr_fdLykM5yNvj4HhzI5qkOZIcfEmCgBrj5M3NAh7xXCt5ay1jJzjORm-D3fuVFMfxvLH7UtTngMBzb62bGUpyRFCmRGrNwpqz1T95bgnz5jc9z0dROUG8c18l-j-Sbi-6TZpn3OVDDTfaf2Lo7EbW95X-x6wijNJKIPCNZQ5Wdxi0LnC5TUzvuF919zG7vMHIKDi-tYgc_6vIb5npCing3vsoagvDcXAgicLABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlibm5Srn7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjpu5Srn7aUAxUjwf0FHQhRLqLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE&num=1&cid=CAQS0gEABaugfY7PD6_lZEituvmV_XqPMdADX44QcQUM4x9VMB_Az6rICMdpA9oVSQEtF7XfHTuWZLFL0fIzgDmObzWAZVuZ2lYn62hDauPQcBxMmjCeUkVATYJmHG-AlpEzvw8lu97nFe9XR4yTxgCYlCmIYI9Sg6p-u60_qAa7tr4dnKw_VADU4FgqmHyqEHACsgDkGsCa-X33U-lX5WRewhnQ7JUIU7on9pP9JosO3cVhHnX0OJts664CIwqjqF9GqTX9jwUGqdy2kpm01XQoWrpFZCUYAQ&sig=AOD64_0PBsoQUIV3vV8uJBut6IOr9VJ3bg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI-rWUq5-2lAMVI8H9BR0IUS6iEAEYASAAEgKzDPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWTeguvnwkMx_nhlMfr8iQaW7yp9oRKcPJE1qF7uVn321KEFkZxotzonWq2VIhPkqQorIKF0zL_B2DUSqrTGO7oaAft52W2byHBNc538lAjYJY3PElYm6NNie3l1bb1CQMBf2l0o2elp1PmABB5XY5lnOfiy8K8w45P8GcWfPaoYaQ0hNUTimVHKxYZ1TzBuZQ5qvUobZf0vEY6AFEuskLe86ymQBECqJMQcoSQvpEPOM8Zx8C50kAiS2IaeZbT2xX9gOguPw6NqoiivkB0_nI4jd-bljPeCEJm1Evg_EFnItOW6PMQNAQ7siVzQZeoyRLjNuS9QWBI_-8qQ2u547xF3SW3YasUx47dK7dluG__7005oMmx8KrBpW78DVvX_NvNVJRQtZBKn28UY9N0geuP9Z0h-oP1zUokpp0x9ujiKMwNZKA0ZKsdjQ7sAMQ8p0UiWHMMjJLIiSqTKPK7TF-sexyAKZdshWrgeJmC_16RmbkmxgxfeNF_5R5kYS-9QbHuejMvz2CbkOopXC69ukWksPADobCpbmzbFK9Z3GL83Te66J3LTR_30MmxpLNdIO8HOUACfirwnPEm66Uz55p0USBpsO4gN-iVyZcWVT9ozzctnbrEZeRqSF0fTd-psvAGFiCSPtPG6zDLpLOM-OrqTOhPFuPxddxuVQy10f820H91-H-zHr5ancs3Nf6EmwroCCC5dstucgiAsmb_qv5W1PJthBvHQfHCd9UxMKvqy528HxHpNW5Zf1BHnJZydi9lcqITo0Ob_wRgbbmMHUE0Bkzr_mR-aSmP_TOWV5Hc1MFTvRFYTjcKjrMNfe6p_pWITVx14qGGaJnvuFfJBtPbgrsdUo118_pqnHL9LPk0Oow4P8m9HgAqkz3LVKYZa1EmNlw24e0LdZLBZ-ux8pw1ogZAQ-R0v6QzTd71YT41zaizDpfKXu9YOrAahC7jietEkkxJ7JWho3k4dP62m6RSuxba1eWW0V4F6NC5d_FBT2ROFvPoHEbbxMJjF_7LFBoCT9cwlSpf843_HZ0VeVziI_aGcXF9BMLNmcYRTFK3-xHtD3z7ql-nnRjfF8i_ycBVCm7mUrImMCyFYA_Ws6TqgC1l_0qnLh2tDWReK3RGGrgVb8Qu4iJJyW9pt1q0DTVet2xr8uxRksNkudZrhRQYTexfhy6VwEX59c5fD01QbqV--CaSd3zTYdo0l_EiGYA7McC7ybFfhu6mA0sq-zBGUqhAx_HcL-yo2k7syr5pTnz-bIamXkbpwnAJO1ZZeN4s-ohB8JzA0fh6aApBkZSZcvRRAuUlBX90knThWA2WsbkYPeuy3DUZe3JLv3vv8bfVNy9LzbCuoyM8TiICbXngOAI-kLmf6FKje5YzE80tHXI_VxUzV2FWKCKSolxrf1yei053okNOUXSTRD5JhCX0uhOdlnEoe-YyDxZ8Hl8oc39AiZ2GFF8EkuZfsQR9SM_cfLPZSIXU3kwq3DUBdwtjDLKUm1T2Gzp_z6S2Ic2PK5ofCJgHkGn708AfKynPEbLIA6rjwewoG2yx4k5WBMOYKDJ8wr0JsO9THq6pEfMoL98ixWMIuKqj0IYIe-L2a9UJJngBv5N07PhIbCaxU9_DpAwRbU4iqKbeHRgIc_WfsCFGXd3UCW3xHNbWOn0n83XDFEHWsN0RSdN9hG9DFU5ArP_axEX87ipDTJLcD1UuPRESDYH0VNHSCPPmrL2Qkjt0a80bQLSClgxmnqvIPQuQKu0WlT-_H_PHnmkh4OhlrLKXBZ-K0h6jo-Tgxu7LkB391ipOpm2MoBmVdq0lux_81KcjFv2lVlZrEFQ95oi2CRiv_i-UB9S3Tc6hWMymawhQO9PSzXN6zl_E3Ch5U3pdstin2Sm8ILHgkRYFEwZGUhoz6NkuicoTQZ8rEdiTWVdL8wvD-zbQREcX1FHWHqor0cqzAYF44OfxHJd00GtGj7_cQCCgRdxaXM9Yo5IHXgc5ZpGcHQw9tbKYAF5L10qi1gYsIkb2EfUuY_4m9L94GQ-4hF8McGuVoIGUtSn_j0LwpQ1SSEUQf0vUBF3wj7dgx5bfwyv36AVLD5fxx_EdLFUiNy39rcFckNmwrTcc952ybfZjNxEcUqfNOlgIj4mDX_KB5mIZbQJWWiZi8nAfqxUgg4NUKnL4YBQbu0hdaMWnBHIZBSRyHT8U0ju7sQ4UiIazBe1IvBUzFui1i2BzPj4cTD0RRZMmCOX6tPCeg5tkPzSpZ1XNAHpSwO8xZziaMRO2H_Z0iroQI_jBV_lFXPq4iCRFTFNC41ueulbOxCUAcxgHHauUu4PDdL8-42tJ8XfiaqcxmOCaObcKK_UAcr_q4XyH1o2hnDhAQva3bd-PSmNhqbZGyvOIbxXNf9RJ_EGuCJiKG8JXMj7xx-CLKxxm33qMV8_e&opi=122715837)

**tripwire** { **-m i** | **--init** } [ *options...* ] **  
tripwire** { **-m c** | **--check** } [ *options...* ]

: [ *object1* [ *object2...* ]]

**tripwire** { **-m u** | **--update** } [ *options...* ] **  
tripwire** { **-m p** | **--update-policy** } [ *options...* ]
: *policyfile.txt*

**tripwire** { **-m t** | **--test** } [ *options...* ]

## Description

**Database Initialization Mode**

Running **tripwire** in Database Initialization mode is typically one of the first steps in setting up *Tripwire* for regular operation. This mode creates a baseline database in the location specified by the DBFILE variable in the *Tripwire* configuration file. The database is essentially a snapshot of the objects residing on the system. During later *Tripwire* integrity checks, this database serves as the basis for comparison.

When run in Database Initialization mode, **tripwire** reads the policy file, generates a database based on its contents, and then cryptographically signs the resulting database. Options can be entered on the command line to specify which policy, configuration, and key files are used to create the database. The filename for the database can be specified as well. If no options are specified, the default values from the current configuration file are used.

**Integrity Checking Mode**

After building the *Tripwire* database, the next step is typically to run **tripwire** in Integrity Checking mode. This mode scans the system for violations, as specified in the policy file. Using the policy file rules, *Tripwire* will compare the state of the current file system against the initial baseline database. An integrity checking report is printed to *stdout* and is saved in the location specified by the REPORTFILE setting in the *Tripwire* configuration file.

The generated report describes each policy file violation in detail, depending on whether the specified file system object was added, deleted, or changed. Each report item lists the properties of the object as it currently resides on the file system, and, if appropriate, the old value stored in the database. If there are differences between the database and the current system, the administrator can either fix the problem by replacing the current file with the correct file (e.g., an intruder replaced */bin/login* ), or update the database to reflect the new file (e.g., a fellow system administrator installed a new version of */usr/local/bin/emacs* ). The ( **-I** or **--interactive** ) option launches an editor that allows the user to update the database quickly. The Database Update mode of **tripwire** can also be used.

**Database Update Mode**

Running **tripwire** in Database Update mode allows any differences between the database and the current system to be reconciled. This will prevent the violation from showing up in future reports. If the reported change is unexpected and potentially malicious, then the changed file should be replaced with the original version. If there is a valid reason for the change, the database must be changed to match the current files.

In Database Update mode, the items to be changed are specified in a "ballot box" in the plain text report that is launched in an editor program. The entries to be updated are specified by leaving the "x" next to each policy violation. After the user exits the editor and provides the correct local passphrase, **tripwire** will update the database. Options to control this operation include the ( **-Z** or **--secure-mode** ) and ( **-a** or **--accept-all** ) flags.

**Policy Update Mode**

Policy update mode is used by **tripwire** to change or update the policy file and to synchronize an earlier database with new policy file information. The filename of the new clear text version of the policy file is specified on the command line. The new policy file is compared to the existing version, and the database is updated according to the new policy rules. Any changes in the database since the last integrity check will be detected and reported. How these violations are interpreted depends on the security mode specified with the ( **-Z** or **--secure-mode** ) option. In **high** security mode (the default), *Tripwire* will print a list of violations and exit without making changes to the database. In **low** security mode, the violations are still reported, but changes to the database are made automatically.

Because the policy and database files are binary-encoded and cryptographically signed, the user will be prompted for the site and local passphrases to change the policy settings. After the database is successfully updated, the database and policy files are re-encoded and signed.

**Test Mode**

Test mode is used to check the operation of the *Tripwire* email notification system. When run in this mode, *Tripwire* will use the email notification settings specified in the configuration file to send a test email message. If MAILMETHOD is set to SMTP, the SMTPHOST and SMTPPORT values will be used to send email. If MAILMETHOD is set to SENDMAIL, the MAILPROGRAM value will be used. If email notification is working correctly, the address specified on the command line will receive the following message:

```
To: user@domain.com
     From: user <user@domain.com>
     Subject: Test email message from Tripwire

    If you receive this message, email notification
     from Tripwire is working correctly.
```

Test mode only tests email notification for the address specified on the command-line, and does not check for errors in the syntax used with the emailto attribute in the policy file.

## Options

**Database Initialization mode:**

: 
  **-m i** , **--init**
  
  Mode selector.

**-v** , **--verbose**
: Verbose output mode. Mutually exclusive with ( **-s** ).

**-s** , **--silent** , **--quiet**
: Silent output mode. Mutually exclusive with ( **-v** ).

**-c** *cfgfile* , **--cfgfile** *cfgfile*
: Use the specified configuration file.

**-p** *polfile* , **--polfile** *polfile*
: Use the specified policy file.

**-d** *database* , **--dbfile** *database*
: Write to the specified database file.

**-S** *sitekey* , **--site-keyfile** *sitekey*
: Use the specified site key file to read the configuration and policy files.

**-L** *localkey* , **--local-keyfile** *localkey*
: Use the specified local key file to write the new database file. Mutually exclusive with ( **-e** ).

**-P** *passphrase* , **--local-passphrase** *passphrase*
: Specifies passphrase to be used with local key to sign the new database. Mutually exclusive with ( **-e** ).

**-e** , **--no-encryption**
: Do not sign the database being stored. The database file will still be compressed and will not be human-readable. Mutually exclusive with ( **-L** ) and ( **-P** ).

______________________________________________________________________________

**Integrity Checking mode:**

: *[ object1* [ *object2...* ]]

**-m c** , **--check**
: Mode selector.

**-I** , **--interactive**
: At the end of integrity checking, the resulting report is opened in an editor where database updates can be easily specified using the ballot boxes included in the report.

**-v** , **--verbose**
: Verbose output mode. Mutually exclusive with ( **-s** ).

**-s** , **--silent** , **--quiet**
: Silent output mode. Mutually exclusive with ( **-v** ).

**-c** *cfgfile* , **--cfgfile** *cfgfile*
: Use the specified configuration file.

**-p** *polfile* , **--polfile** *polfile*
: Use the specified policy file.

**-d** *database* , **--dbfile** *database*
: Use the specified database file.

**-r** *report* , **--twrfile** *report*
: Write the specified report file.

**-S** *sitekey* , **--site-keyfile** *sitekey*
: Use the specified site key file to read the configuration and policy files.

**-L** *localkey* , **--local-keyfile** *localkey*
: Use the specified local key file to read the database file and, if ( **-E** ) is specified, to write the report file.

**-P** *passphrase* , **--local-passphrase** *passphrase*
: Specifies passphrase to be used with local key to sign the database when ( **-I** ) is used, and to sign the report when ( **-E** ) is used. Valid only with ( **-I** ) or ( **-E** ).

**-n** , **--no-tty-output**
: Suppress the report from being printed at the console.

**-V** *editor* , **--visual** *editor*
: Use the specified editor to edit the update ballot boxes. Meaningful only with ( **-I** ).

**-E** , **--signed-report**
: Specifies that the *Tripwire* report will be signed. If no passphrase is specified on the command line, **tripwire** will prompt for the local passphrase.

**-i** *list* , **--ignore** *list*
: Do not compute or compare the properties specified in *list* . Any of the letter codes (abcdgimnprstulCHMS) specified in propertymasks can be excluded. Use of this option overrides information from the policy file. The format to be used for *list* is a double-quoted, comma-delimited list of properties (e.g. *--ignore "p,c,m"* ).

**-l** { *level* | *name* }, **--severity** { *level* | *name* }
: Check only policy rules with severity greater than or equal to the given level. The level may be specified as a number or as a name. Severity names are defined as follows:

Low 33

: 
  Medium
  
  66
  
  High
  
  100
: Mutually exclusive with ( **-R** ).

**-R** *rule* , **--rule-name** *rule*
: Check only the specified policy rule. Mutually exclusive with ( **-l** ).

**-x** *section* , **--section** *section*
: Only check the rules in the specified section of the policy file. For *Tripwire 2.4.1* , FS is the only meaningful argument for this flag.

**-M** , **--email-report**
: Specifies that reports be emailed to the **recipient** (s) designated in the policy file.

**-t** *level* , **--email-report-level** *level*
: Specifies the detail level of email reports, overriding the EMAILREPORTLEVEL variable in the configuration file. *level* must be a number from 0 to 4. Valid only with ( **-M** ).

[ *object1* [ *object2...* ]]
: List of files and directories that should be integrity checked. Default is all files. If files are specified for checking, the **--severity** and **--rule-name** options will be ignored.

______________________________________________________________________________

**Database Update mode:**

: 
  **-m u** , **--update**
  
  Mode selector.

**-v** , **--verbose**
: Verbose output mode. Mutually exclusive with ( **-s** ).

**-s** , **--silent** , **--quiet**
: Silent output mode. Mutually exclusive with ( **-v** ).

**-c** *cfgfile* , **--cfgfile** *cfgfile*
: Use the specified configuration file.

**-p** *polfile* , **--polfile** *polfile*
: Use the specified policy file.

**-d** *database* , **--dbfile** *database*
: Update the specified database file.

**-r** *report* , **--twrfile** *report*
: Read the specified report file.

**-S** *sitekey* , **--site-keyfile** *sitekey*
: Use the specified site key file to read the configuration and policy files.

**-L** *localkey* , **--local-keyfile** *localkey*
: Use the specified local key file to read the database file and report file, and to re-write the database file.

**-P** *passphrase* , **--local-passphrase** *passphrase*
: Specifies passphrase to be used with local key to sign the database.

**-V** *editor* , **--visual** *editor*
: Use the specified editor to edit the update ballot boxes. Mutually exclusive with ( **-a** ).

**-a** , **--accept-all**
: Specifies that all the entries in the report file are updated without prompting. Mutually exclusive with ( **-V** ).

**-Z** { low | high }, **--secure-mode** { low | high }
: 
  Specifies the security level, which affects how certain conditions are handled when inconsistent information is found between the report file and the current database:
  
  High: In **high** security mode, if a file does not match the properties in the report file, Tripwire reports the differences as warnings, and exits without changing the database.
  
  Low: In **low** security mode, inconsistencies are reported as warnings, but the changes are still made to the database.

______________________________________________________________________________

**Policy Update mode:**

: *policyfile.txt*

**-m p** , **--update-policy**
: Mode selector.

**-v** , **--verbose**
: Verbose output mode. Mutually exclusive with ( **-s** ).

**-s** , **--silent** , **--quiet**
: Silent output mode. Mutually exclusive with ( **-v** ).

**-c** *cfgfile* , **--cfgfile** *cfgfile*
: Use the specified configuration file.

**-p** *polfile* , **--polfile** *polfile*
: Write the specified policy file.

**-d** *database* , **--dbfile** *database*
: Use the specified database file.

**-S** *sitekey* , **--site-keyfile** *sitekey*
: Use the specified site key file to read the configuration file, and read and write the policy file.

**-L** *localkey* , **--local-keyfile** *localkey*
: Use the specified local key file to read and write the database file.

**-P** *passphrase* , **--local-passphrase** *passphrase*
: Specifies passphrase to be used with local key to sign the database.

**-Q** *passphrase* , **--site-passphrase** *passphrase*
: Specifies passphrase to be used with site key to sign the new policy file.

**-Z** { low | high }, **--secure-mode** { low | high }
: 
  Specifies the security level, which affects how certain conditions are handled when the existing filesystem does not match the database information. Since the database produced at the end of a policy update becomes the baseline for future integrity checks, this consistency-checking ensures that no substantive filesystem changes have occurred since the last integrity check.
  
  High: In **high** security mode, if a file on the filesystem does not match the properties in the database file, Tripwire reports the differences as warnings, and exits without changing the database or the policy file.
  
  Low: In **low** security mode, inconsistencies are reported as warnings, but the changes are still made to the database and policy file.

*policyfile.txt*
: Specifies the text policy file that will become the new policy file.

______________________________________________________________________________

**Test mode:**

: 
  **-m t** , **--test**
  
  Mode selector.

**-e** *user@domain.com* , **--email** *user@domain.com*
: Use the specified email address. This parameter must be supplied when test mode is used. Only one address may be specified.

## Version Information

This man page describes **tripwire** version 2.4.1

## Authors

Tripwire, Inc.

## Copying Permissions

Permission is granted to make and distribute verbatim copies of this man page provided the copyright notice and this permission notice are preserved on all copies.

Permission is granted to copy and distribute modified versions of this man page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.

Permission is granted to copy and distribute translations of this man page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by Tripwire, Inc.

Copyright 2000 Tripwire, Inc. Tripwire is a registered trademark of Tripwire, Inc. in the United States and other countries. All rights reserved.

## See Also

**[twintro](https://linux.die.net/man/8/twintro)** (8), **[twadmin](https://linux.die.net/man/8/twadmin)** (8), **[twprint](https://linux.die.net/man/8/twprint)** (8), **[siggen](https://linux.die.net/man/8/siggen)** (8), **[twconfig](https://linux.die.net/man/4/twconfig)** (4), **[twpolicy](https://linux.die.net/man/4/twpolicy)** (4), **[twfiles](https://linux.die.net/man/5/twfiles)** (5)

*The Design and Implementation of Tripwire: A UNIX File Integrity Checker* by Gene Kim and Eugene Spafford. Purdue Technical Report CSD-TR-93-071.
---
title: radiusd_selinux(8) - Linux man page
source: "https://linux.die.net/man/8/radiusd_selinux"
---

# radiusd_selinux(8) - Linux man page

## Name

radiusd_selinux - Security Enhanced Linux Policy for the radiusd processes

## Description

Security-Enhanced Linux secures the radiusd processes via flexible mandatory access control.

The radiusd processes execute with the radiusd_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep radiusd_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNQYnFwSUMxdHBRREZUcXdPZ1VkUDBVb3hBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES8RAK4hBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1M3Y5X3A5WmgtUlhqMkF4U2ltNEdXV3lWUUVERC12VlQzUU54TFE1Ry1Xd0JMNDM2NkxLWTl5VFl5cE1TQnpNTjlpbzF2dEtrdUJIZ0dCNDhEckp4SVhtV1BzSmw4MExLa3JURk40eXBMcEpCTE10cnVfN1A5YWdkbTJ3NDFpV1FmZ1IzUnQ3NGZ4RUlGRnJnMVhfUmJLQXpWVzc5dndXSWJMdzRzc1VITV9GTG55M1psU1Jyc192ekFYQXREQzEtS2pQdDU0VVFRMHY2Q0p5RENQV0s5N1JldENPd3JIdmRaU0taS0cwTUtEYWQ1Tzdhc3ZtNW1xR1hSTXpYQVVfSEpXVHdSMXNnd0JJLXRhWWNuQWJ0RVJRQ0RhX3pleUZJdHczNU5KMTNEZG9NbkljaUZqVFZENkEtWThvaGptX3F6eGI2aE5FSGZOR0txUmstRW1rM3JLRWhSY0gtUE9mMkxyZGdqWGt3dEx5aHBNTm5kZjY4bTZRM0VvWVNGaTRoOHg2eFZPc196ZDlkX2lPeFNkZDNFTlJ4WHhwUnc2ckJWbGRudEh3cUp6ZVg3MDZzaTBoajVOazNMYVNGbmN2S3drdWFEX2J2MV95UF9rdEktQnUwOG40MkJmQkQwOUlGcXVmTEQ2SjFjM3E3V3p5dGRLVnFINmhkcXVVUU1mWmRBTWpIWm5FVDFudmpfOG5HNW16WFJjYzI3VVN1Qi1SVm5SNmc0elo4OVJHSngwb3k4dHp4dWtKUXVialBhZWJVZWM1c0IwejRuUnE2X1FWUVYtT25SdEdjcy1aWUExVFhuYWRhY2tNZ3JUeGlQSEVFUmtSQmlpcVExREw0RzJXTHRibUpDNWl3SGR0UnJaVnBOR2JJNVBrVXNSTy1hTUJEem9tMnRkZ1dRMGxxLU8wbHdsWkhYUlhHS2I4d2dsMUJZZVFobHBVaVhQTERteURlWjVIMlhXczVMMGNwNTZIMXljS3lZbWtpTl9TTnlFVnVRUkwtSnJsYmZZdVdncER1TDVjVm0xQmFsYmNZakt2ZS16UDlZTm9xR0FaTTNYbTIxYVZtTG1NRGpQbXRrQjN5dDROcTRSUkpteUEzakg2TlZzSkE5V0xlUUZ3UGpyZmdZdWczQUZvRFZHVm40QlExSHBVZWZiQVIxZGs5cS03Slp5X3lhZ1dNSi12LWFFSlJUcmNJNXVxTnBCQlBPTC1CUldRc09kZzlsZUk4SVhoRHVfcEFWaGU2NTlzT0pOME11WmtaNl8xZjUxM2dfQkh1Y3lBTnh6MExQWmE2bkpUaG9pdjk4cnVyZ204OXdPd3EtSFFscEt4MU5nV01GZW82ZkhPOXJnRkNMcVZYSkxxR0pKQkxzbnBIV3piblVFeXhxSlZrNzRBcmlGUjBqcTgtYUhOZWxJbmdUcDkxaVVCWHVfeFZxSFRqVlQtV3RSQU9hczFPMExWNnBuSGpIMXFZWk9lRGNPSU1XSnUwYUdLMmFuM0hGLU1HTXRjbjRCd0pBaDRtTXJrVHJLV3dQU1hhbTNuZkJuX25Zc3VOT3g1bWNTcklnSjBtbW9jVi1xbFlYOUJINDJsbGUxQ01MZTV4bUwzaXdzb3pnZEVJSGJRVklud1R3ajRYZFAtb1JjUlUwcGNKOGJCMnZ6S2ZYZFctWFlhbkhjMnVTSGFENHAwelYtamJjaW9Eb2Z2Mk9TN0pHdTlFSTZFbDlNdnFUakM0N1lhNWVCODB6dTB5UjJlU2JLZ0NCMG54V1VOT0ZVQnBlNHdfQ0VkVmdDUWprR29KUDQtNzEyaWl3TWdFdy1zQzVpYzV1WVRhSmNsdlphMmg5U2ptQTdsQTZYUVl0QVR6ZXhRYzdXWU9QdFEmc2FpPUFNZmwtWVFsR2ltYkJKOVdFZkFXUGZrbTMyLTh2R0MxRVdSLUo4MmhqTkRjYkcyWTVLWUxKSlRtbHRZTFRRWVFucHoyNTdUekhveDl0OXZlNHMzcmc0a01oNUFZQWthMkZBX0VPMWVabjB5aHlCaHNHSFVyQzFaSldOekdTYmVsZm1qSEVZanJmVGV2YlZHdnJvLWtyRTNnb1U3Y3YtMWZrVXJGTWNQTVZlbFZCSHh0RDN0dU5FVGM1WHdHT05XN091ZTgzelpLQmNKU2I2c3g2YnFBaFUtcS03Vk5XR1p5SkRXQ0lhSVJkdmFkQUlQSkd0QktSMGFJZVJNUDNPaEhVZDFXdjNWcEx2U1hNMnpjQ0RqTDk4QWVHXzg0Ykd3TWNmS2FHVDVQUUYwM3RrY282Nnc0OXVsRTRUbWcwUU5FaTN1RVQ3M2YzR1diU2tETmhyc1ZiNTNrUE1PY3RFbyZzaWc9Q2cwQXJLSlN6QU9zb3RuQjQxeWJFQUUmY2lkPUNBUVMwZ0VBQmF1Z2ZkVlhLdUppNFFwcldPcEppa0oya1NRZ3BHVUlwUjE2bDhSRDRraEx5N0hUUm9jWTVmakNFYkNJQkVtNzhjQWNZWngxZnEzRlBXTUtsbjFqVGhBT0dRMHl1RTBqazVvbGN4b2ttbUpxYzVYcVhQVTJ6NTJ3U2YwN24yV3ZFMlcxdDZRdGFwdHBLbDl4LWxuR2VpOFFzZHo1ZnlfeS1LTlpWMDgxcHdtaVU5dTcwanhocTBDMGR5R1FPbUhrdl9WTmoyb3VELWh1U2paSmNpa1FLTDZsbkZtdDRVMGZncTRpTEZVSXF1b0h1ZWpQaS1wa0VaWUJBUnVXWUZEcFhqXzFBR3lHdkhZNVFQOFJXNm1zZEg0WUFREgAaACABKAAwBDgAGh4KGkNQYnFwSUMxdHBRREZUcXdPZ1VkUDBVb3hBEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C1Kl3fIIEava8Arrg6tkPv4qhoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE5wFP0LL-KrkjdC6wWbdokikiuAgZ2qsrEvpWFgyqgfZFIZAHqt3yuKuj9gai4KOAb9CszkQoNqCalc4OxbTWLumLTY9P2F6VBJhoYHUwmoRflCFNGClO4s00cKqevfNYVNLt26iLf2gk7193CQt65RZmBCnNlazc2vX4-OMOG8O7WaPb6yc321X1W0l2v-noder1IzYKSeNUxoNSI47gqTAJKB6jHgXe8rYtUc8FW7n1q69Z2kKgCQCYMtLqj3SISgmmoJao9K20sDqbKBrVW5MoB0EEayt93wWqNWrNrJ7uFVNMeUEjSqHABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj9zqSAtbaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjb86SAtbaUAxU6sDoFHT9FKMTwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9uqkgLW2lAMVOrA6BR0_RSjEEAEYASAAEgJPUPD_BwE&num=1&cid=CAQS0gEABaugfdVXKuJi4QprWOpJikJ2kSQgpGUIpR16l8RD4khLy7HTRocY5fjCEbCIBEm78cAcYZx1fq3FPWMKln1jThAOGQ0yuE0jk5olcxokmmJqc5XqXPU2z52wSf07n2WvE2W1t6QtaptpKl9x-lnGei8Qsdz5fy_y-KNZV081pwmiU9u70jxhq0C0dyGQOmHkv_VNj2ouD-huSjZJcikQKL6lnFmt4U0fgq4iLFUIquoHuejPi-pkEZYBARuWYFDpXj_1AGyGvHY5QP8RW6msdH4YAQ&sig=AOD64_0UN5z0glAOnrfwVSR3XVzSn5r3UA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9uqkgLW2lAMVOrA6BR0_RSjEEAEYASAAEgJPUPD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C1Kl3fIIEava8Arrg6tkPv4qhoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE5wFP0LL-KrkjdC6wWbdokikiuAgZ2qsrEvpWFgyqgfZFIZAHqt3yuKuj9gai4KOAb9CszkQoNqCalc4OxbTWLumLTY9P2F6VBJhoYHUwmoRflCFNGClO4s00cKqevfNYVNLt26iLf2gk7193CQt65RZmBCnNlazc2vX4-OMOG8O7WaPb6yc321X1W0l2v-noder1IzYKSeNUxoNSI47gqTAJKB6jHgXe8rYtUc8FW7n1q69Z2kKgCQCYMtLqj3SISgmmoJao9K20sDqbKBrVW5MoB0EEayt93wWqNWrNrJ7uFVNMeUEjSqHABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj9zqSAtbaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjb86SAtbaUAxU6sDoFHT9FKMTwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9uqkgLW2lAMVOrA6BR0_RSjEEAEYASAAEgJPUPD_BwE&num=1&cid=CAQS0gEABaugfdVXKuJi4QprWOpJikJ2kSQgpGUIpR16l8RD4khLy7HTRocY5fjCEbCIBEm78cAcYZx1fq3FPWMKln1jThAOGQ0yuE0jk5olcxokmmJqc5XqXPU2z52wSf07n2WvE2W1t6QtaptpKl9x-lnGei8Qsdz5fy_y-KNZV081pwmiU9u70jxhq0C0dyGQOmHkv_VNj2ouD-huSjZJcikQKL6lnFmt4U0fgq4iLFUIquoHuejPi-pkEZYBARuWYFDpXj_1AGyGvHY5QP8RW6msdH4YAQ&sig=AOD64_0UN5z0glAOnrfwVSR3XVzSn5r3UA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9uqkgLW2lAMVOrA6BR0_RSjEEAEYASAAEgJPUPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C1Kl3fIIEava8Arrg6tkPv4qhoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE5wFP0LL-KrkjdC6wWbdokikiuAgZ2qsrEvpWFgyqgfZFIZAHqt3yuKuj9gai4KOAb9CszkQoNqCalc4OxbTWLumLTY9P2F6VBJhoYHUwmoRflCFNGClO4s00cKqevfNYVNLt26iLf2gk7193CQt65RZmBCnNlazc2vX4-OMOG8O7WaPb6yc321X1W0l2v-noder1IzYKSeNUxoNSI47gqTAJKB6jHgXe8rYtUc8FW7n1q69Z2kKgCQCYMtLqj3SISgmmoJao9K20sDqbKBrVW5MoB0EEayt93wWqNWrNrJ7uFVNMeUEjSqHABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj9zqSAtbaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjb86SAtbaUAxU6sDoFHT9FKMTwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9uqkgLW2lAMVOrA6BR0_RSjEEAEYASAAEgJPUPD_BwE&num=1&cid=CAQS0gEABaugfdVXKuJi4QprWOpJikJ2kSQgpGUIpR16l8RD4khLy7HTRocY5fjCEbCIBEm78cAcYZx1fq3FPWMKln1jThAOGQ0yuE0jk5olcxokmmJqc5XqXPU2z52wSf07n2WvE2W1t6QtaptpKl9x-lnGei8Qsdz5fy_y-KNZV081pwmiU9u70jxhq0C0dyGQOmHkv_VNj2ouD-huSjZJcikQKL6lnFmt4U0fgq4iLFUIquoHuejPi-pkEZYBARuWYFDpXj_1AGyGvHY5QP8RW6msdH4YAQ&sig=AOD64_0UN5z0glAOnrfwVSR3XVzSn5r3UA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9uqkgLW2lAMVOrA6BR0_RSjEEAEYASAAEgJPUPD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C1Kl3fIIEava8Arrg6tkPv4qhoQye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE5wFP0LL-KrkjdC6wWbdokikiuAgZ2qsrEvpWFgyqgfZFIZAHqt3yuKuj9gai4KOAb9CszkQoNqCalc4OxbTWLumLTY9P2F6VBJhoYHUwmoRflCFNGClO4s00cKqevfNYVNLt26iLf2gk7193CQt65RZmBCnNlazc2vX4-OMOG8O7WaPb6yc321X1W0l2v-noder1IzYKSeNUxoNSI47gqTAJKB6jHgXe8rYtUc8FW7n1q69Z2kKgCQCYMtLqj3SISgmmoJao9K20sDqbKBrVW5MoB0EEayt93wWqNWrNrJ7uFVNMeUEjSqHABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj9zqSAtbaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjb86SAtbaUAxU6sDoFHT9FKMTwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9uqkgLW2lAMVOrA6BR0_RSjEEAEYASAAEgJPUPD_BwE&num=1&cid=CAQS0gEABaugfdVXKuJi4QprWOpJikJ2kSQgpGUIpR16l8RD4khLy7HTRocY5fjCEbCIBEm78cAcYZx1fq3FPWMKln1jThAOGQ0yuE0jk5olcxokmmJqc5XqXPU2z52wSf07n2WvE2W1t6QtaptpKl9x-lnGei8Qsdz5fy_y-KNZV081pwmiU9u70jxhq0C0dyGQOmHkv_VNj2ouD-huSjZJcikQKL6lnFmt4U0fgq4iLFUIquoHuejPi-pkEZYBARuWYFDpXj_1AGyGvHY5QP8RW6msdH4YAQ&sig=AOD64_0UN5z0glAOnrfwVSR3XVzSn5r3UA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI9uqkgLW2lAMVOrA6BR0_RSjEEAEYASAAEgJPUPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUFJCvo4kHQF1wi_7CPmpC0wUpAmHwwOha9RfqSnnXSrg6ZXEbaJq5U4lLtBahFYylUQ3iAWUkDxeOSChxWDPkFIxLjR2QQYZIuteeJHGhf_6N6NLX_UmENiB9-uhTiO6m4utIxxHBP8h8UsFNgXLfroO3KbcMOGB_a86kS7hy-Onbxu_IecapgPP4IGbiUl1YzaZ02pQONwJ1bRF1D1ULK9Z7h17glzExitG7frtR8HGGu9ovAlZRp4Ha4GrbpvtHQb4jctkflBg130dTFAUvjJtHmN388EpnmX9de4qZdBD9CdtrXEIwlBMBpgQnFq8puHIO1BRN2OJWk728oINxK49VZ0sw-oYadXyO_uDfbFRv6sgrLXuIdDWraDgimrEt-Lr5-4XyLQ-hb4ZXUw58tj4NdxAFzobFdum66OxEVsd6c8PqW1kWARvN4TfjYBLHjK2CS6xvMF-32oK9LOJK6NZGOVcKKpTN5THcUPHVIA1Geik36WfVnAhYw7Hr7qEvpQH1-hbksfNQSXIYEGPwjapHSQBoAyVs23ZpAsA2r-5mH2MJns2QzwptXMTDnrIzPtGr8QEhP5zETpzdFOXMTmEcbRhkXCL2DslRvimYHiUUn2NYtPORb_gCL5WVbjUhBv98HM6psVYg1Xbqze6xn75XUc0KsipNkUsWQhCrfCFyhuOnMBCC5AOl_T4TfZ-2bphO-2bna-E7ajr-TAotRI4Q6RDQnxu4QeQwpblCh0rhIMIg5Paob8QPuEUDOQpyviqw70DHhox-PIyzTwI1SMFB_lKh-Y_pivK5VfXo0cILmUXMIJwQmHDhMubC_kYe6f3zu6M5oVQtb6T-njSMB3zk8yn2Jwy0vaGgddAyF0zjaUOIqz5q7JxCv5YcCy-N8sQQ3-xgBLNhQmtJJ3uXoTjI8GNQ4DRw7VxzoloBoy3uXywlA2l6R3xIIhzq6Zg4KVSGVBRYT_-LczvRuvOX1a1Tv9ysfixm56BjKw995J2yPimt9cC8F4aivyttfnUd7Ej41eg9mjj3EV62CdgU-kVHb4xBcsdxS8nsPm2xQs16FkhrmHVaSzf8nTx-M9gbB4uWwoZBIfhpILWF2bhPRR8F15DBYpJLhEFWOB0OWbdfjYMnie0TnBWrVewlz6-cHaxL5LhF2GuuQq9fvs-iplFWuibT99HRw_I9E4hs3Q818dM63PMG2Y8TIii3om0pG2I8EzxZS-ceOd7DvRhx2RW-sM0OFgkYMD_i2v8v0O8Q_CiX0PZhjQxtBSajC-2UNCrT1ykZLu5CNslXd1JsCBvvgt-P2al2vvhgiXssHT2sNObM79-NrNlKdS5TaYD0IbWdZOXw5zU3BAj0blrm9NCbgOhqbE9Oatm-CuLzVgNiYPAim4fvN-x7DDRpa8bo1bx1aR5esKBOTgJ7b7O4gizvWn4WqG3jlQXDK54gADE7qKoAZzGEk2hGvlueIC4vHCXWTfx4yAFds6uYEmYYmZCtIXtglMwxVPZ-ZwviYcpPF0b9gIubNn3vrarYdtgLVv_G-K4-o1aWqNPPiQX4Jl9FceBA0lnqs-zkfWzHfT1YQPY0MJlFNERjK2nk2qHMoKEKTZdfn5YABN9fglVjdIFxU5_uOIax_JtdGlzle_j2gStsuuueLBan-BGnOtIPqRPJde8nLleQ5nkY8qQcdD74CmXEIVqwCxBQ6C8u5YH2EAgvKydhfAHuicMbIh_sIU4GjjKDA3Zv4UE41iFkajrUfb1BeTOrQDi-Q2KVnqmSqSLNljc3WjcDxa12OkjkMPbNR8A0Hsq15BjevPVZnp7RXgvmchW325I-myCgGnacRluR3UsukJVtDbklkw1sFdQ4rnPLA-_UJ9GTHZ1XZSIKtaFFJeOcgaBi1UiT2V-C2pqDsGN5BTb7W2u9TIG0KbUQ6LGrNkIEDhd4tfh7k3ZM1DhVUJa2FMjiWLez91Bo6EHxD6Vlk6hRARlEUjagrn8MdDFaTVCwpw-Z9Ty_wADmWldsErcs0jST6rNbgafulAQTcYR9jC0l3azvtKOK7zAlhiN8LuFijJWoJStCm1U6zmv1DaZIMf2GHdC_FIBqEGeR3-Pl6S9oq4BSUajzcvYj3am9fqbXlOQbw9a0_K66ypWoO9nyvS-cUIsBr3VhAzKrHADtsDU-3AZE1smyy3Fthdqw3m4fWf6fjMBnpFgfisYdTb6QA8480_mmzLLmxN2qBIWnu7M4O83ybLwS5VjXak4tEyFX4pGJhMrZ8Ax-67NNu7dSlTUNGVXoU5Z6-j0GcRZ-30u5BmcXpdhz2uz8zgqFZrFXYf-ywmAy6bffv2C8p__wkIu9JxzScUmhaMjLTMUfbKOReoM3z_hoeNbNUD4hlgrUytP1nmc3nxO65gjAVzFIJJMEkzvrIzld8kAdGp-uO2eqoJw&opi=122715837)

The radiusd_t SELinux type can be entered via the "radiusd_exec_t" file type. The default entrypoint paths for the radiusd_t domain are the following:"

/etc/cron.(daily|monthly)/radiusd, /etc/cron.(daily|weekly|monthly)/freeradius, /usr/sbin/radiusd, /usr/sbin/freeradius

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux radiusd policy is very flexible allowing users to setup their radiusd processes in as secure a method as possible.

The following process types are defined for radiusd:

**radiusd_t**

Note: **semanage permissive -a radiusd_t**

can be used to make the process type radiusd_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## Booleans

SELinux policy is customizable based on least access required. radiusd policy is extremely flexible and has several booleans that allow you to manipulate the policy and run radiusd with the tightest access possible.

If you want to allow users to login using a radius server, you must turn on the authlogin_radius boolean.

**setsebool -P authlogin_radius 1**

If you want to allow users to login using a radius server, you must turn on the authlogin_radius boolean.

**setsebool -P authlogin_radius 1**

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux radiusd policy is very flexible allowing users to setup their radiusd processes in as secure a method as possible.

The following file types are defined for radiusd:

**radiusd_etc_rw_t**

- Set files with the radiusd_etc_rw_t type, if you want to treat the files as radiusd etc read/write content.

**radiusd_etc_t**

- Set files with the radiusd_etc_t type, if you want to store radiusd files in the /etc directories.

**radiusd_exec_t**

- Set files with the radiusd_exec_t type, if you want to transition an executable to the radiusd_t domain.

**radiusd_initrc_exec_t**

- Set files with the radiusd_initrc_exec_t type, if you want to transition an executable to the radiusd_initrc_t domain.

**radiusd_log_t**

- Set files with the radiusd_log_t type, if you want to treat the data as radiusd log data, usually stored under the /var/log directory.

**radiusd_var_lib_t**

- Set files with the radiusd_var_lib_t type, if you want to store the radiusd files under the /var/lib directory.

**radiusd_var_run_t**

- Set files with the radiusd_var_run_t type, if you want to store the radiusd files under the /run directory.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Port Types

SELinux defines port types to represent TCP and UDP ports.

You can see the types associated with a port by using the following command:

**semanage port -l**

Policy governs the access confined processes have to these ports. SELinux radiusd policy is very flexible allowing users to setup their radiusd processes in as secure a method as possible.

The following port types are defined for radiusd:

**radius_port_t**
Default Defined Ports:
: udp 1645,1812

## Managed Files

The SELinux process type radiusd_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**faillog_t**

/var/log/btmp.*

/var/log/faillog.*

/var/log/tallylog.*

/var/run/faillock(/.*)?

**initrc_tmp_t**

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

**radiusd_etc_rw_t**

/etc/raddb/db.daily

**radiusd_log_t**

/var/log/radius(/.*)?

/var/log/radutmp.*

/var/log/radwtmp.*

/var/log/radacct(/.*)?

/var/log/radius.log.*

/var/log/freeradius(/.*)?

/var/log/radiusd-freeradius(/.*)?

**radiusd_var_lib_t**

/var/lib/radiousd(/.*)?

**radiusd_var_run_t**

/var/run/radiusd(/.*)?

/var/run/radiusd.pid

**root_t**

/

/initrd

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**semanage port** can also be used to manipulate the port definitions

**semanage boolean** can also be used to manipulate the booleans

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[radiusd](https://linux.die.net/man/8/radiusd)** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8) , **[setsebool](https://linux.die.net/man/8/setsebool)** (8)
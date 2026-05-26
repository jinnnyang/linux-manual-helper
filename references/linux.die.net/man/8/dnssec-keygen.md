---
title: "dnssec-keygen(8): DNSSEC key generation tool - Linux man page"
source: "https://linux.die.net/man/8/dnssec-keygen"
---

# dnssec-keygen(8) - Linux man page

## Name

dnssec-keygen - DNSSEC key generation tool

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPU2VrSUtPdHBRREZWRlNDQVFkaFJRZWZ3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCii38vH1-_____8BMLfy8fUDOAFAAUgAUAESwxEKtBFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1NXUtNGhKUkYweGVaQUZKbFR3YmR5ZkhmWl9RNGRKMHlfZ3o0ODdDLW9hdlE4LTJPa0lXbVZFWkg3eGhjakIxVU90Q3ZOd2N3aHZ3cmJ4cGVFS1duZlp3NklhcFZnMllTMzl6ODMyZ05iMFZ6UWRncVQyRVFlN3FCcnB6bDhQekVtNUFObDNWTUhMLWFnNzVtTkFYbkRxaUZ6UzREVTR1WkxiUS1TeU9MWXhiQ0xPN0hIZzEta2xud1ZnWksybVBxM2xiYjh3Y3FZa0RfRFRhYXFsX3dkM0dOLVFDZGpNZ2w1Y0FJdWhUVXJHRkptcTVPSDF0WEJKT19qNVp5SmVFQ25FbjFQOVpiMXJFbEp3NVotNFM0OHVKMm5PZzBYNzgwTFBnNXhkMFpiOVRpb0lHRjY3ZHYwdTMyeGJGengtMFpqeWt0YVFHSS1uZlYyaXJ5S0pJaUZPZkViZGs3LWVFOWxoa0VYYnJHajdPUFFzWXRBQk9JeWdMeGNfSmJFMW5tUm5rS282cFo2aTA2ZzlDMkl4dkhTMzlEb18yUHB1NVlBMEttWTNWWnBvdVVtUngtUTU0dk1fXzgyZFNiZmJFcUhPUXBwZmZ5YnA3MGlrb1N0UjlDN01CckpnY1pUZnpXUEp6QnRjQnQ1ai1ydHZSSGdHOUxtMGN1LWR5ZVk2dlI0UmZxejdnejBHUFF1Q3VxaDJqWUs1RWhfZThBN2FER3RackNwYjhsMWMwMV9jclJBMDhUd25EVnZHeU9GSXloMnI4YzhWeTBRTnVlcDEtTmNfMDUxMUlVSXFMdFE4XzY0Rm02OTFMc25OZHJsYVFlalR3c2R3dUVmb3Rvb0JmX0IxSEk1ZzhZVzdjbmE4VGZrVkg3VWdTWm9NNGJRVmFWOW9weTBoX3NHdWVxU3ByUEJLQWluTDV4Mi1oWWl0dzZCYmhhbEdoeFV6S2pxUzU2Nm00OTNVdVdkbDZoTVFkVVFKaE9tcjZuTWxfQ1JPVEF2NVBhMnc0U0lfSjlMRHktOV81NUlSejIyQXBWY1VwVWs5T0p1MFc4a3ljdVVhRHNCTDhIX1hYdDJiNWRVMWpVZHNCSUZuTlFxYnQ1MkhRSlcxYWZ0N3FXcll0eUxkZWRaWXhKTGNMY2hwNE1uWHZOV1l3ZjdLdzVBMno2VV9sYXNNWFc3dkh6TERyeDV6WXpVSjlCNGdYSVIwWDZPMmFZdGtKVEpBTGtfMERFZno2VndkdEJFb183cVk3M1EwVHNBVWcwVFZBMGFhN0o2Z3ZxWWpMLWRQUS1YOUdjVnp2dDV3LXpaNmpwcHB0aldOOV9JdEh6Q285dlBsX1FxTTg1U0x6TkNaZ19UQ2M4bXozUE5WX3MzQTVlYjFhQnBiWXMtYVhEbGtYc1ZKYzU3OWg3NUtMZENrZzlOclJaSUVOMTMtRVZucG9QQVpHcXJRSGthWTNmMmVqSDBvLVJodzljNTVBNmJmTjhhMGowV1RBMTZSRGxtNjZsa1EwZDJ4enBwN2RPT1FOUlF0QkQzcUNZTjRaT3prT2EyLUVTdHdfNkJGQnN5UWlGaWppczNqaVVGMW5wR0x6Yk4wUURXOFl3cjVmd2FkaXhGTEdzNHZFSFBrWmtpcUZmb1NObmhSQ3hJZGNoV2hlX1IzRURBWm1tRTh6ZmUtVkF3eDNGWmpJV1NmQnJhcG1PdERFZ3JLckI0ZmJjV050NmJaOE9jNE02V1MwRWd2RjdadVNzR3NwTDYySWZPclFCc0t1S2dNNDNNQmF1WENBUVFmV1hhMnRENWV5d1BfdV91VndjOGtSM0pSRDV4UHc0RFBNMGJyMjhRaGhGcGtiVEZ6dU9DanVJJnNhaT1BTWZsLVlUa3ZwdlYtd2tTZzBydEtHTDhFY2hHSEtNal9mYUkwbHJXZ1NzU3lUem44X25WeTJwbDdzNlpMU2dJR21hQnljVmJTTHZ0Y2xYVWdOdUM5Rmt3OGpKWUVpYzBvUzFxeTIwOExDQjlkTHVDTFF6WFU1R3VNeXZPdmtXakNmcU0zTDBtWktOYVdMR284VWVfYS1qdTZldFI5Q0JMeXNjUnlPYVBWRDItQmF2UXBoZTB5RXhEUE1fQmI5Sks5S1VUVWQ2NFRfZ29ISWI1N0czaFBpX0Z0RF9wZFJSd2V1UXZ6MHFIbEgtU3dmRXdBbmZmUjlkbE9MMk82Y2FuS1VtTFFkQW9sYlBHWlYxZmlkODlxQk5RYTRlR01WYVpBaldLR2tFb21nNnhmNGpxSjdSLWNIRnRodHJXWEc4NG1WSU5zT3I3d0NFVGc5dmZ2aGlNWjI0dVVlREJPd3ZnRXlmc1Rya1ZiUzBMSkZCYjJYaGZHQUY3M3NGOERheXZ6blhFMFRJQUFabWNfQSZzaWc9Q2cwQXJLSlN6SUhqaFktWEVRcTVFQUUmY2lkPUNBUVM5UUVBQmF1Z2ZTSng5RmROMUVLdmthMGRZc1hoX0hVcnEyTkZ0VkZNSmdCQXFoZHJJZlZnWmdPS2pHODZFdWk5X2lHdVBKY0NldUhmYUQyX05KU1hYVnpVYlNkaVF1anRPcTJHYXREWTdoRndrQjBteGphVDlBMHpVRHhhODRtVzVHTHlnZ1pVa29JTlYyVmxqYzljSGJLNW1tSFVjU0MyR05pTi1OWE4wQjBIWEdac00xQm5xZ0RoZ3BjX2dvbjZfYk44YVVERTdfTHlNYWlBRDExZHIzRm1EMzVXWnFTeGMtNzhDSThVUm9IZWdwc3FTZVlRLWt3VVJMcEp6VnVtWldYYjMxOUdkRkdHeHVlV3lRWXJnU25wSzBtWWowRHU0RGJzMGJtT3o2WEd1THpUN0VtejZQUUxIRG1Vd0wtOFVJQ3YwSUtlb2hnQhIAGgAgASgAMAQ4ABoeChpDT1Nla0lLT3RwUURGVkZTQ0FRZGhSUWVmdxAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-fEsmlkEauTpN9GkodAPhan4-Aef5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE5AFP0CMKDNTjmDWSnq0-cMXXeCWcFPgAEJKwfJwgrmsrhRQBsALkSjB0-TkrJmqQS79IC-3B6H6qfRuxKMEn-rrXZppgVNlzKqPPLV6KF9I6q2urYjKxEDTPR37hbJeFvoHwoCEUk90x-F90oD_rA-hvnyRHp3rSqoraSeEgi42GPkWrtX6RyZ_mwrit-Ax7cOwLkfRRuqbOMNdtcI6QsfMl37hn0HyXk-QvmQJGTUdAbmkJvdMRpwSySwjNcG0gXZOKy-mX4t6vkCno0Uh5rIiDNRMLH1GI7LmnWRvspJ37IBjKLWnABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliSg5CCjraUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjLpZCCjraUAxVRUggEHYUUHn_wDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE&num=1&cid=CAQS9QEABaugfSJx9FdN1EKvka0dYsXh_HUrq2NFtVFMJgBAqhdrIfVgZgOKjG86Eui9_iGuPJcCeuHfaD2_NJSXXVzUbSdiQujtOq2GatDY7hFwkB0mxjaT9A0zUDxa84mW5GLyggZUkoINV2Vljc9cHbK5mmHUcSC2GNiN-NXN0B0HXGZsM1BnqgDhgpc_gon6_bN8aUDE7_LyMaiAD11dr3FmD35WZqSxc-78CI8URoHegpsqSeYQ-kwURLpJzVumZWXb319GdFGGxueWyQYrgSnpK0mYj0Du4Dbs0bmOz6XGuLzT7Emz6PQLHDmUwL-8UICv0IKeohgB&sig=AOD64_1vQ1Y2Fwv0glW51a61VVpzt21utg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE)[天翼云Token  
Plan低至9.9元](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-fEsmlkEauTpN9GkodAPhan4-Aef5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE5AFP0CMKDNTjmDWSnq0-cMXXeCWcFPgAEJKwfJwgrmsrhRQBsALkSjB0-TkrJmqQS79IC-3B6H6qfRuxKMEn-rrXZppgVNlzKqPPLV6KF9I6q2urYjKxEDTPR37hbJeFvoHwoCEUk90x-F90oD_rA-hvnyRHp3rSqoraSeEgi42GPkWrtX6RyZ_mwrit-Ax7cOwLkfRRuqbOMNdtcI6QsfMl37hn0HyXk-QvmQJGTUdAbmkJvdMRpwSySwjNcG0gXZOKy-mX4t6vkCno0Uh5rIiDNRMLH1GI7LmnWRvspJ37IBjKLWnABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliSg5CCjraUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjLpZCCjraUAxVRUggEHYUUHn_wDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE&num=1&cid=CAQS9QEABaugfSJx9FdN1EKvka0dYsXh_HUrq2NFtVFMJgBAqhdrIfVgZgOKjG86Eui9_iGuPJcCeuHfaD2_NJSXXVzUbSdiQujtOq2GatDY7hFwkB0mxjaT9A0zUDxa84mW5GLyggZUkoINV2Vljc9cHbK5mmHUcSC2GNiN-NXN0B0HXGZsM1BnqgDhgpc_gon6_bN8aUDE7_LyMaiAD11dr3FmD35WZqSxc-78CI8URoHegpsqSeYQ-kwURLpJzVumZWXb319GdFGGxueWyQYrgSnpK0mYj0Du4Dbs0bmOz6XGuLzT7Emz6PQLHDmUwL-8UICv0IKeohgB&sig=AOD64_1vQ1Y2Fwv0glW51a61VVpzt21utg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE)[打开](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-fEsmlkEauTpN9GkodAPhan4-Aef5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE5AFP0CMKDNTjmDWSnq0-cMXXeCWcFPgAEJKwfJwgrmsrhRQBsALkSjB0-TkrJmqQS79IC-3B6H6qfRuxKMEn-rrXZppgVNlzKqPPLV6KF9I6q2urYjKxEDTPR37hbJeFvoHwoCEUk90x-F90oD_rA-hvnyRHp3rSqoraSeEgi42GPkWrtX6RyZ_mwrit-Ax7cOwLkfRRuqbOMNdtcI6QsfMl37hn0HyXk-QvmQJGTUdAbmkJvdMRpwSySwjNcG0gXZOKy-mX4t6vkCno0Uh5rIiDNRMLH1GI7LmnWRvspJ37IBjKLWnABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliSg5CCjraUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjLpZCCjraUAxVRUggEHYUUHn_wDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE&num=1&cid=CAQS9QEABaugfSJx9FdN1EKvka0dYsXh_HUrq2NFtVFMJgBAqhdrIfVgZgOKjG86Eui9_iGuPJcCeuHfaD2_NJSXXVzUbSdiQujtOq2GatDY7hFwkB0mxjaT9A0zUDxa84mW5GLyggZUkoINV2Vljc9cHbK5mmHUcSC2GNiN-NXN0B0HXGZsM1BnqgDhgpc_gon6_bN8aUDE7_LyMaiAD11dr3FmD35WZqSxc-78CI8URoHegpsqSeYQ-kwURLpJzVumZWXb319GdFGGxueWyQYrgSnpK0mYj0Du4Dbs0bmOz6XGuLzT7Emz6PQLHDmUwL-8UICv0IKeohgB&sig=AOD64_1vQ1Y2Fwv0glW51a61VVpzt21utg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-fEsmlkEauTpN9GkodAPhan4-Aef5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE5AFP0CMKDNTjmDWSnq0-cMXXeCWcFPgAEJKwfJwgrmsrhRQBsALkSjB0-TkrJmqQS79IC-3B6H6qfRuxKMEn-rrXZppgVNlzKqPPLV6KF9I6q2urYjKxEDTPR37hbJeFvoHwoCEUk90x-F90oD_rA-hvnyRHp3rSqoraSeEgi42GPkWrtX6RyZ_mwrit-Ax7cOwLkfRRuqbOMNdtcI6QsfMl37hn0HyXk-QvmQJGTUdAbmkJvdMRpwSySwjNcG0gXZOKy-mX4t6vkCno0Uh5rIiDNRMLH1GI7LmnWRvspJ37IBjKLWnABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliSg5CCjraUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjLpZCCjraUAxVRUggEHYUUHn_wDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE&num=1&cid=CAQS9QEABaugfSJx9FdN1EKvka0dYsXh_HUrq2NFtVFMJgBAqhdrIfVgZgOKjG86Eui9_iGuPJcCeuHfaD2_NJSXXVzUbSdiQujtOq2GatDY7hFwkB0mxjaT9A0zUDxa84mW5GLyggZUkoINV2Vljc9cHbK5mmHUcSC2GNiN-NXN0B0HXGZsM1BnqgDhgpc_gon6_bN8aUDE7_LyMaiAD11dr3FmD35WZqSxc-78CI8URoHegpsqSeYQ-kwURLpJzVumZWXb319GdFGGxueWyQYrgSnpK0mYj0Du4Dbs0bmOz6XGuLzT7Emz6PQLHDmUwL-8UICv0IKeohgB&sig=AOD64_1vQ1Y2Fwv0glW51a61VVpzt21utg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C-fEsmlkEauTpN9GkodAPhan4-Aef5qD-hgHUhZby7xXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAlVuRRm-woM-qAMByAPLBKoE5AFP0CMKDNTjmDWSnq0-cMXXeCWcFPgAEJKwfJwgrmsrhRQBsALkSjB0-TkrJmqQS79IC-3B6H6qfRuxKMEn-rrXZppgVNlzKqPPLV6KF9I6q2urYjKxEDTPR37hbJeFvoHwoCEUk90x-F90oD_rA-hvnyRHp3rSqoraSeEgi42GPkWrtX6RyZ_mwrit-Ax7cOwLkfRRuqbOMNdtcI6QsfMl37hn0HyXk-QvmQJGTUdAbmkJvdMRpwSySwjNcG0gXZOKy-mX4t6vkCno0Uh5rIiDNRMLH1GI7LmnWRvspJ37IBjKLWnABMH0pcflBYgFuszL4ViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliSg5CCjraUA7EJCwUgJBVzo_-ACgGYCwHICwGqDQJDTsgNAeoNEwjLpZCCjraUAxVRUggEHYUUHn_wDQKIDgnYEwPQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE&num=1&cid=CAQS9QEABaugfSJx9FdN1EKvka0dYsXh_HUrq2NFtVFMJgBAqhdrIfVgZgOKjG86Eui9_iGuPJcCeuHfaD2_NJSXXVzUbSdiQujtOq2GatDY7hFwkB0mxjaT9A0zUDxa84mW5GLyggZUkoINV2Vljc9cHbK5mmHUcSC2GNiN-NXN0B0HXGZsM1BnqgDhgpc_gon6_bN8aUDE7_LyMaiAD11dr3FmD35WZqSxc-78CI8URoHegpsqSeYQ-kwURLpJzVumZWXb319GdFGGxueWyQYrgSnpK0mYj0Du4Dbs0bmOz6XGuLzT7Emz6PQLHDmUwL-8UICv0IKeohgB&sig=AOD64_1vQ1Y2Fwv0glW51a61VVpzt21utg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/AI/zhuanxiang%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1601467%26gad_source%3D5%26gad_campaignid%3D23826982458%26gclid%3DEAIaIQobChMI5J6Qgo62lAMVUVIIBB2FFB5_EAEYASAAEgLB7_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVsZoxbrSWul2TmFIqOetayrOeegmrqYQXIF3-hggQJIX9NkYY5JJM1E0bgScsPbzl4z0eFndG-oTYN0rvyOh2g3MwDJj5f5FAAVUP8HLN3G_9dZ32CKQti568IZr9mLJB99YHLUBC9yNV3tFihAcY5VWreCWUNtr_JhtBsYNQUNuFB8OEVCP9g22J0Np4iWkuLXHKgU957znv4-adEEGpPEYyUJALB0PnnvDitlEvnQ_vq_q_uqyOPfnqOBu5hrEcqdTTAJ12vXR5a3VHD_DN6qKtbLY-k7NHd6ljOIfQJyBuOodZhU8N3yODrfhmx4fDI-ZMQUdOkYna81sDXhdwj-bQ1GItpHv324B_Y4qgCdXLN42zY7JkQWO_Eb4xITnbxfhxbPR_UIpU8nhWDg79jeKS5Dso1yYg6IWIeTA63np4AKzN32f87_MPOGuBSvQLxgTehTlbPURnxGzhRLdb2qK0XM55ehxeu03uTf_C0VeEgGR346owXXhd61WCfFeLU9sBPjYJTFkGrxhnlJBF8O-kShlXVoGrSman4qL-8ie3Kbr0lwgLmbWwkQKgqUCu-V40fBi6f8qLtMLjSnZdMK0afkyxEoKOH6UtYp7dIDKT27AkjInXodlQLzbnpKtOzFBiJEPBe-C9DQC3wYqEJ6To19VJUf8FD2tkB0m1xZuNitAkz7iPM2ncZGRMifdfemQo7MlYAK8TvE-JRRK3UHjg19P1Op7813VtXvLBcusCLxrojtYIx_L5UFUhHXIh46odc5J83SFfHiSAJpqt_ieI-2wyvn0vDf-qDj0KcXEVnVeHO8AzWnjY6tJdsxxhJhoTcW8vKTAtvvagkaMreiWu0ht_oYJtvuJWxVtnc_1RHCW3LAh27ujM6xZTnG1itk3rq3xjCyxrDr9fcL_fANwlrRldj4Es1kiqPQLQrvsOSEETsmYbgELjuuwQscq4ETg_mgN-7VyTKlTRbHqpQJzYK6OTE_3Q9PVNG6ltzIiWyclKZZYnrmHrdBoqb4bl1_QH8GghkqkRjT8eVpv8AMG-pt6REf-cRtze8-7GKZVpbdtlbMfCK0vLuze8IU67gVBkd3sfaadPiKdK5EwGPAXosm5drl8O1npBpwaG7T36FNltnCM35ZcmHTO0t39D2Fuqo5vi0oP_MqfUhE5CnLn-bfHtQA2Nm1ciEyiSlY7LsdKkRyfIxcoEGK6ahFhTENC_USC8XyFozckiBsN2cG1IhrsDQtHccuQrmBNzEpu9gYDrBgzT2xFW4LejXuH2T0y_C7QzwsS0_eyYsC3iJHHms91uTI2gcxVMomVCu4sypF_pswiPAOTyU5YCM8g5XP68APkaG4d4WpoP9T3wrUYUyvOvqvCnGWm1d9d6_iPTN0eF7J2VU-czSy1saoX2M5_UfQFJAVjte7aQnVgZIqDZT76wWaqjJ-BQECixRyuFOz3r7u_220DaxkrCk9UIlrv4NjqXkK_zP65SaXC06tWM7HX0kroGGztDsvNl88h_v-EDjM0DYqA_o4fDQt2ESTV5jxbxNR93IHHarYYaSzvX1bjxwaRg2JFAqhRFkBJp16NRNIFLyhlU1FR2PbUxz3TkfZ20DawlxrihndvNGf6fMgeBRICBpvL6KkFPAd0IRGzcqc3zRfEvWneWOfwezckcOxYSWpzThcY2-lSLpVeLz-Ynqdq5ZdUpIcnuO4jv_soIOVoCLu_1kCkFT7DcMgHNSE3GbWKE6m_UKLYh14s9MLMx5rPeO6nVFo3wm8kjR_1ECqlOZbpbjkLuhnuAQjnc60i2jGqWlZZ0UvOFccPMNXyXI0kgFBYbwFT1Vd-yjZ-6spjrBhu_qAD_phL6rnhGDhftjSPv0UHnC_w7W6-A8L3LginUwEBZ777ASDoFNRvFZqJOIMCvSZJiqeHvUGFAsPM5LSTY942fplksEwl4kRLQZpOn-oVYyQDSeNrWISGOIqy38y1wcJu_IuSfd13dP2hw4F415XNVi-IgdGzsR_sBvUEHgJWHUDD8l_cuC_yMRMagrSHaupsr6Bz2e-7IFBPTYUBQlfKbAym2nU2Y0h8jrs-QapNPsSYUtUGC8fkebCBMfxymuUpQKFgv0YJNV9UyBVpAPTSDEu3hKc8vuZcl90tmclpP7b173QJQ3rWIajQCJpPvBcnZXcivT1riZ7dIsKsSZnrhmJDR6MCQNTx1A1MDvULXrETHh71N11M3jrgTdCS_wzAEELAuCerVs-CIBlEBuV0Ho0778u3bNxksW1S9nW9pfIU5v5nDcmRkdIb3lU9sBmKlwwN7nfAkarT2naraS-l7Yg-AHAXYQa4DWDjnnrjNejb4DOpDxSU6ngD2blev2LXcSC7n7dIb3Wbe1dLQPwHo54Onl9QVDzaQ0fUFdhg80Ae55FaHqBPNLJvohtLTSxBvwy-ErxBZzsajX_EbPmM-Jdi_HYGAlD13r-pRVWDsHt1GUfRMHeg&opi=122715837)

**dnssec-keygen** [ **-a** *algorithm* ] [ **-b** *keysize* ] [ **-n** *nametype* ] [ **-3** ] [ **-A** *date/offset* ] [ **-C** ] [ **-c** *class* ] [ **-D** *date/offset* ] [ **-E** *engine* ] [ **-e** ] [ **-f** *flag* ] [ **-G** ] [ **-g** *generator* ] [ **-h** ] [ **-I** *date/offset* ] [ **-i** *interval* ] [ **-K** *directory* ] [ **-k** ] [ **-P** *date/offset* ] [ **-p** *protocol* ] [ **-q** ] [ **-R** *date/offset* ] [ **-r** *randomdev* ] [ **-S** *key* ] [ **-s** *strength* ] [ **-t** *type* ] [ **-v** *level* ] [ **-z** ] {name}

## Description

**dnssec-keygen** generates keys for DNSSEC (Secure DNS), as defined in RFC 2535 and RFC 4034. It can also generate keys for use with TSIG (Transaction Signatures) as defined in RFC 2845, or TKEY (Transaction Key) as defined in RFC 2930.

The **name** of the key is specified on the command line. For DNSSEC keys, this must match the name of the zone for which the key is being generated.

## Options

-a *algorithm*

: 
  Selects the cryptographic algorithm. For DNSSEC keys, the value of **algorithm** must be one of RSAMD5, RSASHA1, DSA, NSEC3RSASHA1, NSEC3DSA, RSASHA256, RSASHA512 or ECCGOST. For TSIG/TKEY, the value must be DH (Diffie Hellman), HMAC-MD5, HMAC-SHA1, HMAC-SHA224, HMAC-SHA256, HMAC-SHA384, or HMAC-SHA512. These values are case insensitive.
  
  If no algorithm is specified, then RSASHA1 will be used by default, unless the **-3** option is specified, in which case NSEC3RSASHA1 will be used instead. (If **-3** is used and an algorithm is specified, that algorithm will be checked for compatibility with NSEC3.)
  
  Note 1: that for DNSSEC, RSASHA1 is a mandatory to implement algorithm, and DSA is recommended. For TSIG, HMAC-MD5 is mandatory.
  
  Note 2: DH, HMAC-MD5, and HMAC-SHA1 through HMAC-SHA512 automatically set the -T KEY option.

-b *keysize*
: 
  Specifies the number of bits in the key. The choice of key size depends on the algorithm used. RSA keys must be between 512 and 2048 bits. Diffie Hellman keys must be between 128 and 4096 bits. DSA keys must be between 512 and 1024 bits and an exact multiple of 64. HMAC keys must be between 1 and 512 bits.
  
  The key size does not need to be specified if using a default algorithm. The default key size is 1024 bits for zone signing keys (ZSK's) and 2048 bits for key signing keys (KSK's, generated with **-f KSK** ). However, if an algorithm is explicitly specified with the **-a** , then there is no default key size, and the **-b** must be used.

-n *nametype*
: Specifies the owner type of the key. The value of **nametype** must either be ZONE (for a DNSSEC zone key (KEY/DNSKEY)), HOST or ENTITY (for a key associated with a host (KEY)), USER (for a key associated with a user(KEY)) or OTHER (DNSKEY). These values are case insensitive. Defaults to ZONE for DNSKEY generation.

-3
: Use an NSEC3-capable algorithm to generate a DNSSEC key. If this option is used and no algorithm is explicitly set on the command line, NSEC3RSASHA1 will be used by default. Note that RSASHA256, RSASHA512 and ECCGOST algorithms are NSEC3-capable.

-C
: Compatibility mode: generates an old-style key, without any metadata. By default, **dnssec-keygen** will include the key's creation date in the metadata stored with the private key, and other dates may be set there as well (publication date, activation date, etc). Keys that include this data may be incompatible with older versions of BIND; the **-C** option suppresses them.

-c *class*
: Indicates that the DNS record containing the key should have the specified class. If not specified, class IN is used.

-E *engine*
: Uses a crypto hardware (OpenSSL engine) for random number and, when supported, key generation. When compiled with PKCS#11 support it defaults to pkcs11; the empty name resets it to no engine.

-e
: If generating an RSAMD5/RSASHA1 key, use a large exponent.

-f *flag*
: Set the specified flag in the flag field of the KEY/DNSKEY record. The only recognized flags are KSK (Key Signing Key) and REVOKE.

-G
: Generate a key, but do not publish it or sign with it. This option is incompatible with -P and -A.

-g *generator*
: If generating a Diffie Hellman key, use this generator. Allowed values are 2 and 5. If no generator is specified, a known prime from RFC 2539 will be used if possible; otherwise the default is 2.

-h
: Prints a short summary of the options and arguments to **dnssec-keygen** .

-K *directory*
: Sets the directory in which the key files are to be written.

-k
: Deprecated in favor of -T KEY.

-p *protocol*
: Sets the protocol value for the generated key. The protocol is a number between 0 and 255. The default is 3 (DNSSEC). Other possible values for this argument are listed in RFC 2535 and its successors.

-q
: Quiet mode: Suppresses unnecessary output, including progress indication. Without this option, when **dnssec-keygen** is run interactively to generate an RSA or DSA key pair, it will print a string of symbols to *stderr* indicating the progress of the key generation. A '.' indicates that a random number has been found which passed an initial sieve test; '+' means a number has passed a single round of the Miller-Rabin primality test; a space means that the number has passed all the tests and is a satisfactory key.

-r *randomdev*
: Specifies the source of randomness. If the operating system does not provide a */dev/random* or equivalent device, the default source of randomness is keyboard input. *randomdev* specifies the name of a character device or file containing random data to be used instead of the default. The special value *keyboard* indicates that keyboard input should be used.

-S *key*
: Create a new key which is an explicit successor to an existing key. The name, algorithm, size, and type of the key will be set to match the existing key. The activation date of the new key will be set to the inactivation date of the existing one. The publication date will be set to the activation date minus the prepublication interval, which defaults to 30 days.

-s *strength*
: Specifies the strength value of the key. The strength is a number between 0 and 15, and currently has no defined purpose in DNSSEC.

-T *rrtype*
: Specifies the resource record type to use for the key. **rrtype** must be either DNSKEY or KEY. The default is DNSKEY when using a DNSSEC algorithm, but it can be overridden to KEY for use with **SIG** (0). Using any TSIG algorithm (HMAC-* or DH) forces this option to KEY.

-t *type*
: Indicates the use of the key. **type** must be one of AUTHCONF, NOAUTHCONF, NOAUTH, or NOCONF. The default is AUTHCONF. AUTH refers to the ability to authenticate data, and CONF the ability to encrypt data.

-v *level*
: Sets the debugging level.

## Timing Options

Dates can be expressed in the format YYYYMMDD or YYYYMMDDHHMMSS. If the argument begins with a '+' or '-', it is interpreted as an offset from the present time. For convenience, if such an offset is followed by one of the suffixes 'y', 'mo', 'w', 'd', 'h', or 'mi', then the offset is computed in years (defined as 365 24-hour days, ignoring leap years), months (defined as 30 24-hour days), weeks, days, hours, or minutes, respectively. Without a suffix, the offset is computed in seconds.

-P *date/offset*

: Sets the date on which a key is to be published to the zone. After that date, the key will be included in the zone but will not be used to sign it. If not set, and if the -G option has not been used, the default is "now".

-A *date/offset*
: Sets the date on which the key is to be activated. After that date, the key will be included in the zone and used to sign it. If not set, and if the -G option has not been used, the default is "now".

-R *date/offset*
: Sets the date on which the key is to be revoked. After that date, the key will be flagged as revoked. It will be included in the zone and will be used to sign it.

-I *date/offset*
: Sets the date on which the key is to be retired. After that date, the key will still be included in the zone, but it will not be used to sign it.

-D *date/offset*
: Sets the date on which the key is to be deleted. After that date, the key will no longer be included in the zone. (It may remain in the key repository, however.)

-i *interval*
: 
  Sets the prepublication interval for a key. If set, then the publication and activation dates must be separated by at least this much time. If the activation date is specified but the publication date isn't, then the publication date will default to this much time before the activation date; conversely, if the publication date is specified but activation date isn't, then activation will be set to this much time after publication.
  
  If the key is being created as an explicit successor to another key, then the default prepublication interval is 30 days; otherwise it is zero.
  
  As with date offsets, if the argument is followed by one of the suffixes 'y', 'mo', 'w', 'd', 'h', or 'mi', then the interval is measured in years, months, weeks, days, hours, or minutes, respectively. Without a suffix, the interval is measured in seconds.

## Generated Keys

When **dnssec-keygen** completes successfully, it prints a string of the form *Knnnn.+aaa+iiiii* to the standard output. This is an identification string for the key it has generated.

• *nnnn* is the key name.

• *aaa* is the numeric representation of the algorithm.

• *iiiii* is the key identifier (or footprint).
**dnssec-keygen** creates two files, with names based on the printed string. *Knnnn.+aaa+iiiii.key* contains the public key, and *Knnnn.+aaa+iiiii.private* contains the private key.

The *.key* file contains a DNS KEY record that can be inserted into a zone file (directly or with a $INCLUDE statement).

The *.private* file contains algorithm-specific fields. For obvious security reasons, this file does not have general read permission.

Both *.key* and *.private* files are generated for symmetric encryption algorithms such as HMAC-MD5, even though the public and private key are equivalent.

## Example

To generate a 768-bit DSA key for the domain **example.com** , the following command would be issued:

**dnssec-keygen -a DSA -b 768 -n ZONE example.com**

The command would print a string of the form:

**Kexample.com.+003+26160**

In this example, **dnssec-keygen** creates the files *Kexample.com.+003+26160.key* and *Kexample.com.+003+26160.private* .

## See Also

**[dnssec-signzone](https://linux.die.net/man/8/dnssec-signzone)** (8), BIND 9 Administrator Reference Manual, RFC 2539, RFC 2845, RFC 4034.

## Author

Internet Systems Consortium

## Copyright

Copyright © 2004, 2005, 2007-2010 Internet Systems Consortium, Inc. ("ISC")  
Copyright © 2000-2003 Internet Software Consortium.

## Referenced By

**[dig](https://linux.die.net/man/1/dig)** (1), **[dnssec-dsfromkey](https://linux.die.net/man/8/dnssec-dsfromkey)** (8), **[dnssec-keyfromlabel](https://linux.die.net/man/8/dnssec-keyfromlabel)** (8), **[dnssec-makekeyset](https://linux.die.net/man/8/dnssec-makekeyset)** (8), **[dnssec-revoke](https://linux.die.net/man/8/dnssec-revoke)** (8), **[dnssec-settime](https://linux.die.net/man/8/dnssec-settime)** (8), **[dnssec-signkey](https://linux.die.net/man/8/dnssec-signkey)** (8), **[dtinitconf](https://linux.die.net/man/1/dtinitconf)** (1), **[genkrf](https://linux.die.net/man/1/genkrf)** (1), **[nsupdate](https://linux.die.net/man/1/nsupdate)** (1), **[nsupdate](https://linux.die.net/man/8/nsupdate)** (8), **[zonesigner](https://linux.die.net/man/1/zonesigner)** (1)
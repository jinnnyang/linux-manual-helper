---
title: "torsocks.conf(5): config file for torsocks - Linux man page"
source: "https://linux.die.net/man/5/torsocks.conf"
---

# torsocks.conf(5) - Linux man page

## Name

**torsocks.conf** - configuration file for ***[torsocks](https://linux.die.net/man/8/torsocks)** (8)*

## Summary

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CokBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNOSFF4STdkdFpRREZYRzNmd1FkUmxvU0tRGAEiFgjsECDsECgCMAI4AV09Chc_6gECCBko_bqbyvj_____ATD9uptKOAFAAUgAUAESlQgKhghodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0cFFBRlhlcnNvNm9zUVBFc211dnphbC1faVN2VkhCMEhGMlFQaFg5cjJyVVp4RUd3cnRuVWNnWll4dUtkeGRUSERLaV80a2FnbnRyQ2lDSzNpYTRDWU8tNldMNUFRSzlnU1pRV0lCcmVnZ1pta1h4M3N0V0pjamNkanU2V2k1VFNzSFIwTFhWaF9Gb242bGdHVER3OUxjMmwzMV9aWVNSRVZSNEFkMkRJUXNQLW1tMk5JV1VvNi12MDZLYWJUYW4tYjNGajFObEJUSng1WVNYUHBtRUEmc2FpPUFNZmwtWVRCcHRLRXlPbW9nYzQtbXpPcWZ0VnNsNlV1dXBzajdSUmFVY2swaWptMXJ5X0c2QS1ab2VZUmVHMkVpN3hyZEVyTTFzcncxaG1tNkNJclZHcDJhaF9fUDNaUGpMZDJ4Q3J0Z243R3MzNnNaVmU5S1laMml3Z2x0SmRKUjdweUJYeFJJNldISk1pclp0VVBmRFdLRDVaemZGU2QtTHZQMXZGUXVmVGU2cGpNT3lRc1NhWFZLLVp0MUh1REZuNW9HVXVoSDAtalZnbjdDTS1wSWluUElkLVVuclRpNEpqeFdYUHZlazBsRXNpSURQVUpkXzRfbVVDdTZ3aEg4SERFTFBfOVNWS3k1VjJXMVY2WG1zUjlNcEdzNloyUFctOXdBVXhSMmd3Q0kzUkRjMUxiNTdJblM5cmU4aTZMb1U0Uk1VTmJnNkRxUnNtZkhrTzFKS05XZGFvWEI5R1VxcHRVRmwxcVdQazU2elBJc3UzdDJKNVJ3MWZmJnNpZz1DZzBBcktKU3pNSG1BaEk0bG82TEVBRSZjaWQ9Q0FRUzlRRUFCYXVnZmNwcHpyeDZ3S3laMjEzYWQ3bFNsYTBKRmtkMzRzZnJWNFFMUDZhZmFJb0lYU3pac2VSb0czV3Q2STVVSWQzbzJOMXhTWnEwbmJwczF5SmxzSDBWOC1zUGVwNFo1eGJYNUctT0ZabnBWSzlTdFZqMGk2V3JBTmROTWRtWmNXTFRuZlFFZHFmZVEtaEFmYmVURkR2MXk2ZkcwdTN3RXNScXMxNkU2MDFuQ3ZiSDRxejBUYzZ4QXFERlV1SFA2M2IyUHZxeUtIQUhvcENvLXNtNlFUc2tQRUFWZmJKUVU2eDVMeTNWdXRXbU1XczRmS3FhR1Fsb05RQzJybXpJUWk0UG9iYTBQalY5XzhsU2k4SEZuSjI1VE1RS0RxUVJNZXJ5TEVIQ2VFSk5McUxSQXNJd1V6THFlSTRzOTJyYU1QaHh5aGdCEgAaACABKAEwBDgAGh4KGkNOSFF4STdkdFpRREZYRzNmd1FkUmxvU0tREAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[日本独享5M  
带宽，仅需25元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CK6x-UyYEapHbJPHu_tMPxrTJyAKepKr8hgGYu4eh8xO66MCD6Q4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTgAU_Q7jfqC8TDlZ7qZ8LKx5Se_2w1U3_ZoZbWIJyQwjCvtCR2wmpPbayFc8OBdtRvufxI6is8wVh_fUDifapZaj1Q8UVxkx728hir6g2AgZDg_XXqSMfCSMgDH2bqkbtSBQ6rHLsbieXR24YpbJXqpnNllJX24Eld19YbigIE-Bw2EjTuQ7mE5qT-N-G2y-o4fQgC9PQ5Mb5S6ZfErOIv_eZcOZDejz5uWiBlouN49VaLoWEupZTfHLIkVrO327shqPOwRrRJh5VLF7hzkhgDWZ9naEI1-8kz4ugeUlCb7jKUwASamKikpQWIBc3El6FUgAeF2LgtqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliirMCO3bWUA7EJ_kPwarg02gyACgGYCwHICwGqDQJDTsgNAeoNEwjo1sSO3bWUAxVxt38EHUZaEinwDQKIDgnYEw6IFAvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAOPQLQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0dDEjt21lAMVcbd_BB1GWhIpEAEYASAAEgJjS_D_BwE&num=1&cid=CAQS9QEABaugfcppzrx6wKyZ213ad7lSla0JFkd34sfrV4QLP6afaIoIXSzZseRoG3Wt6I5UId3o2N1xSZq0nbps1yJlsH0V8-sPep4Z5xbX5G-OFZnpVK9StVj0i6WrANdNMdmZcWLTnfQEdqfeQ-hAfbeTFDv1y6fG0u3wEsRqs16E601nCvbH4qz0Tc6xAqDFUuHP63b2PvqyKHAHopCo-sm6QTskPEAVfbJQU6x5Ly3VutWmMWs4fKqaGQloNQC2rmzIQi4Poba0PjV9_8lSi8HFnJ25TMQKDqQRMeryLEHCeEJNLqLRAsIwUzLqeI4s92raMPhxyhgB&sig=AOD64_0-zO2FYdbcvS89GPD0rGY1r26YUw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI0dDEjt21lAMVcbd_BB1GWhIpEAEYASAAEgJjS_D_BwE)[香港云服务器，仅需19元起，同时还  
有国内，日本多地可选，丰富您的  
业务，拓展您的渠道。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CK6x-UyYEapHbJPHu_tMPxrTJyAKepKr8hgGYu4eh8xO66MCD6Q4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTgAU_Q7jfqC8TDlZ7qZ8LKx5Se_2w1U3_ZoZbWIJyQwjCvtCR2wmpPbayFc8OBdtRvufxI6is8wVh_fUDifapZaj1Q8UVxkx728hir6g2AgZDg_XXqSMfCSMgDH2bqkbtSBQ6rHLsbieXR24YpbJXqpnNllJX24Eld19YbigIE-Bw2EjTuQ7mE5qT-N-G2y-o4fQgC9PQ5Mb5S6ZfErOIv_eZcOZDejz5uWiBlouN49VaLoWEupZTfHLIkVrO327shqPOwRrRJh5VLF7hzkhgDWZ9naEI1-8kz4ugeUlCb7jKUwASamKikpQWIBc3El6FUgAeF2LgtqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliirMCO3bWUA7EJ_kPwarg02gyACgGYCwHICwGqDQJDTsgNAeoNEwjo1sSO3bWUAxVxt38EHUZaEinwDQKIDgnYEw6IFAvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAOPQLQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0dDEjt21lAMVcbd_BB1GWhIpEAEYASAAEgJjS_D_BwE&num=1&cid=CAQS9QEABaugfcppzrx6wKyZ213ad7lSla0JFkd34sfrV4QLP6afaIoIXSzZseRoG3Wt6I5UId3o2N1xSZq0nbps1yJlsH0V8-sPep4Z5xbX5G-OFZnpVK9StVj0i6WrANdNMdmZcWLTnfQEdqfeQ-hAfbeTFDv1y6fG0u3wEsRqs16E601nCvbH4qz0Tc6xAqDFUuHP63b2PvqyKHAHopCo-sm6QTskPEAVfbJQU6x5Ly3VutWmMWs4fKqaGQloNQC2rmzIQi4Poba0PjV9_8lSi8HFnJ25TMQKDqQRMeryLEHCeEJNLqLRAsIwUzLqeI4s92raMPhxyhgB&sig=AOD64_0-zO2FYdbcvS89GPD0rGY1r26YUw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI0dDEjt21lAMVcbd_BB1GWhIpEAEYASAAEgJjS_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CK6x-UyYEapHbJPHu_tMPxrTJyAKepKr8hgGYu4eh8xO66MCD6Q4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTgAU_Q7jfqC8TDlZ7qZ8LKx5Se_2w1U3_ZoZbWIJyQwjCvtCR2wmpPbayFc8OBdtRvufxI6is8wVh_fUDifapZaj1Q8UVxkx728hir6g2AgZDg_XXqSMfCSMgDH2bqkbtSBQ6rHLsbieXR24YpbJXqpnNllJX24Eld19YbigIE-Bw2EjTuQ7mE5qT-N-G2y-o4fQgC9PQ5Mb5S6ZfErOIv_eZcOZDejz5uWiBlouN49VaLoWEupZTfHLIkVrO327shqPOwRrRJh5VLF7hzkhgDWZ9naEI1-8kz4ugeUlCb7jKUwASamKikpQWIBc3El6FUgAeF2LgtqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliirMCO3bWUA7EJ_kPwarg02gyACgGYCwHICwGqDQJDTsgNAeoNEwjo1sSO3bWUAxVxt38EHUZaEinwDQKIDgnYEw6IFAvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAOPQLQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0dDEjt21lAMVcbd_BB1GWhIpEAEYASAAEgJjS_D_BwE&num=1&cid=CAQS9QEABaugfcppzrx6wKyZ213ad7lSla0JFkd34sfrV4QLP6afaIoIXSzZseRoG3Wt6I5UId3o2N1xSZq0nbps1yJlsH0V8-sPep4Z5xbX5G-OFZnpVK9StVj0i6WrANdNMdmZcWLTnfQEdqfeQ-hAfbeTFDv1y6fG0u3wEsRqs16E601nCvbH4qz0Tc6xAqDFUuHP63b2PvqyKHAHopCo-sm6QTskPEAVfbJQU6x5Ly3VutWmMWs4fKqaGQloNQC2rmzIQi4Poba0PjV9_8lSi8HFnJ25TMQKDqQRMeryLEHCeEJNLqLRAsIwUzLqeI4s92raMPhxyhgB&sig=AOD64_0-zO2FYdbcvS89GPD0rGY1r26YUw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI0dDEjt21lAMVcbd_BB1GWhIpEAEYASAAEgJjS_D_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CK6x-UyYEapHbJPHu_tMPxrTJyAKepKr8hgGYu4eh8xO66MCD6Q4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTgAU_Q7jfqC8TDlZ7qZ8LKx5Se_2w1U3_ZoZbWIJyQwjCvtCR2wmpPbayFc8OBdtRvufxI6is8wVh_fUDifapZaj1Q8UVxkx728hir6g2AgZDg_XXqSMfCSMgDH2bqkbtSBQ6rHLsbieXR24YpbJXqpnNllJX24Eld19YbigIE-Bw2EjTuQ7mE5qT-N-G2y-o4fQgC9PQ5Mb5S6ZfErOIv_eZcOZDejz5uWiBlouN49VaLoWEupZTfHLIkVrO327shqPOwRrRJh5VLF7hzkhgDWZ9naEI1-8kz4ugeUlCb7jKUwASamKikpQWIBc3El6FUgAeF2LgtqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliirMCO3bWUA7EJ_kPwarg02gyACgGYCwHICwGqDQJDTsgNAeoNEwjo1sSO3bWUAxVxt38EHUZaEinwDQKIDgnYEw6IFAvQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAOPQLQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI0dDEjt21lAMVcbd_BB1GWhIpEAEYASAAEgJjS_D_BwE&num=1&cid=CAQS9QEABaugfcppzrx6wKyZ213ad7lSla0JFkd34sfrV4QLP6afaIoIXSzZseRoG3Wt6I5UId3o2N1xSZq0nbps1yJlsH0V8-sPep4Z5xbX5G-OFZnpVK9StVj0i6WrANdNMdmZcWLTnfQEdqfeQ-hAfbeTFDv1y6fG0u3wEsRqs16E601nCvbH4qz0Tc6xAqDFUuHP63b2PvqyKHAHopCo-sm6QTskPEAVfbJQU6x5Ly3VutWmMWs4fKqaGQloNQC2rmzIQi4Poba0PjV9_8lSi8HFnJ25TMQKDqQRMeryLEHCeEJNLqLRAsIwUzLqeI4s92raMPhxyhgB&sig=AOD64_0-zO2FYdbcvS89GPD0rGY1r26YUw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI0dDEjt21lAMVcbd_BB1GWhIpEAEYASAAEgJjS_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVOke4EeN83VBQbTPyAMPmPnnP1uc5LqxtZaR4EEfhDgOxyIc1VdxJO_cgQNq7gyhWFerO9Xh8WLemI4PVbfkbqrBzeEIrKxbgpk89GPcVez2fPgkPtuwfLLZtEoNLUc4Y3N29WY6G5KbM4k6cwZfUaFbV2SsePc4byh8E3KrcMj67pSbUjzJVPTmKbBnteFUfdiCjVq8ScufsHwJqN7XouNh2r_xVnrHvmkXCHzQVX85NI9mFlisJ4I25MxsfsmAEPf00T8vW4xx2Y5Cn_hkDfVCrsBIIKXHjh4EgtP9tQXPL-c1faznNHDqPHjMzb4pY9VLzIuRM42yW50mocdZOMas3D0vZrIKfBD0EzGdbEPMUPvhQB6bZRdmzX-sw4FG7S0H4gnzymf6uX04NqNxrYrHms8EScxl-n8Rvoi47FFMGML0iVG41D8zLTJAYRlvglg6KUqertLKl4zi1EOYkYIfnjkQ74uC8V76zNZdMLmlrQ826zRB__7atdQHnnDX5tX5VajEDw1-l_TxOgj2D2ZeOvXtFMgNUtaGUfV0yKpkx20gn8GOzfWXjw4N9ARgLiEfk3iL05dSgihlB9GE-qY4xQa7J_vyr3V3pwP703e8tolhWUXd3yzTAgHt4Hj_TK2ZugBa7obcVAYGvU5KQyFMubJw2PH60hq9MT4-7wmaNLCT9awkOeSfSTFTJ5SBeiMcQffACzFxs9Yy3Z0G1HRCXRB6T4bPrvd8z9zIhCWRTxeaiq-OmwYiPqkStZ3ZDCJzpwoMc7xGGLaZ5vUmCx70634owX4yfb9Tl8ghH6XwMolJ1oYOj43fKhrjZczPT9LSUGJhgmjTa8GOR7RQkZLiCWOpoXbzqBbUgQ64v76DZe2qiyVFWm84wRPx8C25PVWfNkJ83BA6jJFAFP3Bp3RFIXp57eYtc9tuC_nk2QhvqWQa4zdt7JXwGvUiQ5RdoB8bnO3q3ffgP30aQVVl1twGJuADXqUG1i-k1l2BmG-eDKFnhU9A3U1caoVL-pXDAdM84WyoSy_-ks2cDJkUK4tCkSGqJEq6ZGIpGnqqTxVVNp5RQb_8QOVHkuuNnYVqsyEkTG2HSVHHbuVtBUyD2WR6uZE0gpkvJjEdVHJI3_kL_44EPjPnP0Np1mPA92L1esfoWKUgPI6vlutxphL1HPEGR9Ny23gjpGZQf8jv0YFoQGLCfOY8ww_NZlX-VSAPlnV5En6CI--1rFOCap2-_gRxE4tQo7y9ahxJjrVVjKNhpPChJfyI3_rOjGh2xnpEXuw87DNMPNpAPrGjlEIBPtUo63PB_DKSazaQ43Zv1q3_MEkZJ98hbd2OgF1e5ju9nMLCXpIEdySrg19YY7CZavr9NWciLj2-UcH-0ZBwFWUII9IthVa2w7O5df2z1aFoATr6P9xlgTlHv4u0G0HMMF77uKlOgB0kVwF_cYf3hw56BGEtHj4eNly-CB6XA2CSOEChQQ1tFQW6xIsWSzsnUVjFMJKfnEPjPgAxfpCUEFIdTEV-4n411A2wSRTaBIPOAVLk9O5puGrMaSuinH_9i3Tiw2aee3PvKOIcRUbWx9zxLa1IYA5-gCXfgAM_Vk-IMYS_i0tVwRlgLdDJWJqrRn7Z6I_uV9Jwg7-rb9tgvaD02pHdlUdWpPM2usL7sub6-XtnLhuUZ-kxUB4-AXhNtDo9aB0wJvUGQU0RQVRg40942nUvd9VJ_IMMGHJ-rDF7eyrN7tKHt07OueJL7wKDV1CkPkvCe_7k717jNhAn6RJpAXrUMKcDOinesIm8hjg3kr6hvWedUnvvzSOqoJulHU7xzbx2ejUGatV9YEW-J6c9Z1kARORQN_JOX7Z4xN45lcjGbLcamXftChOSmiwPXM6XtIz00CsJpCIin18sipvrGbFnolEk2uFx9198HHxokE8aNqLCPP7E1oTOm0X5qLicg2nHM6DAMdiD6RQLrovHTNnHiePQg112F5X1kOvHDceHT88S8fCSD5c9TudAxqopj-nsuiLXtrvxE_CrZRFj6EAL6A49E1XR5F-zt3Jfu3sEKNC2HUTvhbgLzmVEZmI7Vs89nbFnJWuZgeLaEy_FW0e-QaaIaTJREQx_anvoWxt7LeMOyNslQqU3VJPXDS1qr-yXxsliwFoduY9QTmMkJUdDQy-Fa0XMKgzieruKYoo6cZbmNpkho0gr7WB7B_LtSMkYG6y015uFj6fwC1BiHHapI4Ob-LH6mLtM8OiSsO9mjROJ5H_uPMAskPWMruhBsI1cKz1J2uRRbwHvyu2XRjWGdMRTS-eQeDfk98jGw_JG6qYO4_mNBXDEpThA5lHXW9MFlQkHosSPmlqkwJiIyXkUQbNLbg_4gf4d6k2MGN5Dm9H7cZ0UI68BhBmk4r5J5PS5lXMv8hofk3b2iH2knun3PL4zLDvNzC0rGOvww6m_1BMV5C9kKCQG2_fF7dbpkd9Ke3ZwkD09qKfNFKFWbGK32A&opi=122715837)

By default, torsocks will assume that it should connect to the SOCKS proxy running at 127.0.0.1 on port 9050. This is the default address and port for Tor's socks server on most installations. If you are running a normal Tor installation and have no special requirements, then you should not need to create, edit or invoke a configuration file when using torsocks.

Your installation of torsocks includes a default configuration file that contains values sensible for use with most Tor installations. The installation location for your default configuration file is:

/etc/torsocks.conf

In order to use a configuration file, you must set the environment variable TORSOCKS_CONF_FILE with the location of the file.

If TORSOCKS_CONF_FILE is not set, torsocks will attempt to read the configuration file at /etc/torsocks.conf. If that file cannot be read, torsocks will use sensible defaults for most Tor installations, i.e. it will assume that you want to use a SOCKS proxy running at 127.0.0.1 (localhost) on port 9050.

An example of typical usage is provided under the 'example' heading at the end of this manual page. The script 'usewithtor' provided with your torsocks installation will set this environment variable for you, and load the configuration file provided with your installation.

If you want to use a custom file in a different location, you should set the environment variable yourself and then use the torsocks command, rather than usewithtor.

## Overview

The configuration for torsocks can be anything from two lines to hundreds of lines based on the needs at any particular site. The basic idea is to define any networks the machine can access directly (i.e without the use of a SOCKS server) and define one or many SOCKS servers to be used to access other networks (including a 'default' server).

Local networks are declared using the 'local' keyword in the configuration file. When applications attempt to connect to machines in networks marked as local torsocks will not attempt to use a SOCKS server to negotiate the connection.

Obviously if a connection is not to a locally accessible network it will need to be proxied over a SOCKS server. However, many installations have several different SOCKS servers to be used to access different internal (and external) networks. For this reason the configuration file allows the definition of 'paths' as well as a default SOCKS server.

Paths are declared as blocks in the configuration file. That is, they begin with a 'path {' line in the configuration file and end with a '}' line. Inside this block directives should be used to declare a SOCKS server (as documented later in this manual page) and 'reaches' directives should be used to declare networks and even destination ports in those networks that this server should be used to reach. N.B Each path MUST define a SOCKS server and contain one or more 'reaches' directives.

SOCKS server declaration directives that are not contained within a 'path' block define the default SOCKS server. If torsocks needs to connect to a machine via a SOCKS server (i.e it isn't a network declared as 'local') and no 'path' has declared it can reach that network via a 'reaches' directive this server is used to negotiate the connection.

## Configuration Syntax

The basic structure of all lines in the configuration file is:

> <directive> = <parameters>

The exception to this is 'path' blocks which look like:

> path {
> 
> > <directive> = <parameters>
> 
> }

Empty lines are ignored and all input on a line after a '#' character is ignored.

### Directives

The following directives are used in the torsocks configuration file:

*server*
: The IP address of the SOCKS server (e.g "server = 10.1.4.253"). Only one server may be specified per path block, or one outside a path block (to define the default server). Unless --disable-hostnames was specified to configure at compile time the server can be specified as a hostname (e.g "server = socks.nec.com")

*server_port*
: The port on which the SOCKS server receives requests. Only one server_port may be specified per path block, or one outside a path (for the default server). This directive is not required if the server is on the standard port (1080).

*server_type*
: 
  SOCKS version used by the server. Versions 4 and 5 are supported (but both for only the connect operation). The default is 4. Only one server_type may be specified per path block, or one outside a path (for the default server).
  
  You can use the inspectorsocks utility to determine the type of server, see the 'UTILITIES' section later in this manual page.

*default_user*
: This specifies the default username to be used for username and password authentication in SOCKS version 5. In order to determine the username to use (if the socks server requires username and password authentication) torsocks first looks for the environment variable TSOCKS_USERNAME, then looks for this configuration option, then tries to get the local username. This option is not valid for SOCKS version 4 servers. Only one default_user may be specified per path block, or one outside a path (for the default server)

*default_pass*
: This specified the default password to be used for username and password authentication in SOCKS version 5. In order to determine the password to use (if the socks server requires username and password authentication) torsocks first looks for the environment variable TSOCKS_PASSWORD, then looks for this configuration option. This option is not valid for SOCKS version 4 servers. Onle one default_pass may be specified per path block, or one outside a path (for the default server)

*local*
: An IP/Subnet pair specifying a network which may be accessed directly without proxying through a SOCKS server (e.g "local = 10.0.0.0/255.0.0.0"). Obviously all SOCKS server IP addresses must be in networks specified as local, otherwise torsocks would need a SOCKS server to reach SOCKS servers.

*reaches*
: This directive is only valid inside a path block. Its parameter is formed as IP[:startport[-endport]]/Subnet and it specifies a network (and a range of ports on that network) that can be accessed by the SOCKS server specified in this path block. For example, in a path block "reaches = 150.0.0.0:80-1024/255.0.0.0" indicates to torsocks that the SOCKS server specified in the current path block should be used to access any IPs in the range 150.0.0.0 to 150.255.255.255 when the connection request is for ports 80-1024.

*tordns_enable*
: This enables the use of the 'tordns' feature in torsocks, which overrides the standard C library name resolution calls to use SOCKS. The default value is 'true'.

*tordns_deadpool_range*
: Tor hidden sites do not have real IP addresses. This specifies what range of IP addresses will be handed to the application as "cookies" for .onion names. Of course, you should pick a block of addresses which you aren't going to ever need to actually connect to. The default value is '127.0.69.0/255.255.255.0'.

*tordns_cache_size*
: This specifies the number of IP addresses looked up through SOCKS to cache. The default value is 256. Each entry consumes 260 bytes of memory, so the default adds 66,560 bytes of overhead to each 'torified' process. NOTE: if the number of IP addresses in tordns_deadpool_range is less than the value specified for tordns_cache_size, then the cache will be shrunk to fit the deadpool range. This is to prevent duplicate deadpool addresses from ever appearing in the cache.

## Utilities

torsocks comes with two utilities that can be useful in creating and verifying the torsocks configuration file.

## Example

export TORSOCKS_CONF_FILE=$PWD/torsocks.conf  
torsocks ssh [account@sshserver.com](mailto:account@sshserver.com)

## See Also

***[torsocks](https://linux.die.net/man/8/torsocks)** (8)*

## Author

Robert Hogan ([robert@roberthogan.net](mailto:robert@roberthogan.net)) Shaun Clowes ([delius@progsoc.uts.edu.au](mailto:delius@progsoc.uts.edu.au))

## Copyright

Copyright 2009 Robert Hogan Copyright

2000 Shaun Clowes

Renamed for use by torsocks to avoid conflict with torsocks by Robert Hogan.

torsocks and its documentation may be freely copied under the terms and conditions of version 2 of the GNU General Public License, as published by the Free Software Foundation (Cambridge, Massachusetts, United States of America).

This documentation is based on the documentation for logwrites, another shared library interceptor. One line of code from it was used in torsocks and a lot of the documentation :) logwrites is by [adam@yggdrasil.com](mailto:adam@yggdrasil.com) (Adam J. Richter) and can be had from ftp.yggdrasil.com pub/dist/pkg

## Referenced By

**[torsocks](https://linux.die.net/man/1/torsocks)** (1), **[usewithtor](https://linux.die.net/man/1/usewithtor)** (1)
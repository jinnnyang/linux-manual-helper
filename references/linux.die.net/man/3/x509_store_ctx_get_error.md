---
title: x509_store_ctx_get_error(3) - Linux man page
source: "https://linux.die.net/man/3/x509_store_ctx_get_error"
---

# x509_store_ctx_get_error(3) - Linux man page

## Name

X509_STORE_CTX_get_error, X509_STORE_CTX_set_error, X509_STORE_CTX_get_error_depth, X509_STORE_CTX_get_current_cert, X509_STORE_CTX_get1_chain, X509_verify_cert_error_string - get or set certificate verification status information

## Synopsis

```
#include <openssl/x509.h>
#include <openssl/x509_vfy.h>

int    X509_STORE_CTX_get_error(X509_STORE_CTX *ctx);
void   X509_STORE_CTX_set_error(X509_STORE_CTX *ctx,int s);
int    X509_STORE_CTX_get_error_depth(X509_STORE_CTX *ctx);
X509 * X509_STORE_CTX_get_current_cert(X509_STORE_CTX *ctx);

STACK_OF(X509) *X509_STORE_CTX_get1_chain(X509_STORE_CTX *ctx);

const char *X509_verify_cert_error_string(long n);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNMX2JfSk9ZczVRREZmQzNmd1FkTXN3UTJnGAEiKgjYEhCcoQEYnM09IJzNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSiSrsnK-f____8BMJKuycoBOAFAAUgAUAES9QcK5gdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0V2c1ZlY0Y1NIQzgtOF9JNHRoR2hnQWhXMGFxbG42dHZqYWFyTDF0X3NDSnh3eXBlZTlhamFOdURWRmNfMjJ4QjJSTUhtVTY5Sy11YnlxTFNLaklBckRKOFR5VVhBanpkbncyekZpSkNzZGtPYUNheG5oVHlQNHcza0daQUpQNVdRRTRUdHctakRPMTdqcmgyY1BCWW9oQ2t2dlZXNVpqTWxJLW5XR2RNWUxQNnM0M2FjM3ZOUkhVX1l2bVlVV291OE9adzNZYWQ3ZnFUemxDNUJhOG8mc2FpPUFNZmwtWVNMMlN6NGpNM2lUNEdxUTR2N3BIeXV5LUxtejE5bVVuUFdWQmRqS0lUWkw1LWdsUTNNYlJfZDllSmtLSHg5b2p1SmtlcnppQkhNLUNUcXBvU3B6cjZZQWYzV3VPUjNlT1BTbERuUHVxSFFRSGMzQnAtb1VmMzljZ244VUlqZjFRQ0JOOVNKaFp1clktVVE1SVFDOUtiTmVFVzJRUU1sMi1PNjVHTWpzRWNmcm1OREdiTS12VGhjNkViXzZJd3U2MW9Xam11YmtWLU5VajNrdllNUk5NaFBmV1lJUWlkRFM3aVJfUUNBOEtteTdKRmtmSV9Nc3Fud0F0SFdaSElkU20xQUZCeDBRQjczQTNpZUpBNmdTSVFrQVRmU2VVajBybGsxbUkydzVNLWpZM1diMUhSVVpJSHRfZU5jQmo2S3d0VzRmT3F2SjVOUmFTVEE2WVg5eW5GQTd4ZFJ5RE1feE1BTUtFRVkmc2lnPUNnMEFyS0pTekNLcDctTU1sb3B5RUFFJmNpZD1DQVFTNlFFQUJhdWdmVUFfd1F4bjR3UWlQOURQMTB2UnllQUhZVzQ0MjJZQXVibkJiZFFjUnBJRjNmVHYyUGhyVkx2M2gxZGgxTEtDS0FXLXZETHRNYkRrT3JUbjV1WlFqc3dudGtLYlc5aUtNa1lnWURfdV84dFA3M2xhOXBFdXhlQTEyaEFtOEFIbXNSTmxpUmwxdTEwMEwzYTk0NjMzYnYxTFVPUWxtbi1lQjRiekUwUGF6QWUzX3RtRWcteVFEVmFQUFNMbHFrajNTQ096OEVtR0h1TkJaZ0VydkhfSDlXVTI5WVdTSFQxVFk0bFBNT2J6STB3MFFVVWk3MkR1R21aY0ZJUDFGTUNHRFZqeUhudS1STGZZZFZiR0JwOFdMc2UyLVkwSDRIN1FoazFBd3lRWU5xbmh2UnpCUVJnQhIAGgAgASgAMAQ4ABoeChpDTF9iX0pPWXM1UURGZkMzZndRZE1zd1EyZxAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="en" data-creative-load-listener="">[Python Word  
to PDF, JPG](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C2oSildECav-8HfDv_tMPspjD0A2essrHgwHXuOy2kRWa3brcjg4QASCHifUBYInrxYT0E6ABxZDQ_gPIAQGoAwHIA8sEqgTyAU_Q9AxQt_DQ8c1hxV8LEJArc_Y3Vm5LDyKLNyg5ad6ebubKBCawtDELD3SoFU9ixS0rzSEoaySJvv5ZodiqvvKkGJ9ymiVqNVMhZ988RMqvu9k4yaaBy__2INNRM7mgwuq_V1JVsHEHlzoJaF-UqZrUFWFLK9WG-Z7ZzMvfUuwNJbOay5U09K9ZQnlHARz0GUKzO4hTOseuqzHv7wyitUzXZHIeR3GySUPyWoh1sllzzDApxHvZTYjWSsTlGfTLCHNbiv-gdv3lGK8z4IwUg2s3P21MmI1sSvQrofH_hMqc_AvUqSEKgZWfsTB_l3bIc-MdwASFvdmyvQWIBcOm7j2AB6PvrwGoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIrj-JOYs5QDsQkjRBdXiZ44PoAKAZgLAcgLAaoNAkpQyA0B6g0TCP7i_JOYs5QDFfC3fwQdMswQ2vANAogOCdgTDYgUA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADQw_tAEgoxODYyNzc5NjQyGAGyGAkSArFfGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIv9v8k5izlAMV8Ld_BB0yzBDaEAEYASAAEgIJnfD_BwE&num=1&cid=CAQS6QEABaugfUA_wQxn4wQiP9DP10vRyeAHYW4422YAubnBbdQcRpIF3fTv2PhrVLv3h1dh1LKCKAW-vDLtMbDkOrTn5uZQjswntkKbW9iKMkYgYD_u_8tP73la9pEuxeA12hAm8AHmsRNliRl1u100L3a94633bv1LUOQlmn-eB4bzE0PazAe3_tmEg-yQDVaPPSLlqkj3SCOz8EmGHuNBZgErvH_H9WU29YWSHT1TY4lPMObzI0w0QUUi72DuGmZcFIP1FMCGDVjyHnu-RLfYdVbGBp8WLse2-Y0H4H7Qhk1AwyQYNqnhvRzBQRgB&sig=AOD64_31B0fUX3BeMpKPj5axCu9xfWDMXQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.e-iceblue.com/Introduce/doc-for-python.html%3Fgad_source%3D5%26gad_campaignid%3D129733443%26gclid%3DEAIaIQobChMIv9v8k5izlAMV8Ld_BB0yzBDaEAEYASAAEgIJnfD_BwE)[Fast and High-Quality  
Performance](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C2oSildECav-8HfDv_tMPspjD0A2essrHgwHXuOy2kRWa3brcjg4QASCHifUBYInrxYT0E6ABxZDQ_gPIAQGoAwHIA8sEqgTyAU_Q9AxQt_DQ8c1hxV8LEJArc_Y3Vm5LDyKLNyg5ad6ebubKBCawtDELD3SoFU9ixS0rzSEoaySJvv5ZodiqvvKkGJ9ymiVqNVMhZ988RMqvu9k4yaaBy__2INNRM7mgwuq_V1JVsHEHlzoJaF-UqZrUFWFLK9WG-Z7ZzMvfUuwNJbOay5U09K9ZQnlHARz0GUKzO4hTOseuqzHv7wyitUzXZHIeR3GySUPyWoh1sllzzDApxHvZTYjWSsTlGfTLCHNbiv-gdv3lGK8z4IwUg2s3P21MmI1sSvQrofH_hMqc_AvUqSEKgZWfsTB_l3bIc-MdwASFvdmyvQWIBcOm7j2AB6PvrwGoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIrj-JOYs5QDsQkjRBdXiZ44PoAKAZgLAcgLAaoNAkpQyA0B6g0TCP7i_JOYs5QDFfC3fwQdMswQ2vANAogOCdgTDYgUA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADQw_tAEgoxODYyNzc5NjQyGAGyGAkSArFfGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIv9v8k5izlAMV8Ld_BB0yzBDaEAEYASAAEgIJnfD_BwE&num=1&cid=CAQS6QEABaugfUA_wQxn4wQiP9DP10vRyeAHYW4422YAubnBbdQcRpIF3fTv2PhrVLv3h1dh1LKCKAW-vDLtMbDkOrTn5uZQjswntkKbW9iKMkYgYD_u_8tP73la9pEuxeA12hAm8AHmsRNliRl1u100L3a94633bv1LUOQlmn-eB4bzE0PazAe3_tmEg-yQDVaPPSLlqkj3SCOz8EmGHuNBZgErvH_H9WU29YWSHT1TY4lPMObzI0w0QUUi72DuGmZcFIP1FMCGDVjyHnu-RLfYdVbGBp8WLse2-Y0H4H7Qhk1AwyQYNqnhvRzBQRgB&sig=AOD64_31B0fUX3BeMpKPj5axCu9xfWDMXQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.e-iceblue.com/Introduce/doc-for-python.html%3Fgad_source%3D5%26gad_campaignid%3D129733443%26gclid%3DEAIaIQobChMIv9v8k5izlAMV8Ld_BB0yzBDaEAEYASAAEgIJnfD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C2oSildECav-8HfDv_tMPspjD0A2essrHgwHXuOy2kRWa3brcjg4QASCHifUBYInrxYT0E6ABxZDQ_gPIAQGoAwHIA8sEqgTyAU_Q9AxQt_DQ8c1hxV8LEJArc_Y3Vm5LDyKLNyg5ad6ebubKBCawtDELD3SoFU9ixS0rzSEoaySJvv5ZodiqvvKkGJ9ymiVqNVMhZ988RMqvu9k4yaaBy__2INNRM7mgwuq_V1JVsHEHlzoJaF-UqZrUFWFLK9WG-Z7ZzMvfUuwNJbOay5U09K9ZQnlHARz0GUKzO4hTOseuqzHv7wyitUzXZHIeR3GySUPyWoh1sllzzDApxHvZTYjWSsTlGfTLCHNbiv-gdv3lGK8z4IwUg2s3P21MmI1sSvQrofH_hMqc_AvUqSEKgZWfsTB_l3bIc-MdwASFvdmyvQWIBcOm7j2AB6PvrwGoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIrj-JOYs5QDsQkjRBdXiZ44PoAKAZgLAcgLAaoNAkpQyA0B6g0TCP7i_JOYs5QDFfC3fwQdMswQ2vANAogOCdgTDYgUA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADQw_tAEgoxODYyNzc5NjQyGAGyGAkSArFfGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIv9v8k5izlAMV8Ld_BB0yzBDaEAEYASAAEgIJnfD_BwE&num=1&cid=CAQS6QEABaugfUA_wQxn4wQiP9DP10vRyeAHYW4422YAubnBbdQcRpIF3fTv2PhrVLv3h1dh1LKCKAW-vDLtMbDkOrTn5uZQjswntkKbW9iKMkYgYD_u_8tP73la9pEuxeA12hAm8AHmsRNliRl1u100L3a94633bv1LUOQlmn-eB4bzE0PazAe3_tmEg-yQDVaPPSLlqkj3SCOz8EmGHuNBZgErvH_H9WU29YWSHT1TY4lPMObzI0w0QUUi72DuGmZcFIP1FMCGDVjyHnu-RLfYdVbGBp8WLse2-Y0H4H7Qhk1AwyQYNqnhvRzBQRgB&sig=AOD64_31B0fUX3BeMpKPj5axCu9xfWDMXQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.e-iceblue.com/Introduce/doc-for-python.html%3Fgad_source%3D5%26gad_campaignid%3D129733443%26gclid%3DEAIaIQobChMIv9v8k5izlAMV8Ld_BB0yzBDaEAEYASAAEgIJnfD_BwE)[E-ICEBLUE](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C2oSildECav-8HfDv_tMPspjD0A2essrHgwHXuOy2kRWa3brcjg4QASCHifUBYInrxYT0E6ABxZDQ_gPIAQGoAwHIA8sEqgTyAU_Q9AxQt_DQ8c1hxV8LEJArc_Y3Vm5LDyKLNyg5ad6ebubKBCawtDELD3SoFU9ixS0rzSEoaySJvv5ZodiqvvKkGJ9ymiVqNVMhZ988RMqvu9k4yaaBy__2INNRM7mgwuq_V1JVsHEHlzoJaF-UqZrUFWFLK9WG-Z7ZzMvfUuwNJbOay5U09K9ZQnlHARz0GUKzO4hTOseuqzHv7wyitUzXZHIeR3GySUPyWoh1sllzzDApxHvZTYjWSsTlGfTLCHNbiv-gdv3lGK8z4IwUg2s3P21MmI1sSvQrofH_hMqc_AvUqSEKgZWfsTB_l3bIc-MdwASFvdmyvQWIBcOm7j2AB6PvrwGoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIrj-JOYs5QDsQkjRBdXiZ44PoAKAZgLAcgLAaoNAkpQyA0B6g0TCP7i_JOYs5QDFfC3fwQdMswQ2vANAogOCdgTDYgUA9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAADQw_tAEgoxODYyNzc5NjQyGAGyGAkSArFfGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIv9v8k5izlAMV8Ld_BB0yzBDaEAEYASAAEgIJnfD_BwE&num=1&cid=CAQS6QEABaugfUA_wQxn4wQiP9DP10vRyeAHYW4422YAubnBbdQcRpIF3fTv2PhrVLv3h1dh1LKCKAW-vDLtMbDkOrTn5uZQjswntkKbW9iKMkYgYD_u_8tP73la9pEuxeA12hAm8AHmsRNliRl1u100L3a94633bv1LUOQlmn-eB4bzE0PazAe3_tmEg-yQDVaPPSLlqkj3SCOz8EmGHuNBZgErvH_H9WU29YWSHT1TY4lPMObzI0w0QUUi72DuGmZcFIP1FMCGDVjyHnu-RLfYdVbGBp8WLse2-Y0H4H7Qhk1AwyQYNqnhvRzBQRgB&sig=AOD64_31B0fUX3BeMpKPj5axCu9xfWDMXQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.e-iceblue.com/Introduce/doc-for-python.html%3Fgad_source%3D5%26gad_campaignid%3D129733443%26gclid%3DEAIaIQobChMIv9v8k5izlAMV8Ld_BB0yzBDaEAEYASAAEgIJnfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVJn40bd75hgEoGhcLAkFy8xq07Zna_IelaCcUJM1dLoHZ8idu1-9ilK_0cmj5rabWsJIhPLbm4AEHmzSssdszxExbn2zEr0HJJGGYCgGCtxan5K6XT3m8PYtfiaK2hXPi5f3BthwR-FjweHEWbO73Jr1C8jG_6oxARE8GYE7qHktmOASonU_n6g9PyDYD97Af91SC9YKDbWb0D1yRRe2r7zq6uR3MSwd5fFBiP4839T_yjl3eCJPxC-vAFGB_c3M7M1Hb3V5ha8xMm2GqN5OM6DLz0aoCYe9SqFOPDAakkwH2cDI__D7YPtv1rkHnRl0pYNMFsban9O9LnKBCyy5--q7FX3SUWJK4hqO9miYNLgYitwa99tZqTcKPnvLUg-j_sZEXRo28jzZRvio1u3jYhKFIyiTd-SrpqrfoyvyM7i4mV7vbUHAfGlmXu9nrEyZBmSqeIp4JOJ6W6fBe-VvSiTIHadU8Ngarm7Spl27UDCM_4PMQGt9OBGciTXV5FIrh0x31P-AGo-T5KjHusPiKuf50wp14nR5_Ab4WUmEyIOZSyplmNfCQPi6J6g6U-B_WN3FXPGxy4psFanI78mauleKt74ZRBqlxGkH2HEVNkM9Aajqyu0pe36o56evQFbpotoVxsGMzcsEh1V1TujkEtEcsiN0Wcuwwj_IoA1GNViNbTkalQrHVOix4mScfIkEqnXIq3I0yHTSg22HCPiR_bRl67QrBqFIz6qu1iCvXiKKISh7xX-vNmt1Oql5FfAtJ7ajnbTxATezBW--Qjf404tJARIxmRRoqGZ2qhkEdNAvjeJBQC4uHohGZROi8ScKM6S5v3H_R3eiyINUttuQhtcvI_IYv30y6LbXUHy2vZTgTFiULv3VU-0b4_bemn2RjyOjwYQlJ1FDgtlmYRpv8hvmfidOJ4UC_abQC60tG3YMb1xp2-Zwfr1ZGAZXze3rejTkrtPxLiUKbz06AlEAMEHZO5e1Uk6li-eq2xHO7dfR_8ZQxO3bzmmL-f3FVZjbYikibnWmIjPAqSJ8kifqKZCeKuAbi1yTi7c3Mbdty6s4p0pmRBZEbNp14P-HeZUwP1O5D0P9IlRYpMcouNjzC7B_RmIUC3JX1xI4wOzbW9rfKHiKsT2qrmlHodBFzr3krWs69TdHoVYXXMGMsvqyu2pp8MTD8RECaQg8juOUq-32VSLDvHGo_8qr7lXbVvcpkvksQNWWmA72Hg_hrltf8YGwi5fCLiwkcxFxTE7nI9an3PfAVDnG4FpxhevmwnWpspD4r1a8fO35MGzcAtJ3Dw70IjFjyJY8J52L9aalniBjJdHlyEeTL_XPn3t41UQ79lqHMGsQ1EvPJjzKo0Ldd1PtvufB7C8UuKBEdh4SSzqvrJpzaALW4tYEX2krwk3De26okyCcsxNkRNLqnZrYNLq11fAprAp9f04a3aiDmojIMdDA_19y-GxTLzmdG9n8kvEH_OvQPpRpO6brZ-90cdam1a9i8viIWr3vg0tWtKAEq09YyhKOff9VOe2omusU3U76ztF8KLzNrXsNsWvGqm7iZdK0t6cjnKjEGsB5kHrjrct5wr3v7koBzwex33fvwI01eHco0X00uuzMiqnKNcKKGZc0OTMuVtb7kgcGl79HaHSbp1uHeoQXfwEnoItYcHHuOXRi4aqq-m_dwr37IJXM3CKFgNd5PizwPe8fRIsNhignL5SCu-fqgwwJwtPbcOluZnHiaJM1xgnw-QSZtGf-wTCh_FZBp27ESOnfhmp4yDfILVHwEdgrz6d4ZTLCJ7wG7LZqeS-N1mjxhIXM8J_jThtgAnwkXmmQhH7wMxZ23Mj05PUktayL-cOl8_sEnje-6SnWb_j9o2qx-UC2_9jTBzxldXSnS-3OGtlz6nAjhIQdL79bIxEzSgXdB8IlVC3UEcyPx5Iat6SAdxZeqBA_G0Nw4WXqYrUo19COXqwq9I0z1f6B9lIZd-b5Cl9wP-WFt9MDtP4dYJs-OwQD_CH1Ync1Q81jXjx9iOSXlk83Pf1RLXeoXEzbZGZ3dH3rcCmLGA2_GdupWPt2BKl2p1_AwPKA9vOyfNSUr-LdQqPh-9I6NUhDK2a9rUVIPjVnjE09chzZC5xlhvvjI4HB5_JxE8Gp5UumRUUEZOPAyA583clxGB31Sq2DWhhItcn9ODi7sR89X6XRYK1QM3SgACqIP35dKV2P2Yf63EXd0oLmIpeTPQldIf28SXFEXOKc83ahmkTZ2-9kibejwP9oi3hD0xeo1yUld7i7QrC27VYybcX2wwD_rS66-JLegnfakKSyDKlTai_e3edUFOdeINgUZ3tAIyrbtHVqIH5h1iMlDzUQ5sPS9PRqtBDgtsVKWvyiCysJCLbttqJLI4Kuhf0UhXum5Vs28urV2kVPD4qkM3k4nIoeZPEobcn6WCPTEcUIPcTk-rYiStD6tDy7tFTnrcK0QGwOQjo5v2RcU&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTRR_nzXVJ-3MfqdkD35ZIqHiGjTpzuPPPeRwT3rZe7aK-sbOAb2HSpFZteOpA-ytwPtxtRVQSIG15mA0vEaneaegw4lA)

These functions are typically called after *X509_verify_cert()* has indicated an error or in a verification callback to determine the nature of an error.

*X509_STORE_CTX_get_error()* returns the error code of **ctx** , see the **ERROR CODES** section for a full description of all error codes.

*X509_STORE_CTX_set_error()* sets the error code of **ctx** to **s** . For example it might be used in a verification callback to set an error based on additional checks.

*X509_STORE_CTX_get_error_depth()* returns the **depth** of the error. This is a non-negative integer representing where in the certificate chain the error occurred. If it is zero it occured in the end entity certificate, one if it is the certificate which signed the end entity certificate and so on.

*X509_STORE_CTX_get_current_cert()* returns the certificate in **ctx** which caused the error or **NULL** if no certificate is relevant.

*X509_STORE_CTX_get1_chain()* returns a complete validate chain if a previous call to *X509_verify_cert()* is successful. If the call to *X509_verify_cert()* is **not** successful the returned chain may be incomplete or invalid. The returned chain persists after the **ctx** structure is freed, when it is no longer needed it should be free up using:

```
sk_X509_pop_free(chain, X509_free);
```

*X509_verify_cert_error_string()* returns a human readable error string for verification error **n** .

## Return Values

*X509_STORE_CTX_get_error()* returns **X509_V_OK** or an error code.

*X509_STORE_CTX_get_error_depth()* returns a non-negative error depth.

*X509_STORE_CTX_get_current_cert()* returns the cerificate which caused the error or **NULL** if no certificate is relevant to the error.

*X509_verify_cert_error_string()* returns a human readable error string for verification error **n** .

## Error Codes

A list of error codes and messages is shown below. Some of the error codes are defined but currently never returned: these are described as "unused".

**X509_V_OK: ok**
: the operation was successful.

**X509_V_ERR_UNABLE_TO_GET_ISSUER_CERT: unable to get issuer certificate**
: the issuer certificate could not be found: this occurs if the issuer certificate of an untrusted certificate cannot be found.

**X509_V_ERR_UNABLE_TO_GET_CRL: unable to get certificate CRL**
: the CRL of a certificate could not be found.

**X509_V_ERR_UNABLE_TO_DECRYPT_CERT_SIGNATURE: unable to decrypt certificate's signature**
: the certificate signature could not be decrypted. This means that the actual signature value could not be determined rather than it not matching the expected value, this is only meaningful for RSA keys.

**X509_V_ERR_UNABLE_TO_DECRYPT_CRL_SIGNATURE: unable to decrypt CRL 's signature**
: the CRL signature could not be decrypted: this means that the actual signature value could not be determined rather than it not matching the expected value. Unused.

**X509_V_ERR_UNABLE_TO_DECODE_ISSUER_PUBLIC_KEY: unable to decode issuer public key**
: the public key in the certificate SubjectPublicKeyInfo could not be read.

**X509_V_ERR_CERT_SIGNATURE_FAILURE: certificate signature failure**
: the signature of the certificate is invalid.

**X509_V_ERR_CRL_SIGNATURE_FAILURE: CRL signature failure**
: the signature of the certificate is invalid.

**X509_V_ERR_CERT_NOT_YET_VALID: certificate is not yet valid**
: the certificate is not yet valid: the notBefore date is after the current time.

**X509_V_ERR_CERT_HAS_EXPIRED: certificate has expired**
: the certificate has expired: that is the notAfter date is before the current time.

**X509_V_ERR_CRL_NOT_YET_VALID: CRL is not yet valid**
: the CRL is not yet valid.

**X509_V_ERR_CRL_HAS_EXPIRED: CRL has expired**
: the CRL has expired.

**X509_V_ERR_ERROR_IN_CERT_NOT_BEFORE_FIELD: format error in certificate's notBefore field**
: the certificate notBefore field contains an invalid time.

**X509_V_ERR_ERROR_IN_CERT_NOT_AFTER_FIELD: format error in certificate's notAfter field**
: the certificate notAfter field contains an invalid time.

**X509_V_ERR_ERROR_IN_CRL_LAST_UPDATE_FIELD: format error in CRL 's lastUpdate field**
: the CRL lastUpdate field contains an invalid time.

**X509_V_ERR_ERROR_IN_CRL_NEXT_UPDATE_FIELD: format error in CRL 's nextUpdate field**
: the CRL nextUpdate field contains an invalid time.

**X509_V_ERR_OUT_OF_MEM: out of memory**
: an error occurred trying to allocate memory. This should never happen.

**X509_V_ERR_DEPTH_ZERO_SELF_SIGNED_CERT: self signed certificate**
: the passed certificate is self signed and the same certificate cannot be found in the list of trusted certificates.

**X509_V_ERR_SELF_SIGNED_CERT_IN_CHAIN: self signed certificate in certificate chain**
: the certificate chain could be built up using the untrusted certificates but the root could not be found locally.

**X509_V_ERR_UNABLE_TO_GET_ISSUER_CERT_LOCALLY: unable to get local issuer certificate**
: the issuer certificate of a locally looked up certificate could not be found. This normally means the list of trusted certificates is not complete.

**X509_V_ERR_UNABLE_TO_VERIFY_LEAF_SIGNATURE: unable to verify the first certificate**
: no signatures could be verified because the chain contains only one certificate and it is not self signed.

**X509_V_ERR_CERT_CHAIN_TOO_LONG: certificate chain too long**
: the certificate chain length is greater than the supplied maximum depth. Unused.

**X509_V_ERR_CERT_REVOKED: certificate revoked**
: the certificate has been revoked.

**X509_V_ERR_INVALID_CA: invalid CA certificate**
: a CA certificate is invalid. Either it is not a CA or its extensions are not consistent with the supplied purpose.

**X509_V_ERR_PATH_LENGTH_EXCEEDED: path length constraint exceeded**
: the basicConstraints pathlength parameter has been exceeded.

**X509_V_ERR_INVALID_PURPOSE: unsupported certificate purpose**
: the supplied certificate cannot be used for the specified purpose.

**X509_V_ERR_CERT_UNTRUSTED: certificate not trusted**
: the root CA is not marked as trusted for the specified purpose.

**X509_V_ERR_CERT_REJECTED: certificate rejected**
: the root CA is marked to reject the specified purpose.

**X509_V_ERR_SUBJECT_ISSUER_MISMATCH: subject issuer mismatch**
: the current candidate issuer certificate was rejected because its subject name did not match the issuer name of the current certificate. This is only set if issuer check debugging is enabled it is used for status notification and is **not** in itself an error.

**X509_V_ERR_AKID_SKID_MISMATCH: authority and subject key identifier mismatch**
: the current candidate issuer certificate was rejected because its subject key identifier was present and did not match the authority key identifier current certificate. This is only set if issuer check debugging is enabled it is used for status notification and is **not** in itself an error.

**X509_V_ERR_AKID_ISSUER_SERIAL_MISMATCH: authority and issuer serial number mismatch**
: the current candidate issuer certificate was rejected because its issuer name and serial number was present and did not match the authority key identifier of the current certificate. This is only set if issuer check debugging is enabled it is used for status notification and is **not** in itself an error.

**X509_V_ERR_KEYUSAGE_NO_CERTSIGN:key usage does not include certificate signing**
: the current candidate issuer certificate was rejected because its keyUsage extension does not permit certificate signing. This is only set if issuer check debugging is enabled it is used for status notification and is **not** in itself an error.

**X509_V_ERR_INVALID_EXTENSION: invalid or inconsistent certificate extension**
: A certificate extension had an invalid value (for example an incorrect encoding) or some value inconsistent with other extensions.

**X509_V_ERR_INVALID_POLICY_EXTENSION: invalid or inconsistent certificate policy extension**
: A certificate policies extension had an invalid value (for example an incorrect encoding) or some value inconsistent with other extensions. This error only occurs if policy processing is enabled.

**X509_V_ERR_NO_EXPLICIT_POLICY: no explicit policy**
: The verification flags were set to require and explicit policy but none was present.

**X509_V_ERR_DIFFERENT_CRL_SCOPE: Different CRL scope**
: The only CRLs that could be found did not match the scope of the certificate.

**X509_V_ERR_UNSUPPORTED_EXTENSION_FEATURE: Unsupported extension feature**
: Some feature of a certificate extension is not supported. Unused.

**X509_V_ERR_PERMITTED_VIOLATION: permitted subtree violation**
: A name constraint violation occured in the permitted subtrees.

**X509_V_ERR_EXCLUDED_VIOLATION: excluded subtree violation**
: A name constraint violation occured in the excluded subtrees.

**X509_V_ERR_SUBTREE_MINMAX: name constraints minimum and maximum not supported**
: A certificate name constraints extension included a minimum or maximum field: this is not supported.

**X509_V_ERR_UNSUPPORTED_CONSTRAINT_TYPE: unsupported name constraint type**
: An unsupported name constraint type was encountered. OpenSSL currently only supports directory name, DNS name, email and URI types.

**X509_V_ERR_UNSUPPORTED_CONSTRAINT_SYNTAX: unsupported or invalid name constraint syntax**
: The format of the name constraint is not recognised: for example an email address format of a form not mentioned in RFC3280 . This could be caused by a garbage extension or some new feature not currently supported.

**X509_V_ERR_CRL_PATH_VALIDATION_ERROR: CRL path validation error**
: An error occured when attempting to verify the CRL path. This error can only happen if extended CRL checking is enabled.

**X509_V_ERR_APPLICATION_VERIFICATION: application verification failure**
: an application specific error. This will never be returned unless explicitly set by an application.

## Notes

The above functions should be used instead of directly referencing the fields in the **X509_VERIFY_CTX** structure.

In versions of OpenSSL before 1.0 the current certificate returned by *X509_STORE_CTX_get_current_cert()* was never **NULL** . Applications should check the return value before printing out any debugging information relating to the current certificate.

If an unrecognised error code is passed to *X509_verify_cert_error_string()* the numerical value of the unknown code is returned in a static buffer. This is not thread safe but will never happen unless an invalid code is passed.

## See Also

**[x509_verify_cert](https://linux.die.net/man/3/x509_verify_cert)** (3)

## History

TBA

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 281:
: You forgot a '=back' before '=head1'

## Referenced By

**[x509_store_ctx_set_verify_cb](https://linux.die.net/man/3/x509_store_ctx_set_verify_cb)** (3)
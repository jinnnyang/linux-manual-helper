---
title: gpt-bundle(8) - Linux man page
source: "https://linux.die.net/man/8/gpt-bundle"
---

# gpt-bundle(8) - Linux man page

## Name

**gpt-bundle** - Creates binary or source bundles from an installation or a collection of source packages.

## Synopsis

**gpt-bundle** [options] packages

```
Options:

   -verbose                       Print copious output
   -help                          Print usage
   -man                           Print man page.
   -version                       Print GPT version.
   -srcdir=PATH                   Directory containing source packages
   -tmpdir=PATH                   Directory used to create binary packages
   -installdir=PATH               Directory containing an installation
   -bn=NAME                       Name of the bundle
   -bv=MAJOR.MINOR                Version of the bundle
   -bs=STABILITY                  Stability of the bundle contents
   -bl=VERSION                    Version Label of the bundle
   -native                        Create bundles of native pkgs (RPMs only).
   -all                           Bundle everything in the package directory..
   -nodeps                        Don't include any dependent packages.
   -nosetups                      Don't include dependent setup packages.
   -template                      Outputs empty Bundle Def XML file.
   -bundledef=FILE                Outputs XML file with command line values.
   -exclude=PACKAGE               Don't include PACKAGE in bundle
   -config=FILE                   Use bundle options stored in FILE
   -xml=FILE                      XML bundle description file
   -output=FILE                   Name of the bundle file,
   -rpmprefix=PATH                Absolute path encoded in the RPM.
   -buildnumber=NUMBER            Build number used for pgm_static packages
   -rpmlicense=LABEL              License Label added to the RPM header
   [packages]                     List of packages to be bundled
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPclVzNm5OdFpRREZZTTRSQWdkcGZrSDNRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES5RAK1hBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2WVhlUG1oRHpzZmtVU2FQMU5pRllLeUNaZXFRakpHVUxhMDVDTk90bjdERXJJZ2c4eEt1RVJJbTFWLVlndmJXcFh4T2ZyaThlbEo3Y0xtMEVRN1lQZzRqc2RTck5fd00xVGMySE9XVHlud1V2aGtmYldyVUExUVdNaFQxOEczUEdqN2I2eFRxbVhTMU5xbm1QcFlxMU14eU9EQ2pEMWlKMHpsOTZlQ3dObk12Smx3YUpQb1RsOEE1bVEtb0RfQWc0dEFRTUp3MTgxelQ5QmxqQjhrZDdIVnhkY2x3NUFSM0JmdTJHRFlEZlpyVnN0NTlxS3d2bjh1WHlmb2lMbHV6Rk1TaHF2Z0U0YmRqUjFXc0U4VHRlZ3JyTDNDazlrejRtVFVRRnVDMlNOUjBiNzZTcjZpZ1Y4Z0VqQk5ZdXpIRHo0Wnl3NzBoMVRtMGswaklwejEzWTd3MGtLWk9XOTVHZ2ZnVXI0T1RSeHJsQTFYTkdHV0xGOGtaNjhFTUZnNFpmRktiR1QxdHN3NzNOblR6alNBOXgyU2cyR0lEcHRfQjkxelBWSjFiX1JZdUlPYkY4N0JmdHJFMWt2enZyZlN1TzNMYXdfVFpSa2ZQdlNMSHNiV1lVQ0M0OTMtUzNzbXQ4NGpaX19iVURBVTd4TUp5MVF2UVAzVTBnX0RLYUp3WGV3T0FpVVhyQk5ienVtU2NoQld1TkNPQUVOUlZQeFM0Y3A3dlg0VEpDRTlLdWJtRjRRNjl4aXlNNmZtam9FZjlwSnJsNnNtWXVUYTZxS0Zaams4OGt3dXpjMmRyZWJqY0VnVmRaUnpWTldSalRsbC1ObzN6Z2RoYzdOQklHeXU0cnNZbXpPSzQybHh2Q1JWSXQzeVpINzl2NnNxNEpwQm1pUnByaTlGSXgtTVB6QU5tZ0VNUUt1NUxEX3N4amFZMnNMd0prMVRfbU04R3lOUGwyNG1TSXZZVk9tbnFuVWdiSmZveXFPcWplaXctQUdPcjl2cDlqRVA3SVRtSWU0YkFnNVZpd2ZJT2hnTHdfMW40b0pmR3Z2RFZzNmRZbkdIRHh0OFRqd3dWNG5rRnY2NnNzcWxIVDAxdW9EeEhmSUhPRldrRUMydmFHbm1nb1VfWjlzZXEyN2ZucnVwNk84bDR2VU1UZm1SelNQRmhhdWtWVlozZlJzNXpiNG9mS3lHRmNtQ3l0OEIwS0d3VWRQRk9VU1JCZjlmM0gxelV1VGRqWlpTdEZZcnltYVpPQmlRUlNiRlE0Wk40NzNxVEQzbkxKb3VFNjZBSGZyWEI5RlY1Y2RCT1RFNGpHS040QTlIcFBTX3dYSHQ2bkdoRnpaZlBwampicy1sNGNsN2lyX3N3Q2kxVXB3Y0k5VUp3dEFmWHg3bzJZRlIwcTN5dWtuN3I3eU9QX2V3NE8tUFY0VkRQbDU2SXJ6WWtXMGlRYVVoWnNXSURkaWotM09LeTdoVlFVYnlCZURiZTFPbWhobUF2a2VDUnpMOUtTYVlmQVo2WWJtd3YwNmxiczBBeFVpc3pGeUhmZkZaNFVpQWtpeWZseXNtbjlMQm5fTjM4UWd4WW9WQ0NRc1lONmduQzlQTkg1djhyUmZiVzI0bm0wbGlwZ3c3R0szYW1hZUlPcDhOOXpUMXB1ZUNTaHpVTFYyS1N6ZG5IN3pNOEVIX1NoUU5xVGNXelBmck5RNlltQTF1Nl9NU2RWc0VGRllqTnZpbHlSWndYbEQwUW50MzNwVWw0WnVSQno3WlNaWkw2cDd5M3d1SjB2el9vaGlFN2QxNXV3NmpBWi1UNTZ3NUtqWm92eTVfdUc4MWdGNmRMd1FGZkU2TG5WY2x6QkJKSms2cEdfVnZvQ0kmc2FpPUFNZmwtWVFKQ0NjTDNKdnV2TjVGOThWYjBDTXAwdUptTVNjVER3YTRzRV8yRmljWWpsQXBrNWdjTEdkMHJmM05IbzJyaHpWRW9hSkJneHN0X0I1MHl6UEg3UVRRMHBBSGJ3ZTluWlZUQUdoR2JGTVpFbWdvRXByYWM2SnlBQVBUQThsZkRBcHFTUWN4ZFhPYjd3Y0RxbWJsR3J6U1J3aTRFSFRNUXk2ZXZxMHY0X3poTkJnV0F4czFGTmY5cFoyRExYZi1ZOWd0UFVkVTBWY3Izd2hIS19LTTBZRG9zclhtSnAzbmZ5NDFBV3gxNjRrX1pDNkUwajh5R1dvR3NvZTQ0b3p0OHByRHN6UlZIbUczbGhDUHhkbzgwUUhHU2xMVUNnMnM0RFA1WF9JOF8zczNHbkRndy1UeWRfZUI2Rm9kUjhEZFA5WW9ua2F2NW81N1Q3TFpTYTZwdFl1eCZzaWc9Q2cwQXJLSlN6RTZGUUFaVHlOa1RFQUUmY2lkPUNBUVMwQUVBQmF1Z2ZXaWVEcEdCUlRLelc0YVZ1c2ExRWhiY1F6bjUtM1c5azJPQTRwUjFnUnJUd3lueTJKN3pYVUZCbWhsMFRWTmcxcHE0bHFNRW9YYjBEc0FEX0JvWmwzaGNKNXNxRXZqSXIzUFEwczNkWWVwT0t2cVZGWnhYQUl6S040UFgxQ1Fvd1dteTdVX1dJbklXOTB1MEtUaWlPVHlhZklkczlrN3RDajk5R0dQQS1sV0V4WEJwMVQzTU5PRmYwZVZEdFBlQTk5dUMyY0Q4dGlHTm9fVkRvdUc2ME41RWstOXdMdU1QS1JaWGtoNTdfc2xCc2FLSUpTWjM4em1XbjlhZ2F2a3RrWDdjdTFRdkk0NlJaV0hMR0FFEgAaACABKAAwBDgAGh4KGkNPclVzNm5OdFpRREZZTTRSQWdkcGZrSDNREAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLVkkxBUEauriO4PxkPIPpfOf6A2e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTiAU_Q3svxY-zwCURvKuFVPMeR--Spvp2Ai136EWak5oTl5XKdKyUMTJfWSR2pPFU4AAEHXEpgBvpVnwTiJ2Pe-Zv-cGodvLI_f76IiE7nKdaLL_K_O_qEeMH9Up-SnK677ymuACKPsRuSGzzdfjeR3kHFylXZ2n_m0vsjzijYZ6--HPLcW8LJqfbCLarssa4rCzDO-WQKgCyEaaxo2_HYLUkzIs_YSGap98PZzG0NB4Uks306dmzae8HCz_9Fi8TGnn9FXKHejfHCSrJORzMAb8dfZBHyEUBgVjv8QJHJWYyGM9bABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljkv7OpzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi02bOpzbWUAxWDOEQIHaX5B93wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE&num=1&cid=CAQS0AEABaugfWieDpGBRTKzW4aVusa1EhbcQzn5-3W9k2OA4pR1gRrTwyny2J7zXUFBmhl0TVNg1pq4lqMEoXb0DsAD_BoZl3hcJ5sqEvjIr3PQ0s3dYepOKvqVFZxXAIzKN4PX1CQowWmy7U_WInIW90u0KTiiOTyafIds9k7tCj99GGPA-lWExXBp1T3MNOFf0eVDtPeA99uC2cD8tiGNo_VDouG60N5Ek-9wLuMPKRZXkh57_slBsaKIJSZ38zmWn9agavktkX7cu1QvI46RZWHLGAE&sig=AOD64_3AgQOcA87mPzxIzLUxcDB9OMUQeg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLVkkxBUEauriO4PxkPIPpfOf6A2e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTiAU_Q3svxY-zwCURvKuFVPMeR--Spvp2Ai136EWak5oTl5XKdKyUMTJfWSR2pPFU4AAEHXEpgBvpVnwTiJ2Pe-Zv-cGodvLI_f76IiE7nKdaLL_K_O_qEeMH9Up-SnK677ymuACKPsRuSGzzdfjeR3kHFylXZ2n_m0vsjzijYZ6--HPLcW8LJqfbCLarssa4rCzDO-WQKgCyEaaxo2_HYLUkzIs_YSGap98PZzG0NB4Uks306dmzae8HCz_9Fi8TGnn9FXKHejfHCSrJORzMAb8dfZBHyEUBgVjv8QJHJWYyGM9bABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljkv7OpzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi02bOpzbWUAxWDOEQIHaX5B93wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE&num=1&cid=CAQS0AEABaugfWieDpGBRTKzW4aVusa1EhbcQzn5-3W9k2OA4pR1gRrTwyny2J7zXUFBmhl0TVNg1pq4lqMEoXb0DsAD_BoZl3hcJ5sqEvjIr3PQ0s3dYepOKvqVFZxXAIzKN4PX1CQowWmy7U_WInIW90u0KTiiOTyafIds9k7tCj99GGPA-lWExXBp1T3MNOFf0eVDtPeA99uC2cD8tiGNo_VDouG60N5Ek-9wLuMPKRZXkh57_slBsaKIJSZ38zmWn9agavktkX7cu1QvI46RZWHLGAE&sig=AOD64_3AgQOcA87mPzxIzLUxcDB9OMUQeg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLVkkxBUEauriO4PxkPIPpfOf6A2e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTiAU_Q3svxY-zwCURvKuFVPMeR--Spvp2Ai136EWak5oTl5XKdKyUMTJfWSR2pPFU4AAEHXEpgBvpVnwTiJ2Pe-Zv-cGodvLI_f76IiE7nKdaLL_K_O_qEeMH9Up-SnK677ymuACKPsRuSGzzdfjeR3kHFylXZ2n_m0vsjzijYZ6--HPLcW8LJqfbCLarssa4rCzDO-WQKgCyEaaxo2_HYLUkzIs_YSGap98PZzG0NB4Uks306dmzae8HCz_9Fi8TGnn9FXKHejfHCSrJORzMAb8dfZBHyEUBgVjv8QJHJWYyGM9bABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljkv7OpzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi02bOpzbWUAxWDOEQIHaX5B93wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE&num=1&cid=CAQS0AEABaugfWieDpGBRTKzW4aVusa1EhbcQzn5-3W9k2OA4pR1gRrTwyny2J7zXUFBmhl0TVNg1pq4lqMEoXb0DsAD_BoZl3hcJ5sqEvjIr3PQ0s3dYepOKvqVFZxXAIzKN4PX1CQowWmy7U_WInIW90u0KTiiOTyafIds9k7tCj99GGPA-lWExXBp1T3MNOFf0eVDtPeA99uC2cD8tiGNo_VDouG60N5Ek-9wLuMPKRZXkh57_slBsaKIJSZ38zmWn9agavktkX7cu1QvI46RZWHLGAE&sig=AOD64_3AgQOcA87mPzxIzLUxcDB9OMUQeg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLVkkxBUEauriO4PxkPIPpfOf6A2e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTiAU_Q3svxY-zwCURvKuFVPMeR--Spvp2Ai136EWak5oTl5XKdKyUMTJfWSR2pPFU4AAEHXEpgBvpVnwTiJ2Pe-Zv-cGodvLI_f76IiE7nKdaLL_K_O_qEeMH9Up-SnK677ymuACKPsRuSGzzdfjeR3kHFylXZ2n_m0vsjzijYZ6--HPLcW8LJqfbCLarssa4rCzDO-WQKgCyEaaxo2_HYLUkzIs_YSGap98PZzG0NB4Uks306dmzae8HCz_9Fi8TGnn9FXKHejfHCSrJORzMAb8dfZBHyEUBgVjv8QJHJWYyGM9bABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljkv7OpzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi02bOpzbWUAxWDOEQIHaX5B93wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE&num=1&cid=CAQS0AEABaugfWieDpGBRTKzW4aVusa1EhbcQzn5-3W9k2OA4pR1gRrTwyny2J7zXUFBmhl0TVNg1pq4lqMEoXb0DsAD_BoZl3hcJ5sqEvjIr3PQ0s3dYepOKvqVFZxXAIzKN4PX1CQowWmy7U_WInIW90u0KTiiOTyafIds9k7tCj99GGPA-lWExXBp1T3MNOFf0eVDtPeA99uC2cD8tiGNo_VDouG60N5Ek-9wLuMPKRZXkh57_slBsaKIJSZ38zmWn9agavktkX7cu1QvI46RZWHLGAE&sig=AOD64_3AgQOcA87mPzxIzLUxcDB9OMUQeg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLVkkxBUEauriO4PxkPIPpfOf6A2e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTiAU_Q3svxY-zwCURvKuFVPMeR--Spvp2Ai136EWak5oTl5XKdKyUMTJfWSR2pPFU4AAEHXEpgBvpVnwTiJ2Pe-Zv-cGodvLI_f76IiE7nKdaLL_K_O_qEeMH9Up-SnK677ymuACKPsRuSGzzdfjeR3kHFylXZ2n_m0vsjzijYZ6--HPLcW8LJqfbCLarssa4rCzDO-WQKgCyEaaxo2_HYLUkzIs_YSGap98PZzG0NB4Uks306dmzae8HCz_9Fi8TGnn9FXKHejfHCSrJORzMAb8dfZBHyEUBgVjv8QJHJWYyGM9bABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljkv7OpzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi02bOpzbWUAxWDOEQIHaX5B93wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE&num=1&cid=CAQS0AEABaugfWieDpGBRTKzW4aVusa1EhbcQzn5-3W9k2OA4pR1gRrTwyny2J7zXUFBmhl0TVNg1pq4lqMEoXb0DsAD_BoZl3hcJ5sqEvjIr3PQ0s3dYepOKvqVFZxXAIzKN4PX1CQowWmy7U_WInIW90u0KTiiOTyafIds9k7tCj99GGPA-lWExXBp1T3MNOFf0eVDtPeA99uC2cD8tiGNo_VDouG60N5Ek-9wLuMPKRZXkh57_slBsaKIJSZ38zmWn9agavktkX7cu1QvI46RZWHLGAE&sig=AOD64_3AgQOcA87mPzxIzLUxcDB9OMUQeg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CLVkkxBUEauriO4PxkPIPpfOf6A2e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTiAU_Q3svxY-zwCURvKuFVPMeR--Spvp2Ai136EWak5oTl5XKdKyUMTJfWSR2pPFU4AAEHXEpgBvpVnwTiJ2Pe-Zv-cGodvLI_f76IiE7nKdaLL_K_O_qEeMH9Up-SnK677ymuACKPsRuSGzzdfjeR3kHFylXZ2n_m0vsjzijYZ6--HPLcW8LJqfbCLarssa4rCzDO-WQKgCyEaaxo2_HYLUkzIs_YSGap98PZzG0NB4Uks306dmzae8HCz_9Fi8TGnn9FXKHejfHCSrJORzMAb8dfZBHyEUBgVjv8QJHJWYyGM9bABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljkv7OpzbWUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi02bOpzbWUAxWDOEQIHaX5B93wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE&num=1&cid=CAQS0AEABaugfWieDpGBRTKzW4aVusa1EhbcQzn5-3W9k2OA4pR1gRrTwyny2J7zXUFBmhl0TVNg1pq4lqMEoXb0DsAD_BoZl3hcJ5sqEvjIr3PQ0s3dYepOKvqVFZxXAIzKN4PX1CQowWmy7U_WInIW90u0KTiiOTyafIds9k7tCj99GGPA-lWExXBp1T3MNOFf0eVDtPeA99uC2cD8tiGNo_VDouG60N5Ek-9wLuMPKRZXkh57_slBsaKIJSZ38zmWn9agavktkX7cu1QvI46RZWHLGAE&sig=AOD64_3AgQOcA87mPzxIzLUxcDB9OMUQeg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6tSzqc21lAMVgzhECB2l-QfdEAEYASAAEgKExvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUoYAMWgPCgC0aRxsCePis0oV4K57krIXv9oFVukbwl3CPU3ypj-M9sXgxsEDyYsE8QER67P5O7Na2sOim3SaindxfWk8_ue8epDeiEhKjSxtrrsi2zrGOZ9M3X4QQA0V7MNfO4BhRDw9RHST49bVsKLYQNv4bR3dy4ciiDX2-cQRESNVaq1vOZ1kLcUORjEsgibRWBAzLFe8qMnN0lRy80SHO-jkTKg7WSNk2zXNZEwyKDVrIxZBUFaEX7-HsKUsaIv0HXdE5y_E2t963QbxnNNeYKjNEjNUkuMedLFSjf-T3bFudd9yZuJK9JJTBtHkPDZ6Y1gVvDrEP_fhuDVZCnKzGzzgLe26IcVTi-8eta_I_sZV9h_PI3sodAOSV6e0yBVBaaqO30OcEmD91P_HyM3pIU_AS7jEyJmdOIe9UBWYbCRzKcBOf025gHL51Oo7jpMfC7ArXayHwMXoXO5MI66j2V2PJpgG7aNoIO-FSefvEaIYb_BAALv2sIcsC-PUwvQD7x1_MQ-yJ7OkixT3OaiWX_QC2HogLSm03QffW3Cyr4tUS6NOQVht_FAmRFof19-ScS2sOsimVKoyIYCTykOdF1Qo2qw07kXSVL5e0YvXeyCy0YIMqfluv8l-y7YDC9JpB98tquKn_t3wPTvU7Pdh3W4z59BaYzjXErLeCSvYUG51VbFb5SGrRd2iubmTZvGcOQn9BKPkwNVx2U5SINRhWaWHBofb33-yFuWcECikSx1L4Dm-drQ7UBl7pC1FHwe4TP2TPAubhdRWqLg4dfK4vHaIzIEiuel4pEml-c-iu2MQkuk1UWe-SMaJZt9hCrt9bHPtEPHNWbPx8RyuukqvG_JsAgGwUkdagzpMaXhFNj4wQHDOHNwPteKP46L_p8YHW8237F5tHcRE3TStgCVLk4mtb2-lnVtqgTAUdHidOwzqLmC69MuVMT2Tq4bdUOLKUeTqb3WazRVkZS_7cr3dawob-PnsVBOkYLvPEWA61UDaKEnLSYeTIMl6aUTL4uKJECPKF-IQne4h5hj2WzStRta_XuQr8nX7E68AgobWGkonWiNGN9uGwMsYOGu4jmv1atf0tlyfGWnMv7ZfvxEMyKc0WKin1KUHo6b-RsXiFxeJdWhBVVIDtQNLN-e7nrpVdxmAnlvFDqooWbJ3cA8FpFYkCqJtDCwehUzJUcSFS7xE2B81f6xhLJbzthf7DbPY0768MtxonJL6yHEmAwvRFdZVwzR4IvEt1cczs98D89H1jRiE4OdkaHUv6wsDogupHvNNkS-kcNimMl6kjY0e8IXdNi2EGVo-2UynNKdd2P7F8U-nV-7wetiG_I9mqb8ZuATupar5azL2jt3ZRuRs_zqQIQT_bVFnORRjXCOT99R5UsOr2eUKkZXdPrRA674gkn2jHw-jkwuhWwlXh2EytpI-aSDiQOy0d4QXHdEMjIQP3bXm_6YhyZNEwlCGN0ZbD9Wnr3gSXm5ztszMuGEO2sT2QuOsuoHxSFKlslfHnvaGD21dWVKy5YqgMvi3JaMBoMhsr6rhIAgGUVKbaVbiAuCEVK0Yl2-r8e6paVKfEgxgzRGUixhdLavBfWKzHyVwjnUyR2eW0l-y3_jTwaJ-XSnZ2HOGwBt5UwCrIeGAr9X8OAAkGbvH6wjVTdMCCpmX4gqxH0GTp-2eD0RJCJW29USfF9uz_JEe3YpVjjIVnd5VwDUT1odXhtS_nrtbvyCcxkuq6o-RZbiF3_Wb-lVk8V1t_mGi90EkeEzaKDMpq1LEZgfOh5Lx6LY1_EQVIFzhlDuv71uQKkmu2eH7VTD4XCwVCz4JKvhoWHAtNMUerO30_GX9hoiE8ZLKTHdSU-MzOiFa8Ix_pkT_ZuCTlAQzB9uZNRJyAhVI7K2gLDKXldcsyRW5X2Te1fDoQ3ETI84ni-xckf2ycLOKZU6QP1Jvmv8BTiPNS7ZJdB96G6NP8euQgpoahpyEN-voHA-BnciSfaDoUQ70-kgcxGzUtGgH-yScseBti5IgftlGZm7u4nuK5kQQDlxTWp0_ZJI-LtPsZyr6IRLWTM9slnEE3H-AHuQm_OykgybboHOwFklcfN5eIP0pdg_SYgnCRE5bFRthXeGAU10u_PL6QddG4DYZJMsFHKZ_YCIbTkNWNkrAvQmafF9lo8Boi-wgVP3pzgBif236nruCHRC0yKzkHxihFaEWkQn743MjYb23tNnyIP3AYRcOXu7ctOyjKgxuhg7TxGFbKZfGepnUNjhhzQloP3hNaygAFtGrQmXT00hQUQo4U55jcq0V3HWgU4TH2qZZ3v8_FgmC_iHzE47yiF4rZbFW4YMB24uO3q7jxvuXK21-OFDXb-8WGOPgIdZ6JHkCmv1bBNn6NcHBXR6o0CYi2zwxWLrDORoHxPcX_tKbBaH8EG&opi=122715837)

**gpt-bundle** Creates binary or source bundles from an installation or a collection of source packages. These bundles can then distributed be installed using *gpt-install* or *gpt-build* . A bundle consists of a collection of packages and a XML formatted description file.

The script accepts a list of packages from the command line or from an inputed bundle description file. It expands this list to include all of the packages that the listed packages depend on. It then uses this expanded list to create a new bundle description file which is then added to the collection of packages to form a bundle.

**gpt-bundle** assumes that all of the packages needed to create a source bundle are found in one subdirectory identified by the *-srcdir* switch.

**gpt-bundle** assumes that all of the packages need to create a binary bundle are installed in a location identified by the *-installdir* flag or $GLOBUS_LOCATION.

The list of packages that can be entered from the command line are of the form *NAME-FLAVOR-PACKAGE_TYPE* . The wildcard character '*' can also be used.

## Options

**-srcdir=PATH**

: Specifies where the directory containing your source packages is. If this is used, a source bundle will be created. Note that this flag is required to create source bundles.

**-installdir=PATH**
: Specifies where the installation used for creating binary bundles is. $GLOBUS_LOCATION is the default.

**-xml=FILE**
: Specifies the input bundle description file. A new file will be generated using the contents of this file and included in the bundle.

**-bundlename=NAME**
: The name of the bundle. This name is stored in the bundle description file and used as part of the bundle filename if **-output** is not specified.

**-bundleversion=MAJOR.MINOR**
: This is the bundle version number. It is stored in the bundle description file and used for bundle updates. It is also used for the bundle filename if **-bundlelabel** is not specified.

**-bundlelabel=VERSION**
: This is the bundle version label. It is stored in the bundle description file as a string and so can accomodate any versioning scheme. The label is used in user queries, and as part of the bundle filename.

**-bundlestability=STABILITY**
: This is the bundle version stability. It is a field that is used to indicate the stability of this version of the bundle. The field can have values of **experimental** , **alpha** , **beta** , or **production** . The default vaule is experimental. The field is stored in the bundle description file and used for user queries.

**-tmpdir=PATH**
: Specifies the where the directory is that **gpt-bundle** should use to store generated binary packages.

**-all**

Tells **gpt-bundle** to bundle all of the packages in the source package directory or installation.

**-native**

Tells **gpt-bundle** to also bundle packages that are in the native format of the operating system. Presently this only works for RPMS on linux. **gpt-bundle** will output two bundle giving the native bundle a platform specific extension such as -rpm.

**-nodeps**

Tells **gpt-bundle** to only include the packages specified--do not check for or include dependencies.
**-nosetups**
: Tells **gpt-bundle** to exclude any packages that are pulled in by a setup dependencies. Note that setup packages that are listed on the command line will still be added to the bundle..

**-exclude=package1,package2,...**
: This option excludes the listed packages from the created bundle. It can be specified multiple times with the final listing used being an aggregate of all the listed packages. This option can be abbreviated as '-exclude=package1,package2,...'.

**-output=FILE**
: This is an alternative way to specify the bundle name. The output file is put in the directory from which **gpt-bundle** was invoked if no path was given, in a directory relative it if a relative path was given, or in the absolute location, if given.

**-template**
: Creates an empty Bundle XML that can be modified and used to create a new bundle.

**-bundledef=FILE**
: Creates an XML file with name equal to **FILE** .gpt-bundle.xml. This file will contain a GPT Bundle definition with values set to those passed in on the command line.

**-rpmprefix=<path_to_installation** >
: This should be set to the path to your GLOBUS_LOCATION . GPT will use a value of "/usr/grid" if this option is not specified.

**-rpmlicense=<label** >
: Provides an alternate copyright label for the rpms. The default is whatever GPT was configured with.

**-help**

Print a brief help message and exits.
**-buildnumber=<number** >
: Build number used to version static packages.

**-man**

Prints the manual page and exits.
**-version**
: Prints the version of GPT and exits.

## Bundle Definition File Overrides

The *-bundle** switches can be used to override content in the bundle definition file inputted by the *-xml* switch. The relationship between the switches and the bundle definition file contents is shown in the following table:

```
I<Switch>         I<Element>         I<Attribute>

-bundlename       GPTBundleData      Name
-bundleversion    BundleReleaseInfo  Major, Minor
-bundlelabel      BundleReleaseInfo  VersionLabel
-bundlestability  VersionStability   Release
```

## Bundle Names and Versions

**gpt-bundle** encourages a naming convention for bundle filenames. The convention can be overriden using the *-output* switch. The convention is as follows:

```
NAME-VERSION-src_bundle.tar.gz for source bundles
NAME-VERSION-ARCH-gpt.tar.gz for gpt binary bundles. ARCH is the platform ID.
NAME-VERSION-ARCH-rpm.tar.gz for rpm binary bundles.
```

NAME comes from the *-bundlename* switch. VERSION comes from the *-bundlelabel* switch. If this switch is not used then VERSION comes from the *-bundleversion* switch.

Unless overrided by the switches previously mentioned, the values for can also be extracted from the bundle definition file inputted by the *-xml* switch.

## See Also

**[gpt-build](https://linux.die.net/man/8/gpt-build)** (8) **[gpt-install](https://linux.die.net/man/8/gpt-install)** (8) **[gpt-pkg](https://linux.die.net/man/8/gpt-pkg)** (8)

## Author

Michael Bletzinger <[mbletzin@ncsa.uiuc.edu](mailto:mbletzin@ncsa.uiuc.edu)>, Eric Blau <[blau@mcs.anl.gov](mailto:blau@mcs.anl.gov)> and Patrick Duda <[pduda@ncsa.uiuc.edu](mailto:pduda@ncsa.uiuc.edu)>
---
title: "icmp(7): IPv4 ICMP kernel module - Linux man page"
source: "https://linux.die.net/man/7/icmp"
---

# icmp(7) - Linux man page

## Name

icmp - Linux IPv4 ICMP kernel module.

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CokBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNKdUV0TlRZdFpRREZWbEpMUVFkZGdFMDVBGAEiFgjsECDsECgCMAI4AV09Chc_6gECCBko_bqbyvj_____ATD9uptKOAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1a2dDYm8yTmFkQ0dESXlfbTJqd1NqTlZiYkd3MV84V0V0ZENPaVBBS1ZybEdVWGNsZzFKeXo5M3BTM2NxWE5PWHBKRmNWVEpOSE5zMUVxT3pvQ3UzNENPeEJfTWdVYTFNb1hFd2xwMGlFcy01T3Fzd0FxQ1J0anF5MG41a25jS2FYZ191MTlIVlF1U3BlQXlGbDlHeXZNUnVVTFhWWUFWX2hoa2QyOEhFeVVXem5NcElJNlprQkt5cWtjOEx5dnNrRUlvcGxYeS1NblJBUTlOZmlJbUEmc2FpPUFNZmwtWVJVakwxeklxX3dFRDk1N21RSXNaVG9XQXJta2RoaDFzTVU5ajJleXdvR21PeE9Ecm5ReDhzWEtpWWpvSHFRN2hYZzdhdmRYcm1qRW1lX2hwamtldnkwWXRpcldBZzlobGtFU2o5dFV6YWVIZTNYMV9kRlJ4Wm5SellNTEhkUHJHMU9MUVJYMHlSRm5WM3Y1OXRzcXQzd09QZWc4cE9iVlF5bi1MM3NTWkYxdDk4RTk3a2VXY2tySGRrQmUxd3NLZGlKLTRlaGdDVXBWVEFkSHFZUER2ZkY0MDVNN2pKSzY5c2JLRVAxZ1c0ZmJFR1ZSSk1OMUZ4OFhadWNoellrZE9TVVloNmo1RmVhUUlnSmY5V012dldBSHFTRVNDdmVZY1RUM19GNHVWTjhSem4zMU5senp4N3RuMmNwbmFmU2syTG82WjVYJnNpZz1DZzBBcktKU3pJUDJ5ZmNjaDlNakVBRSZjaWQ9Q0FRUzBRRUFCYXVnZmVDdEVEQW84OVpJNG5wT2JsM1pvMWJmemZKOHN3S1l6RTAzR19ienJ1cmNPWjBIQzZlVjQ3UDNuX0RreHBER3lqamJ5dlVIN1JiNjh4WnVzMFAzRTByTmNubklmUHBWZllyWWlETGhQTncwU3FMNV81N0xEXzdJVHZzQ0VYNXlabkNzek5fNmpGblJqVnFIbmJQcFlNMTNkMkJtR1lMbmdNeFdoS2ZkR1J1eXdYN3A0WWhTY0lCeEp2a1pnTDRkOXk5aHd0YWdOWVNPNzMxTDJGVFd4aXdMT3pGdVVfSnNzX011VVFhRVUyZG5Bak1adDZBNmVEVmN6UnBXM3pCeXZIeEJKQ2pSNVpZQlJuV2d5aGdCEgAaACABKAAwBDgAGh4KGkNKdUV0TlRZdFpRREZWbEpMUVFkZGdFMDVBEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[香港40核服务器，  
仅需499元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkdHSpyEEatuUOtmStdEP9oLQoQ6epKr8hgGYu4eh8xOm--GOjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCl7qwGki_gz6oAwHIA8sEqgTTAU_QUQq5-iVEM4LiPvOGzMFjY8ILw_Vv7hsp3IdCA2bKd4nZxkbITbfp5oPgH6ec4hc8z84iz0PoAPVavr1IF-A4TngJKQuqLefCiwOD3-5f_ol5QDIEwo3UVExKZND3ogvEAwiKhu6rbzHfif_obKdcTPDUAyfWdTxsREF9FOUXdf4krTZPnlGtr7mdgwsxEvcNagBsyCEvG1qEtl7gvADgFpVPaZtQT_AxI8fTiQtCU10EaTJz8-hL4TEgol-02ftOGQpKo2ImF_UVPxYgbMMX5yzABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLaKsNTYtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCPGLtNTYtZQDFVlJLQQddgE05PANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABg7O5AEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIm4S01Ni1lAMVWUktBB12ATTkEAEYASAAEgKsf_D_BwE&num=1&cid=CAQS0QEABaugfeCtEDAo89ZI4npObl3Zo1bfzfJ8swKYzE03G_bzrurcOZ0HC6eV47P3n_DkxpDGyjjbyvUH7Rb68xZus0P3E0rNcnnIfPpVfYrYiDLhPNw0SqL5_57LD_7ITvsCEX5yZnCszN_6jFnRjVqHnbPpYM13d2BmGYLngMxWhKfdGRuywX7p4YhScIBxJvkZgL4d9y9hwtagNYSO731L2FTWxiwLOzFuU_Jss_MuUQaEU2dnAjMZt6A6eDVczRpW3zByvHxBJCjR5ZYBRnWgyhgB&sig=AOD64_2EC52yiiI945Hch1InRxNluEbX6g&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIm4S01Ni1lAMVWUktBB12ATTkEAEYASAAEgKsf_D_BwE)[香港、美国、日本、国内云服务器，裸  
金属，机柜租赁，一站式选择您所需要的  
产品。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkdHSpyEEatuUOtmStdEP9oLQoQ6epKr8hgGYu4eh8xOm--GOjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCl7qwGki_gz6oAwHIA8sEqgTTAU_QUQq5-iVEM4LiPvOGzMFjY8ILw_Vv7hsp3IdCA2bKd4nZxkbITbfp5oPgH6ec4hc8z84iz0PoAPVavr1IF-A4TngJKQuqLefCiwOD3-5f_ol5QDIEwo3UVExKZND3ogvEAwiKhu6rbzHfif_obKdcTPDUAyfWdTxsREF9FOUXdf4krTZPnlGtr7mdgwsxEvcNagBsyCEvG1qEtl7gvADgFpVPaZtQT_AxI8fTiQtCU10EaTJz8-hL4TEgol-02ftOGQpKo2ImF_UVPxYgbMMX5yzABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLaKsNTYtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCPGLtNTYtZQDFVlJLQQddgE05PANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABg7O5AEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIm4S01Ni1lAMVWUktBB12ATTkEAEYASAAEgKsf_D_BwE&num=1&cid=CAQS0QEABaugfeCtEDAo89ZI4npObl3Zo1bfzfJ8swKYzE03G_bzrurcOZ0HC6eV47P3n_DkxpDGyjjbyvUH7Rb68xZus0P3E0rNcnnIfPpVfYrYiDLhPNw0SqL5_57LD_7ITvsCEX5yZnCszN_6jFnRjVqHnbPpYM13d2BmGYLngMxWhKfdGRuywX7p4YhScIBxJvkZgL4d9y9hwtagNYSO731L2FTWxiwLOzFuU_Jss_MuUQaEU2dnAjMZt6A6eDVczRpW3zByvHxBJCjR5ZYBRnWgyhgB&sig=AOD64_2EC52yiiI945Hch1InRxNluEbX6g&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIm4S01Ni1lAMVWUktBB12ATTkEAEYASAAEgKsf_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkdHSpyEEatuUOtmStdEP9oLQoQ6epKr8hgGYu4eh8xOm--GOjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCl7qwGki_gz6oAwHIA8sEqgTTAU_QUQq5-iVEM4LiPvOGzMFjY8ILw_Vv7hsp3IdCA2bKd4nZxkbITbfp5oPgH6ec4hc8z84iz0PoAPVavr1IF-A4TngJKQuqLefCiwOD3-5f_ol5QDIEwo3UVExKZND3ogvEAwiKhu6rbzHfif_obKdcTPDUAyfWdTxsREF9FOUXdf4krTZPnlGtr7mdgwsxEvcNagBsyCEvG1qEtl7gvADgFpVPaZtQT_AxI8fTiQtCU10EaTJz8-hL4TEgol-02ftOGQpKo2ImF_UVPxYgbMMX5yzABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLaKsNTYtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCPGLtNTYtZQDFVlJLQQddgE05PANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABg7O5AEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIm4S01Ni1lAMVWUktBB12ATTkEAEYASAAEgKsf_D_BwE&num=1&cid=CAQS0QEABaugfeCtEDAo89ZI4npObl3Zo1bfzfJ8swKYzE03G_bzrurcOZ0HC6eV47P3n_DkxpDGyjjbyvUH7Rb68xZus0P3E0rNcnnIfPpVfYrYiDLhPNw0SqL5_57LD_7ITvsCEX5yZnCszN_6jFnRjVqHnbPpYM13d2BmGYLngMxWhKfdGRuywX7p4YhScIBxJvkZgL4d9y9hwtagNYSO731L2FTWxiwLOzFuU_Jss_MuUQaEU2dnAjMZt6A6eDVczRpW3zByvHxBJCjR5ZYBRnWgyhgB&sig=AOD64_2EC52yiiI945Hch1InRxNluEbX6g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIm4S01Ni1lAMVWUktBB12ATTkEAEYASAAEgKsf_D_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkdHSpyEEatuUOtmStdEP9oLQoQ6epKr8hgGYu4eh8xOm--GOjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCl7qwGki_gz6oAwHIA8sEqgTTAU_QUQq5-iVEM4LiPvOGzMFjY8ILw_Vv7hsp3IdCA2bKd4nZxkbITbfp5oPgH6ec4hc8z84iz0PoAPVavr1IF-A4TngJKQuqLefCiwOD3-5f_ol5QDIEwo3UVExKZND3ogvEAwiKhu6rbzHfif_obKdcTPDUAyfWdTxsREF9FOUXdf4krTZPnlGtr7mdgwsxEvcNagBsyCEvG1qEtl7gvADgFpVPaZtQT_AxI8fTiQtCU10EaTJz8-hL4TEgol-02ftOGQpKo2ImF_UVPxYgbMMX5yzABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLaKsNTYtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCPGLtNTYtZQDFVlJLQQddgE05PANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABg7O5AEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIm4S01Ni1lAMVWUktBB12ATTkEAEYASAAEgKsf_D_BwE&num=1&cid=CAQS0QEABaugfeCtEDAo89ZI4npObl3Zo1bfzfJ8swKYzE03G_bzrurcOZ0HC6eV47P3n_DkxpDGyjjbyvUH7Rb68xZus0P3E0rNcnnIfPpVfYrYiDLhPNw0SqL5_57LD_7ITvsCEX5yZnCszN_6jFnRjVqHnbPpYM13d2BmGYLngMxWhKfdGRuywX7p4YhScIBxJvkZgL4d9y9hwtagNYSO731L2FTWxiwLOzFuU_Jss_MuUQaEU2dnAjMZt6A6eDVczRpW3zByvHxBJCjR5ZYBRnWgyhgB&sig=AOD64_2EC52yiiI945Hch1InRxNluEbX6g&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIm4S01Ni1lAMVWUktBB12ATTkEAEYASAAEgKsf_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUf-uYMIzCoHPIfLd97XRrG-9e0aRRx3A1CbNr6_xrLPDKYwLsdwcGq4n9IcOvp04V375Wvq59B6Htprz7Z24uul7SMGYKKamJKtJQJKxLEXdqEughlCblLD7_SwGzOD23Ign9hvrHt1vlILaAMisBR9IIM3vGwWw8LjPHuu9N4H8D9M4zwxJRPh5GPcIeW4QKLrXsWakMn1uzrH74N3IuZ6YGjmB0fchYvLJDWw3oEXxLWRHtyw3ordhQY_lJNdpqg0gmdBPKhm1VNQvnMQ-Wfl__cvfywJQikJJxn91P5vTIMAUgaiOOOJipXqmhpJz5YoFwmgtM-swoh5J3SRZNBEhHhbjD8uQrP1KX3jtHDndi9bshzhipYVyaKW7O16vYDRjPOdHLPSwHu-h47gRIXQMM0mvEJkHLE0sFlTH0sJ38sh8kYX5Hc8_Wi64M85gVXdQ1Q5whmRI1YKryhvoNSdxKQ5G0ZBKMN31ickAIo5fzRzZcfVPdNW7T3DyMnl5LDvSr3iOaYqAZ0gYhQHg6fQgCADH9536oTDsnGs6Ayw8QjmM0kIFFfodrwKqUsxBn1CTkiC5aE3a96PiV-akvtDcR6FoNObonrtQNDW8XVg-zuOmCGKwyQBuLN0VTog8bahugAMxLx0w3RWTFil0YgTjaNuj4LOL4TmyiCm-FkajU81y29MBQjGvGXfOQnnGfSdN4x3aUs4UGh6MqpAUyFpMUeywnJasWtZDE-cb7xVrNVikDNIAsAqzjRYvmyuDlquV8ugyCLHv_MgFXYH1VtEd9RtxSc1_vhWnCZnDmGV1BOixXt8U_CofUIDX8feNdHVk2ixvvOye6TBwu_sQZQOJRZd4WoJYEHj5nGSbRCMIqkbz5j0MAwrZNTyvTqjZUhcaR8GLvGchNCLejybGN_IM8eFHvemUlfIAQzBuHfGgbn7pnuvxXywLIG0E_MbMpx1gO4mf09_gxztkZUeB46v0B55Wk5V-P2A2Q9wHkrAFVkUwqc43T10ETZtsAljdTx0pj6ka-IjXJg8aytU-i9PcFYeVqK2PQu-Ls_rHEVVG-PTD0MBv2YkOsVuuX2LDbXm7_8TG6nkbV1bV0GpDD6ZKIjsql5xyCED74LFoz9vZNkmUiP6WCGx6gboEhfDliaEEa07EXvGp1YL57HENUDt8foCb3VTRqKCNQ1msRgsjlc8JsCLBXl-xiF-7Bo1e4CUblUQaVdJkJ0Cx0X9XxK-G9bMWIkoJXEG_EGbeywyuiOzQEVnNGnIXzQhqPN4w6M40dMBAutIj97dnS2u5Bcn9CtYZTIvxmqlX4-OMTB4kah4M0WfErppq2ZfkASlwzOGnTHI0GN21XBtoKj_AYs-zsklTsODy-saj8PLVzIeBlqbvhkPKSamugZQSSmX_mIb7Md9JaAxdoqqyjFkErQPci8t6c9_xbeKTA6ei2TOKp4mZCRjVCX2f6U8km8cH2vqdyIQES4S53wUGM1UaBgLj-iSsAfx9K_zfqKkVmP3fOWS1PLA5SUwZlkZc7DbddAvtKgkVZHRcoCpmKPBdLHk1w0HF3xCxE87gZZcTsLF22CMdoTHuriyXif6gAWvQae3Huj5qA2DfGRFyGAws_XZmoIUYhsrGK1HVSO-zh8Vc8wluhur8PUlcnIaStwFDGQRFmyusz_PPIZ2A3ERjJGDy1_XukAHo5WPh5J2JKJPP6GjytGQReNoxp0TTIuhCj_ow2JBkogSGrSOk7gXNDyXrs4h712biEZwUE7i7cpvt1uJrRKNpfa3GYThiFF1Er22d9pc5r-GAia4ECdLyhyOXaaINrwfyK_0q8Ab6Nj_U2wTkl2wYimcW7Zs4rxBiAS_u3fKDjfBqk1QEwiu4Kl7SNSEzEHkEYRMLa3WnXPE_8Jg5ATEZ79Q4cTDscasEM4E-sysfxG-CvAH55RXoW799X_csCRPTjPuy6-c71EkXgdz2_qm9uqdPG1m-E-hBTQScclO-GgijMxc4r26VXnim32eYPmkXUc3lC74gc0uSf6-UXfThozHSxNThXlO3ZQ1qhHBxyEBSb7lKIRCc9QY8uYdEuKJTaAtMcs-ZbUgFi-_IM4ivlXprc_o42IOylByLwbNrMk802LtzoE9uXZVMDFIAHB6Iu1Hjtb5NkptCUyfM7SucWepeN4o9yUCrI7GB3sTdr4X9PjwRnmAzdnwDEoZCD0G9wTbORd5UibBevCkeXI3FfqQm5QOf6fgRkOShKkDdKYx3MkNf1KQvQ16iieVG3RdhhZHyC6cYgEtJoc_99h8HEzKRcF6YLnK6o6-ED4zGAAjahwXwyDoFJ3vXbLPAtzMviLxpVcUJLu2LUKWHpmq7Q14TS3WwCp4CinudrHuufUE1JviyDRjhpoBNWNM112GIWYMwSAB0jXGs2dyxQDSshp&opi=122715837)

This kernel protocol module implements the Internet Control Message Protocol defined in RFC 792. It is used to signal error conditions and for diagnosis. The user doesn't interact directly with this module; instead it communicates with the other protocols in the kernel and these pass the ICMP errors to the application layers. The kernel ICMP module also answers ICMP requests.

A user protocol may receive ICMP packets for all local sockets by opening a raw socket with the protocol **IPPROTO_ICMP** . See **[raw](https://linux.die.net/man/7/raw)** (7) for more information. The types of ICMP packets passed to the socket can be filtered using the **ICMP_FILTER** socket option. ICMP packets are always processed by the kernel too, even when passed to a user socket.

Linux limits the rate of ICMP error packets to each destination. **ICMP_REDIRECT** and **ICMP_DEST_UNREACH** are also limited by the destination route of the incoming packets.

**/proc interfaces**

ICMP supports a set of */proc* interfaces to configure some global IP parameters. The parameters can be accessed by reading or writing files in the directory */proc/sys/net/ipv4/* . Most of these parameters are rate limitations for specific ICMP types. Linux 2.2 uses a token bucket filter to limit ICMPs. The value is the timeout in jiffies until the token bucket filter is cleared after a burst. A jiffy is a system dependent unit, usually 10ms on i386 and about 1ms on alpha and ia64.
*icmp_destunreach_rate* (Linux 2.2 to 2.4.9)
: Maximum rate to send ICMP Destination Unreachable packets. This limits the rate at which packets are sent to any individual route or destination. The limit does not affect sending of **ICMP_FRAG_NEEDED** packets needed for path MTU discovery.

*icmp_echo_ignore_all* (since Linux 2.2)
: If this value is nonzero, Linux will ignore all **ICMP_ECHO** requests.

*icmp_echo_ignore_broadcasts* (since Linux 2.2)
: If this value is nonzero, Linux will ignore all **ICMP_ECHO** packets sent to broadcast addresses.

*icmp_echoreply_rate* (Linux 2.2 to 2.4.9)
: Maximum rate for sending **ICMP_ECHOREPLY** packets in response to **ICMP_ECHOREQUEST** packets.

*icmp_errors_use_inbound_ifaddr* (Boolean; default: disabled; since Linux 2.6.12)
: 
  If disabled, ICMP error messages are sent with the primary address of the exiting interface.
  
  If enabled, the message will be sent with the primary address of the interface that received the packet that caused the ICMP error. This is the behavior that many network administrators will expect from a router. And it can make debugging complicated network layouts much easier.
  
  Note that if no primary address exists for the interface selected, then the primary address of the first non-loopback interface that has one will be used regardless of this setting.

*icmp_ignore_bogus_error_responses* (Boolean; default: disabled; since Linux 2.2)
: Some routers violate RFC1122 by sending bogus responses to broadcast frames. Such violations are normally logged via a kernel warning. If this parameter is enabled, the kernel will not give such warnings, which will avoid log file clutter.

*icmp_paramprob_rate* (Linux 2.2 to 2.4.9)
: Maximum rate for sending **ICMP_PARAMETERPROB** packets. These packets are sent when a packet arrives with an invalid IP header.

*icmp_ratelimit* (integer; default: 1000; since Linux 2.4.10)
: Limit the maximum rates for sending ICMP packets whose type matches *icmp_ratemask* (see below) to specific targets. 0 to disable any limiting, otherwise the minimum space between responses in milliseconds.

*icmp_ratemask* (integer; default: see below; since Linux 2.4.10)
: 
  Mask made of ICMP types for which rates are being limited.
  
  Significant bits: IHGFEDCBA9876543210  
  Default mask: 0000001100000011000 (0x1818)
  
  Bit definitions (see the Linux kernel source file *include/linux/icmp.h* ):
: 
  ```
  0 Echo Reply
  3 Destination Unreachable *
  4 Source Quench *
  5 Redirect
  8 Echo Request
  B Time Exceeded *
  C Parameter Problem *
  D Timestamp Request
  E Timestamp Reply
  F Info Request
  G Info Reply
  H Address Mask Request
  I Address Mask Reply
  ```
: The bits marked with an asterisk are rate limited by default (see the default mask above).

*icmp_timeexceed_rate* (Linux 2.2 to 2.4.9)
: Maximum rate for sending **ICMP_TIME_EXCEEDED** packets. These packets are sent to prevent loops when a packet has crossed too many hops.

## Versions

Support for the **ICMP_ADDRESS** request was removed in 2.2.

Support for **ICMP_SOURCE_QUENCH** was removed in Linux 2.2.

## Notes

As many other implementations don't support **IPPROTO_ICMP** raw sockets, this feature should not be relied on in portable programs.

**ICMP_REDIRECT** packets are not sent when Linux is not acting as a router. They are also only accepted from the old gateway defined in the routing table and the redirect routes are expired after some time.

The 64-bit timestamp returned by **ICMP_TIMESTAMP** is in milliseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).

Linux ICMP internally uses a raw socket to send ICMPs. This raw socket may appear in **[netstat](https://linux.die.net/man/8/netstat)** (8) output with a zero inode.

## See Also

**[ip](https://linux.die.net/man/7/ip)** (7)

RFC 792 for a description of the ICMP protocol.

## Referenced By

**[rdisc](https://linux.die.net/man/8/rdisc)** (8)
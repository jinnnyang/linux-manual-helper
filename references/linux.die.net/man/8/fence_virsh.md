---
title: "fence_virsh(8): Fence agent for virsh - Linux man page"
source: "https://linux.die.net/man/8/fence_virsh"
---

# fence_virsh(8) - Linux man page

## Name

fence_virsh - Fence agent for virsh

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CokBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNQS1ZpUEhZdFpRREZieFF3d1lkX1l3bGdnGAEiFgjsECDsECgCMAI4AV09Chc_6gECCBko_bqbyvj_____ATD9uptKOAFAAUgAUAEStQcKpgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2X192S2NhR28xVVRxVWxjM0N1Nl9yUFJyLTJRa3FoVWZZaHlWUmpGQl91X0xLenk5U0JrcG5FdGp3Z3VpNC1qMTJpUXZvalE3a2Y1X2gwdmdQazBFUTF2VmVHUkZpajdSVV9xRTRVQmdFVU1PYnZFWjJnbU9VemxoV1ZibV81UndwWVd2Q2UtWWlwa0hnSkFCSTBWMm80Q1pQRjdXOXpVUnBROGpxMDEzMFBkMXk3b0E3Q0JseFptZGlqb25QZHhuYk0yWFhKc3VuZjlrdW9mRmF3em8mc2FpPUFNZmwtWVRXNng5TFBKNUhlOGpJenFHNHF6YVdCZ2liaWhPTEN2dFQtQjdFRXZBaHFHdEIwN3IwNTNwT2VoN3otTGp4Y19GVFhhd1kxaGptSWpsZ3FYcTFBeThPbTBkM3FKSEIzajMtZmlMQ1RaMG12ZS1zNUdvZmxvYTdYc1N2NEJOSmdrblNSbjFwVkZPTTFrbGU4NkxpRUNmU0M4dXlOQUg3ZGFWbHZhbHJ2NU5nTndvcTZUcWd0T3A4WDJVeXc0WFFFOFJweDE5ZnM2SjU4MXJnWVdOYjFKNlNRWlktdV9zQndLTlVRSXBhNjA2RXd4Wm5Sa1NZenhobDNoSGhvSkZzMERndlNnYzBJV1VqY2Q5Q25WM2N0WUlwdk5kdlNtUTFhRl85VVNUTkxVbGowZ3pndVhyMXlDNDhjOUo3SGZqZUdkWUpjTVNFJnNpZz1DZzBBcktKU3pKck5SX1B6amxLR0VBRSZjaWQ9Q0FRUzBRRUFCYXVnZldjR3JPR0VmVG53T2dfZW5yYWQyRWFuSV85QWNjYmFqV3VpSlJobTVoZm10ekROVUMxcWhmc2FJdUJ0YTFkWUdMaExSSUgyYmZybVduZVB4aW1DQUZpVXEtVHFjaWJXTi1QRGZtQm5kZkg2cVlPSGM1dDUwUjh6eUpCTUlUdVFxeVN6Z0k5WG1GejdqWjRHNUNuWEpUUjd3Q0ZKdVlHZzFEUmJyNE9KRVZtcEt6LVphVm9LMWRNX0F5NHR3ZC1fQmRCdFRwYXV3dl8xSmNDY0toQ2JHQzBYNjNpSmFSb29QRU9pNUR3ZjdNU3FjUnlpdllGbjZkOXFhMFhmRmpfYWdJeU9XZlk0WkRYWkhjWDh0eGdCEgAaACABKAAwBDgAGh4KGkNQS1ZpUEhZdFpRREZieFF3d1lkX1l3bGdnEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[日本独享5M  
带宽，仅需25元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CaKQv5CEEavKTA7yhjeYP_ZmWkQiepKr8hgGYu4eh8xO-qOqSjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTlAU_QPOBT0u8at_pb090ENEZLvWany4QKpO_2-mgCJ_JlKagrvGanHcWmSzmOYXcKTDS9hF6txtlsVzflZH9LBtYflAXlGX-b3puN_61_ssVDaYhnAclNhIXABMd5FH96k2cJMmO7tg8auggWQFnsAqS6lB7gEB7b24tBdQjnI1WdjLdiuNOLmcgUue72T1iVfwMpoTU67bgcgsSMSzOkDSUtkOkIBFhThbtJf7LfShszDCSX8a0Im3bEWYchDzBSCDpYLXGuPrDgVwYyVpm_BBRXlpPSNfDXR76CRh0mhbrI2X4_pzXABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKH_hvHYtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCO-aiPHYtZQDFbxQwwYd_YwlgvANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAgkvFAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8pWI8di1lAMVvFDDBh39jCWCEAEYASAAEgJ67PD_BwE&num=1&cid=CAQS0QEABaugfWcGrOGEfTnwOg_enrad2EanI_9AccbajWuiJRhm5hfmtzDNUC1qhfsaIuBta1dYGLhLRIH2bfrmWnePximCAFiUq-TqcibWN-PDfmBndfH6qYOHc5t50R8zyJBMITuQqySzgI9XmFz7jZ4G5CnXJTR7wCFJuYGg1DRbr4OJEVmpKz-ZaVoK1dM_Ay4twd-_BdBtTpauwv_1JcCcKhCbGC0X63iJaRooPEOi5Dwf7MSqcRyivYFn6d9qa0XfFj_agIyOWfY4ZDXZHcX8txgB&sig=AOD64_0y8OcAIHhQHv16Z8A5KwzRo3KbyA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI8pWI8di1lAMVvFDDBh39jCWCEAEYASAAEgJ67PD_BwE)[香港、美国、日本、国内云服务器，  
裸金属，机柜租赁，一站式选择您所  
需要的产品。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CaKQv5CEEavKTA7yhjeYP_ZmWkQiepKr8hgGYu4eh8xO-qOqSjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTlAU_QPOBT0u8at_pb090ENEZLvWany4QKpO_2-mgCJ_JlKagrvGanHcWmSzmOYXcKTDS9hF6txtlsVzflZH9LBtYflAXlGX-b3puN_61_ssVDaYhnAclNhIXABMd5FH96k2cJMmO7tg8auggWQFnsAqS6lB7gEB7b24tBdQjnI1WdjLdiuNOLmcgUue72T1iVfwMpoTU67bgcgsSMSzOkDSUtkOkIBFhThbtJf7LfShszDCSX8a0Im3bEWYchDzBSCDpYLXGuPrDgVwYyVpm_BBRXlpPSNfDXR76CRh0mhbrI2X4_pzXABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKH_hvHYtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCO-aiPHYtZQDFbxQwwYd_YwlgvANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAgkvFAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8pWI8di1lAMVvFDDBh39jCWCEAEYASAAEgJ67PD_BwE&num=1&cid=CAQS0QEABaugfWcGrOGEfTnwOg_enrad2EanI_9AccbajWuiJRhm5hfmtzDNUC1qhfsaIuBta1dYGLhLRIH2bfrmWnePximCAFiUq-TqcibWN-PDfmBndfH6qYOHc5t50R8zyJBMITuQqySzgI9XmFz7jZ4G5CnXJTR7wCFJuYGg1DRbr4OJEVmpKz-ZaVoK1dM_Ay4twd-_BdBtTpauwv_1JcCcKhCbGC0X63iJaRooPEOi5Dwf7MSqcRyivYFn6d9qa0XfFj_agIyOWfY4ZDXZHcX8txgB&sig=AOD64_0y8OcAIHhQHv16Z8A5KwzRo3KbyA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI8pWI8di1lAMVvFDDBh39jCWCEAEYASAAEgJ67PD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CaKQv5CEEavKTA7yhjeYP_ZmWkQiepKr8hgGYu4eh8xO-qOqSjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTlAU_QPOBT0u8at_pb090ENEZLvWany4QKpO_2-mgCJ_JlKagrvGanHcWmSzmOYXcKTDS9hF6txtlsVzflZH9LBtYflAXlGX-b3puN_61_ssVDaYhnAclNhIXABMd5FH96k2cJMmO7tg8auggWQFnsAqS6lB7gEB7b24tBdQjnI1WdjLdiuNOLmcgUue72T1iVfwMpoTU67bgcgsSMSzOkDSUtkOkIBFhThbtJf7LfShszDCSX8a0Im3bEWYchDzBSCDpYLXGuPrDgVwYyVpm_BBRXlpPSNfDXR76CRh0mhbrI2X4_pzXABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKH_hvHYtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCO-aiPHYtZQDFbxQwwYd_YwlgvANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAgkvFAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8pWI8di1lAMVvFDDBh39jCWCEAEYASAAEgJ67PD_BwE&num=1&cid=CAQS0QEABaugfWcGrOGEfTnwOg_enrad2EanI_9AccbajWuiJRhm5hfmtzDNUC1qhfsaIuBta1dYGLhLRIH2bfrmWnePximCAFiUq-TqcibWN-PDfmBndfH6qYOHc5t50R8zyJBMITuQqySzgI9XmFz7jZ4G5CnXJTR7wCFJuYGg1DRbr4OJEVmpKz-ZaVoK1dM_Ay4twd-_BdBtTpauwv_1JcCcKhCbGC0X63iJaRooPEOi5Dwf7MSqcRyivYFn6d9qa0XfFj_agIyOWfY4ZDXZHcX8txgB&sig=AOD64_0y8OcAIHhQHv16Z8A5KwzRo3KbyA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI8pWI8di1lAMVvFDDBh39jCWCEAEYASAAEgJ67PD_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CaKQv5CEEavKTA7yhjeYP_ZmWkQiepKr8hgGYu4eh8xO-qOqSjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCt1RJpTjCgz6oAwHIA8sEqgTlAU_QPOBT0u8at_pb090ENEZLvWany4QKpO_2-mgCJ_JlKagrvGanHcWmSzmOYXcKTDS9hF6txtlsVzflZH9LBtYflAXlGX-b3puN_61_ssVDaYhnAclNhIXABMd5FH96k2cJMmO7tg8auggWQFnsAqS6lB7gEB7b24tBdQjnI1WdjLdiuNOLmcgUue72T1iVfwMpoTU67bgcgsSMSzOkDSUtkOkIBFhThbtJf7LfShszDCSX8a0Im3bEWYchDzBSCDpYLXGuPrDgVwYyVpm_BBRXlpPSNfDXR76CRh0mhbrI2X4_pzXABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKH_hvHYtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaIMDCoKCgiO37ECleKxAqoNAkNOyA0B6g0TCO-aiPHYtZQDFbxQwwYd_YwlgvANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAgkvFAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI8pWI8di1lAMVvFDDBh39jCWCEAEYASAAEgJ67PD_BwE&num=1&cid=CAQS0QEABaugfWcGrOGEfTnwOg_enrad2EanI_9AccbajWuiJRhm5hfmtzDNUC1qhfsaIuBta1dYGLhLRIH2bfrmWnePximCAFiUq-TqcibWN-PDfmBndfH6qYOHc5t50R8zyJBMITuQqySzgI9XmFz7jZ4G5CnXJTR7wCFJuYGg1DRbr4OJEVmpKz-ZaVoK1dM_Ay4twd-_BdBtTpauwv_1JcCcKhCbGC0X63iJaRooPEOi5Dwf7MSqcRyivYFn6d9qa0XfFj_agIyOWfY4ZDXZHcX8txgB&sig=AOD64_0y8OcAIHhQHv16Z8A5KwzRo3KbyA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI8pWI8di1lAMVvFDDBh39jCWCEAEYASAAEgJ67PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWsxv219hpNztslNN481NfDECoTT1RE2IUBntNxm90_K9-PnKMbKCP954jQi3DSwmcMnB9LQQyky4RQ75l0m7a-EDZl8U4cr21Nu6QceY9_xAnUqSrjUGEFBwvE4ER2g0N6DOHjq-YnQViqkwrgp0akK9LDx4LRG24jOkJ9mDlNWrG5RNBiY6pZcywW-faDOxwFG87tfs7eYJyBsPt7JqfVR8EamUUilcnbr6c-YxWxHbXeyqoNdC1lyf0xl4ytWPxdqnqE6Kk3bw0BjoTZlCCCKHfpjZUj6Om3VX-E7dYrm-fWF11wY4u478TRTI2dT0LAaC_nRo5Vo10nMZv9Nmdkb7G7oX5WsUmuXQzz8gp8bGBFR_hvP9tY8k8zhwcmOUeQ-12YMHAan_7Q_X1GpswcdLnry-bQ2PsRyAJcWPe961FHtxjM6-XbQk5a-I38JCfPrh7FWzplU2zs9zo-sii430NPWSwYh94Qfmz85FmQDX0tQPba5nFioDaY_Pi2Y7GqPhO73UdDNl6BuU40RCEyoZnZcbEYXaY0CejWPWD0j_xjO4WDvUIsQKesZf0fNs6RqLE8C3mrRdeQdqQz0vYfm_42xW_qCNuvNCk8GIk3DFKk-9n5D4SlRZFFSF1ufBqMqOoOCe2oeCNVNPO_ll-EHNUXOydYOdTtWzjfzPob0Q7y3jFsQ26kuORVw87BiqNuPdRM654NSuSsFAWN1lVaj-_00uC8Hie2VnHLeyqv91Fk6uc1AGiJJhCD76aa9JrCX3Lhngtk0epf0qITOKaXqwJwGVnKbubMp1jGEFRI5OVMOoNq-PoF3R5X3xgc5HomVMR69Q9rw5U-k2txGeTI1vbs3nEl6rqMCXyR7ZPzGrsS29UP1yvuzo9PdhGWDWOsJntkbTWbTX2rxs3AXeZ6aux4y5solDtAh7msUmhILcgfCESAmm--swBvCJSQ19zPGFD5xxJk8WJ6_rdrIxtVHgkH79st4DVx5t-vUl10Un1uwEFt54x4i7J5X93QcWNSqlqkX4gC3S5ki7W-Uz8KN29-xAzGl6XhiOC2cyI43NKbw1fNsbRpx7AYXtCQZP3ttYrSVKW28Ov-I6lS1VzQ2iy0ZSto3t8qdXP-zYtMMXpOECRgbLknUG2-alvD-_SDg3hSBf1h7h3HzZVJMbs8mI4q1n78vP5EEsM0SLefjk0E-61Q7Mshd-ihRZKU9nnUZ13n-ZInEFVU0g0BlcQzNayJ8GgfEOGOKS4s8FcN9BtyaguDEQyZ8P5-EsnFJaVTc2DxcGGyjOx_DkfErGPhPnUpUn7DOn4WyWLl_2wAP2WMcEN6C87kRY3n6s9BhzlmG_GRCT-WRgaqOQalaMZdf_LPJvT5fP-3BYC4QZUfiXMOuu4cJxk5lGynBguvJ1BlaSylekGLvI5xm_ilHu7xWnFzajQdxrjx1D9tccxeyx82xBzVkuEEdmKPmgHJlqivj-_SNpNlB7zi_vccfRjeXSzqHiLBWPzi0577FRi5kuZwjs6eIzPc2Bhf_TXBjeWcRFJ8byB5lrHUr1Fq17LzC_tv-eke9Qw-cjVRjXGGGZEpxcXgoacITuq1Yn7nnQHq65MEdwUro0pjo9Hq26skePN4yKrmOBWBcHvvBwMjzsUAc73TCtT0RUoC2aZlVqJRNiLZ23KYGnThE5JPFUNmgpLkjCJlPvEWQ5eQp1AKCuIng3oWZzO5iXU7eES-Y9LbTus7FaaiYBKdMQNn0p7KZPD47VPTMrdx1SAtdq6EyCRaaANY7y5MF_3A2NvYPvwA6yHU1l5VTIwDj9NCgGpisTd66EfEjYBkA5wzdatuI30oQuOb6D2cmTvGoJbNvHqPWEtgqZLKO0HjIb-Ysu-nbJvYfRHeO8z2-KqMOqicKKSziuUpi9KjFL1so3QtBMUDiKpi2ve5zEBRSpbggRYypswJELCw9uOnagYMQpBke22DkqXvEjNi7qAOPejQnDr059iB-YALp_o-v9stOSDn835glTkAFxmvZow3OYo12E9EOrSzVwS06TX1qpTnxBbLLjggrtypgVW6o5I1aJ4EFc2Jbwn_yHLlHJgGNHxtuOFRQ7pxyM95bYuSLwV4pOWqXpoaOGWGI94iueiN0N3Mqs7saWDYH3nZgsH1l6x1GtUQok6xUI6-kzmU2QhQib3FUJdp7niLZ9aFL7RLdW8jpQL_slYQMzP9zIQ5VyC6MKB2W1oWdnfFuHvMXhRrrEG2t9kaVf68E8zl8N41M19SBwcAGMJsRVJjP8qpenZlpvH_02FQ1pNGD6Gb2i3BSIXgk6qpduiwD1agxYLgH2ZXR6HrjSMuELYiwVr-OTs0nI8EgGRs-6qKsct4Q-VUFAXHXzgXUdXNnGstYE3RQK0E8FIf6qWVOHgDUFYVtFZr6Gybo74Zn_Lv2u8cWphk33KBytKFO8k0mRdtOOjrPuSe&opi=122715837)

fence_virsh is an I/O Fencing agent which can be used with the virtual machines managed by libvirt. It logs via ssh to a dom0 and there run virsh command, which does all work.

By default, virsh needs root account to do properly work. So you must allow ssh login in your sshd_config.

fence_virsh accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. fence_virsh can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts.

## Parameters

**-o, --action=<action>**
: Fencing Action (Default Value: reboot)

**-a, --ip=<ip>**
: IP Address or Hostname This parameter is always required.

**-l, --username=<name>**
: Login Name This parameter is always required.

**-p, --password=<password>**
: Login password or passphrase

**-S, --password-script=<script>**
: Script to retrieve password

**-x, --ssh**
: SSH connection (Default Value: true)

**-k, --identity-file=<filename>**
: Identity file for ssh

**-n, --plug=<id>**
: Physical plug number or name of virtual machine This parameter is always required.

**-4, --inet4-only**
: Forces agent to use IPv4 addresses only

**-6, --inet6-only**
: Forces agent to use IPv6 addresses only

**-u, --ipport=<port>**
: TCP port to use for connection with device

**-v, --verbose**
: Verbose mode

**-D, --debug-file=<debugfile>**
: Write debug information to given file

**-V, --version**
: Display version information and exit

**-h, --help**
: Display help and exit

**-C, --separator=<char>**
: Separator for CSV created by operation list (Default Value: ,)

**--power-timeout**
: Test X seconds for status change after ON/OFF (Default Value: 20)

**--shell-timeout**
: Wait X seconds for cmd prompt after issuing command (Default Value: 3)

**--login-timeout**
: Wait X seconds for cmd prompt after login (Default Value: 5)

**--power-wait**
: Wait X seconds after issuing ON/OFF (Default Value: 0)

**--delay**
: Wait X seconds before fencing is started (Default Value: 0)

**--retry-on**
: Count of attempts to retry power on (Default Value: 1)

## Actions

**on**
: Power on machine.

**off**
: Power off machine.

**reboot**
: Reboot machine.

**status**
: This returns the status of the plug/virtual machine.

**list**
: List available plugs with aliases/virtual machines if there is support for more then one device. Returns N/A otherwise.

**monitor**
: Check if fencing device is running. List available plugs/virtual machines or get status of machine (if it does not support more).

**metadata**
: Display the XML metadata describing this resource.

## Stdin Parameters

**action**
: Fencing Action (Default Value: reboot)

**ipaddr**
: IP Address or Hostname This parameter is always required.

**login**
: Login Name This parameter is always required.

**passwd**
: Login password or passphrase

**passwd_script**
: Script to retrieve password

**secure**
: SSH connection (Default Value: true)

**identity_file**
: Identity file for ssh

**port**
: Physical plug number or name of virtual machine This parameter is always required.

**inet4_only**
: Forces agent to use IPv4 addresses only

**inet6_only**
: Forces agent to use IPv6 addresses only

**ipport**
: TCP port to use for connection with device

**verbose**
: Verbose mode

**debug**
: Write debug information to given file

**version**
: Display version information and exit

**help**
: Display help and exit

**separator**
: Separator for CSV created by operation list (Default Value: ,)

**power_timeout**
: Test X seconds for status change after ON/OFF (Default Value: 20)

**shell_timeout**
: Wait X seconds for cmd prompt after issuing command (Default Value: 3)

**login_timeout**
: Wait X seconds for cmd prompt after login (Default Value: 5)

**power_wait**
: Wait X seconds after issuing ON/OFF (Default Value: 0)

**delay**
: Wait X seconds before fencing is started (Default Value: 0)

**retry_on**
: Count of attempts to retry power on (Default Value: 1)
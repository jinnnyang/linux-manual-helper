---
title: "vgs(8): report info about volume groups - Linux man page"
source: "https://linux.die.net/man/8/vgs"
---

# vgs(8) - Linux man page

## Name

vgs - report information about volume groups

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNM004SWlOczVRREZTMFBSQWdkYTdvWGFBGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKODjmaX5_____wEw4OOZpQE4AUABSABQARLJCAq6CGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3VVdnhlenBBQk44U0E0eDh3ZXNLdXRiS3pvS2lsMnpOY29RVkgyWkhSUUZPMTNFbTJiNXduR0JGNHJjcmlTSHBIMHZRVDNtbW45aFl1SEljX1NxNVVwR0VXOUhzNXluUTk5M1Ytdi1zRG5NbDZGR0J3dE9aVnFQbkkySWl0eFNjWEtaT3JjN1pNUmNjRXhHbXZyZWhoMDVPNEs0Z1NvRjRVcHZIMFFoTkhFNWhwd2JnV3ltcXBCOEtDUk0zd2ZaT3NqY0NFZzEzVDFTQUVyY3M5YVQzMCZzYWk9QU1mbC1ZUngtRWd1RkZjNnlKNXBrTkg3cEhOYS1Wd081bVk2TUh5dWJGTXJhaThLX3diZG1JWm1FUk9OYVZ6THBTNFZ1NmF5TEVGZEJhTFVqWmRRNUZCQnBGNU9xdFN6eUhYWmVaY1JlMHQzblljczdkV0t3dDdKVkFvVVlaZkFZZ1Blc2d5U19hajRfcE5RR2pQR2ZCZ2xCd1dDVzJadl9uTHQ2eGZCOGhFTEhvbkxNeFZMYjJKQUdLSmtkZHY1LU11REs1NDB2MjJJZzcxRkRVR19IVjI1MTl1OGFCMzJJNFRveW54VmlscnlVcHZIa0dFUUZpYlBwMlRFSXF4ZWhMVl9LRFFfQkJYaFlZMHhYeGhQMGVhNUNyVzlEUUoyMlh6Y2NObnVodjhxdHo0VDJPUU5xbkFQdTRCMEdNU2RwR2NOWkUwWTdWY2NzQ0dYRTdpaUJGY21sUFlxTzA1SklDTDB6VXQyUHktb211ekpSeGJ5dno1LTlmbGJObkpVNGlrd2VyOHNyR2EtbW51Z256eFpVZyZzaWc9Q2cwQXJLSlN6S2JzMWo2ZndXX2NFQUUmY2lkPUNBUVNpQUlBQmF1Z2ZRdGd0N05VRC1YUGlNc0VTdnAyQ2tXNkRrMjhIY3BjM3pGUy1CdVdCMXRxbnFHd2dPTllNOXFrOGdjRjRUd3F3OTZNNWxZOUROYmpOR3IydlJ2Z0loaVViazRlcHo0MThmaW45RktrV0thZHlCbUZpNjlsWmloMDN0U2taelFKcjd2QkV1Zk5jOU41a01TYWRmSzBVSGdqZkdvbmdyd2FBVVQ4N0I1M1A4TFJheXdBX1pJamZadUNwRjRsVWZjNjlreWhqMDdCMWVqcE5YQzdOWUU3UDNFaDdjaUt6ZmZBQVhRUWo2ekhva0FMdWhhNV8xbVpTYXRyMVR4dC1idHROeXgxeXlWUlZhOEVUQkQ3YkNoTmRvcDhGblZwdUU2MlMxaGNjN2xaZUxPQTE2dndIMW1uZ1pvSVlJSFVQMWRLNkJMRVl0WDBzYVFuZzBSQmlLZkdEOTNWQ0Y4WUFREgAaACABKAAwBDgAGh4KGkNNM004SWlOczVRREZTMFBSQWdkYTdvWGFBEAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[注册即得2个  
永久免费环境](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CIM_J9cUCao3-Ga2ekPIP6_TewAaOkqmDhwGAiaK1jxbds6SekQ4QASCHifUBYJ2h34HYBaAB09KAoQLIAQGoAwHIA8sEqgTWAU_QJRQIdc1ZGG52rk-oInEEHmpb8dCr2FgMYZy5EcGNwdM9Ec9j86KNStRrHrhX2cVU5pvRjxSSSNQE3D4aIb7QnqM2OTcltY5lsx7c6E2MOB6sfLaiBOxJJ4fujYD82cudZgdc2xV3KosjTP5mCLWCc3DmS0Zc70tw8oeqcCCEim59Erz1wfTuW10EkvEKXqO53cd7O8QIWRHs__uN-wmZrUc5UwYmjZ8HzWqf5IpReCdRu7_zLjYHs7iaYOGdP7A3ZdN2sX9r240yYgAHmpWVIpsxg5HABKTXz_DuBYgFn6ek5liAB5Wt_94BqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLrfCIjbOUA7EJItsDcOVP-guACgGYCwHICwGiDAgqBgoEluKxAqoNAkNOyA0B6g0TCP3R8IiNs5QDFS0PRAgda7oXaPANAogOCbAO8qSqgBnYEwzQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAcOkQQRIKMTg2Mjc3OTY0MhgBshgJEgLoWRgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIzczwiI2zlAMVLQ9ECB1ruhdoEAEYASAAEgLYIPD_BwE&num=1&cid=CAQSiAIABaugfQtgt7NUD-XPiMsESvp2CkW6Dk28Hcpc3zFS-BuWB1tqnqGwgONYM9qk8gcF4Twqw96M5lY9DNbjNGr2vRvgIhiUbk4epz418fin9FKkWKadyBmFi69lZih03tSkZzQJr7vBEufNc9N5kMSadfK0UHgjfGongrwaAUT87B53P8LRaywA_ZIjfZuCpF4lUfc69kyhj07B1ejpNXC7NYE7P3Eh7ciKzffAAXQQj6zHokALuha5_1mZSatr1Txt-bttNyx1yyVRVa8ETBD7bChNdop8FnVpuE62S1hcc7lZeLOA16vwH1mngZoIYIHUP1dK6BLEYtX0saQng0RBiKfGD93VCF8YAQ&sig=AOD64_0wNTZRvxmBsClXfWC2VFOVpVbh8g&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://activity.adspower.com/ap/dist/fast/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3DPmax-%25E7%25A4%25BE%25E5%25AA%2592%25E5%25B9%25B3%25E5%258F%25B0%25E4%25BB%2598%25E8%25B4%25B9%25E5%2590%258D%25E5%258D%2595-CN-20260511%26utm_content%3D%25E7%25A4%25BE%25E5%25AA%2592%25E5%25B9%25B3%25E5%258F%25B0%25E4%25BB%2598%25E8%25B4%25B9%25E5%2590%258D%25E5%258D%2595%26utm_campaign%3D%26campaignid%3D%7B23831527176%7D%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9242488%26utm_matchtype%3D%26utm_targetid%3D%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3D%26utm_content%3D%26utm_campaign%3D%26campaignid%3D23831527176%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9242488%26utm_matchtype%3D%26utm_targetid%3D%26gad_source%3D5%26gad_campaignid%3D23836824479%26gclid%3DEAIaIQobChMIzczwiI2zlAMVLQ9ECB1ruhdoEAEYASAAEgLYIPD_BwE)[通过深度伪装 Canvas 和 WebGL 等指  
纹，AdsPower 让您的账号环境无懈  
可击。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CIM_J9cUCao3-Ga2ekPIP6_TewAaOkqmDhwGAiaK1jxbds6SekQ4QASCHifUBYJ2h34HYBaAB09KAoQLIAQGoAwHIA8sEqgTWAU_QJRQIdc1ZGG52rk-oInEEHmpb8dCr2FgMYZy5EcGNwdM9Ec9j86KNStRrHrhX2cVU5pvRjxSSSNQE3D4aIb7QnqM2OTcltY5lsx7c6E2MOB6sfLaiBOxJJ4fujYD82cudZgdc2xV3KosjTP5mCLWCc3DmS0Zc70tw8oeqcCCEim59Erz1wfTuW10EkvEKXqO53cd7O8QIWRHs__uN-wmZrUc5UwYmjZ8HzWqf5IpReCdRu7_zLjYHs7iaYOGdP7A3ZdN2sX9r240yYgAHmpWVIpsxg5HABKTXz_DuBYgFn6ek5liAB5Wt_94BqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLrfCIjbOUA7EJItsDcOVP-guACgGYCwHICwGiDAgqBgoEluKxAqoNAkNOyA0B6g0TCP3R8IiNs5QDFS0PRAgda7oXaPANAogOCbAO8qSqgBnYEwzQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAcOkQQRIKMTg2Mjc3OTY0MhgBshgJEgLoWRgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIzczwiI2zlAMVLQ9ECB1ruhdoEAEYASAAEgLYIPD_BwE&num=1&cid=CAQSiAIABaugfQtgt7NUD-XPiMsESvp2CkW6Dk28Hcpc3zFS-BuWB1tqnqGwgONYM9qk8gcF4Twqw96M5lY9DNbjNGr2vRvgIhiUbk4epz418fin9FKkWKadyBmFi69lZih03tSkZzQJr7vBEufNc9N5kMSadfK0UHgjfGongrwaAUT87B53P8LRaywA_ZIjfZuCpF4lUfc69kyhj07B1ejpNXC7NYE7P3Eh7ciKzffAAXQQj6zHokALuha5_1mZSatr1Txt-bttNyx1yyVRVa8ETBD7bChNdop8FnVpuE62S1hcc7lZeLOA16vwH1mngZoIYIHUP1dK6BLEYtX0saQng0RBiKfGD93VCF8YAQ&sig=AOD64_0wNTZRvxmBsClXfWC2VFOVpVbh8g&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://activity.adspower.com/ap/dist/fast/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3DPmax-%25E7%25A4%25BE%25E5%25AA%2592%25E5%25B9%25B3%25E5%258F%25B0%25E4%25BB%2598%25E8%25B4%25B9%25E5%2590%258D%25E5%258D%2595-CN-20260511%26utm_content%3D%25E7%25A4%25BE%25E5%25AA%2592%25E5%25B9%25B3%25E5%258F%25B0%25E4%25BB%2598%25E8%25B4%25B9%25E5%2590%258D%25E5%258D%2595%26utm_campaign%3D%26campaignid%3D%7B23831527176%7D%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9242488%26utm_matchtype%3D%26utm_targetid%3D%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3D%26utm_content%3D%26utm_campaign%3D%26campaignid%3D23831527176%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9242488%26utm_matchtype%3D%26utm_targetid%3D%26gad_source%3D5%26gad_campaignid%3D23836824479%26gclid%3DEAIaIQobChMIzczwiI2zlAMVLQ9ECB1ruhdoEAEYASAAEgLYIPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CIM_J9cUCao3-Ga2ekPIP6_TewAaOkqmDhwGAiaK1jxbds6SekQ4QASCHifUBYJ2h34HYBaAB09KAoQLIAQGoAwHIA8sEqgTWAU_QJRQIdc1ZGG52rk-oInEEHmpb8dCr2FgMYZy5EcGNwdM9Ec9j86KNStRrHrhX2cVU5pvRjxSSSNQE3D4aIb7QnqM2OTcltY5lsx7c6E2MOB6sfLaiBOxJJ4fujYD82cudZgdc2xV3KosjTP5mCLWCc3DmS0Zc70tw8oeqcCCEim59Erz1wfTuW10EkvEKXqO53cd7O8QIWRHs__uN-wmZrUc5UwYmjZ8HzWqf5IpReCdRu7_zLjYHs7iaYOGdP7A3ZdN2sX9r240yYgAHmpWVIpsxg5HABKTXz_DuBYgFn6ek5liAB5Wt_94BqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLrfCIjbOUA7EJItsDcOVP-guACgGYCwHICwGiDAgqBgoEluKxAqoNAkNOyA0B6g0TCP3R8IiNs5QDFS0PRAgda7oXaPANAogOCbAO8qSqgBnYEwzQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAcOkQQRIKMTg2Mjc3OTY0MhgBshgJEgLoWRgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIzczwiI2zlAMVLQ9ECB1ruhdoEAEYASAAEgLYIPD_BwE&num=1&cid=CAQSiAIABaugfQtgt7NUD-XPiMsESvp2CkW6Dk28Hcpc3zFS-BuWB1tqnqGwgONYM9qk8gcF4Twqw96M5lY9DNbjNGr2vRvgIhiUbk4epz418fin9FKkWKadyBmFi69lZih03tSkZzQJr7vBEufNc9N5kMSadfK0UHgjfGongrwaAUT87B53P8LRaywA_ZIjfZuCpF4lUfc69kyhj07B1ejpNXC7NYE7P3Eh7ciKzffAAXQQj6zHokALuha5_1mZSatr1Txt-bttNyx1yyVRVa8ETBD7bChNdop8FnVpuE62S1hcc7lZeLOA16vwH1mngZoIYIHUP1dK6BLEYtX0saQng0RBiKfGD93VCF8YAQ&sig=AOD64_0wNTZRvxmBsClXfWC2VFOVpVbh8g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://activity.adspower.com/ap/dist/fast/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3DPmax-%25E7%25A4%25BE%25E5%25AA%2592%25E5%25B9%25B3%25E5%258F%25B0%25E4%25BB%2598%25E8%25B4%25B9%25E5%2590%258D%25E5%258D%2595-CN-20260511%26utm_content%3D%25E7%25A4%25BE%25E5%25AA%2592%25E5%25B9%25B3%25E5%258F%25B0%25E4%25BB%2598%25E8%25B4%25B9%25E5%2590%258D%25E5%258D%2595%26utm_campaign%3D%26campaignid%3D%7B23831527176%7D%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9242488%26utm_matchtype%3D%26utm_targetid%3D%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3D%26utm_content%3D%26utm_campaign%3D%26campaignid%3D23831527176%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9242488%26utm_matchtype%3D%26utm_targetid%3D%26gad_source%3D5%26gad_campaignid%3D23836824479%26gclid%3DEAIaIQobChMIzczwiI2zlAMVLQ9ECB1ruhdoEAEYASAAEgLYIPD_BwE)[AdsPower](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CIM_J9cUCao3-Ga2ekPIP6_TewAaOkqmDhwGAiaK1jxbds6SekQ4QASCHifUBYJ2h34HYBaAB09KAoQLIAQGoAwHIA8sEqgTWAU_QJRQIdc1ZGG52rk-oInEEHmpb8dCr2FgMYZy5EcGNwdM9Ec9j86KNStRrHrhX2cVU5pvRjxSSSNQE3D4aIb7QnqM2OTcltY5lsx7c6E2MOB6sfLaiBOxJJ4fujYD82cudZgdc2xV3KosjTP5mCLWCc3DmS0Zc70tw8oeqcCCEim59Erz1wfTuW10EkvEKXqO53cd7O8QIWRHs__uN-wmZrUc5UwYmjZ8HzWqf5IpReCdRu7_zLjYHs7iaYOGdP7A3ZdN2sX9r240yYgAHmpWVIpsxg5HABKTXz_DuBYgFn6ek5liAB5Wt_94BqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLrfCIjbOUA7EJItsDcOVP-guACgGYCwHICwGiDAgqBgoEluKxAqoNAkNOyA0B6g0TCP3R8IiNs5QDFS0PRAgda7oXaPANAogOCbAO8qSqgBnYEwzQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAcOkQQRIKMTg2Mjc3OTY0MhgBshgJEgLoWRgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIzczwiI2zlAMVLQ9ECB1ruhdoEAEYASAAEgLYIPD_BwE&num=1&cid=CAQSiAIABaugfQtgt7NUD-XPiMsESvp2CkW6Dk28Hcpc3zFS-BuWB1tqnqGwgONYM9qk8gcF4Twqw96M5lY9DNbjNGr2vRvgIhiUbk4epz418fin9FKkWKadyBmFi69lZih03tSkZzQJr7vBEufNc9N5kMSadfK0UHgjfGongrwaAUT87B53P8LRaywA_ZIjfZuCpF4lUfc69kyhj07B1ejpNXC7NYE7P3Eh7ciKzffAAXQQj6zHokALuha5_1mZSatr1Txt-bttNyx1yyVRVa8ETBD7bChNdop8FnVpuE62S1hcc7lZeLOA16vwH1mngZoIYIHUP1dK6BLEYtX0saQng0RBiKfGD93VCF8YAQ&sig=AOD64_0wNTZRvxmBsClXfWC2VFOVpVbh8g&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://activity.adspower.com/ap/dist/fast/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3DPmax-%25E7%25A4%25BE%25E5%25AA%2592%25E5%25B9%25B3%25E5%258F%25B0%25E4%25BB%2598%25E8%25B4%25B9%25E5%2590%258D%25E5%258D%2595-CN-20260511%26utm_content%3D%25E7%25A4%25BE%25E5%25AA%2592%25E5%25B9%25B3%25E5%258F%25B0%25E4%25BB%2598%25E8%25B4%25B9%25E5%2590%258D%25E5%258D%2595%26utm_campaign%3D%26campaignid%3D%7B23831527176%7D%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9242488%26utm_matchtype%3D%26utm_targetid%3D%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_term%3D%26utm_content%3D%26utm_campaign%3D%26campaignid%3D23831527176%26adgroupid%3D%26adid%3D%26network%3Dx%26device%3Dc%26locid%3D9242488%26utm_matchtype%3D%26utm_targetid%3D%26gad_source%3D5%26gad_campaignid%3D23836824479%26gclid%3DEAIaIQobChMIzczwiI2zlAMVLQ9ECB1ruhdoEAEYASAAEgLYIPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUMoBmhJrbCH1YH8j594h7CllE9UIpvxFRHnIUQjgkxSus1XLIWQb317HixZpZw2vJIdc5exp6gkZlFYseORAYc88cbSxhUargj5O5P7LHlT1cBKSyiAoM4eDU9MIvWvbvVEIE9GnhESolLnk4FPXOvNv2iUXHXebtfQgsXWEwUKORRWYzeutrIYgsJbqPIubwRH3eaTjq92QGXCPLTj5t9LGkfqpS9B7GyKOM8PK-iuKCN15GxEjzV-Q35nIYVUiK_1fulI7RcV0uCyp1vH5JHgjz53-IXKS6-njs44GoR7UlyXGwsKl3wui1XkQLfmrvAkxDXzcXKQpo59yyXHHxkf4oDoBwR_Mjp-4cmyJoyXG5_VV_JceEELepyJLjaYgqxLVPFAC4j29WhwQe8R6VYZpBmULeAh38QHNiP262Tw0e9aApF0_nfIh3HaSNpGW3-gKibRG8enOYMf2SYgHztzxKr6VBSD777d3VRyZkXtU5F3b9gRMEMHozHaMqdLQjuHfN80yo1mXNUp4YOhbOOAEcsvrML6vlZ0HgFsEF1VG_UtueeG51ljbIzKNRcoVzr9nqqEH0mXWvC0VBnIQZgk6kHmW_CJhfwbOgJqd_CUZYG3IxSokqOGafE5e0Mg_M3cZJXAIl5ZNmXhrUxoddH6gk6eSi4vTwek_7Aucy8IbgSTLkseGq19ngysF70XOEvG7RFEGCNllvdevmG7o2sEl-TKn6M8sVv_ebo8n68PeC9sjJ4gI0cFRPbDQFhCQkJv1a9WR0pPdTBXJ-8tnVI_m9U--62EY9kQT0lnSXurL78RbOxHWVnnJ0dYo7eXaYHctBwnF3nVTBE3j8u45j1Q_WV91gKaAySbrBOPh9tJisVn3O7aQuAklfWIZ4xzoz_d-V4RELkZ5BOVmOncaxK5EXmM6PkFwdTbkTcqzE-PP4oJP_n-XN1rbobXzSCOHPklGAfOoh5lwyj2ewl8yFZ5JH185bvVOVW384VUZVwTwg4Kth9VsTCJ_JwLJQgdzi4fhHx0taykuXMcPSHPpSXaVf0YTJN9bViUML29VoPrBrOJ3kNrl_ZZ8m3fk64cby-gVFHXu_SdRTEzgtimsKZoGBTMXs4LuAIX_6mLXPARTEhiZZh7agJfnTOzI7DW4ewfZNGWFBeMK2pmTt5FYUht0S0-Frd__sTHmQvb5aSyhyXufEqsXhD3m7IIWQwaNT-tmoVuwhBSMMCj88vCFsSF4LhAyELr_w-WtfXOux7DMqg0Th7b8vXMbPDc_DO24LyeYKfVJJM_zlLrwjXzy5cqzn8yNVT_LpXbk6nWOfMVKvPmIzw1I2emw29U_ZY2HMAxTfnmtPiDRhsUypAtTNQfiOH7jHfrFxyR27njWS8FpJWrgjJWExVVxnI0EZTsdJX0B4x6WBSDrVBhMn47dkP4i909FF01lfbZ753ZycmFbE_kzPZ9ZjWtuUWbgwp2C_dd-FCQufdQFUlN1ss44d3Ml_ByV9mk59fH9YMCqoSgPSV9EJc1FntgymTz5rXxNdZu1nv85gwpF_AUD6EMNH9FDTAe1bPgoiBPQpIGjps6VnMnKvG6D9_8ga_i44PCfHft5yGxmhd_FIcDZlADpiTPBhWbRcB3pa42VxeQQO9LoTFx3_iCLHqsWiHT2WoXUnO7kYFvqewYWjNaFPzZUBCCGAqlb_6HfBW6G4gIfiC8Sf8Is8-B3eiK_03UYaEdiEhanSCckltwuZzle1G-fuTpvMFGpbi7X_xSn_YfO2A14S9m2eYZQJbUQWT6BQ5BDFuh_8a1bCcad-sQFU0mjlM7lAwe7cKhQ3jiTHeVRW3VXQdNLk2xNm4sXsmJi0rknh226UI-rfRO0OBAsayaTuZ3Ds2PBmdTdG0fd8F0_pFsDMnnh5RBguDSZJSb2IMObMmf37iOsoNXVYnmxMNCb14x992eyrNkn1EAPU__YJxeNd2WioKI1PrCFV2C1kIJh9Nz7ORV-Ok-pB8iqCVkJd7tcQjLoX1tPTP3nOZd8R_7a33HdnBgRKlqUb7jNnJRPDu_9JXUvkMWmCWMoDcDmWuhzkAGQCq4A8aDqrROpAHgOdry76_8fjtqSVxbe_zzNfolQycc9PwvwjkIv7lUCbw4t-lCCgkArDRFTgarvNs-QxtpxRPGqK6R9wedf6f_a4iAnhu-q3eAb_HG-fu0Rlq37Fhn7pYEGG-Fus6hDBH9_ZTrb5x6WOeVLKEcewaz2A4PomHerdQeofHqPFl56afALC9Pb2t-49zGteeBxtKVyBIk0BamlG_NAAZLAHcQwGnPz9XLdp93anZKETm7KHAEy11oPNx7iEv_sZ6zyCWGInIbkb52Y2MO510sFhnR7V96CTKRl9aLAfFa1HsSwxOSPEI-AqJOvt2WMxX_WgO57UlYbN4HwbXDzEpqdBJFrdqm-FLiyxrk7zAO2unLgUh-H--ED3SMjun6098M28B804-OfNgMI0HhYOldJ-xHDx7oBUPr8bcPVoNh3StkPZD0scZjLWq57KfA1kg00u8s3OTIq6oEge25zlVulrcoX5uipyonfhbSNEiYfDn9Beh_9p2-dLM1dyR6rPZ5uq2wdoEoakPhFJBzyOH2kIh1eVhwD3IVm-9plB3RZ3ZfjetR2BGSI4dUwc_d5HpC2x7pNV72j_x4uLC_E5ibTM0eJDikueFIY9jeGTftpwiaV2QZzyo6PsNIITBQL0zbdgjo-SZhf0CCLSMNVKBtopdpVaujLyPle2XU_rhvrBJqkVrPn6p-kjntZ4XbKBHLc53hK8sg8RqgHEvJjRTj203MOblUp5JuhCshXNpBa_4mHYQtluex8AXmF6K3ZVn6PiW6zpwFv4dZQ00je-SAXgAW_G9DZqTpCw8aIdH-vxdEtNxgmUKSnrVQV_FkVjG65ceVRQ&opi=122715837) **vgs** [ **-a** | **--all** ] [ **--aligned** ] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **--ignorelockingfailure** ] [ **--nameprefixes** ] [ **--noheadings** ] [ **--nosuffix** ] [ **-o** | **--options** [ *+* ] *Field1* [ *,Field2* ...]] [ **-O** | **--sort** [ *+* | *-* ] *Key1* [ *,* [ *+* | *-* ] *Key2* ...]] [ **-P** | **--partial** ] [ **--rows** ] [ **--separator** *Separator* ] [ **--unbuffered** ] [ **--units** *hHbBsSkKmMgGtTpPeE* ] [ **--unquoted** ] [ **-v** | **--verbose** ] [ **--version** ] [ *VolumeGroupName* [ *VolumeGroupName* ...]]

## Description

vgs produces formatted output about volume groups.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**--all**
: List all volume groups. Equivalent to not specifying any volume groups.

**--aligned**
: Use with **--separator** to align the output columns.

**--nameprefixes**
: Add an "LVM2_" prefix plus the field name to the output. Useful with **--noheadings** to produce a list of field=value pairs that can be used to set environment variables (for example, in ***[udev](https://linux.die.net/man/7/udev)** (7)* rules).

**--noheadings**
: Suppress the headings line that is normally the first line of output. Useful if grepping the output.

**--nosuffix**
: Suppress the suffix on output sizes. Use with **--units** (except h and H) if processing the output.

**-o** , **--options**
: Comma-separated ordered list of columns. Precede the list with '+' to append to the default selection of columns.

Use **-o vg_all** to select all volume group columns.
Use **-o help** to view the full list of columns available.
Column names include: vg_fmt, vg_uuid, vg_name, vg_attr, vg_size, vg_free,
: vg_sysid, vg_extent_size, vg_extent_count, vg_free_count, max_lv, max_pv, pv_count, lv_count, snap_count, vg_seqno, vg_tags, vg_mda_count, vg_mda_free, and vg_mda_size, vg_mda_used_count.

Any "vg_" prefixes are optional. Columns mentioned in either ***[pvs](https://linux.die.net/man/8/pvs)** (8)*
: or ***[lvs](https://linux.die.net/man/8/lvs)** (8)* can also be chosen, but columns cannot be taken from both at the same time.

The vg_attr bits are:
1
: Permissions: (w)riteable, (r)ead-only

2
: **Resi** (z)eable

3
: **E** (x)ported

4
: (p)artial: one or more physical volumes belonging to the volume group are missing from the system

5
: Allocation policy: (c)ontiguous, ***c** (l)* ing, (n)ormal, (a)nywhere, (i)nherited

6

(c)lustered

**-O** , **--sort**
: Comma-separated ordered list of columns to sort by. Replaces the default selection. Precede any column with ' *-* ' for a reverse sort on that column.

**--rows**
: Output columns as rows.

**--separator *Separator***
: String to use to separate each column. Useful if grepping the output.

**--unbuffered**
: Produce output immediately without sorting or aligning the columns properly.

**--units *hHbBsSkKmMgGtTpPeE***
: All sizes are output in these units: (h)uman-readable, (b)ytes, (s)ectors, (k)ilobytes, (m)egabytes, (g)igabytes, (t)erabytes, (p)etabytes, (e)xabytes. Capitalise to use multiples of 1000 (S.I.) instead of 1024. Can also specify custom units e.g. --units 3M

**--unquoted**
: When used with **--nameprefixes** , output values in the field=value pairs are not quoted.

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[vgdisplay](https://linux.die.net/man/8/vgdisplay)** (8)* , ***[pvs](https://linux.die.net/man/8/pvs)** (8)* , ***[lvs](https://linux.die.net/man/8/lvs)** (8)*

## Referenced By

**[fence_scsi](https://linux.die.net/man/8/fence_scsi)** (8), **[fence_scsi_test](https://linux.die.net/man/8/fence_scsi_test)** (8), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3)
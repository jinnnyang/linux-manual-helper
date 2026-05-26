---
title: fence_eaton_snmp(8) - Linux man page
source: "https://linux.die.net/man/8/fence_eaton_snmp"
---

# fence_eaton_snmp(8) - Linux man page

## Name

fence_eaton_snmp - Fence agent for Eaton over SNMP

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPZXI4c1d1dHBRREZVUGxfUVVkdl9jSWVRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES8hAK4xBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0UWwxZUxCWU1IOFFkUkNEWGpxS1VmOGlJRU50bldmSGhjODBtUE5iRVYwT1JwQm1VemtLZWVPM2hPT2hic2lLa3ZJTldQdGdHekJSUThSbFhoRUNTd0luZXNsTzFNdU9PMllXOGJVZ1ZLWFFiOWtvVERtWVhQQmh0cUhNT1Z2MC05OWJ5YjFTS3ZhalFuLVlmQXJxUVFzTjczdHZIRVZOM2x3R0k3WEczSUFIQXFCUlE3UmR3LUpjUjRFRThLSXlJS0hxejRzeHRXZi13SzlLczJrd0dTZnJnZUp3NFdVdEE1N0hkUmdLMXg3Z3lJaW9kWWQ2YnRwY2hqVU1SQU5JNzZJbTJxb2RjT0owaHJHN3k0ZXF1bHVwREUweVMwOE0wbHVqUkxWTXV6WHB2V0wxNlAxQTczc0paNVVUVmtOd3hPYnNYTUs0cmRMT3VrSXFlc2VSemVxY2d0a2MyczRnakYyZVM3R2RmbnpvTFVOSVB0ZzRCYkJnR2c4NzdRMTNtNFBlYkEzU3V2MlY5Mm5HU084UVZBZ2dJd0Y1ZDFEWDNTSUh2dDR6UHRHZ1BYZnh0enJKT01ibkNnOFE5NTRMR1V4cFc2ZUhvVHVvQmdsdC0ycC10Y29jRDBFYkM1MlpPYTFEQ0ktY3YxdmM0SS0wTC1mQzBwVHpKN1h4cGpaNk5zamJQcmV6MnNHNlVCUzh5akdjcUt2aXdQdm9mUlJxSjl4R0JTbm1XOVZFdWc2TjBMa2E4T2hMcmJTcDhUQUZnTWVIZzJ5dktEY29qNjhDbnhNZEFnOUhtamZUZW1lYWFtWm5kWWlIWWgxaDJUS3g5UWtFQTVtejBmdVRaNjJpMC1ZeFAwVlRHWi1NY0xHRU5ia0xTUUlUWjNodzVVNHR1cWlteDEzbmFQTXRXU1FSYk1lSDF0SG84dklmdnU2VzMzMERGbjg0RVZNa2g4SlRuei1uSVJIX0ExX0d2bDUybjdqblU2UHVneGhZT3Yzb2FOY19YbWJXQ3BlQTM1b0tEcE9CNjdhYjg3cXJpZHVOWDBodHg1TWx5X084d18tcGFXc1NzT2dsMVZ3ZFZHdkxYNzduN093WlRObWtUSVRtMWRwQjZDdTNwT1Y3ejJKamE1Zkg1QTIzallqWlhXZzIwVl9Qd25jZmFKZEZUTEx4TmRBZndxNThTZ2Q1VjZOMkpXYnE5OEhpbDRsZkJNekNjQy1NSEpvQ1F5cEl3QjRTSlRhSEdWaC1JMmhXSXB1VmFYczB0aTJ5M2FQbGxQZHFULTA5dE80cjdRZEZZcG1VTGctS1J4WFcwaDdCZUJjX0tNREw2VWk2eEZYTUpfalo1SkZHaGtBZG9UYlc3MnVwTlNwRGxMV1pUZ1Mta3BIMUFKdWx2VHBpOXc4ZnR2VVpDNzhuQzhscnZRNG5iT1psVW9BQXRObE0yRTZzbUl6Z0JZOXJYMGI4NXBLVEZibndTWFB4LWN1b2FobWd1T1J4UG94LTVIenBRQmp6THlxZEcxTGF5WDVuRWJDcG44RFBYN0dqX29TV0laamx1SzRiZE05UnpIZEI4dzYzMUlwcDVJQ3NiMS03M2ppTTdtTVRQbEpyY0R6eUtQbTUzZVp0QWQ5cmNzcktoQ2puTFZvMEhqY1ZidEZWNS1JR012aXhZV0F3RG5YX01LTjZRLVhhQnRWVFdDbzN2cVdGUnU5UWZVc2hoVnhWWnFSZkcySVBSR1NoSnRrOVJhTTdyeUdHTlQwWnIxbWxkbi1GQXlwa3ppY0F3VlBRZmRWTFdlbGlKbWZEQ3RQdkRJM0E1Z3MyS3pGRXh5OFNGSXBKaWZ6bUphaHJBd2V5RVZZTmhwQnM2MUxCbWpuWk5kU1lJJnNhaT1BTWZsLVlRUS1kWUZ4ZEtHTFh5RElOcU00alU2aTZiMmItUE1LV2hfZUY1Y0JjVGgzVUlodWpGRkl4N2I4dmRyUTFUMWNzUG5mWmNJUTVWYjBWeXQ0b01zNUlMb205SzgwZm1oVDRscVRHT2tPSmVHLWdIdDBmalhXZ0xINmVMdHdwQ3F2akhPdldSUUpQeXZZM2NCR3d1cWZaSzhRTlpZZXo5YVR6TlVtSEtYNjFwSnNQUlotd0FmLWx6N3Zuc3dEUDgzVGFDV3JBNUJ1QklhTUpFdXU0ZFNvSnpJX3g2dGNNQV9XZzBGUFZCVVZORmJPN3pwb2RaMjhMdF90QUQ0UHN4aEYzZXI1ZkhCMkJPYVRGTVN1SnFweWZha2t6UG9ZdHBFVHNZY2NrVHo4OXp5bDdMYnZLN0JpVXotMEZaQnlLUWJPN0dxRnJpZTJ3UXRpNVgwUXo2UW40R3BqcHcmc2lnPUNnMEFyS0pTek1jWFE1dDZvZjd3RUFFJmNpZD1DQVFTMGdFQUJhdWdmYmVTT3lWLWV0aWRjZXozYm5vbGgxaXFVUzFSclZzNWlRT1dPZFNPVHZWWWdtYm15Q0RuMXFwM1FkaGp6OTdHZzh0SzJIcmh6ZFJKSVJscm5mdjlvMXhkLTREQ3lfOVc2VU85RzNNUEtiQ0JtaDhYU2pqNjBnMUY0R0Uwci1CQS1Wa3Y1dEVKT29lVlNfaWNUNmhSb3N2blhQNnJJdTNDRlpPYUc5SDFCU1dFMUVzS2swdUN0OVEwRUpuOEdfeVdaRC1mYlB4STlSQjJTVlpOWmR1ei1ObHB4NnVhMlJQWVB1YzBLaHZkdWdOalhwZTRfY1FwUmNsQjNsTDNsZ1VEdmtsRW40M1N2UzRrNDJ4ZUkyY1lBURIAGgAgASgAMAQ4ABoeChpDT2VyOHNXdXRwUURGVVBsX1FVZHZfY0llURAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8XlstnsEauf4OsPK998Pv--jyAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgTmAU_QGthDoX25rKcrTq6-HfWHUjZbnxl57B9uRXlKPDqDyWVM3MYZeuX0pqdH4sZqPcn-AsfO6g9fnipXhGUKGOrxaL3xx82MOxRY89pS0zK5qwUJsy2E9bboAFd1Pj2SQKcbCmZGNuoJEqUBXajnkZ-N-duK9tvLjurIdvDR6QjkjkXERpReOIovHT7zHail2_eNiDIZhhFq3R-ynmdcL4_gXlKWn8P_OL_osQb1MJDZrpapMsZAUGOKmW__xsIfFSt91HB4AbMuthDymALrEkXIUop3UN1GqFAzZlEs5SojSKqWe3XrwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtovyxa62lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq7Hyxa62lAMVQ-X9BR2_9wh58A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE&num=1&cid=CAQS0gEABaugfbeSOyV-etidcez3bnolh1iqUS1RrVs5iQOWOdSOTvVYgmbmyCDn1qp3Qdhjz97Gg8tK2HrhzdRJIRlrnfv9o1xd-4DCy_9W6UO9G3MPKbCBmh8XSjj60g1F4GE0r-BA-Vkv5tEJOoeVS_icT6hRosvnXP6rIu3CFZOaG9H1BSWE1EsKk0uCt9Q0EJn8G_yWZD-fbPxI9RB2SVZNZduz-Nlpx6ua2RPYPuc0KhvdugNjXpe4_cQpRclB3lL3lgUDvklEn43SvS4k42xeI2cYAQ&sig=AOD64_2MAzR6DWnfUJkCIt3Y-EQkg2CjIQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8XlstnsEauf4OsPK998Pv--jyAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgTmAU_QGthDoX25rKcrTq6-HfWHUjZbnxl57B9uRXlKPDqDyWVM3MYZeuX0pqdH4sZqPcn-AsfO6g9fnipXhGUKGOrxaL3xx82MOxRY89pS0zK5qwUJsy2E9bboAFd1Pj2SQKcbCmZGNuoJEqUBXajnkZ-N-duK9tvLjurIdvDR6QjkjkXERpReOIovHT7zHail2_eNiDIZhhFq3R-ynmdcL4_gXlKWn8P_OL_osQb1MJDZrpapMsZAUGOKmW__xsIfFSt91HB4AbMuthDymALrEkXIUop3UN1GqFAzZlEs5SojSKqWe3XrwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtovyxa62lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq7Hyxa62lAMVQ-X9BR2_9wh58A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE&num=1&cid=CAQS0gEABaugfbeSOyV-etidcez3bnolh1iqUS1RrVs5iQOWOdSOTvVYgmbmyCDn1qp3Qdhjz97Gg8tK2HrhzdRJIRlrnfv9o1xd-4DCy_9W6UO9G3MPKbCBmh8XSjj60g1F4GE0r-BA-Vkv5tEJOoeVS_icT6hRosvnXP6rIu3CFZOaG9H1BSWE1EsKk0uCt9Q0EJn8G_yWZD-fbPxI9RB2SVZNZduz-Nlpx6ua2RPYPuc0KhvdugNjXpe4_cQpRclB3lL3lgUDvklEn43SvS4k42xeI2cYAQ&sig=AOD64_2MAzR6DWnfUJkCIt3Y-EQkg2CjIQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8XlstnsEauf4OsPK998Pv--jyAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgTmAU_QGthDoX25rKcrTq6-HfWHUjZbnxl57B9uRXlKPDqDyWVM3MYZeuX0pqdH4sZqPcn-AsfO6g9fnipXhGUKGOrxaL3xx82MOxRY89pS0zK5qwUJsy2E9bboAFd1Pj2SQKcbCmZGNuoJEqUBXajnkZ-N-duK9tvLjurIdvDR6QjkjkXERpReOIovHT7zHail2_eNiDIZhhFq3R-ynmdcL4_gXlKWn8P_OL_osQb1MJDZrpapMsZAUGOKmW__xsIfFSt91HB4AbMuthDymALrEkXIUop3UN1GqFAzZlEs5SojSKqWe3XrwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtovyxa62lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq7Hyxa62lAMVQ-X9BR2_9wh58A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE&num=1&cid=CAQS0gEABaugfbeSOyV-etidcez3bnolh1iqUS1RrVs5iQOWOdSOTvVYgmbmyCDn1qp3Qdhjz97Gg8tK2HrhzdRJIRlrnfv9o1xd-4DCy_9W6UO9G3MPKbCBmh8XSjj60g1F4GE0r-BA-Vkv5tEJOoeVS_icT6hRosvnXP6rIu3CFZOaG9H1BSWE1EsKk0uCt9Q0EJn8G_yWZD-fbPxI9RB2SVZNZduz-Nlpx6ua2RPYPuc0KhvdugNjXpe4_cQpRclB3lL3lgUDvklEn43SvS4k42xeI2cYAQ&sig=AOD64_2MAzR6DWnfUJkCIt3Y-EQkg2CjIQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8XlstnsEauf4OsPK998Pv--jyAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgTmAU_QGthDoX25rKcrTq6-HfWHUjZbnxl57B9uRXlKPDqDyWVM3MYZeuX0pqdH4sZqPcn-AsfO6g9fnipXhGUKGOrxaL3xx82MOxRY89pS0zK5qwUJsy2E9bboAFd1Pj2SQKcbCmZGNuoJEqUBXajnkZ-N-duK9tvLjurIdvDR6QjkjkXERpReOIovHT7zHail2_eNiDIZhhFq3R-ynmdcL4_gXlKWn8P_OL_osQb1MJDZrpapMsZAUGOKmW__xsIfFSt91HB4AbMuthDymALrEkXIUop3UN1GqFAzZlEs5SojSKqWe3XrwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtovyxa62lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq7Hyxa62lAMVQ-X9BR2_9wh58A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE&num=1&cid=CAQS0gEABaugfbeSOyV-etidcez3bnolh1iqUS1RrVs5iQOWOdSOTvVYgmbmyCDn1qp3Qdhjz97Gg8tK2HrhzdRJIRlrnfv9o1xd-4DCy_9W6UO9G3MPKbCBmh8XSjj60g1F4GE0r-BA-Vkv5tEJOoeVS_icT6hRosvnXP6rIu3CFZOaG9H1BSWE1EsKk0uCt9Q0EJn8G_yWZD-fbPxI9RB2SVZNZduz-Nlpx6ua2RPYPuc0KhvdugNjXpe4_cQpRclB3lL3lgUDvklEn43SvS4k42xeI2cYAQ&sig=AOD64_2MAzR6DWnfUJkCIt3Y-EQkg2CjIQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8XlstnsEauf4OsPK998Pv--jyAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgTmAU_QGthDoX25rKcrTq6-HfWHUjZbnxl57B9uRXlKPDqDyWVM3MYZeuX0pqdH4sZqPcn-AsfO6g9fnipXhGUKGOrxaL3xx82MOxRY89pS0zK5qwUJsy2E9bboAFd1Pj2SQKcbCmZGNuoJEqUBXajnkZ-N-duK9tvLjurIdvDR6QjkjkXERpReOIovHT7zHail2_eNiDIZhhFq3R-ynmdcL4_gXlKWn8P_OL_osQb1MJDZrpapMsZAUGOKmW__xsIfFSt91HB4AbMuthDymALrEkXIUop3UN1GqFAzZlEs5SojSKqWe3XrwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtovyxa62lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq7Hyxa62lAMVQ-X9BR2_9wh58A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE&num=1&cid=CAQS0gEABaugfbeSOyV-etidcez3bnolh1iqUS1RrVs5iQOWOdSOTvVYgmbmyCDn1qp3Qdhjz97Gg8tK2HrhzdRJIRlrnfv9o1xd-4DCy_9W6UO9G3MPKbCBmh8XSjj60g1F4GE0r-BA-Vkv5tEJOoeVS_icT6hRosvnXP6rIu3CFZOaG9H1BSWE1EsKk0uCt9Q0EJn8G_yWZD-fbPxI9RB2SVZNZduz-Nlpx6ua2RPYPuc0KhvdugNjXpe4_cQpRclB3lL3lgUDvklEn43SvS4k42xeI2cYAQ&sig=AOD64_2MAzR6DWnfUJkCIt3Y-EQkg2CjIQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8XlstnsEauf4OsPK998Pv--jyAee4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgTmAU_QGthDoX25rKcrTq6-HfWHUjZbnxl57B9uRXlKPDqDyWVM3MYZeuX0pqdH4sZqPcn-AsfO6g9fnipXhGUKGOrxaL3xx82MOxRY89pS0zK5qwUJsy2E9bboAFd1Pj2SQKcbCmZGNuoJEqUBXajnkZ-N-duK9tvLjurIdvDR6QjkjkXERpReOIovHT7zHail2_eNiDIZhhFq3R-ynmdcL4_gXlKWn8P_OL_osQb1MJDZrpapMsZAUGOKmW__xsIfFSt91HB4AbMuthDymALrEkXIUop3UN1GqFAzZlEs5SojSKqWe3XrwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtovyxa62lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq7Hyxa62lAMVQ-X9BR2_9wh58A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE&num=1&cid=CAQS0gEABaugfbeSOyV-etidcez3bnolh1iqUS1RrVs5iQOWOdSOTvVYgmbmyCDn1qp3Qdhjz97Gg8tK2HrhzdRJIRlrnfv9o1xd-4DCy_9W6UO9G3MPKbCBmh8XSjj60g1F4GE0r-BA-Vkv5tEJOoeVS_icT6hRosvnXP6rIu3CFZOaG9H1BSWE1EsKk0uCt9Q0EJn8G_yWZD-fbPxI9RB2SVZNZduz-Nlpx6ua2RPYPuc0KhvdugNjXpe4_cQpRclB3lL3lgUDvklEn43SvS4k42xeI2cYAQ&sig=AOD64_2MAzR6DWnfUJkCIt3Y-EQkg2CjIQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI56vyxa62lAMVQ-X9BR2_9wh5EAEYASAAEgKaF_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXKy0kWnlj2AWYizsaLRF4Cm5t7yc0mU7QUfwVbzI9NT0t-HwlHNKnWuNxtGKnVRjWnibGYL-ixlvvhn9dPKiA4Id0jKJp2MKEt2WPO7CVFzRaeAelO0WIJUIDApnb_PC0AilUK6E0jiJK5qAlbozacPiXYeswLLxz447SpXZdEg8WpR1w21BOb-bCbXjCqRxP1p8AFmpl1iYQLq1jg_Enz4rnYdOwFQjrpVbqYQ6sgSMOUdZWlMQfDrOZWg93Vi_bmqh1ZAODtYr5XFS9a4u3cjYJNH9Pa3SE3nGLMQOiBtF8MV-SRqC_oE1zZU4jCDAgbAF1oFiKU8z_odTNnLvFHeqtDVZx0mHG5skpYgyc4tPdFj5piTiEE9SzFcXSUMittEYx6D6w_HS02GnSnqtkGsyNEVv3T-Ch2mgwssbOEKQpC3XHxrp3_N5fRA9jITLHMVdw_2dLqe08B9addCkVd0ITxyndlK5cRPUjhYrOagL-nv4ET_xloklLGxLv4etXUxgg8GIP41C6s6t2XdnT6fJAgA5O-nVo5p8-DwMhjzn6vpe1OgbiN_0VAcR0zNYcluKtSU3VxIzQs5QR0ac5Ne7ZJvF8bdKW4Qz8R1KI6cRu26WNkWDzv44ZCPNCHqAKq70hCxwFaVnhexsMowAiGk_6mncxpHRZR40u8TfsNo4TRBWCzBADD-Kq8Jx6-o3Iw1dSzjobnL-V0sFbQqs3ib_vUBbbVu1dpTDhGJSeEU5bwIjV4VOvisqiZdnclzJ1trXFUdS8G_p4KJ08doqy0z_WvlMeeaBp9lXNLquLeypIzyvVjgFPHLWlXEXywSqtXEQOLkOw-_boHOTApxDcbz89g41pGeQs0noeE9W3HaBicyfbnsTXxYmKiHuLK0NEQ-Hr_tpjmyB8vf5S-lgDVMZj60SY3R7KNvdryIQ2NqQ_bkzxC3Yf_uug0FBSI5EzkzxkUbT5PYEHHynyM-9a4DTCgkZRzzLqkdbUtmJPoC0JTYQA_410lL82pZcEGLiN_c9pOn-5y8htrtPf3yrwJn2nJxBbEFAjJPT8AAdJjjPODrsbRqWKdfLztatKEHTjs2ocGoVWLt7KAkCwXUp67lntadwbM5XaBoKVDHbdJrtxM4KQA2y3SqedtTRNnDrBCLkdZdcM3JCS9sOnu0KnqyZynLm4SrPV_JH94xYsyMRtpDjltOHc8ry7CrREZ2E7oJIbRvvy3VNtT1aYq3aqu45n8ARw_9xSxAjW-IXWZ7O5WhJPJWh3kV2nFugIRFBmnbYNFckRqEdBJwsUIGuPC0INevM_d2PyHI59q5geqnZqJ_84VNS5vCwCR0MANnnzKlCPzja54KinwCYMMV9m7IEmACVTpa3_oF4MFBkD2RyafivGpdxZXxJ0LrpwL_wt5hbGyl2PLRw9YMoYj0npYXH8dnAWktUw2FgTm4mccuKd_3aHQzNv-peolye8X5eiI4kDmJXjOK58YP6-vjlTM3ImntHGuyKLhAQ83httpVCRa8HF5TBbfYOILLdnPdfMnViBIpahLlFdzQtT7as0n0dVWinm_h53B8CUJidZrxGweiLyoHWYVi4wnO1dd-fW4Lv5IU90YcckqEZQ7TBxN8ApCxDLzTP1w0ZNfKuvjalcMryk3X07_IQLPJDbWD6NqEsXT4C4O4jLGcd0OvXIbwGMk2C_N_QiZOOgUY3kSEOY38qDCyG6WkdzHxxHDgLg0yAw50x_HlHsrhWMWs-GTMU07QJ9Zo_j6ta2E6YK57f3FGysra7y4UNHCuQEf0JeKuD0R2ph01yOhQ_u2F2KQTCop5g59np_rq2c8lXcbqCtYNflRI6k03PoqXtXxbeDHxyvqtipAnepQd479K0TKvGZT5HRG7fgiflcYX5QKfLpX-5eMsZm45Ur21dP3s_wNDQJfU7nKnGbRA0kbrPVtj0erW7FRLiBqgCeUZLq_-YTISIqYPSsaZLEmR0y-EYixE8__xUGc0zNQSiORczXLsSWHy5IO84L2VruwBDPdmcXEU9UMjjhZdPphujjTJPUzFI2Zlx1RCRMqodIhVZQrytpKWsTkn71O5DjRriekBQBL4-4Lmmw2aIEezgIaD1xvJM8wI56sCeQiOUPGVHlXt6Bp9qHEnEBzWWFpH6AClKC_B-_Dng2BlDPEdZlDMC_Q0e71xhEK94DPfUq6yk07Bq-NlWcQSm95hecCOTTWjsjErZrW3y3A1Yoj7dGCWM1MBPMkF3QlcH50xh9pvVpHyieqRy_j515AT1SY9pnUox6pdK01YplEAKke-aGw3kDj-Q2PTHzr0rceYhSPO9MDS8iqDcMutne9LynUquNHc3jKbjT0Bm8Q85qPBgxV1-nbJhqYAOkMiZr-8kN07J15SSAvGwkxVhVjRxwnRiyHKbT6nzu0kK6pbFOOp0w&opi=122715837)

fence_eaton_snmp is an I/O Fencing agent which can be used with the Eaton network power switch. It logs into a device via SNMP and reboots a specified outlet. It supports SNMP v1 and v3 with all combinations of authenticity/privacy settings.

fence_eaton_snmp accepts options on the command line as well as from stdin. Fenced sends parameters through stdin when it execs the agent. fence_eaton_snmp can be run by itself with command line options. This is useful for testing and for turning outlets on or off from scripts.

Vendor URL: [http://powerquality.eaton.com](http://powerquality.eaton.com/)

## Parameters

**-o, --action=<action>**
: Fencing Action (Default Value: reboot)

**-a, --ip=<ip>**
: IP Address or Hostname This parameter is always required.

**-l, --username=<name>**
: Login Name

**-p, --password=<password>**
: Login password or passphrase

**-S, --password-script=<script>**
: Script to retrieve password

**-n, --plug=<id>**
: Physical plug number or name of virtual machine This parameter is always required.

**-d, --snmp-version=<ver>**
: Specifies SNMP version to use (1,2c,3) (Default Value: 1)

**-c, --community=<community>**
: Set the community string (Default Value: private)

**-b, --snmp-auth-prot=<prot>**
: Set authentication protocol (MD5|SHA)

**-E, --snmp-sec-level=<level>**
: Set security level (noAuthNoPriv|authNoPriv|authPriv)

**-B, --snmp-priv-prot=<prot>**
: Set privacy protocol (DES|AES)

**-P, --snmp-priv-passwd=<pass>**
: Set privacy protocol password

**-R, --snmp-priv-passwd-script**
: Script to run to retrieve privacy password

**-u, --udpport**
: UDP/TCP port to use for connection with device (Default Value: 161)

**-4, --inet4-only**
: Forces agent to use IPv4 addresses only

**-6, --inet6-only**
: Forces agent to use IPv6 addresses only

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
: Wait X seconds after issuing ON/OFF (Default Value: 2)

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
: Login Name

**passwd**
: Login password or passphrase

**passwd_script**
: Script to retrieve password

**port**
: Physical plug number or name of virtual machine This parameter is always required.

**snmp_version**
: Specifies SNMP version to use (1,2c,3) (Default Value: 1)

**community**
: Set the community string (Default Value: private)

**snmp_auth_prot**
: Set authentication protocol (MD5|SHA)

**snmp_sec_level**
: Set security level (noAuthNoPriv|authNoPriv|authPriv)

**snmp_priv_prot**
: Set privacy protocol (DES|AES)

**snmp_priv_passwd**
: Set privacy protocol password

**snmp_priv_passwd_script**
: Script to run to retrieve privacy password

**udpport**
: UDP/TCP port to use for connection with device (Default Value: 161)

**inet4_only**
: Forces agent to use IPv4 addresses only

**inet6_only**
: Forces agent to use IPv6 addresses only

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
: Wait X seconds after issuing ON/OFF (Default Value: 2)

**delay**
: Wait X seconds before fencing is started (Default Value: 0)

**retry_on**
: Count of attempts to retry power on (Default Value: 1)
---
title: ipmi-raw(8) - Linux man page
source: "https://linux.die.net/man/8/ipmi-raw"
---

# ipmi-raw(8) - Linux man page

## Name

ipmi-raw - execute IPMI commands by hex values

## Synopsis

**ipmi-raw** [ *OPTION* ...] [ *<lun> <netfn> COMMAND-HEX-BYTES* ...]

## Description

**Ipmi-raw** is used to execute IPMI commands by hex values.

## General Options

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMYmNnOE9ydHBRREZYcXNPZ1VkR0hZN2J3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAESyBEKuRFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1X3FWcUt2WlV1anVkbUw3eVM0UlNHY21yMDVKeFVXRnQ1c1lORUpLM3drdmlfQW1NaElScmhBOUlyVklqcnUtNnVia0trYnVJdW9rRWdRTGgzOUN6d2VIT0dOLUhETGhhN1NBQjM0anV5Mm5ibG85U1Z4WjRPOTYtWXJMbzB0MFg5dlE0aVNxcGNNcDBPUUktTVVoSVVmN2Jtd0h2RTdKTWh3ZHpuOTB4TWhtRHFZZEQya3Fqc0hteUNVUVRtbmN0M1NHcy1TNnhLNjJId09aUGJQQWpvTDgzSUx6UUI5YWx2YXhVNnpjODl2NXJhRFFoUFFyU0pyTUVhemctM2d2QVYtSThHZWhvS041OFN3NlFlRWItdjh4VENFV0haTzNXb0RuaFZOSExrOWh1bUJSZGNkUVg4bTFoYWRtWVg5cXBlN210SF9XejczZTgzcGZOWWFweFdzTmoxVUVRVDhOQWVtblhJWVpkSTBsa2lybEJ2RnlDSTBpZ3VQa3lKWXRxdnVMTjJwV3JNS0RqQmZZUkwwUm9MaUNDeGd1V1h0TGl3MV9idHJwdXBqOFZYN1V2LWg0eVlOZGVlSllyUm5Zem9RR0JEZy1XTXViSFNZVWtFSTZBcEd2UWlfNzhrdFJIMTNiOUktX0ltNXpRRzNxY3MtLTRpZzk2MmpvYjg2ZnRRS25RN2daS1RvSkx0QzFESTU1aFZweEphX0hlY0VqdUstcUFFT2J2UDJsTDVDMkRuWVZPR1RwZmVwTEJJa3JQUzNlRXN2UjdfOEY0dzZnNTBkRVdiOVp3SEViVW5nMzlFaGxlbmhOLVFBU3R6cHhqWkxXV3ZTUXZyUTF0a3p1ME1kUTF1M0daUE1FUVhpWHYzYkNwbnNlVXg4VmlfNWhmNDc1UkdJWTQ4X2d2TnJ6TEU2OWNmXzNqMHdxbkFMS1RMemtGX0hEYXVJeFpvZjhWN0FORk44RjRlNzEwcnZsdldHdmFrMzZnZFRlRDBFVlNhekdYN3hiWFl3ZEQzbW5EMGI3NkVzTW5xUnpyXzcwTEhqM20xb1UzeDlwbDRZbGJMdFU3QV9FTWNqOHk2N051VzIzdXowb0kyX1djSl9ReWtGZ0tRWkFkczZGcHpTN25HSE9YcnJvTGFOdTVBNjNGWG5IeWxWYnkyRkhoWkgyTmkya05KWGFiMTFGZjEzSkhieDVQNXA3enBDTnowOUdDZ25vWUhaVkxVTWxLRldEbUNSc0NYS19BdXRydW1sRlBFLTNjTTJDV1ptejlSSXhmR3o1VTRFWktMeTM3RDhZNmtfbGZxb1FsUndtLWFhUUppVHJ5TWFadGxqdTVwdmxCRFZHY0QwVGsteml5QnZQeXUwNHBtaFNmTjhJNkczS2wxcUtqalh3NDJ4SG1iSS1wSmlsOVJFd2pTZjFhQlZDTFY2b01CeXVuQlExZUYybXFiWjNOdDJnSl9PdDNSNnk1ckxaUUQtRFl6LVhBMjVkMFROVUJIalNiYWZGZVRSZzV0ak5fX09HeFFtcDktbEY3alF5ZjdOMDZyZzIxdkZ3U0ppSkJYZkxwZW9xdlJ1MFlOVDVxbzJ0YXZhZ1ZPRk5scHllakVMS2EzNVhTOGFxS241TGpNWmxIaVF5SENRUzY4QWl3VmNOeWZSS3V0cFNXZHNiU1BmRi1jaVlsODlJN0IzVzZNelBsMmNjb3RJMHg5aFV5NEtYbFE3YVJZVGZFSFduOVE3T0xVcmtqVDVUbktXTXI5NGY4YmRQM0M0d2NfeHVEclRpZEN5RlI4VW44Ymhia3h1RjB0NWxCREhTVTVtcUFxYnIzbmdKcWhnRmtGT2VmQkxqajRlTVNlMHlNYjhxX2RUbGsmc2FpPUFNZmwtWVIyS2ZEZ0p2cG80UFozZkM0aHYzVV9LeW5mdjFhZDlldHpzOHpSUkN4cHExOFB4UUI1c0JhZDlhd3RYVG1qTW1FdlRfMHdhZ0U3RzVDYnFpZGJoc0d3U3FxRlZxRWdsd0dXa244NkF1VEJrX1FOZlNXWVNBaVhxRFNjVkxPZjVzWldTbW1nQi05ZE5oNmVjUWRZSHpDSTdieWRkYXhkM3lJUVY5QTVLWWI3QW5xV29BRE1pcGFjZXpRZDkwWF9zRWg1R1U4VHBXc1VydDhXMjlxalk0UHNTWTE4ZzNYWlJCWXVqSTMya2prMHJSNDh2X2FMeHNBTUhrVVFfOS1fcXBJaXM1OHcyOWpLZWI3MjFXTlZSZlYxM1ROQXhwMF9MTW1ONG5KcHVIZEZGSlRUTTkxaWxURm1XQThxaWdKYUVYZkw4N21fRy1mYVJtZ21HcVZaYUlqazgwZzVzNmxmTVhUYmtSSVNHMnJqUVJob1dQcGo1elNsTlZwNzQ2RVlFdU9xVFh0SyZzaWc9Q2cwQXJLSlN6R2RlWkVHSzQyY0FFQUUmY2lkPUNBUVM5QUVBQmF1Z2ZTMWx3elhaeGxMYW05RHZOaXYweGtKdWJ3OVJ1OWNjcnBUdFFWNzhyZjFxdlZqb1BZU21zMnQtQ1hQVUhVNmNLRS1TOE1zbktTa0ZLZ0Q3OGxSc1lLcUwyNE9uT1RFdHZUWlFXYmxMLV9SVHg5N1h1NWh5WFJtV2ZjQVZQbzB5OGlTY3MxVXQ4WFBlZXlSR19IRk5FT2RXN2MtYzRTM09hTGswWldyZzJFc190ZTdRX3VZWWVURXU1bUdQMVFUdTI0bk1JNXl6alR0Sk5xUjAwRE1Ic29rY3VubkZRSHVlUTlTbE5INzhFRkFQOVJRM0tHa3JLN0hWZVdBSE0xVF84VGFqck5sME9RYU1zOHBYVXBZRWlxYnZVbUJIeHhjNENTcWF2YjRuZ3NHSWR4VHFtRDJlZ1lVN2ZlRFhUcnhIR0FFEgAaACABKAAwBDgAGh4KGkNMYmNnOE9ydHBRREZYcXNPZ1VkR0hZN2J3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0c3-i3gEavbqJ_rY6tkPmOzt-Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTkAU_Qg53QFsqP51Guh13X-KCAtUtiYlftukWQcGuNbB2vHh3Gm123iw6wVNWewrsobNLlopKtT7dLx-dJ0tWi1_GHGI4lfcxmBsmmC5_tgQPczZrN5E-f96pUnG3WUNlCTc5GOi21awjOhtXy4GZ9WRNaOd32RexWmloQ46e6xlMDY7_bWRbHVS42BfWywAMXGS9Tm9Hzn7IeUsQBkIZDF90oyqycaUoUJHZ_0JTweSgQTDCEjqFTp3iZso6XV1XK2hfV9AVqyXVaD7Tf3WiNKC7ysFi-w_pXKmTcASh0pk7jU0KYCMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WODBg8OrtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIPjg8OrtpQDFXqsOgUdGHY7b_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE&num=1&cid=CAQS9AEABaugfS1lwzXZxlLam9DvNiv0xkJubw9Ru9ccrpTtQV78rf1qvVjoPYSms2t-CXPUHU6cKE-S8MsnKSkFKgD78lRsYKqL24OnOTEtvTZQWblL-_RTx97Xu5hyXRmWfcAVPo0y8iScs1Ut8XPeeyRG_HFNEOdW7c-c4S3OaLk0ZWrg2Es_te7Q_uYYeTEu5mGP1QTu24nMI5yzjTtJNqR00DMHsokcunnFQHueQ9SlNH78EFAP9RQ3KGkrK7HVeWAHM1T_8TajrNl0OQaMs8pXUpYEiqbvUmBHxxc4CSqavb4ngsGIdxTqmD2egYU7feDXTrxHGAE&sig=AOD64_2o-nEUslqy8_M21YZBGcp2HTaYJg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0c3-i3gEavbqJ_rY6tkPmOzt-Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTkAU_Qg53QFsqP51Guh13X-KCAtUtiYlftukWQcGuNbB2vHh3Gm123iw6wVNWewrsobNLlopKtT7dLx-dJ0tWi1_GHGI4lfcxmBsmmC5_tgQPczZrN5E-f96pUnG3WUNlCTc5GOi21awjOhtXy4GZ9WRNaOd32RexWmloQ46e6xlMDY7_bWRbHVS42BfWywAMXGS9Tm9Hzn7IeUsQBkIZDF90oyqycaUoUJHZ_0JTweSgQTDCEjqFTp3iZso6XV1XK2hfV9AVqyXVaD7Tf3WiNKC7ysFi-w_pXKmTcASh0pk7jU0KYCMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WODBg8OrtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIPjg8OrtpQDFXqsOgUdGHY7b_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE&num=1&cid=CAQS9AEABaugfS1lwzXZxlLam9DvNiv0xkJubw9Ru9ccrpTtQV78rf1qvVjoPYSms2t-CXPUHU6cKE-S8MsnKSkFKgD78lRsYKqL24OnOTEtvTZQWblL-_RTx97Xu5hyXRmWfcAVPo0y8iScs1Ut8XPeeyRG_HFNEOdW7c-c4S3OaLk0ZWrg2Es_te7Q_uYYeTEu5mGP1QTu24nMI5yzjTtJNqR00DMHsokcunnFQHueQ9SlNH78EFAP9RQ3KGkrK7HVeWAHM1T_8TajrNl0OQaMs8pXUpYEiqbvUmBHxxc4CSqavb4ngsGIdxTqmD2egYU7feDXTrxHGAE&sig=AOD64_2o-nEUslqy8_M21YZBGcp2HTaYJg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0c3-i3gEavbqJ_rY6tkPmOzt-Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTkAU_Qg53QFsqP51Guh13X-KCAtUtiYlftukWQcGuNbB2vHh3Gm123iw6wVNWewrsobNLlopKtT7dLx-dJ0tWi1_GHGI4lfcxmBsmmC5_tgQPczZrN5E-f96pUnG3WUNlCTc5GOi21awjOhtXy4GZ9WRNaOd32RexWmloQ46e6xlMDY7_bWRbHVS42BfWywAMXGS9Tm9Hzn7IeUsQBkIZDF90oyqycaUoUJHZ_0JTweSgQTDCEjqFTp3iZso6XV1XK2hfV9AVqyXVaD7Tf3WiNKC7ysFi-w_pXKmTcASh0pk7jU0KYCMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WODBg8OrtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIPjg8OrtpQDFXqsOgUdGHY7b_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE&num=1&cid=CAQS9AEABaugfS1lwzXZxlLam9DvNiv0xkJubw9Ru9ccrpTtQV78rf1qvVjoPYSms2t-CXPUHU6cKE-S8MsnKSkFKgD78lRsYKqL24OnOTEtvTZQWblL-_RTx97Xu5hyXRmWfcAVPo0y8iScs1Ut8XPeeyRG_HFNEOdW7c-c4S3OaLk0ZWrg2Es_te7Q_uYYeTEu5mGP1QTu24nMI5yzjTtJNqR00DMHsokcunnFQHueQ9SlNH78EFAP9RQ3KGkrK7HVeWAHM1T_8TajrNl0OQaMs8pXUpYEiqbvUmBHxxc4CSqavb4ngsGIdxTqmD2egYU7feDXTrxHGAE&sig=AOD64_2o-nEUslqy8_M21YZBGcp2HTaYJg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0c3-i3gEavbqJ_rY6tkPmOzt-Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTkAU_Qg53QFsqP51Guh13X-KCAtUtiYlftukWQcGuNbB2vHh3Gm123iw6wVNWewrsobNLlopKtT7dLx-dJ0tWi1_GHGI4lfcxmBsmmC5_tgQPczZrN5E-f96pUnG3WUNlCTc5GOi21awjOhtXy4GZ9WRNaOd32RexWmloQ46e6xlMDY7_bWRbHVS42BfWywAMXGS9Tm9Hzn7IeUsQBkIZDF90oyqycaUoUJHZ_0JTweSgQTDCEjqFTp3iZso6XV1XK2hfV9AVqyXVaD7Tf3WiNKC7ysFi-w_pXKmTcASh0pk7jU0KYCMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WODBg8OrtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIPjg8OrtpQDFXqsOgUdGHY7b_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE&num=1&cid=CAQS9AEABaugfS1lwzXZxlLam9DvNiv0xkJubw9Ru9ccrpTtQV78rf1qvVjoPYSms2t-CXPUHU6cKE-S8MsnKSkFKgD78lRsYKqL24OnOTEtvTZQWblL-_RTx97Xu5hyXRmWfcAVPo0y8iScs1Ut8XPeeyRG_HFNEOdW7c-c4S3OaLk0ZWrg2Es_te7Q_uYYeTEu5mGP1QTu24nMI5yzjTtJNqR00DMHsokcunnFQHueQ9SlNH78EFAP9RQ3KGkrK7HVeWAHM1T_8TajrNl0OQaMs8pXUpYEiqbvUmBHxxc4CSqavb4ngsGIdxTqmD2egYU7feDXTrxHGAE&sig=AOD64_2o-nEUslqy8_M21YZBGcp2HTaYJg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0c3-i3gEavbqJ_rY6tkPmOzt-Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTkAU_Qg53QFsqP51Guh13X-KCAtUtiYlftukWQcGuNbB2vHh3Gm123iw6wVNWewrsobNLlopKtT7dLx-dJ0tWi1_GHGI4lfcxmBsmmC5_tgQPczZrN5E-f96pUnG3WUNlCTc5GOi21awjOhtXy4GZ9WRNaOd32RexWmloQ46e6xlMDY7_bWRbHVS42BfWywAMXGS9Tm9Hzn7IeUsQBkIZDF90oyqycaUoUJHZ_0JTweSgQTDCEjqFTp3iZso6XV1XK2hfV9AVqyXVaD7Tf3WiNKC7ysFi-w_pXKmTcASh0pk7jU0KYCMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WODBg8OrtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIPjg8OrtpQDFXqsOgUdGHY7b_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE&num=1&cid=CAQS9AEABaugfS1lwzXZxlLam9DvNiv0xkJubw9Ru9ccrpTtQV78rf1qvVjoPYSms2t-CXPUHU6cKE-S8MsnKSkFKgD78lRsYKqL24OnOTEtvTZQWblL-_RTx97Xu5hyXRmWfcAVPo0y8iScs1Ut8XPeeyRG_HFNEOdW7c-c4S3OaLk0ZWrg2Es_te7Q_uYYeTEu5mGP1QTu24nMI5yzjTtJNqR00DMHsokcunnFQHueQ9SlNH78EFAP9RQ3KGkrK7HVeWAHM1T_8TajrNl0OQaMs8pXUpYEiqbvUmBHxxc4CSqavb4ngsGIdxTqmD2egYU7feDXTrxHGAE&sig=AOD64_2o-nEUslqy8_M21YZBGcp2HTaYJg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C0c3-i3gEavbqJ_rY6tkPmOzt-Qae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA8sEqgTkAU_Qg53QFsqP51Guh13X-KCAtUtiYlftukWQcGuNbB2vHh3Gm123iw6wVNWewrsobNLlopKtT7dLx-dJ0tWi1_GHGI4lfcxmBsmmC5_tgQPczZrN5E-f96pUnG3WUNlCTc5GOi21awjOhtXy4GZ9WRNaOd32RexWmloQ46e6xlMDY7_bWRbHVS42BfWywAMXGS9Tm9Hzn7IeUsQBkIZDF90oyqycaUoUJHZ_0JTweSgQTDCEjqFTp3iZso6XV1XK2hfV9AVqyXVaD7Tf3WiNKC7ysFi-w_pXKmTcASh0pk7jU0KYCMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WODBg8OrtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCIPjg8OrtpQDFXqsOgUdGHY7b_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE&num=1&cid=CAQS9AEABaugfS1lwzXZxlLam9DvNiv0xkJubw9Ru9ccrpTtQV78rf1qvVjoPYSms2t-CXPUHU6cKE-S8MsnKSkFKgD78lRsYKqL24OnOTEtvTZQWblL-_RTx97Xu5hyXRmWfcAVPo0y8iScs1Ut8XPeeyRG_HFNEOdW7c-c4S3OaLk0ZWrg2Es_te7Q_uYYeTEu5mGP1QTu24nMI5yzjTtJNqR00DMHsokcunnFQHueQ9SlNH78EFAP9RQ3KGkrK7HVeWAHM1T_8TajrNl0OQaMs8pXUpYEiqbvUmBHxxc4CSqavb4ngsGIdxTqmD2egYU7feDXTrxHGAE&sig=AOD64_2o-nEUslqy8_M21YZBGcp2HTaYJg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIttyDw6u2lAMVeqw6BR0YdjtvEAEYASAAEgITh_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV69xWqgKbwazIc1_0jQQcTHKh0OnsbsGkka_3haQGjKeeDrkijJX4zOcSHfaXripGF1E97x5ZdtBuj-CnxWGwEGwEJzRON-o293SmKM8wI3LEthvPBUykuRxikjAV5mg2mRKzMGPRtIe2R-EedQ_1tzsvFpLy67HCvIUks8AQFQ_nr_QiTtzIRENB1X_Dllne83V9MfvBJaYudESxVGQog5EfNvV28X4wZEKnFgzecM-sWbOIGcIAiULJelxye3gH1YKDhTQ_52o02tFCGqUrZVnOf-0xHn6Ffe_iBcoWasjQ5Q70j8kmW5deYa03xHsMsAjA_00zM4Dz5aVZ6o23hhzYobuidRy4credN70drfe6fn8B-A9m4VzcgOpotkA7XwJHI6rruDz95gmuAAWHLyu6sN6qWZxp7-PaJkJSmBJtLSB7RYJZfIUfCrnq5Cqovy6ua1H5mt66nt9ak0TGVLTVsLMLFqFQMA_cEdBaItnGYtnWZ59C4WG_hVt3UYaKO-9_NBlxe55pWwNEsp_1nS4f67nuibTKIXKs5Bs7yW85UMYL8SaknTHBmGHPvTgvI73MU2UfJAVnmJAtWU2a7AdztjZTy9dybmA70WEhfDfkwYYC1p8iLmFrPtukfiXbTAlRxURQRCXrHWMPupPKTaEDrLq1NS08FnM1S2hS9J3_Wt7OYSout2h3ZZUrS8Pnw62XJmMNXoFX0zNcUSaYU_5ZclyHSGoo2BG2_qeqwH8S7cYxjpBkpadPYvV_4vGUFOMEbd74CbWhzgWGoJ_Pp7DBSBcHYjw0X4gwJAJeiS6-vV7CrfaBeqvbiC4b9yL8VbVoGMScWaOZkUU9y2ZOLGmMDKwXqtC-0bMZOTpVJYh3uhvGpswnYk-8wIttmJEgM9FaOOGiMqyQcprSRWKPkHevHbQL0wGIt-ruEtpLlXqwRfAm8p39c4g-g59s1xouM3D64cCnxD9IX6N57Cl_JZkG2wOXhXNpkziQ1SLmJ0i1HA-ID5HEOzGZy9U3gOBE1sdW_slVhhyltML5BYY_ZqOgb9D-Zp40BvYwktTF3IkhUZmhIPbPKtl5IKlbzFTRChSKPMvJ-BrT8rit6-O6LDTd5zXe3tO1igbzJxdVAqHwlL2OmZRWm8rOQV5WzFnayapK85tUVsswMCjy1fFW_TiFxf-GAcZ4u8WhGLbb5F70FRQf2qDOsPcnWYy5v-mSVheT9eEpYADFrE2PwvHe4EVSf3fU_h2HGZyalWVWuUYsMz1wDxvyqAijbeL2KqcbLrLsAfNHX2FBPgp_NKpF-QzaYd0H5WNCBFfC4WswHHaP90oTpg2SS7xY7MParFknby9Ys9osiGBhRqgcEJZ96aEpmuIsZQQNTv_5oLdA2dID9eihtUdlf8J071KG3pMqBZAxAbq0ByLsNVKsFKOfWJSx2H2F3cZSBnBGmHzwKqhu_1zlqkue4r_hldcZhReShTEzGdQQq4IJpZWdNbYLu3QZj5AlmLK5H8ppXKR1le0TD1k2uvstn400o5H6uYR72LNiU3fyoebShzbDbtTzb8p6KuF-9228eMjoeuX1J-tV_W42vxDExUdO626Fi7CPvF7aMognOgXzP_IzO8MC9V2WB_6WtVhNbSdx6USUXcO04xb7gkba0dPqNyPyQPEpRTmdH2wC_G7tcK7kFd9Kqm_naquQNdbhIq9ShFmUk47RGnXrxn1mb_dZaqEFz-CQOYaTEzWKlDccq2ULzyQ5Os8xzSol5NTCIkaQN168HHcCn7opSKSwSmOI0HHS2gQmb5TVs2Eu6ELoPMzCZJeKB9c4hYGcwSFwboXSJFB3eo3lEulsSDIeokbYbLp7nXf7TuA4Mxh_a7T8ujA3diZyKdxulKW6kCCXI8VYislLLP55KsWN2dbMsFYU6XttJRmcWSxo_iNZ_VtggdLLXRGQURlHb0afmwfq0CPy7cdAu_4FXBa5BLG_U4d8gXwUIVV7j9Uys_v5gCa6VMM9KvRmgzeEqpda_ZHPXSc0gmNnTcxEeo8ac9BYgjQQOHGXFp_qH-SywHoQquR3xzbkK-HJ0s1YxhAwG5awz3K4WrtLcscpoJUm8dwP8W4EPld94vpT0bXA-NxjLdaqEbQ3MH5Kqy8UArPiLrPqfO_xsptgcEDjYXxjX3f5gg68Go5ZgN7jQIZks6PitqhlHJROTHMFOkw7oYuCFPPbC_4NZbG3kWwDkTOxeK6aoeFRHZQA4lbMHSTZLPcZ51ThEISv8iBC3bwn23RztgHhzlaJQbkWcldrvOtJ4C9gj_u4b2v3ezQcOEV5DmymREQzFRXOA4S2c3utS7LiA6OD3REbXzsf39rJHK0mtY-2aCc2Qg1is3lPLtH45FcXLfGJE2-gyE3sAR6mDvylRhIBO7cb88rGPsZ2cPzXNzLX727h7JcJJ0x8Ipyh1I4VehmlqiXy-HZZXQcQfSOr3y1x5K9As7l2CdJyrERTxCRLR&opi=122715837) The following options are general options for configuring IPMI communication and executing general tool commands.

**-D** , **--driver-type** = *IPMIDRIVER*
: Specify the driver type to use instead of doing an auto selection. The currently available outofband drivers are LAN and LAN_2_0, which perform IPMI 1.5 and IPMI 2.0 respectively. The currently available inband drivers are KCS, SSIF, OPENIPMI, and SUNBMC.

**--disable-auto-probe**
: Do not probe in-band IPMI devices for default settings.

**--driver-address** = *DRIVER-ADDRESS*
: Specify the in-band driver address to be used instead of the probed value. *DRIVER-ADDRESS* should be prefixed with "0x" for a hex value and '0' for an octal value.

**--driver-device** = *DEVICE*
: Specify the in-band driver device path to be used instead of the probed path.

**--register-spacing** =REGISTER-SPACING
: Specify the in-band driver register spacing instead of the probed value.

**-h** , **--hostname** = *IPMIHOST1,IPMIHOST2,...*
: Specify the remote **host** (s) to communicate with. Multiple hostnames may be separated by comma or may be specified in a range format; see HOSTRANGED SUPPORT below.

**-u** , **--username** = *USERNAME*
: Specify the username to use when authenticating with the remote host. If not specified, a null (i.e. anonymous) username is assumed. The required user privilege will depend on the raw commands executed.

**-p** , **--password** = *PASSWORD*
: Specify the password to use when authenticationg with the remote host. If not specified, a null password is assumed. Maximum password length is 16 for IPMI 1.5 and 20 for IPMI 2.0.

**-P** , **--password-prompt**
: Prompt for password to avoid possibility of listing it in process lists.

**-k** , **--k-g** = *K_G*
: Specify the K_g BMC key to use when authenticating with the remote host for IPMI 2.0. If not specified, a null key is assumed. To input the key in hexadecimal form, prefix the string with '0x'. E.g., the key 'abc' can be entered with the either the string 'abc' or the string '0x616263'

**-K** , **--k-g-prompt**
: Prompt for k-g to avoid possibility of listing it in process lists.

**--session-timeout** = *MILLISECONDS*
: Specify the session timeout in milliseconds. Defaults to 20000 milliseconds (20 seconds) if not specified.

**--retransmission-timeout** = *MILLISECONDS*
: Specify the packet retransmission timeout in milliseconds. Defaults to 1000 milliseconds (1 second) if not specified. The retransmission timeout cannot be larger than the session timeout.

**-a** , **--authentication-type** = *AUTHENTICATION-TYPE*
: Specify the IPMI 1.5 authentication type to use. The currently available authentication types are NONE, STRAIGHT_PASSWORD_KEY, MD2, and MD5. Defaults to MD5 if not specified.

**-I** , **--cipher-suite-id** = *CIPHER-SUITE-ID*
: 
  Specify the IPMI 2.0 cipher suite ID to use. The Cipher Suite ID identifies a set of authentication, integrity, and confidentiality algorithms to use for IPMI 2.0 communication. The authentication algorithm identifies the algorithm to use for session setup, the integrity algorithm identifies the algorithm to use for session packet signatures, and the confidentiality algorithm identifies the algorithm to use for payload encryption. Defaults to cipher suite ID 3 if not specified. The following cipher suite ids are currently supported:
  
  0 - Authentication Algorithm = None; Integrity Algorithm = None; Confidentiality Algorithm = None
  
  1 - Authentication Algorithm = HMAC-SHA1; Integrity Algorithm = None; Confidentiality Algorithm = None
  
  2 - Authentication Algorithm = HMAC-SHA1; Integrity Algorithm = HMAC-SHA1-96; Confidentiality Algorithm = None
  
  3 - Authentication Algorithm = HMAC-SHA1; Integrity Algorithm = HMAC-SHA1-96; Confidentiality Algorithm = AES-CBC-128
  
  6 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = None; Confidentiality Algorithm = None
  
  7 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = HMAC-MD5-128; Confidentiality Algorithm = None
  
  8 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = HMAC-MD5-128; Confidentiality Algorithm = AES-CBC-128
  
  11 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = MD5-128; Confidentiality Algorithm = None
  
  12 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = MD5-128; Confidentiality Algorithm = AES-CBC-128

**-l** , **--privilege-level** = *PRIVILEGE-LEVEL*
: Specify the privilege level to be used. The currently available privilege levels are USER, OPERATOR, and ADMIN. Defaults to USER if not specified.

**--config-file** = *FILE*
: Specify an alternate configuration file.

**-W** , **--workaround-flags** = *WORKAROUNDS*
: Specify workarounds to vendor compliance issues. Multiple workarounds can be specified separated by commas. See WORKAROUNDS below for a list of available workarounds.

**--debug**
: Turn on debugging.

**-?** , **--help**
: Output a help list and exit.

**--usage**
: Output a usage message and exit.

**-V** , **--version**
: Output the program version and exit.

## Ipmi-raw Options

The following options are specific to **Ipmi-raw.**

**-f** , **--file** = *CMD-FILE*
: Specify a file to read command requests from.

## Hostranged Options

The following options manipulate hostranged output. See HOSTRANGED SUPPORT below for additional information on hostranges.

**-B** , **--buffer-output**
: Buffer hostranged output. For each node, buffer standard output until the node has completed its IPMI operation. When specifying this option, data may appear to output slower to the user since the the entire IPMI operation must complete before any data can be output. See HOSTRANGED SUPPORT below for additional information.

**-C** , **--consolidate-output**
: Consolidate hostranged output. The complete standard output from every node specified will be consolidated so that nodes with identical output are not output twice. A header will list those nodes with the consolidated output. When this option is specified, no output can be seen until the IPMI operations to all nodes has completed. If the user breaks out of the program early, all currently consolidated output will be dumped. See HOSTRANGED SUPPORT below for additional information.

**-F** , **--fanout**
: Specify multiple host fanout. A "sliding window" (or fanout) algorithm is used for parallel IPMI communication so that slower nodes or timed out nodes will not impede parallel communication. The maximum number of threads available at the same time is limited by the fanout. The default is 64.

**-E** , **--eliminate**
: Eliminate hosts determined as undetected by **ipmidetect.** This attempts to remove the common issue of hostranged execution timing out due to several nodes being removed from service in a large cluster. The **ipmidetectd** daemon must be running on the node executing the command.

**--always-prefix**
: Always prefix output, even if only one host is specified or communicating in-band. This option is primarily useful for scripting purposes. Option will be ignored if specified with the **-C** option.

## Hostranged Support

Multiple hosts can be input either as an explicit comma separated lists of hosts or a range of hostnames in the general form: prefix[n-m,l-k,...], where n < m and l < k, etc. The later form should not be confused with regular expression character classes (also denoted by []). For example, foo[19] does not represent foo1 or foo9, but rather represents a degenerate range: foo19.

This range syntax is meant only as a convenience on clusters with a prefixNN naming convention and specification of ranges should not be considered necessary -- the list foo1,foo9 could be specified as such, or by the range foo[1,9].

Some examples of range usage follow:

```
foo[01-05] instead of foo01,foo02,foo03,foo04,foo05
foo[7,9-10] instead of foo7,foo9,foo10
foo[0-3] instead of foo0,foo1,foo2,foo3
```

As a reminder to the reader, some shells will interpret brackets ([ and ]) for pattern matching. Depending on your shell, it may be necessary to enclose ranged lists within quotes.

By default, standard output from each node specified will be output with the hostname prepended to each line. Although this output is readable in many situations, it may be difficult to read in other situations. For example, output from multiple nodes may be mixed together. The **-B** and **-C** options can be used to change this default.

In-band IPMI Communication will be used when the host "localhost" is specified. This allows the user to add the localhost into the hostranged output.

## General Troubleshooting

Most often, IPMI over LAN problems involve a misconfiguration of the remote machine's BMC. Double check to make sure the following are configured properly in the remote machine's BMC: IP address, MAC address, subnet mask, username, user enablement, user privilege, password, LAN privilege, LAN enablement, and allowed authentication **type** (s). For IPMI 2.0 connections, double check to make sure the cipher suite **privilege** (s) and K_g key are configured properly. The *****[bmc-config](https://linux.die.net/man/8/bmc-config)** (8)*** tool can be used to check and/or change these configuration settings.

The following are common issues for given error messages:

"username invalid" - The username entered (or a NULL username if none was entered) is not available on the remote machine. It may also be possible the remote BMC's username configuration is incorrect.

"password invalid" - The password entered (or a NULL password if none was entered) is not correct. It may also be possible the password for the user is not correctly configured on the remote BMC.

"password verification timeout" - Password verification has timed out. A "password invalid" error (described above) or a generic "session timeout" (described below) occurred. During this point in the protocol it cannot be differentiated which occurred.

"k_g invalid" - The K_g key entered (or a NULL K_g key if none was entered) is not correct. It may also be possible the K_g key is not correctly configured on the remote BMC.

"privilege level insufficient" - An IPMI command requires a higher user privilege than the one authenticated with. Please try to authenticate with a higher privilege. This may require authenticating to a different user which has a higher maximum privilege.

"privilege level cannot be obtained for this user" - The privilege level you are attempting to authenticate with is higher than the maximum allowed for this user. Please try again with a lower privilege. It may also be possible the maximum privilege level allowed for a user is not configured properly on the remote BMC.

"authentication type unavailable for attempted privilege level" - The authentication type you wish to authenticate with is not available for this privilege level. Please try again with an alternate authentication type or alternate privilege level. It may also be possible the available authentication types you can authenticate with are not correctly configured on the remote BMC.

"cipher suite id unavailable" - The cipher suite id you wish to authenticate with is not available on the remote BMC. Please try again with an alternate cipher suite id. It may also be possible the available cipher suite ids are not correctly configured on the remote BMC.

"ipmi 2.0 unavailable" - IPMI 2.0 was not discovered on the remote machine. Please try to use IPMI 1.5 instead.

"connection timeout" - Initial IPMI communication failed. A number of potential errors are possible, including an invalid hostname specified, an IPMI IP address cannot be resolved, IPMI is not enabled on the remote server, the network connection is bad, etc. Please verify configuration and connectivity.

"session timeout" - The IPMI session has timed out. Please reconnect.

If IPMI over LAN continually times out, you may wish to increase the retransmission timeout. Some remote BMCs are considerably slower than others.

Please see WORKAROUNDS below to also if there are any vendor specific bugs that have been discovered and worked around.

## Workarounds

With so many different vendors implementing their own IPMI solutions, different vendors may implement their IPMI protocols incorrectly. The following lists the handful of compliance issues discovered and the workarounds currently supported.

When possible, workarounds have been implemented so they will be transparent to the user. However, some will require the user to specify a workaround be used via the -W option.

The hardware listed below may only indicate the hardware that a problem was discovered on. Newer versions of hardware may fix the problems indicated below. Similar machines from vendors may or may not exhibit the same problems.

Intel SR870BN4: BMCs would not respond to retransmissions of a Get Session Challenge Request if a previous Get Session Challenge response was lost. Resolved by sending retransmitted Get Session Challenge requests from a different source port. Automatically handled.

Tyan S2882 with m3289 BMC: After the IPMI session is brought up, packet responses return empty session IDs to the client. This will likely cause "session timeout" errors to occur. In order to work around this issue, the "idzero" workaround must be specified. The option will allow empty session IDs to be accepted by the client.

Dell PowerEdge 2850,SC1425: When Per-Message Authentication is disabled, packet responses contain non-null authentication data (when it should in fact be null). This will likely cause "session timeout" errors to occur. In order to work around this issue, the "unexpectedauth" workaround must be specified. The option will allow unexpected non-null authcodes to be checked as though they were expected. This compliance bug is confirmed to be fixed on newer firmware.

IBM eServer 325: The remote BMC will advertise that Per Message Authentication is disabled, but actually require it for the protocol. This will likely cause "session timeout" errors to occur. In order to work around this issue, the "forcepermsg" workaround must be specified. The option will force Per Message Authentication to be used no matter what is advertised by the remote BMC.

Supermicro H8QME with SIMSO daughter card: The remote BMC will advertise that Per Message Authentication is disabled, but actually require it for the protocol. Automatically handled.

Asus P5M2/P5MT-R/RS162-E4/RX4: The motherboard does not properly report username capabilities and/or K_g status. This will likely cause "username invalid" or "k_g invalid" errors to occur. In order to work around this issue, the "authcap" workaround must be specified.

Intel SR1520ML/X38ML: The motherboard does not properly report username capabilities and/or K_g status. This will likely cause "username invalid" or "k_g invalid" errors to occur. In order to work around this issue, the "authcap" workaround must be specified.

Sun ILOM 1.0/2.0: The session sequence numbers returned for IPMI 1.5 sessions are the wrong endian on some systems running ILOM 1.0/2.0. The incorrect endian depends on the service processor endianness. This will likely cause "session timeout" errors to occur. In order to work around this issue, the "endianseq" workaround must be specified.

Sun Fire 2200/4150/4450 with ELOM: The motherboard does not properly report username capabilities. This will likely cause "username invalid" errors to occur. In order to work around this issue, the "authcap" workaround must be specified.

Intel SE7520AF2 with Intel Server Management Module (Professional Edition): There are a number of Intel IPMI 2.0 authentication bugs. These problems may cause "username invalid", "password invalid", or "k_g invalid" errors to occur. They can be worked around by specifying the "intel20" workaround. The workarounds include padding of usernames, automatic acceptance of a RAKP 4 response integrity check when using the integrity algorithm MD5-128, and password truncation if the authentication algorithm is HMAC-MD5-128.

Supermicro H8QME with SIMSO daughter card: There are several Supermicro IPMI 2.0 bugs on early firmware revisions which can be worked around using the "supermicro20" workaround. These problems may cause "password invalid" errors to occur. These compliance bugs are confirmed to be fixed on newer firmware.

Sun Fire 4100/4200/4500 with ILOM: There are several Sun IPMI 2.0 bugs. These problems may cause "password invalid" or "bmc error" errors to occur. They can be worked around by specifying the "sun20" workaround. The workarounds include handling invalid lengthed hash keys, improperly hashed keys, and invalid cipher suite records.

Inventec 5441, Supermicro X8DTH: The privilege level sent during the Open Session stage of an IPMI 2.0 connection is used for hashing keys instead of the privilege level sent during the RAKP1 connection stage. This may cause "password invalid" or "bad rmcpplus status code" errors to occur. It can be worked around by specifying the "opensesspriv" workaround.

## Examples

**# ipmi-raw 0 6 01**

Execute command 0x01 with LUN 0x0 and NETFN 0x06 on the local machine.

**# ipmi-raw -h ahost -u myusername -p mypassword 0 6 01**

Execute command 0x01 with LUN 0x0 and NETFN 0x06 on a remote machine using IPMI over LAN.

**# ipmi-raw -h mycluster[0-127] -u myusername -p mypassword 0 6 01**

Execute command 0x01 with LUN 0x0 and NETFN 0x06 across a cluster using IPMI over LAN.

**# ipmi-raw**

Read LUN, NETFN, command and request data from standard input.

**# ipmi-raw -f command-file**

Read LUN/FN, command and request data from given file instead of standard input.

**# ipmi-raw < command-file**

Read LUN, NETFN, command and request data from file as standard input.

## Known Issues

On older operating systems, if you input your username, password, and other potentially security relevant information on the command line, this information may be discovered by other users when using tools like the *****[ps](https://linux.die.net/man/1/ps)** (1)*** command or looking in the /proc file system. It is generally more secure to input password information with options like the -P or -K options. Configuring security relevant information in the FreeIPMI configuration file would also be an appropriate way to hide this information.

In order to prevent brute force attacks, some BMCs will temporarily "lock up" after a number of remote authentication errors. You may need to wait awhile in order to this temporary "lock up" to pass before you may authenticate again.

## Reporting Bugs

Report bugs to <[freeipmi-users@gnu.org](mailto:freeipmi-users@gnu.org)> or <[freeipmi-devel@gnu.org](mailto:freeipmi-devel@gnu.org)>.

## Copyright

Copyright © 2005-2008 FreeIPMI Core Team

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## See Also

***[freeipmi.conf](https://linux.die.net/man/5/freeipmi.conf)** (5)* , ***[freeipmi](https://linux.die.net/man/7/freeipmi)** (7)* , ***[bmc-config](https://linux.die.net/man/8/bmc-config)** (8)* , ***[ipmi-oem](https://linux.die.net/man/8/ipmi-oem)** (8)*

[http://www.gnu.org/software/freeipmi/](http://www.gnu.org/software/freeipmi/)

## Referenced By

**[libfreeipmi](https://linux.die.net/man/3/libfreeipmi)** (3)
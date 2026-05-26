---
title: ssl_set_info_callback(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_set_info_callback"
---

# ssl_set_info_callback(3) - Linux man page

## Name

SSL_CTX_set_info_callback, SSL_CTX_get_info_callback, SSL_set_info_callback, SSL_get_info_callback - handle information callback for SSL connections

## Synopsis

```
#include <openssl/ssl.h>

void SSL_CTX_set_info_callback(SSL_CTX *ctx, void (*callback)());
void (*SSL_CTX_get_info_callback(const SSL_CTX *ctx))();

void SSL_set_info_callback(SSL *ssl, void (*callback)());
void (*SSL_get_info_callback(const SSL *ssl))();
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLZmdxYmFkdHBRREZRSENfUVVkTlpJWXp3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES9xEK6BFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1RUg2R1gyYXVvOUZCbWRNdHVadFZKNFg3ZWNkMHZaRzRnblFFMDRpb2c4bi1zRk9SNTN1ODQ1bkd5Wjh6bjltMTdOT2k3V3ZMSUpNUmZaTjRpVXhkWnd4YTdQN21yYTRUcGtfWnNWbFBqTFpOeEtleGpjMkEyaU9fNUwwTG5yMGhkbnZxYU1FTEdMbkRBMFRDdlBPdG9Kc1dUcTQ4cDdZWF9XbG5ZSml1cVUzdTdGUnp0cTRsQnNxWTk3T3VCWHJ3cmRNUm4ybVotR2NDdFBpM1ducUl1TVZZbVd0WE00RUtQZ1Bvc1NkX01jWl9TOU1CY0kxSFRma0NNLXRJcDBjYnc5TXRXVXJIMExxRER6VGNOYU1RUV9IeEo3QWlTbGI4eEZDN3ZYMlgzZnhnRk9FaXFIeGgyRWpmSzlhaWw1cURKLU5DX3JtSUQ0bnZBeUU0RDlxWWg1TTlWUURDMnd5RWluWko1REhrQjFIY21vVWlPZG9GVHNUT2FFLUlhVWVESUs2SHNQWFdqdjd4S2RDWjgyVU9XWVJpdkVtR3ZyY2cxc29HQzZMejNwRHVYUGhIQkt3cnhCZjhrSTZ1RG8wV21lelNBTmI1aGtVMHowOWdXMjlTQXVEbnRZTk12M2RBYUtBXzFTN1BfWFJVRGZPRlU4bW1ORUJKdnRVRkRqeGRJY3VKZnBON0drSFRud3FRRzFjOUJqSlNHa3FjOEVRYk9qalhKSm1QT3FuNENwZzdJX2tNTnRWY3FnRWdZN2JrSzZBeFQ5ZE1tdFJNYzZFcm1Nd3BfY0ppU3FsQjVrUXRfVjdkWW01ZGo4S0Jpa3VSSmt2S25TQ3ZqRzNCWnkwWjd3NUVxSkh2ZFFwQnVUSEhDRVNWXzhxZFVxTWh3bnFGYksxazR5ZzJQdV9LZWtTY1VmLVpDVFhWMHhuTnBZa0VSY0piN25xTkNMSl9FS1lWUGtHbktBUXhxTTd6dS1rR3BPdk1Zai0xV0lnM3JuSG5MYmJhQ1BadFRJZ1FNZXVBZ1BNYmg1ejZmeWNVVGpxMjNHeEEtbnNPNjJjeHlsR2FlWlpyQ2k4SVV6QnFJbEt2TjZVbnlleTN3NlNsQlprSV9zX3NNWkZUcDh4dTlCOFJmNy1ydXA0ZHpFclBmRU1lLWlqT2V1Sll2WlFRbW53a3kxc2pOQm9WNmlPMnN2dkpBeHI0MGhoUTh3blBFdVo0bWI3eGhCWUhTTXlzczl0dVFsdGdibUY5OTlITU9nblM0bkFqUTV3LXI3NDVNTFpab2p3dDlGYk5QYzg0Qy0yaW9MUS1sWkRyakZGcnVqWkZWYU9Cb2lHVkc4OXdDRU5iZnZRc3htbGlrOHV1c2x6RzJzcVJCOTFlcnJSTG9UWjR0dDM1SFpTSUtVQXBMdDd2SWJXaWVvMENyOFFPNkhrdFZCb1ZUcTdkb2lnMTdJYkpUbC1TREViR2g1UWJJTTN6S1ZSOFVCOThoMU5nSkZKMl8tek5uUnNud2M0WEcwTjZDN3ZpQ29xZmpIdmJYdy12OXFfS3BhS09XM1A3dDd5VWljcEJZa0pqSmVHMmxsakU0cG1CLW9QWUszX1c2TXpLdlJqSF91bGZfSENlM29mVHl3S1ZqMTlaZlZFX051WXcwM25fclVMSTVwbW5sLURialhhZjZZbkpzSjR5WmZXRG1lT3lzTXhZbkU5WlFTQldsNnBnb1g1NHI5cWdrNUh1QkFZS2ZmRVpsOEFCelJRR0xoWnFoajFzV285WlFISTloamRrUXVDZkRjQzh4Vlg3SnNaZ2REZmNCZjdjUDhZaDN6eVJBcW1PN213Z0F2YVFQMVZ5X2FDbDAzYTRvSHc3ekdhUjRSOGdOSWR4aE1VX2dPUGNncUNaM09vNTBYSm90ZUR6T2t1SlBURnF3YXdPRU9VaUJuUSZzYWk9QU1mbC1ZUWhtOGFMbmp1eHNvNzFzTmVwbkZ3ajdPd2FnMC16R0p5MHV3NUNDWDJEUXFpTUJ6SUdwYTRGcXJBdDcwU1Myak1GRW5ZaVJ5YUlHa0c4OE1OSTJVbXk3dERWbXlZM181MHJFcTlSTWJTRGQ1cUplVVB6eDZ5N2NXcWZIODVORmtqa2NQTDQ3c0dTLTZPWmlIUVV2RmF6U2pHUmx4Xzg2WFdpRjVySmZWZkUxUV8xWGZOaDZ3X2FVRlFZY1RVNkEyZnZhbHN0SXkxWU5ybFl3SG5mWDVFYVJxbndpSnZhdnJVNFhxal9LS2RvbERESVNreEpCMDVUSkl5Z1R3Sm91dmtnZzJPZ3RuTWRCMXdMcVJiYTl1UXJaRVRCRmxBUzhZRF80c1NFX3RIZnNDTjJuMU52S3VxbmFGQk9tQTlTMVRwV3ZldlZqa1BjaXZCTmJXaWlnNWpFUEluRWFLZDZ1SjhqbmJSUEZjRFJGUzEzcjkxWkFXQUxCUENNNS1aZGR2LXhuQllsJnNpZz1DZzBBcktKU3pCY1prRHI2cTY2Z0VBRSZjaWQ9Q0FRUzlBRUFCYXVnZlNObnFwQ1IxWTRLVlNOZW5LQW1xWncwcklYeFJ5Qlh5ZnRuN0lhZU1vTmRwWm5RSm94Z19uM2hFdjlFTlh4a2RpVEVzTWhsaExhbFQzX2dvZ3NvM3QzbnZoa0VVbWotemZrT2ZSemZYaF9XemtpZDB0cFhjQXNlNnRaNU1GSUxyVkhjakNaOFI2dUFCRi1PTk5wQUFoakFvWFhjblE3S2psMnRwOVZSNWdPdlVQM3Y0Y2VPTmhNc0pTZHpGOGRlS0lOMkRIVEtZM2dQb2ZMNHpGVHdhZk95Wkw2X3V2TlNNZTFOMEdycldmdjZZRDlOLS10SVFSNUFWMzItQ01YdjV6TTFrNWJ5N19HWHg3OHhFeTlTS29Weml6TjFieTcxbXU4cE5KZ3duYTI5VWlrUEZWajBsZU5pOHp0bWJsZXlHQUUSABoAIAEoADAEOAAaHgoaQ0tmZ3FiYWR0cFFERlFIQ19RVWROWklZencQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CC755wmkEaqf3N4GE998PtaTi-Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE8QFP0IuYibeifVlKqOAv3VAxZw85I8CzeSIqWLiPH7xQNOcVmyfKCfH0mxrvUHx2XIlsD7Xq6oVbuErAocYoIJ2cKZ6BB8jAZHWy1HX8NHR-ctu5r2HOwlvmR1x0pAbI2SvgNwCpRhGyEmJDei_dNpzdEPNdLPG4epTMeYz8nLig9UgBJ-esp1Z3XAW3IC8gN8LlwkWEsfTjFwyef25sAXPMgFpycuD-9IWbUVONp2pLZt6YjicXk10yFZ5mkaa0EQ7ThppPhdvG4bUsIRDCE4sreTIAbqGBDjrwXXIAmrY6Jbxuq3EhIdX18yo9nuoL0ouLwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY7sSptp22lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIo-aptp22lAMVAcL9BR01khjP8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE&num=1&cid=CAQS9AEABaugfSNnqpCR1Y4KVSNenKAmqZw0rIXxRyBXyftn7IaeMoNdpZnQJoxg_n3hEv9ENXxkdiTEsMhlhLalT3_gogso3t3nvhkEUmj-zfkOfRzfXh_Wzkid0tpXcAse6tZ5MFILrVHcjCZ8R6uABF-ONNpAAhjAoXXcnQ7Kjl2tp9VR5gOvUP3v4ceONhMsJSdzF8deKIN2DHTKY3gPofL4zFTwafOyZL6_uvNSMe1N0GrrWfv6YD9N--tIQR5AV32-CMXv5zM1k5by7_GXx78xEy9SKoVzizN1by71mu8pNJgwna29UikPFVj0leNi8ztmbleyGAE&sig=AOD64_3yPb9OfbCebtrTEYmRSQ4zq2mMyA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CC755wmkEaqf3N4GE998PtaTi-Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE8QFP0IuYibeifVlKqOAv3VAxZw85I8CzeSIqWLiPH7xQNOcVmyfKCfH0mxrvUHx2XIlsD7Xq6oVbuErAocYoIJ2cKZ6BB8jAZHWy1HX8NHR-ctu5r2HOwlvmR1x0pAbI2SvgNwCpRhGyEmJDei_dNpzdEPNdLPG4epTMeYz8nLig9UgBJ-esp1Z3XAW3IC8gN8LlwkWEsfTjFwyef25sAXPMgFpycuD-9IWbUVONp2pLZt6YjicXk10yFZ5mkaa0EQ7ThppPhdvG4bUsIRDCE4sreTIAbqGBDjrwXXIAmrY6Jbxuq3EhIdX18yo9nuoL0ouLwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY7sSptp22lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIo-aptp22lAMVAcL9BR01khjP8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE&num=1&cid=CAQS9AEABaugfSNnqpCR1Y4KVSNenKAmqZw0rIXxRyBXyftn7IaeMoNdpZnQJoxg_n3hEv9ENXxkdiTEsMhlhLalT3_gogso3t3nvhkEUmj-zfkOfRzfXh_Wzkid0tpXcAse6tZ5MFILrVHcjCZ8R6uABF-ONNpAAhjAoXXcnQ7Kjl2tp9VR5gOvUP3v4ceONhMsJSdzF8deKIN2DHTKY3gPofL4zFTwafOyZL6_uvNSMe1N0GrrWfv6YD9N--tIQR5AV32-CMXv5zM1k5by7_GXx78xEy9SKoVzizN1by71mu8pNJgwna29UikPFVj0leNi8ztmbleyGAE&sig=AOD64_3yPb9OfbCebtrTEYmRSQ4zq2mMyA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CC755wmkEaqf3N4GE998PtaTi-Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE8QFP0IuYibeifVlKqOAv3VAxZw85I8CzeSIqWLiPH7xQNOcVmyfKCfH0mxrvUHx2XIlsD7Xq6oVbuErAocYoIJ2cKZ6BB8jAZHWy1HX8NHR-ctu5r2HOwlvmR1x0pAbI2SvgNwCpRhGyEmJDei_dNpzdEPNdLPG4epTMeYz8nLig9UgBJ-esp1Z3XAW3IC8gN8LlwkWEsfTjFwyef25sAXPMgFpycuD-9IWbUVONp2pLZt6YjicXk10yFZ5mkaa0EQ7ThppPhdvG4bUsIRDCE4sreTIAbqGBDjrwXXIAmrY6Jbxuq3EhIdX18yo9nuoL0ouLwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY7sSptp22lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIo-aptp22lAMVAcL9BR01khjP8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE&num=1&cid=CAQS9AEABaugfSNnqpCR1Y4KVSNenKAmqZw0rIXxRyBXyftn7IaeMoNdpZnQJoxg_n3hEv9ENXxkdiTEsMhlhLalT3_gogso3t3nvhkEUmj-zfkOfRzfXh_Wzkid0tpXcAse6tZ5MFILrVHcjCZ8R6uABF-ONNpAAhjAoXXcnQ7Kjl2tp9VR5gOvUP3v4ceONhMsJSdzF8deKIN2DHTKY3gPofL4zFTwafOyZL6_uvNSMe1N0GrrWfv6YD9N--tIQR5AV32-CMXv5zM1k5by7_GXx78xEy9SKoVzizN1by71mu8pNJgwna29UikPFVj0leNi8ztmbleyGAE&sig=AOD64_3yPb9OfbCebtrTEYmRSQ4zq2mMyA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CC755wmkEaqf3N4GE998PtaTi-Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE8QFP0IuYibeifVlKqOAv3VAxZw85I8CzeSIqWLiPH7xQNOcVmyfKCfH0mxrvUHx2XIlsD7Xq6oVbuErAocYoIJ2cKZ6BB8jAZHWy1HX8NHR-ctu5r2HOwlvmR1x0pAbI2SvgNwCpRhGyEmJDei_dNpzdEPNdLPG4epTMeYz8nLig9UgBJ-esp1Z3XAW3IC8gN8LlwkWEsfTjFwyef25sAXPMgFpycuD-9IWbUVONp2pLZt6YjicXk10yFZ5mkaa0EQ7ThppPhdvG4bUsIRDCE4sreTIAbqGBDjrwXXIAmrY6Jbxuq3EhIdX18yo9nuoL0ouLwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY7sSptp22lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIo-aptp22lAMVAcL9BR01khjP8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE&num=1&cid=CAQS9AEABaugfSNnqpCR1Y4KVSNenKAmqZw0rIXxRyBXyftn7IaeMoNdpZnQJoxg_n3hEv9ENXxkdiTEsMhlhLalT3_gogso3t3nvhkEUmj-zfkOfRzfXh_Wzkid0tpXcAse6tZ5MFILrVHcjCZ8R6uABF-ONNpAAhjAoXXcnQ7Kjl2tp9VR5gOvUP3v4ceONhMsJSdzF8deKIN2DHTKY3gPofL4zFTwafOyZL6_uvNSMe1N0GrrWfv6YD9N--tIQR5AV32-CMXv5zM1k5by7_GXx78xEy9SKoVzizN1by71mu8pNJgwna29UikPFVj0leNi8ztmbleyGAE&sig=AOD64_3yPb9OfbCebtrTEYmRSQ4zq2mMyA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CC755wmkEaqf3N4GE998PtaTi-Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE8QFP0IuYibeifVlKqOAv3VAxZw85I8CzeSIqWLiPH7xQNOcVmyfKCfH0mxrvUHx2XIlsD7Xq6oVbuErAocYoIJ2cKZ6BB8jAZHWy1HX8NHR-ctu5r2HOwlvmR1x0pAbI2SvgNwCpRhGyEmJDei_dNpzdEPNdLPG4epTMeYz8nLig9UgBJ-esp1Z3XAW3IC8gN8LlwkWEsfTjFwyef25sAXPMgFpycuD-9IWbUVONp2pLZt6YjicXk10yFZ5mkaa0EQ7ThppPhdvG4bUsIRDCE4sreTIAbqGBDjrwXXIAmrY6Jbxuq3EhIdX18yo9nuoL0ouLwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY7sSptp22lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIo-aptp22lAMVAcL9BR01khjP8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE&num=1&cid=CAQS9AEABaugfSNnqpCR1Y4KVSNenKAmqZw0rIXxRyBXyftn7IaeMoNdpZnQJoxg_n3hEv9ENXxkdiTEsMhlhLalT3_gogso3t3nvhkEUmj-zfkOfRzfXh_Wzkid0tpXcAse6tZ5MFILrVHcjCZ8R6uABF-ONNpAAhjAoXXcnQ7Kjl2tp9VR5gOvUP3v4ceONhMsJSdzF8deKIN2DHTKY3gPofL4zFTwafOyZL6_uvNSMe1N0GrrWfv6YD9N--tIQR5AV32-CMXv5zM1k5by7_GXx78xEy9SKoVzizN1by71mu8pNJgwna29UikPFVj0leNi8ztmbleyGAE&sig=AOD64_3yPb9OfbCebtrTEYmRSQ4zq2mMyA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CC755wmkEaqf3N4GE998PtaTi-Aye4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAjowtDvkwoM-qAMByAPLBKoE8QFP0IuYibeifVlKqOAv3VAxZw85I8CzeSIqWLiPH7xQNOcVmyfKCfH0mxrvUHx2XIlsD7Xq6oVbuErAocYoIJ2cKZ6BB8jAZHWy1HX8NHR-ctu5r2HOwlvmR1x0pAbI2SvgNwCpRhGyEmJDei_dNpzdEPNdLPG4epTMeYz8nLig9UgBJ-esp1Z3XAW3IC8gN8LlwkWEsfTjFwyef25sAXPMgFpycuD-9IWbUVONp2pLZt6YjicXk10yFZ5mkaa0EQ7ThppPhdvG4bUsIRDCE4sreTIAbqGBDjrwXXIAmrY6Jbxuq3EhIdX18yo9nuoL0ouLwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY7sSptp22lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIo-aptp22lAMVAcL9BR01khjP8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE&num=1&cid=CAQS9AEABaugfSNnqpCR1Y4KVSNenKAmqZw0rIXxRyBXyftn7IaeMoNdpZnQJoxg_n3hEv9ENXxkdiTEsMhlhLalT3_gogso3t3nvhkEUmj-zfkOfRzfXh_Wzkid0tpXcAse6tZ5MFILrVHcjCZ8R6uABF-ONNpAAhjAoXXcnQ7Kjl2tp9VR5gOvUP3v4ceONhMsJSdzF8deKIN2DHTKY3gPofL4zFTwafOyZL6_uvNSMe1N0GrrWfv6YD9N--tIQR5AV32-CMXv5zM1k5by7_GXx78xEy9SKoVzizN1by71mu8pNJgwna29UikPFVj0leNi8ztmbleyGAE&sig=AOD64_3yPb9OfbCebtrTEYmRSQ4zq2mMyA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIp-Cptp22lAMVAcL9BR01khjPEAEYASAAEgIJt_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXgRr_-_dczsjOZItbWfvFeDJlKWpzOPON6kNzouTJFnUxPI2_9t1fOTNejTTFPnxfLs981_KWwrOoOlNpyJev8XuOpRrNsodtCtnsdHPdsBJzTNQim798qARgZVfbWhffsMx38FVKJ6maLE0QFDCsFeIJJqikpqXWfUBtUx_76Apa1uMt2XfBv9n9_aCEMZZlKflBC9XFB17yGlyYTvBikiZ5G1JnQPpMtPoEpvryofEtWYCVoKjIGdaqGAP41McClXmIK1G-WUUHnNhkGdv0W3nn8DmSaxbaAs1QQbd9N8zsG_ZFywLmiHOu0msC8SxRIqUYt_sDLqrhuutBqBnJXa6SYYX2KzjOlMW_1cFcbirXTdiXRxzFhncENSvIGryMOUhAGe51WAWZZbsyXNEGHGXydTrzZiK_m4gmZAHzOH0HqR60YpZfExQClOBlefXw8I4mcrMSBpPIkQSOzl1qc3oMAyCU2tnpMbfiBZ6Btztm3NCpnD8OT7YNOFsBS6X2TPvCYzwHzUPzkI6HOtMaus_DjxEwDcdD_VkLEHVY79atQw4uPARLSU0uihTqIGqWdS2KhIUN5T0mpvuCW-P40B92xmgXgzcPAokmtnYol6QP6XPVVqPES0V0txyIiPHcaF9NQZyU7dIlMGFRFrn3mDfXlD5ca0z-89zWpWFTtq-f6LLL2EsV4c_ilb2gRVNOFoUqR--RfVs-xaFZhdgBBYYegk1zD-KRbTN_9OlvrrvvwzIrbqUbXWq1mGcb1JGBTMRw5hCE7zzgOPOmtNEuClr_z1WuN4S9fjHE94dDbCp5J-YtzUid4k3IvfXKa-M44lWBjrFdll0nlF_CQgJTEYZvZbPfxLMpxJWj1JR-4lM9ZpzdMRGTLrFLYouGERljd45r5BviRM4QNdaYnRaLq4iCme8la4kw07-LpfgdHOmhNfvWEBPqN0OlgRv6OjkeK6xXLzeHlv5gz26IPe4-Vgs3aiO-_cppf3O34XWxcIuyYwBw2KjAVv0fGxU_v8AQkoQNQqIwl1Yd2qL1_DNydg7WsuFLHn1-nA0l7ZO1KVXbtUdDfKaNGoWcHxYRj5pB4XErxhETgOP2SElVaE_ASzt00-ylbcYWU9sL-QpV9OBaD79ToIKSsifya1w8jsocJL-j5IGLEZJlRE_yqgLEiNiljt0AIfXYiWEqxjX_sqsSwdiJNwO8h7KYjFYaBnBv3Xjh_fEIhZljUxM3iHshbPBsFl8hL6rBmRw6PW3eK5uQRXSSSzCZVyfJ1afpg2XeJ4CMaTT7UTST-i0m0oktcnWrceXequp6amAKGDYrUvB5Vd0_3KPhxmrjCEzbrvN4p7djqXtYtplte3U9YU2QVrdnTM1CKPClRtSP3rqX3Puy6SQKIe4SQsrBykn2--y1_LKL7FRko4ixh-wQGq_3mzESpRY4llmfD7H_ojkLHJQvAYzcxdtFvk9DLujcX71vH7T-Uk5gxQfr45vb-TqL31AfRfYWNpAx_4I9xfpukvq-KJrKOIG7_mMqSlQ6BNt5qiOpyvOBD65J7m19lo6xrYa-Go7jk0nNt4NTEoezwmDLgRNOD5mbz4ODLBbcWof4UJ6vWaLL8HDcJLJEqcgD5bnOwsZH50lPT_-SxpSC7lWdBg5xxr5hM_JMlBKrkCT4mUN46ByoVsqyAb-befoXcD0uzR7yGaMs8Jx0HtrhGS_60iSU2pYdlDfVGaDgFOm854oGr_8Hf9Iu7Vf_8VUEsWvgcP7eha1czvfU_luIF0vRModwTCfCVQmkBFShCfYyDhV5uHU-_Or4vmmB6URyqn7cZrfPvsoRIULC7dHxObf_-_ogfwkI5EMIhmzTvepc3DLqDqxUv7FuHxDZGHz3uTOKDZ06q5PAljjqzxDRN8JQM9Ev0GChQxD4W4y2i7-MOPO6BwedTsyOd2pgD6PcJbHRy0vnS32Q1wF1gcGAoJ9PX7UQQ39duHE9sw2_x7RAyKlhuOzj87H3IRbV_XnhbbYIwig6PxTD0lcrtWaNhgp2F9r1gFPSkTnIrZH8wtsUF3fsagP24D0jdFl3Yqw_gQGUCyuRgs3lnY-OPEzoA0-fRYMHNCgLaKG9MNG9JU4_IyissycQFZhpJrMRnzsUjFQzAXfOCHr5gXSrusv8-oN59r4GkFKkMedEx8t0EKLcTQaaLxQzPNYArLkGMbgCIi41Y6jpQpfWpTEOsQA1YoAstpy5wuT93pa6_b7JSFYSeDG96_EQWN6PTg6dQtXbM8AgUxzEiZSGqPQoBHf8tHy5NqdOriZRJ7KS81IxuWo-s7J7V7XKQzIbBK3t50mDRLgVSuVEPdp8QGkJFVMubWK_jDtoT238zbKltwF-e87pgk9AU73pH_N8omhZKpAsAC4VSdkqIXKn5Rg49gBMqDIXfij2DYk2fjSg9uNjPO5GGw1GcfdD7uYYxRiQAskFBV7I0y4pocLyw_9U2piRScw2RBO1ccGzUJmT4gI61UN_AqZ4lm0_SvoB3VSCMLACwJpCnwt5oYnYDlw&opi=122715837)

*SSL_CTX_set_info_callback()* sets the **callback** function, that can be used to obtain state information for SSL objects created from **ctx** during connection setup and use. The setting for **ctx** is overridden from the setting for a specific SSL object, if specified. When **callback** is NULL , not callback function is used.

*SSL_set_info_callback()* sets the **callback** function, that can be used to obtain state information for **ssl** during connection setup and use. When **callback** is NULL , the callback setting currently valid for **ctx** is used.

*SSL_CTX_get_info_callback()* returns a pointer to the currently set information callback function for **ctx** .

*SSL_get_info_callback()* returns a pointer to the currently set information callback function for **ssl** .

## Notes

When setting up a connection and during use, it is possible to obtain state information from the SSL/TLS engine. When set, an information callback function is called whenever the state changes, an alert appears, or an error occurs.

The callback function is called as **callback( SSL *ssl, int where, int ret)** . The **where** argument specifies information about where (in which context) the callback function was called. If **ret** is 0, an error condition occurred. If an alert is handled, SSL_CB_ALERT is set and **ret** specifies the alert information.

**where** is a bitmask made up of the following bits:

SSL_CB_LOOP
: Callback has been called to indicate state change inside a loop.

SSL_CB_EXIT
: Callback has been called to indicate error exit of a handshake function. (May be soft error with retry option for non-blocking setups.)

SSL_CB_READ
: Callback has been called during read operation.

SSL_CB_WRITE
: Callback has been called during write operation.

SSL_CB_ALERT
: Callback has been called due to an alert being sent or received.

SSL_CB_READ_ALERT (SSL_CB_ALERT|SSL_CB_READ)
SSL_CB_WRITE_ALERT (SSL_CB_ALERT|SSL_CB_WRITE)
SSL_CB_ACCEPT_LOOP (SSL_ST_ACCEPT|SSL_CB_LOOP)
SSL_CB_ACCEPT_EXIT (SSL_ST_ACCEPT|SSL_CB_EXIT)
SSL_CB_CONNECT_LOOP (SSL_ST_CONNECT|SSL_CB_LOOP)
SSL_CB_CONNECT_EXIT (SSL_ST_CONNECT|SSL_CB_EXIT)
SSL_CB_HANDSHAKE_START
: Callback has been called because a new handshake is started.

SSL_CB_HANDSHAKE_DONE 0x20
: Callback has been called because a handshake is finished.

The current state information can be obtained using the **[ssl_state_string](https://linux.die.net/man/3/ssl_state_string)** (3) family of functions.

The **ret** information can be evaluated using the **[ssl_alert_type_string](https://linux.die.net/man/3/ssl_alert_type_string)** (3) family of functions.

## Return Values

*SSL_set_info_callback()* does not provide diagnostic information.

*SSL_get_info_callback()* returns the current setting.

## Examples

The following example callback function prints state strings, information about alerts being handled and error messages to the **bio_err** BIO .

```
void apps_ssl_info_callback(SSL *s, int where, int ret)
       {
       const char *str;
       int w;

       w=where& ~SSL_ST_MASK;

       if (w & SSL_ST_CONNECT) str="SSL_connect";
       else if (w & SSL_ST_ACCEPT) str="SSL_accept";
       else str="undefined";

       if (where & SSL_CB_LOOP)
               {
               BIO_printf(bio_err,"%s:%s\n",str, SSL_state_string_long (s));
               }
       else if (where & SSL_CB_ALERT)
               {
               str=(where & SSL_CB_READ)?"read":"write";
               BIO_printf(bio_err,"SSL3 alert %s:%s:%s\n",
                       str,
                       SSL_alert_type_string_long(ret),
                       SSL_alert_desc_string_long(ret));
               }
       else if (where & SSL_CB_EXIT)
               {
               if (ret == 0)
                       BIO_printf(bio_err,"%s:failed in %s\n",
                               str, SSL_state_string_long (s));
               else if (ret < 0)
                       {
                       BIO_printf(bio_err,"%s:error in %s\n",
                               str, SSL_state_string_long (s));
                       }
               }
       }
```

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_state_string](https://linux.die.net/man/3/ssl_state_string)** (3), **[ssl_alert_type_string](https://linux.die.net/man/3/ssl_alert_type_string)** (3)
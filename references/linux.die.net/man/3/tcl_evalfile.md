---
title: "tcl_evalfile(3): execute Tcl scripts - Linux man page"
source: "https://linux.die.net/man/3/tcl_evalfile"
---

# tcl_evalfile(3) - Linux man page

## Name

Tcl_EvalObjEx, Tcl_EvalFile, Tcl_EvalObjv, Tcl_Eval, Tcl_EvalEx, Tcl_GlobalEval, Tcl_GlobalEvalObj, Tcl_VarEval, Tcl_VarEvalVA - execute Tcl scripts

## Synopsis

```
#include <tcl.h>

 int
 Tcl_EvalObjEx ( interp, objPtr, flags )

int
 Tcl_EvalFile ( interp, fileName )

int
 Tcl_EvalObjv ( interp, objc, objv, flags )

int
 Tcl_Eval ( interp, script )

int
 Tcl_EvalEx ( interp, script, numBytes, flags )

int
 Tcl_GlobalEval ( interp, script )

int
 Tcl_GlobalEvalObj ( interp, objPtr )

int
 Tcl_VarEval ( interp, part, part, ...   (char *) NULL )

int
 Tcl_VarEvalVA ( interp, argList )
```

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNT0wzYWkxdHBRREZTa0k3d0lkN2xraEpnGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAESjhEK_xBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0MkVyUy1EbFBtZGd3cnRkX3ZGSFBSUFJZSGg3dXNXTnBWbEU2Q2NaOUhBd2ZLQ0s3V3E0b0g4Rks3bDNGaFRUREZsdjQ2WmdEb3pXZGxlc0pINzgweVFNcFhDVEV1TmJSZ20zdzRORXBWTjFBX0E3Mm9tNFpfUFVabF9EQUpXb2RucldGWWxBSnpLaFJXZkpueTN1c2U5TUN5amVKRVVOVjh0azJFREFJUFFqOEs5Sm03ajZ3cnUwU3hlTUZoVUVzN29ZcFNYUlNxWUY4UW55djkxWVE3clNvVlRneEpPQUxJVGdhSjhoaXM4dk55SGtuY0NDYVZISVRidDhZaU8wU0dkNGRBUEdCU3Y4dV9iZ0VKYmQ5dnVCSGVBUHFGLWRUN0I4d29rdDF0TGJaWGFXeGdDQ1J2TDhSeWg3ZXItSk9hVzZyNWVqR3RpazdDM2J3TUktblNpclNTOVdTYUt0NUFPTXE4aEtOY19JRHFna3R4ekNUTGVKOXNwaGhNMTlXNVhzdnl0QUtXV1RoaGlyZk9KSUViTVRoWll4cXZUSmhrZnhzODd3bjBfU3l3dnRWS25rcW5YbFoxSUJpUXZKUW5zdEYwcTFTRkQtNWUxUC1WdXZwUVdkYWVjQTRMTC1HMWdXSnBuc3Q3U1c4MFZGM3JmS1BDWm1fd3FpSVR0UURBSnVBZFR3cUVuM0l6bXdJNWJ0alpqN1hRZlQtV0RySWJOanpTUHhpcHNoV01QV3VMRjEwRGZvNnd5UE5ndnNaNXRxTGk2XzVENTdVVl92OHN1bzNzOTZobVk5bzZza2ZtNGZtaU1FYXY1bGxFMW92VzIteWVlUEU0WnVZOEZSMmtudjBSS2JYLXJ2aVpFcFVZYmpmNVpzQlVNdW9uVnRJNm9aVldoM3QtYmJGS3BQbW9QX2VEQnAxc19QTUF2MnpVcUtuUzlHMVZmMVduUHEyTHBXSjE0eTBMRGhPcWVGRXYwNHdwRkl4SzZYc0VxaUt5bWVMU0h4a3BtY1FSMW9BWlJ6aXNxUzFfZC1TS3BhOTRsQUZxZnd6T2FKYzRYNFR5OUVLbzRYSnFTV2ctNjJ2dVppbnJ2MWxoYjRSTm1XRjRmeVVxZU1ULWNTY3pNR0VZZFIwYlNUVWhxS21XZWZzUmJqQ0EzTERVZ1pma2VIMjJYUFFZTUlMMTdFZFlQaVFiNGFyc3djc2Y0eHI0cXJkeFlSV2VEaUtkcDZjVUdmeVhvcGh4T1hBbWx4YzBJZ0tfelFQMGp4NFFXb0x2UURhdDk0dXExZFAtN2hOTnFKRDJkd0F3eU5JcDNDWEp2dDlWb09oZUV1TDNLZ3ZpTi1GUTdfNldCblR3WjF2dVp5QkMzN1ByYXdDQ3hHTVBMRUV2cmhXNzltMkR3am9EV2g1bUl2RzRKbVU5NTNmUVoxWHNiVVNvb1NnSG85QjV0VC1tZ2liN19zamtXMDZseS1DSG5VMk9BME5MZWw0WXlPdFl0dFZyLXU3YmlDdXVpTlBzcTM0Z2xNREFDUDJxZFVFZExPNWVCakdieTMxSnpSaHE1ZllaZDJsV1BXUEpHS2s0MkdEbDVqLVRMQlF4S21OeHI4ZS0tdVV5WTEyVGFHTnVSMktvdmF4MHdnVzV0V0VvNENidUpJU3dwQmtpMXowWmtmX195N1ZwdXlwUTNwWEgyb1BzM2JhT3RVZTljSEhGLW1XMGY2OGtHSHdaQmxkMm8yMHdFTU5mbHAwN0hZWTU5TjhGSHNtTnBOLUN1aDJKTnh6c2NMQ2EwMHBwNlI4OHZmSkRXbl9WWnNLV3IzZDN2ODdQV0swUTdWRnY3dmZvR3pTTi1jU1JkdlJQdFUyUVdyOHpvS3hiTXFFREdPTFprUjl3cm9vQVlJZWQ0clNYTWtsWXUzVSZzYWk9QU1mbC1ZUnpXdWF1Q09kX3ZHblIzXzZaWWxzeGhqdkk3R0pGLUltRUNBWGY5NUl6d0NFNzZQVHY0eldwdmZ2UXpQNTE4RWUzUGtZSm83WEhXZ1dsWktUXzRmanRObEVEbkxIZ0NSclJOZjU5cUU0ZlFZYXl1akV0OGxNNWhKeEhyQ1h0YXp1ZXF1RnAzR1R4WVNFQ28tNVRsR0dFRVhOZTYxbTRGdk1MV1BGZ0poaE52Z3phWFFnNHo1MUMwX09hUmJRRmROVGMxY2F3VkFHWUtjM2FseE5jMzJlcTNBNXZLSldmZWdsbTcxME1YZzdKRGl1eE93eWhCMzk1TDItUjJJVDhpVWZfSkhmMlRGNTl1X3JpZGdrN1NoaE1id201eTNhNmw3VUdZamdmMjRQdV9qdHc3cnA4OUw0UTZwbkpuVExKdmhmX3B4YldFNzdVY3I4eVl6dG1ReG03QkRjJnNpZz1DZzBBcktKU3pDVVZDWXIyeF9YYkVBRSZjaWQ9Q0FRUzBnRUFCYXVnZllQV3JhVHNLZktNX0RJcXY0dVl3S1paM0ZJVTlyMXkxY2dvbEg3RnlUbTdidlkxY21lRUVFTkNGdUxDTzBLdzlEajd1UmFkNFhFSVA2YXB3LXVZYmJfX1BKRDBwR1VPRHRmd2hrTlViQ1lBTWtxTlBGOXBJX1gwWWlrRE1PekxNanREcWwtODRVTldya1F4R1o2WGVpdVdGbF8tNUlrRjlhR1BsaGJoUU9PTlhDS0NHYTFwdEliNEU3N2VuZ3dwdTNKdHZqbEJ5b3hLTlRnTi02Q1pLc1dFRGNXM095amtnSjRWYlhMYVItb3pyeWJxb0E3QXM5bHVnd0lRN0xyTWhuR2NTaDd6UkQyY2Jyd2w3T0VZQVESABoAIAEoADAEOAAaHgoaQ01PTDNhaTF0cFFERlNrSTd3SWQ3bGtoSmcQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkNzN0IIEasPjM6mQvMcP7rOFsQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgT2AU_QNVNuc4S1t9dEJK84In8G3HXvPOMYPtqULaRV0KZCor-hgq7m53k_rLb10TRsX2zdwBCxOhh7sLz2UseTymhywCREXrsimYePahoShD-G8VRAUVzyyDNBTyKKt1e5D0wYrSkmY1Mcxm6qOug2Z84u2k0VdBVJJ0l7ddsTYtnQa5uUa-jwMkcqu_opYdIGV1fTw1SWYuquGUNAv6NRIgHH9N1i3JuAP0g7k8yzX9r39rHQpx0CGMkqV-aQ46F4jcr2c8aV7kWwHukA-YdxgpPqZeV5Kwz9ettyGo3dX8-Z5Q0tobmLpNi4-tfPWKk2FcYOlfrDvsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WILv3Ki1tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCNWS3ai1tpQDFSkI7wId7lkhJvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE&num=1&cid=CAQS0gEABaugfYPWraTsKfKM_DIqv4uYwKZZ3FIU9r1y1cgolH7FyTm7bvY1cmeEEENCFuLCO0Kw9Dj7uRad4XEIP6apw-uYbb__PJD0pGUODtfwhkNUbCYAMkqNPF9pI_X0YikDMOzLMjtDql-84UNWrkQxGZ6XeiuWFl_-5IkF9aGPlhbhQOONXCKCGa1ptIb4E77engwpu3JtvjlByoxKNTgN-6CZKsWEDcW3OyjkgJ4VbXLaR-ozrybqoA7As9lugwIQ7LrMhnGcSh7zRD2cbrwl7OEYAQ&sig=AOD64_1GHBwKydDZJsDTm_pUwQln8Q1rEw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkNzN0IIEasPjM6mQvMcP7rOFsQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgT2AU_QNVNuc4S1t9dEJK84In8G3HXvPOMYPtqULaRV0KZCor-hgq7m53k_rLb10TRsX2zdwBCxOhh7sLz2UseTymhywCREXrsimYePahoShD-G8VRAUVzyyDNBTyKKt1e5D0wYrSkmY1Mcxm6qOug2Z84u2k0VdBVJJ0l7ddsTYtnQa5uUa-jwMkcqu_opYdIGV1fTw1SWYuquGUNAv6NRIgHH9N1i3JuAP0g7k8yzX9r39rHQpx0CGMkqV-aQ46F4jcr2c8aV7kWwHukA-YdxgpPqZeV5Kwz9ettyGo3dX8-Z5Q0tobmLpNi4-tfPWKk2FcYOlfrDvsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WILv3Ki1tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCNWS3ai1tpQDFSkI7wId7lkhJvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE&num=1&cid=CAQS0gEABaugfYPWraTsKfKM_DIqv4uYwKZZ3FIU9r1y1cgolH7FyTm7bvY1cmeEEENCFuLCO0Kw9Dj7uRad4XEIP6apw-uYbb__PJD0pGUODtfwhkNUbCYAMkqNPF9pI_X0YikDMOzLMjtDql-84UNWrkQxGZ6XeiuWFl_-5IkF9aGPlhbhQOONXCKCGa1ptIb4E77engwpu3JtvjlByoxKNTgN-6CZKsWEDcW3OyjkgJ4VbXLaR-ozrybqoA7As9lugwIQ7LrMhnGcSh7zRD2cbrwl7OEYAQ&sig=AOD64_1GHBwKydDZJsDTm_pUwQln8Q1rEw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkNzN0IIEasPjM6mQvMcP7rOFsQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgT2AU_QNVNuc4S1t9dEJK84In8G3HXvPOMYPtqULaRV0KZCor-hgq7m53k_rLb10TRsX2zdwBCxOhh7sLz2UseTymhywCREXrsimYePahoShD-G8VRAUVzyyDNBTyKKt1e5D0wYrSkmY1Mcxm6qOug2Z84u2k0VdBVJJ0l7ddsTYtnQa5uUa-jwMkcqu_opYdIGV1fTw1SWYuquGUNAv6NRIgHH9N1i3JuAP0g7k8yzX9r39rHQpx0CGMkqV-aQ46F4jcr2c8aV7kWwHukA-YdxgpPqZeV5Kwz9ettyGo3dX8-Z5Q0tobmLpNi4-tfPWKk2FcYOlfrDvsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WILv3Ki1tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCNWS3ai1tpQDFSkI7wId7lkhJvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE&num=1&cid=CAQS0gEABaugfYPWraTsKfKM_DIqv4uYwKZZ3FIU9r1y1cgolH7FyTm7bvY1cmeEEENCFuLCO0Kw9Dj7uRad4XEIP6apw-uYbb__PJD0pGUODtfwhkNUbCYAMkqNPF9pI_X0YikDMOzLMjtDql-84UNWrkQxGZ6XeiuWFl_-5IkF9aGPlhbhQOONXCKCGa1ptIb4E77engwpu3JtvjlByoxKNTgN-6CZKsWEDcW3OyjkgJ4VbXLaR-ozrybqoA7As9lugwIQ7LrMhnGcSh7zRD2cbrwl7OEYAQ&sig=AOD64_1GHBwKydDZJsDTm_pUwQln8Q1rEw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkNzN0IIEasPjM6mQvMcP7rOFsQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgT2AU_QNVNuc4S1t9dEJK84In8G3HXvPOMYPtqULaRV0KZCor-hgq7m53k_rLb10TRsX2zdwBCxOhh7sLz2UseTymhywCREXrsimYePahoShD-G8VRAUVzyyDNBTyKKt1e5D0wYrSkmY1Mcxm6qOug2Z84u2k0VdBVJJ0l7ddsTYtnQa5uUa-jwMkcqu_opYdIGV1fTw1SWYuquGUNAv6NRIgHH9N1i3JuAP0g7k8yzX9r39rHQpx0CGMkqV-aQ46F4jcr2c8aV7kWwHukA-YdxgpPqZeV5Kwz9ettyGo3dX8-Z5Q0tobmLpNi4-tfPWKk2FcYOlfrDvsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WILv3Ki1tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCNWS3ai1tpQDFSkI7wId7lkhJvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE&num=1&cid=CAQS0gEABaugfYPWraTsKfKM_DIqv4uYwKZZ3FIU9r1y1cgolH7FyTm7bvY1cmeEEENCFuLCO0Kw9Dj7uRad4XEIP6apw-uYbb__PJD0pGUODtfwhkNUbCYAMkqNPF9pI_X0YikDMOzLMjtDql-84UNWrkQxGZ6XeiuWFl_-5IkF9aGPlhbhQOONXCKCGa1ptIb4E77engwpu3JtvjlByoxKNTgN-6CZKsWEDcW3OyjkgJ4VbXLaR-ozrybqoA7As9lugwIQ7LrMhnGcSh7zRD2cbrwl7OEYAQ&sig=AOD64_1GHBwKydDZJsDTm_pUwQln8Q1rEw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkNzN0IIEasPjM6mQvMcP7rOFsQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgT2AU_QNVNuc4S1t9dEJK84In8G3HXvPOMYPtqULaRV0KZCor-hgq7m53k_rLb10TRsX2zdwBCxOhh7sLz2UseTymhywCREXrsimYePahoShD-G8VRAUVzyyDNBTyKKt1e5D0wYrSkmY1Mcxm6qOug2Z84u2k0VdBVJJ0l7ddsTYtnQa5uUa-jwMkcqu_opYdIGV1fTw1SWYuquGUNAv6NRIgHH9N1i3JuAP0g7k8yzX9r39rHQpx0CGMkqV-aQ46F4jcr2c8aV7kWwHukA-YdxgpPqZeV5Kwz9ettyGo3dX8-Z5Q0tobmLpNi4-tfPWKk2FcYOlfrDvsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WILv3Ki1tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCNWS3ai1tpQDFSkI7wId7lkhJvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE&num=1&cid=CAQS0gEABaugfYPWraTsKfKM_DIqv4uYwKZZ3FIU9r1y1cgolH7FyTm7bvY1cmeEEENCFuLCO0Kw9Dj7uRad4XEIP6apw-uYbb__PJD0pGUODtfwhkNUbCYAMkqNPF9pI_X0YikDMOzLMjtDql-84UNWrkQxGZ6XeiuWFl_-5IkF9aGPlhbhQOONXCKCGa1ptIb4E77engwpu3JtvjlByoxKNTgN-6CZKsWEDcW3OyjkgJ4VbXLaR-ozrybqoA7As9lugwIQ7LrMhnGcSh7zRD2cbrwl7OEYAQ&sig=AOD64_1GHBwKydDZJsDTm_pUwQln8Q1rEw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CkNzN0IIEasPjM6mQvMcP7rOFsQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCRrNMlEPDgz6oAwHIA8sEqgT2AU_QNVNuc4S1t9dEJK84In8G3HXvPOMYPtqULaRV0KZCor-hgq7m53k_rLb10TRsX2zdwBCxOhh7sLz2UseTymhywCREXrsimYePahoShD-G8VRAUVzyyDNBTyKKt1e5D0wYrSkmY1Mcxm6qOug2Z84u2k0VdBVJJ0l7ddsTYtnQa5uUa-jwMkcqu_opYdIGV1fTw1SWYuquGUNAv6NRIgHH9N1i3JuAP0g7k8yzX9r39rHQpx0CGMkqV-aQ46F4jcr2c8aV7kWwHukA-YdxgpPqZeV5Kwz9ettyGo3dX8-Z5Q0tobmLpNi4-tfPWKk2FcYOlfrDvsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WILv3Ki1tpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCNWS3ai1tpQDFSkI7wId7lkhJvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE&num=1&cid=CAQS0gEABaugfYPWraTsKfKM_DIqv4uYwKZZ3FIU9r1y1cgolH7FyTm7bvY1cmeEEENCFuLCO0Kw9Dj7uRad4XEIP6apw-uYbb__PJD0pGUODtfwhkNUbCYAMkqNPF9pI_X0YikDMOzLMjtDql-84UNWrkQxGZ6XeiuWFl_-5IkF9aGPlhbhQOONXCKCGa1ptIb4E77engwpu3JtvjlByoxKNTgN-6CZKsWEDcW3OyjkgJ4VbXLaR-ozrybqoA7As9lugwIQ7LrMhnGcSh7zRD2cbrwl7OEYAQ&sig=AOD64_1GHBwKydDZJsDTm_pUwQln8Q1rEw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIw4vdqLW2lAMVKQjvAh3uWSEmEAEYASAAEgJme_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXw85uR_viovZNd5UqeBJXNy_9ydEfjlYRGjXZTdSpi53_XOJQG4gmr_V76RMeu9DEzcfY4jLEmqW3acuWtfMZG1vyKyKtyFMIQC8emrXcolkUqfrLcrgIFCd_n0ury2Zo051DVyeul1zzPFnMThqab2cdgyNxPfGk_4D7lwlAPwyrNJAHpbXQEHljLz4mPyYDmHRwvCcmgQJJrG8RqJdca3Mec3r66zmiPm8HAW8s0NUxG_eQ7c1HsCxtaj0RH65yQ3Yub3yk4CIj5TPev7VTVLa5L8PXwyxkzO2ETVCwaiOJEqzKV9hiVWDcjQYTDCsKUBkgwhUqOTD3cgpABwXuXD_sa6CyyDWa2qlyrvtQ0upvQC45QqPQCAdaN-ojrBead3M5qDR8_uCljlPBp6oucFgrcoCGoEdYXhIrL11Bckq45nLQPFktnQU8GFeRIwdx4xA1fFked5aLShIcFiOvuYv2N2znglMKx-uaJzkOtpOOZ-KvCt9Dg2YKPlrlluoz3TLOo51jjy5d4L-DN4vxJ6fWXBBQvrmYdf4-oEG7lV6CMB9lAsQk3aYeMMH2j-_6a93stuBW8-tVVmikPsylOtfg43j1837LwjNL4DHtWrUDW28E0UFQYADJhCOZdJdmGZyTVtbmmSYmJtBs9PY8Kmk6D3AeohAH6qANRUCVsiQ0rT8b6Z8jAQI6ouddlXgulKLNZSrIEzt1xcWay-e9oOAXCiymgTraMddguwiO3GMYgdUTTu1N_biSmbSGl6WeO7bLahKaOV1BJj6q8_xWsMqEB4BoSzmir3OiPkvPO_WtvyvL8-LhPitxUS3UEhq2swCLDGfs-XsamqJYoTZfgZJS4y-Wm--UkI1so5sVBDKi2g8ycdg1uSr_cykrsTQjWHoGaiwGEgVPzPfcoLKfSlyL4gOhr9DITT3DGT0HwJ_KZ4sH-v5IEjzgNXTCucjIDfWbc4r4au8w7Ds7jsNEUObw4GDolf5movwPgfe9DJMo8oTjrOGK0dku0rh7pnKA3WyQaJgmBC1rQxFwqpTvIVEwP1Dx1v-zos6l08sQ0JVkh83e9yiu0RR4jU8c7Vfh1X_jjO_SPL0IM94-6nczmAfo-RMae65VOzpd_TJN_qzRrHPoPl60_jCIDNuoYLww_Ig-yNAmnnBrZupBSktA_KWdHY0eKUexUXs-x1k_5sZw2elz665rX9we7KL2RjgfmkgZr-w72v5dy75JQEWlZVJx0jBFgOqdxwA7NDnrC0QROSibeEKJaWIf_TqyA6rpfdV2u1aCPtsGiMRH_Tqc-Hd-jUP8zGqLhC5ch5qgB5grNjdyqgpG1DYFtgiDwy1qLWs8PvISF1ShMlYhsqM4fjg_rfA2B1WvOyECrsw-SHqOtQN27RREdwu6fD7t6e1HgC-gB-ztymB65mwl62Ah3wtnNXc6AHkSahO1x7K_psZJzEXhkY0XlCPe0KEvaNzGSccKQIhDVXVBPs6lGbVZt6Aa7pzlozm0u_odxLjPJPv9rpLHRNi8aYzC9yDKH_rw4MNtDpdPpS6-NCllfd7QXoJUBbXVLLSjCwfGk4dHx8nePU5Gra45rHHDTMRXAS1RC6iR1lYxXCZS7vqI4LpR05bb3gcAokApcjQj0HCZc8Z0G7qU0lJugi25-7t3-fMdpJGUWh7I1OtpKIjRUKIOd3rAXZLaaayUzrd2wS5ZxoRYrZJHlDF5n-SLm9sik4lLAFHj2fxDjSekui6MxCBEbrhyJtLENVxVTywZDv1igRYC5RlIbKK-7gpp-zIEw3uuvZi_Ld2pZVsmvoGjo9yZanzcNXugwPrtsCvsBkgfhTV_38iQxYaJ_4FPYEVFe-bnWDGgt3WYL3lSCUQMzspCrnWr4EjH32NCjX3zp9PJbwDNsUqLvBvGeOgarCWzSi5TleL3rjqJlnSDYtlb_iDA7oB4rX6BH_yeRRjioFDJzKdgFO1O60i_FPk5ttM7ra6FCvC3G9P1WCFm0CxcnP_3zsMeKJVFWagefV8JxFxpIDGLAjqh2whoJreK5jHfVgjL2WiQ4WQMTmliFVGLGTD5XtXdG0JsOueXLQ2jrre_RlwfSjkd7ha4K5ivRHm_e3kauNnIYlV46v_QHatnZDE8hj4rrRiV3oo3wkYT0wZA5bOZUWpFpNyY-VZrj3g85BOb1CITFga-Egh92Rde1_V1Eo___swCjk-58RjRZe8sdjYCza4Tfeg147bDsQuhHAAQsGgomfw28qwfD35cZYgGUWYZPyWMEwpyAgp6J-TF4y0jf_JkZynYPwqQQfBq_R5LYCP88u4Q-JvEg4GQ25KtuNXJYF6BDraAj-9BuIEcDAHS8DTR2_YIhc7jisiEvem5lkHQijVIVbXwg46BpWuOTIS1ZrC9KwZJj12PIwBCgGSEvhS240q7UAWlvw1rDz7kXNgKAvXaCHo7xExpr4_VllZs2&opi=122715837)

Tcl_Interp **interp* (in)

Interpreter in which to execute the script. The interpreter's result is modified to hold the result or error message from the script.

Tcl_Obj **objPtr* (in)

A Tcl object containing the script to execute.

int *flags* (in)

ORed combination of flag bits that specify additional options. **TCL_EVAL_GLOBAL** and **TCL_EVAL_DIRECT** are currently supported.

const char **fileName* (in)

Name of a file containing a Tcl script.

int *objc* (in)

The number of objects in the array pointed to by *objPtr* ; this is also the number of words in the command.

Tcl_Obj ***objv* (in)

Points to an array of pointers to objects; each object holds the value of a single word in the command to execute.

int *numBytes* (in)

The number of bytes in *script* , not including any null terminating character. If -1, then all characters up to the first null byte are used.

const char **script* (in)

Points to first byte of script to execute (null-terminated and UTF-8).

char **part* (in)

String forming part of a Tcl script.

va_list *argList* (in)

An argument list which must have been initialized using **va_start** , and cleared using **va_end** .

_________________________________________________________________

## Description

The procedures described here are invoked to execute Tcl scripts in various forms. **Tcl_EvalObjEx** is the core procedure and is used by many of the others. It executes the commands in the script stored in *objPtr* until either an error occurs or the end of the script is reached. If this is the first time *objPtr* has been executed, its commands are compiled into bytecode instructions which are then executed. The bytecodes are saved in *objPtr* so that the compilation step can be skipped if the object is evaluated again in the future.

The return value from **Tcl_EvalObjEx** (and all the other procedures described here) is a Tcl completion code with one of the values **TCL_OK** , **TCL_ERROR** , **TCL_RETURN** , **TCL_BREAK** , or **TCL_CONTINUE** , or possibly some other integer value originating in an extension. In addition, a result value or error message is left in *interp* 's result; it can be retrieved using **Tcl_GetObjResult** .

**Tcl_EvalFile** reads the file given by *fileName* and evaluates its contents as a Tcl script. It returns the same information as **Tcl_EvalObjEx** . If the file could not be read then a Tcl error is returned to describe why the file could not be read. The eofchar for files is "\32" (^Z) for all platforms. If you require a "^Z" in code for string comparison, you can use "\032" or "\u001a", which will be safely substituted by the Tcl interpreter into "^Z".

**Tcl_EvalObjv** executes a single pre-parsed command instead of a script. The *objc* and *objv* arguments contain the values of the words for the Tcl command, one word in each object in *objv* . **Tcl_EvalObjv** evaluates the command and returns a completion code and result just like **Tcl_EvalObjEx** . The caller of **Tcl_EvalObjv** has to manage the reference count of the elements of *objv* , insuring that the objects are valid until **Tcl_EvalObjv** returns.

**Tcl_Eval** is similar to **Tcl_EvalObjEx** except that the script to be executed is supplied as a string instead of an object and no compilation occurs. The string should be a proper UTF-8 string as converted by **Tcl_ExternalToUtfDString** or **Tcl_ExternalToUtf** when it is known to possibly contain upper ASCII characters whose possible combinations might be a UTF-8 special code. The string is parsed and executed directly (using **Tcl_EvalObjv** ) instead of compiling it and executing the bytecodes. In situations where it is known that the script will never be executed again, **Tcl_Eval** may be faster than **Tcl_EvalObjEx** . **Tcl_Eval** returns a completion code and result just like **Tcl_EvalObjEx** . Note: for backward compatibility with versions before Tcl 8.0, **Tcl_Eval** copies the object result in *interp* to *interp->result* (use is deprecated) where it can be accessed directly. This makes **Tcl_Eval** somewhat slower than **Tcl_EvalEx** , which does not do the copy.

**Tcl_EvalEx** is an extended version of **Tcl_Eval** that takes additional arguments *numBytes* and *flags* . For the efficiency reason given above, **Tcl_EvalEx** is generally preferred over **Tcl_Eval** .

**Tcl_GlobalEval** and **Tcl_GlobalEvalObj** are older procedures that are now deprecated. They are similar to **Tcl_EvalEx** and **Tcl_EvalObjEx** except that the script is evaluated in the global namespace and its variable context consists of global variables only (it ignores any Tcl procedures that are active). These functions are equivalent to using the **TCL_EVAL_GLOBAL** flag (see below).

**Tcl_VarEval** takes any number of string arguments of any length, concatenates them into a single string, then calls **Tcl_Eval** to execute that string as a Tcl command. It returns the result of the command and also modifies *interp->result* in the same way as **Tcl_Eval** . The last argument to **Tcl_VarEval** must be NULL to indicate the end of arguments. **Tcl_VarEval** is now deprecated.

**Tcl_VarEvalVA** is the same as **Tcl_VarEval** except that instead of taking a variable number of arguments it takes an argument list. Like **Tcl_VarEval** , **Tcl_VarEvalVA** is deprecated.

## Flag Bits

Any ORed combination of the following values may be used for the *flags* argument to procedures such as **Tcl_EvalObjEx** :

**TCL_EVAL_DIRECT**

This flag is only used by **Tcl_EvalObjEx** ; it is ignored by other procedures. If this flag bit is set, the script is not compiled to bytecodes; instead it is executed directly as is done by **Tcl_EvalEx** . The **TCL_EVAL_DIRECT** flag is useful in situations where the contents of an object are going to change immediately, so the bytecodes will not be reused in a future execution. In this case, it is faster to execute the script directly.

**TCL_EVAL_GLOBAL**

If this flag is set, the script is processed at global level. This means that it is evaluated in the global namespace and its variable context consists of global variables only (it ignores any Tcl procedures at are active).

## Miscellaneous Details

During the processing of a Tcl command it is legal to make nested calls to evaluate other commands (this is how procedures and some control structures are implemented). If a code other than **TCL_OK** is returned from a nested **Tcl_EvalObjEx** invocation, then the caller should normally return immediately, passing that same return code back to its caller, and so on until the top-level application is reached. A few commands, like **for** , will check for certain return codes, like **TCL_BREAK** and **TCL_CONTINUE** , and process them specially without returning.

**Tcl_EvalObjEx** keeps track of how many nested **Tcl_EvalObjEx** invocations are in progress for *interp* . If a code of **TCL_RETURN** , **TCL_BREAK** , or **TCL_CONTINUE** is about to be returned from the topmost **Tcl_EvalObjEx** invocation for *interp* , it converts the return code to **TCL_ERROR** and sets *interp* 's result to an error message indicating that the **return** , **break** , or **continue** command was invoked in an inappropriate place. This means that top-level applications should never see a return code from **Tcl_EvalObjEx** other then **TCL_OK** or **TCL_ERROR** .

## Keywords

execute, file, global, object, result, script
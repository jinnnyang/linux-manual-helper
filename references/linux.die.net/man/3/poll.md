---
title: "poll(3): input/output multiplexing - Linux man page"
source: "https://linux.die.net/man/3/poll"
---

# poll(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

poll - input/output multiplexing

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLYVYtZXEwdHBRREZRT3ZPZ1VkVm1BODB3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES1hAKxxBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2YnN0Skk2ZnNLY3l6UEtVMUlDRjNuVGlHd25Qc20xako1TEVQWFAyNlYyc3ZGcWdPdXBKNURMSl9XNXp4VFV5U2k5RmJRR2NnTzVhWkItcGFqRHRUXzBtd3B4SS1vQkJlOF9CanM5OURSOUVaRWg0YW5LMjJzN0xmbGFxWjlKeHc1N1M0SExCRzhPQlEtQnRIeGRHcUFBVjBWNENZTFRCbmVUQ2tmTUlGcjUxaHVTQXFHNVFtS3NFRHh6ckNacGNfdlAyVndmZGd6LURhUHB1UUx3cXBHZmltUGVXN3JBbWNjQng4a1F0V3hrel9jRHFLaFdzU2ZyY2FWbjRjVUxMQlBYUmJNOGdSTTZkMVZ2cFAwWm05Ykd1TUFkQTBfWmEteVRPZGZVeElEbzJ0QWltOC1MUkxWVHh1R3d3LVo0dlByam1HNi02V1o4OUtOakJpS3dsX0tLTlMtLW1zbExxWXN1cDVycGY2WTUxejBodENlNk9LN3dBYWxLeFMwNUdmMFhVd3gzN0ZpdGxkQUctd2llaDQ5eXFURGllYmFTWHZNbFJoT2pUTzc0V0NnaUNjdXYxWlZlRDBrZTM5MGRzdS1scEJXSVR2WDRxS29lc0toQkp3WVhWZ29BMnFoZ1FOSFNIRFNxTU51alVBLWpYSlBmZG5MQmVnZklzTUtjdnFhV1pSd3FRRHQzS0R1M0lOZ3dhRHItVFo4SWg4ZkkyVE9mWnVuY1kwVm0xS2xoYUVZR1lpQ2JaR0hZWDNfRlVzLXJmcUo1TEFyT24xc2Q5c3g2enFUNF95aE1ZeGRSQzFrejBwYS1uZzJJWUlGbi1aaXdmRTd6TFNMaUtJaENRT1BNTlo1a3dCRlJ1ME91MUFER3ZTTUROZXJEaXpUOXB3QlBaN0J3MHV0aXhfRFNoQmJ5T05nNHVKRjBEb1hEOWJkSU5PZXdWS29jWWxRT2otSEQ4S21GTHJiNmRnYUZUOXVYa3ktMVVOWWhFUTNlSXJXQTA1Umt0S0Nxc2lfVzV2SXlNOVg4OGpxSkpGano4ZVRVRVh0emV4VWI4Ukd2OEhlMzhuT0syWnZ2c2tISjZSX1E4ek9LQzNPZTNtLXdmaTFjOFN0cGQ0SW1GZHFJdTdKdzg3R3N3U2t2YWtzV25Fd3FuZFBMLWRhemRmMmhDVFBraGlRQjNfY1lmNVdJZkFQVldrSEpydDJfUlJxZUlEeVl2bkVpX294el9xbVlMRm9ZanpxVmtQc0xVd0UwRmVGTEtvZWFaODMxWENFcnMtNUdaY2RISlpkRktQdExVUHo2alhRYTJBMWZFVEdaRFlYNWZvS2Q0ZUlHTS04aUhvZ3VZTXIzWXlkWTNrMFU3cjRpd19MLWNZT25BbGEwdzBmdmVJYVlscWJTc3JPVHNjVEFrTTZjYWNtck8yLWJRNnhpNWwwWGlzVnRSSTJGY3BlME50Z2hleUM0UnNfT3pxb1hGNzNhSWN4dFU4VENidjc4SDhRM1JuNFV3b2oySWNBd0QtM3hZWUFmcE12ZHhqYUpLODlGNldXUDNaTV85S2xNQ2tuX2JRTS1WcGpVT1ZQZVFFVU1wZmt5RnVtbEw1UGIwcHM4eDUyYVIzMlRUa2lDeGxBelVUb3dYYVl1MFNYTUtyMGJhSWpsLVNkTGM3bTZSbHN3WnNBc1lMM2lQWWFZc3lpODJnNU1lUW53MThpNGZZdGtNX1AzUWxyNHl5aTE1S081VldicTA4YTR5WWVMUlNIbUhUdllJVk5SLUh1LWdGSHlmbkl5c3luY0FFSTN0MFJRblRkd012LS1wUllqRFByVFpaYmNwSW4zUjQmc2FpPUFNZmwtWVM1RXpUUThvcGVOTTQ4VTJJVzFUUEZmdHhEX2VKeDc4UHM2WGJjYXVpb3MzWWxXVXduaWpxOHFNMXcwZDJNYVR3ZzVDbGFXNF9IX3kxYnNXWWlBM3o5RHVWdE1oOUxTMW1GUko4aHRoeXp2MFhfOHoxbnh4dms5eFpYejRuVkU4bW9Kb3VrZmN4a19hMWVhek9PTVN0Y25QaDNXcksteUtFSkwtRk1iY1BZNW5VNEtMdlFObUx5WFNZSmlPZVU0Z0JpQWN4NXIwcmJtN0VVWWpYS1dUZVB2TlFSQ0hFakctXzVBZDV1Umg2NDNyLUt2LXhmVF94WXdjMkFPMWtfOGRSOGpTaTFzRGVtdnZyZ2w5aWNvLTNlaGp6V2JrV2hJMEFPVlhHMHJPakRtUE05M3o5U0E4bEJZSDkzOEFJU25IcmtKQW41SjdTaF9uRk9va0tQSFROdDlSQSZzaWc9Q2cwQXJLSlN6TFBhQm9memwyV3VFQUUmY2lkPUNBUVMwZ0VBQmF1Z2ZiZmI4bU1jSEMwcXlfaVlRTTI5ZWlfTGlmWUc1YWpFeGJibEs5SUM1a25vVjNJOFZfWHk1eElmdURPc01VZ3g4UzRIb1g5M2FiT1d2d1BIMUlTTzhuMFYyWU55SV9FaHNoMzdsZERGYnp2aThiYWNGc09nRWtvN0tKWkZqY0tXakdoSV93SUhYdmtvdUZxMEstQV9rTEoybTB4VWlqTW9PTWFuLWJNQzZRTFh1WnZ3aXlZMjFuMFhnMTVkQWZ3ajlZVHlsS2FLMUpZNDhuRV9YSFZvR2E5eEdmMkRIZ2hlOUU1eFN6aTBZb1hlSElRMWdNRXI1M1d3ZUkzX3g1QzE3ODk5M3BEVDJibDRqbl9zVGR3WUFREgAaACABKAAwBDgAGh4KGkNLYVYtZXEwdHBRREZRT3ZPZ1VkVm1BODB3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDh72T4IEauaxEYPe6tkP1sDxmQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2AFP0I1jLkcpi81s8S4xeWJOo2nshUaSw34kPplvwyYhN1xr4rQlLEI-cfj9RoCJVkFl6Lwqpxwz_-ep07Yl6rbXIOsVbtIg9fy8fqDgd3HONIF7WIBnTczH6Ncotlofrfb-589A8pokiTHbeCWpahpBho5X--eXZkXo8-wJPB8vt1pYXmKXRtcVWI4oEUo9rUyIgGEJTI_lb_Z-rufj8BBwAI-Miy3qZkbM5GqgFwa7VYJvqn0tLk3lL-oraTly5myrYV26GC4yUpD346Et2O1vE-f74-vYETvABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlip8vjqtLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwj9nfnqtLaUAxUDrzoFHVZgPNPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE&num=1&cid=CAQS0gEABaugfbfb8mMcHC0qy_iYQM29ei_LifYG5ajExbblK9IC5knoV3I8V_Xy5xIfuDOsMUgx8S4HoX93abOWvwPH1ISO8n0V2YNyI_Ehsh37ldDFbzvi8bacFsOgEko7KJZFjcKWjGhI_wIHXvkouFq0K-A_kLJ2m0xUijMoOMan-bMC6QLXuZvwiyY21n0Xg15dAfwj9YTylKaK1JY48nE_XHVoGa9xGf2DHghe9E5xSzi0YoXeHIQ1gMEr53WweI3_x5C178993pDT2bl4jn_sTdwYAQ&sig=AOD64_1jp9iMELPciJLWj-D0wct7qtpegg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDh72T4IEauaxEYPe6tkP1sDxmQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2AFP0I1jLkcpi81s8S4xeWJOo2nshUaSw34kPplvwyYhN1xr4rQlLEI-cfj9RoCJVkFl6Lwqpxwz_-ep07Yl6rbXIOsVbtIg9fy8fqDgd3HONIF7WIBnTczH6Ncotlofrfb-589A8pokiTHbeCWpahpBho5X--eXZkXo8-wJPB8vt1pYXmKXRtcVWI4oEUo9rUyIgGEJTI_lb_Z-rufj8BBwAI-Miy3qZkbM5GqgFwa7VYJvqn0tLk3lL-oraTly5myrYV26GC4yUpD346Et2O1vE-f74-vYETvABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlip8vjqtLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwj9nfnqtLaUAxUDrzoFHVZgPNPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE&num=1&cid=CAQS0gEABaugfbfb8mMcHC0qy_iYQM29ei_LifYG5ajExbblK9IC5knoV3I8V_Xy5xIfuDOsMUgx8S4HoX93abOWvwPH1ISO8n0V2YNyI_Ehsh37ldDFbzvi8bacFsOgEko7KJZFjcKWjGhI_wIHXvkouFq0K-A_kLJ2m0xUijMoOMan-bMC6QLXuZvwiyY21n0Xg15dAfwj9YTylKaK1JY48nE_XHVoGa9xGf2DHghe9E5xSzi0YoXeHIQ1gMEr53WweI3_x5C178993pDT2bl4jn_sTdwYAQ&sig=AOD64_1jp9iMELPciJLWj-D0wct7qtpegg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDh72T4IEauaxEYPe6tkP1sDxmQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2AFP0I1jLkcpi81s8S4xeWJOo2nshUaSw34kPplvwyYhN1xr4rQlLEI-cfj9RoCJVkFl6Lwqpxwz_-ep07Yl6rbXIOsVbtIg9fy8fqDgd3HONIF7WIBnTczH6Ncotlofrfb-589A8pokiTHbeCWpahpBho5X--eXZkXo8-wJPB8vt1pYXmKXRtcVWI4oEUo9rUyIgGEJTI_lb_Z-rufj8BBwAI-Miy3qZkbM5GqgFwa7VYJvqn0tLk3lL-oraTly5myrYV26GC4yUpD346Et2O1vE-f74-vYETvABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlip8vjqtLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwj9nfnqtLaUAxUDrzoFHVZgPNPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE&num=1&cid=CAQS0gEABaugfbfb8mMcHC0qy_iYQM29ei_LifYG5ajExbblK9IC5knoV3I8V_Xy5xIfuDOsMUgx8S4HoX93abOWvwPH1ISO8n0V2YNyI_Ehsh37ldDFbzvi8bacFsOgEko7KJZFjcKWjGhI_wIHXvkouFq0K-A_kLJ2m0xUijMoOMan-bMC6QLXuZvwiyY21n0Xg15dAfwj9YTylKaK1JY48nE_XHVoGa9xGf2DHghe9E5xSzi0YoXeHIQ1gMEr53WweI3_x5C178993pDT2bl4jn_sTdwYAQ&sig=AOD64_1jp9iMELPciJLWj-D0wct7qtpegg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDh72T4IEauaxEYPe6tkP1sDxmQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2AFP0I1jLkcpi81s8S4xeWJOo2nshUaSw34kPplvwyYhN1xr4rQlLEI-cfj9RoCJVkFl6Lwqpxwz_-ep07Yl6rbXIOsVbtIg9fy8fqDgd3HONIF7WIBnTczH6Ncotlofrfb-589A8pokiTHbeCWpahpBho5X--eXZkXo8-wJPB8vt1pYXmKXRtcVWI4oEUo9rUyIgGEJTI_lb_Z-rufj8BBwAI-Miy3qZkbM5GqgFwa7VYJvqn0tLk3lL-oraTly5myrYV26GC4yUpD346Et2O1vE-f74-vYETvABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlip8vjqtLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwj9nfnqtLaUAxUDrzoFHVZgPNPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE&num=1&cid=CAQS0gEABaugfbfb8mMcHC0qy_iYQM29ei_LifYG5ajExbblK9IC5knoV3I8V_Xy5xIfuDOsMUgx8S4HoX93abOWvwPH1ISO8n0V2YNyI_Ehsh37ldDFbzvi8bacFsOgEko7KJZFjcKWjGhI_wIHXvkouFq0K-A_kLJ2m0xUijMoOMan-bMC6QLXuZvwiyY21n0Xg15dAfwj9YTylKaK1JY48nE_XHVoGa9xGf2DHghe9E5xSzi0YoXeHIQ1gMEr53WweI3_x5C178993pDT2bl4jn_sTdwYAQ&sig=AOD64_1jp9iMELPciJLWj-D0wct7qtpegg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDh72T4IEauaxEYPe6tkP1sDxmQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2AFP0I1jLkcpi81s8S4xeWJOo2nshUaSw34kPplvwyYhN1xr4rQlLEI-cfj9RoCJVkFl6Lwqpxwz_-ep07Yl6rbXIOsVbtIg9fy8fqDgd3HONIF7WIBnTczH6Ncotlofrfb-589A8pokiTHbeCWpahpBho5X--eXZkXo8-wJPB8vt1pYXmKXRtcVWI4oEUo9rUyIgGEJTI_lb_Z-rufj8BBwAI-Miy3qZkbM5GqgFwa7VYJvqn0tLk3lL-oraTly5myrYV26GC4yUpD346Et2O1vE-f74-vYETvABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlip8vjqtLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwj9nfnqtLaUAxUDrzoFHVZgPNPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE&num=1&cid=CAQS0gEABaugfbfb8mMcHC0qy_iYQM29ei_LifYG5ajExbblK9IC5knoV3I8V_Xy5xIfuDOsMUgx8S4HoX93abOWvwPH1ISO8n0V2YNyI_Ehsh37ldDFbzvi8bacFsOgEko7KJZFjcKWjGhI_wIHXvkouFq0K-A_kLJ2m0xUijMoOMan-bMC6QLXuZvwiyY21n0Xg15dAfwj9YTylKaK1JY48nE_XHVoGa9xGf2DHghe9E5xSzi0YoXeHIQ1gMEr53WweI3_x5C178993pDT2bl4jn_sTdwYAQ&sig=AOD64_1jp9iMELPciJLWj-D0wct7qtpegg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CDh72T4IEauaxEYPe6tkP1sDxmQ2e4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE2AFP0I1jLkcpi81s8S4xeWJOo2nshUaSw34kPplvwyYhN1xr4rQlLEI-cfj9RoCJVkFl6Lwqpxwz_-ep07Yl6rbXIOsVbtIg9fy8fqDgd3HONIF7WIBnTczH6Ncotlofrfb-589A8pokiTHbeCWpahpBho5X--eXZkXo8-wJPB8vt1pYXmKXRtcVWI4oEUo9rUyIgGEJTI_lb_Z-rufj8BBwAI-Miy3qZkbM5GqgFwa7VYJvqn0tLk3lL-oraTly5myrYV26GC4yUpD346Et2O1vE-f74-vYETvABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlip8vjqtLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwj9nfnqtLaUAxUDrzoFHVZgPNPwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE&num=1&cid=CAQS0gEABaugfbfb8mMcHC0qy_iYQM29ei_LifYG5ajExbblK9IC5knoV3I8V_Xy5xIfuDOsMUgx8S4HoX93abOWvwPH1ISO8n0V2YNyI_Ehsh37ldDFbzvi8bacFsOgEko7KJZFjcKWjGhI_wIHXvkouFq0K-A_kLJ2m0xUijMoOMan-bMC6QLXuZvwiyY21n0Xg15dAfwj9YTylKaK1JY48nE_XHVoGa9xGf2DHghe9E5xSzi0YoXeHIQ1gMEr53WweI3_x5C178993pDT2bl4jn_sTdwYAQ&sig=AOD64_1jp9iMELPciJLWj-D0wct7qtpegg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIppX56rS2lAMVA686BR1WYDzTEAEYASAAEgIR5vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUJtVaFqy6W6-1fJKZweRFXJJ0C5Oe8Nx_r-ynfbpmZ8PF1gbzJUwyAJzXSuk1kB7YzHw9KbOoiFgZcAumzptH3usZudlODrcSC77eWG6r2EiQONpxsTeJz4pBOYdhOcW2ZChCYFefF9O0-gHOsHSyRq8bhKBg4BXp6243RbVtdwgKhHbREAs6DgmGz52EP3p4z9PZqkZPkCYldu4HPr8yvi6bmGCSyk_xjaG3g0bfhIT3is7ENFpH5xQxMnqm5v1if7vreyE9AmgFjQGZwi-d-xABbkXVE1JnmgP5k9x3tjz43YIRcO9vAvk6_cevBxVieFwg4Xc4k-sY3nys1x0msssWHL2ivI-74fvAhVtVcvnVUe9fxst-71OrFmdgB0-slxejsDQJYU3YgIRGfcYi4P2BfJk8-OKBTaMM57gReqV1NnneTGl11rp3OOdedBl39fmzxUOorBNV5ijnJbXA6k8EN7CUSMdLFj3VWNwUhPI4Sis67xGaHPABKRleAEwveMw-t-jJzjxxd4LGi02a2-WiWJO1kYw5leIhPlDKmDleJT35MHDdbsefauZPB6Zxj3Oqx0a1drvUZMlxq3tsbMJbu3BYCbyhn2n4-3PA0QLVWVk4OnFJTA2FJTPH0P6Qfd1zFxyUv-AsN2ykFzfRtfTDUDxTGJv1K7tRJf_h0p5mcIupkk67Jh9z6yLPFOO8PzhuU8xOKmKUVuaJmLz_2ZZl_EzIqW6VKBQbTogeehZ6L-_tJYMo1lkgbvrzIl2UitTQzb7Qmhdt_UHhY6h7CcpWxJ5TsXTuSPVC0PacyBdcXmdQYL18rjRqBot3PKBbUdtlKOLK7SCdWgzyumfg8gk5S8J0LFk73H0rmPKcJBAstXUF8fScSCAEeZSntiMdfA1ylpQoTQ2B2O2FtUYtcxgEF8LXUzWsZG0o8Zz5Tj8wxtA3G4-XjFB3rgSLsffCm5fX68NURAZZqmgVTePOD42rbPogt4wdqJafG2EfEJb67njV3jl3YM9rEiu_DXeNNNwPFFS9NbecwwS4lsW_F65kujWJ7NRT4qMRbDU_fJGA2k7zkEOkZXCaUfnQ6iQh2S2GxdCskFSJvE0D9uX43A4ixrR1w94yvCGxCTwtO__MulPOgEUVJuJLsJu0pVGcZyfRZaj1R6b_3Xi0CLyhSmrEDDimFWtlGzQStr8J__66H1m_b7f6XMnIRqWhSdnorc63pEC58KtOdCCop9S4PLvZn9isqd1QdQGSMM0ywtdNKJ-HePl0VYmwwLeggLhYtpyU_87SRJAirFCNdp89t2rEif73oosWmqPYwoiAQFn8XYXK4yVpYHO-zGwkYlMLUDMqpBGl4hRySaGtQbhM_R7NvIJdOj3AsInqtNCPpd86vDLw7yFYBjnHarC6MJCFcFWcNxm4ZE6wtBVRqsaSuuAA2PovUYrV5HkiKStWQ5iuPpu8ZBt2ScEj2syrYd10Yv7a-Grl2Su0xKntZIuzWRqvCV4-EdW15Nl36-Al1RM_Zvif03XmHXNOvKRoiH5HlLqQTeoNJF4Nz38SKKpv2aAGT_0uCYaD2c5vWItPwP2wcL1TyTnQcHDqGinF4f5PU7NOy4vJvFONIk6Cfz9v3k3TYJeRh95-AWf7J2w_UQyZViXQ_WpjBKVp_0hMcMEMrnteXzSHnUqn9sbdRBtwQgV7rEBg253E_zxKPxjS4QxQRm1v223jLOlATaI0TPqq4nCZz_qhzFMRpkgAEahOEmNQwKiZboBaJUD51O1OYT0nfFfRs1KRgmZwqBXssXvfuSNXv7yQu2tzR9uPLGfqTdlG5FCcQ9jtTqotEmTz5sLghRpmDrIKNrcFXrUH7lU2xQ6zQk4VrKOUkFPT1wiRUzt970GWL0z4_xQq-b0DrLjteLLQlXDPGweqDieSSJ8wbDqnmuhs3A6WSK78meUy-A5zzq_Vy-eMGBDBZ2Hru_p8Nq554HoaHp6OoBu_7euL699DLPAhNY-Qe6f5PbpeqWkyiiJfDMUQYB3_icQxmNpLqCG3W-k_FI_pbVwqY3gVApxteBXgp0kvEpI0idAYa62H49RXmazsRl3BzSisL4vumeHxdXKX5mPU7224uusqSr9S9Vqtqz2j415A2xHJmzBEvQIADsaPKej7yjlanUtBKG_6Gi0buDUXlC4eQab9RwgLlnBaSzXfnekRL4CqnTfA3MjKVR22M5WVjfXy88Pc6QUjSVi_tfUSr9ccPmhdsYQUEtoPkmzUb3Z2naMBpMofDTMoEm1YIYr8Yj5RhWpmwDwJMpaToL4ZBaP53jw0jBgW34bVWulVR_d0ODpWicQYNftJWmXdwUf__MNMzt-l8MHR4vS8aO3AuvHWbkTKs8ilpKluxiNFWFQojYZjVZIjfvdd_mj0&opi=122715837)

**#include <[poll.h](https://linux.die.net/include/poll.h)>  
**

int poll(struct pollfd *fds* **[], nfds_t** *nfds* **, int** *timeout* **);  
**

## Description

The *poll* () function provides applications with a mechanism for multiplexing input/output over a set of file descriptors. For each member of the array pointed to by *fds* , *poll* () shall examine the given file descriptor for the **event** (s) specified in *events* . The number of **pollfd** structures in the *fds* array is specified by *nfds* . The *poll* () function shall identify those file descriptors on which an application can read or write data, or on which certain events have occurred.

The *fds* argument specifies the file descriptors to be examined and the events of interest for each file descriptor. It is a pointer to an array with one member for each open file descriptor of interest. The array's members are **pollfd** structures within which *fd* specifies an open file descriptor and *events* and *revents* are bitmasks constructed by OR'ing a combination of the following event flags:

POLLIN
: Data other than high-priority data may be read without blocking.

For STREAMS, this flag is set in *revents* even if the message is of zero length. This flag shall be equivalent to POLLRDNORM | POLLRDBAND.

POLLRDNORM
: Normal data may be read without blocking.

For STREAMS, data on priority band 0 may be read without blocking. This flag is set in *revents* even if the message is of zero length.

POLLRDBAND
: Priority data may be read without blocking.

For STREAMS, data on priority bands greater than 0 may be read without blocking. This flag is set in *revents* even if the message is of zero length.

POLLPRI
: High-priority data may be read without blocking.

For STREAMS, this flag is set in *revents* even if the message is of zero length.

POLLOUT
: Normal data may be written without blocking.

For STREAMS, data on priority band 0 may be written without blocking.

POLLWRNORM
: Equivalent to POLLOUT.

POLLWRBAND
: Priority data may be written.

For STREAMS, data on priority bands greater than 0 may be written without blocking. If any priority band has been written to on this STREAM, this event only examines bands that have been written to at least once.

POLLERR
: An error has occurred on the device or stream. This flag is only valid in the *revents* bitmask; it shall be ignored in the *events* member.

POLLHUP
: The device has been disconnected. This event and POLLOUT are mutually-exclusive; a stream can never be writable if a hangup has occurred. However, this event and POLLIN, POLLRDNORM, POLLRDBAND, or POLLPRI are not mutually-exclusive. This flag is only valid in the *revents* bitmask; it shall be ignored in the *events* member.

POLLNVAL
: The specified *fd* value is invalid. This flag is only valid in the *revents* member; it shall ignored in the *events* member.

The significance and semantics of normal, priority, and high-priority data are file and device-specific.

If the value of *fd* is less than 0, *events* shall be ignored, and *revents* shall be set to 0 in that entry on return from *poll* ().

In each **pollfd** structure, *poll* () shall clear the *revents* member, except that where the application requested a report on a condition by setting one of the bits of *events* listed above, *poll* () shall set the corresponding bit in *revents* if the requested condition is true. In addition, *poll* () shall set the POLLHUP, POLLERR, and POLLNVAL flag in *revents* if the condition is true, even if the application did not set the corresponding bit in *events* .

If none of the defined events have occurred on any selected file descriptor, *poll* () shall wait at least *timeout* milliseconds for an event to occur on any of the selected file descriptors. If the value of *timeout* is 0, *poll* () shall return immediately. If the value of *timeout* is -1, *poll* () shall block until a requested event occurs or until the call is interrupted.

Implementations may place limitations on the granularity of timeout intervals. If the requested timeout interval requires a finer granularity than the implementation supports, the actual timeout interval shall be rounded up to the next supported value.

The *poll* () function shall not be affected by the O_NONBLOCK flag.

The *poll* () function shall support regular files, terminal and pseudo-terminal devices, FIFOs, pipes, sockets and STREAMS-based files. The behavior of *poll* () on elements of *fds* that refer to other types of file is unspecified.

Regular files shall always poll TRUE for reading and writing.

A file descriptor for a socket that is listening for connections shall indicate that it is ready for reading, once connections are available. A file descriptor for a socket that is connecting asynchronously shall indicate that it is ready for writing, once a connection has been established.

## Return Value

Upon successful completion, *poll* () shall return a non-negative value. A positive value indicates the total number of file descriptors that have been selected (that is, file descriptors for which the *revents* member is non-zero). A value of 0 indicates that the call timed out and no file descriptors have been selected. Upon failure, *poll* () shall return -1 and set *errno* to indicate the error.

## Errors

The *poll* () function shall fail if:

**EAGAIN**
: The allocation of internal data structures failed but a subsequent request may succeed.

**EINTR**
: A signal was caught during *poll* ().

**EINVAL**
: The *nfds* argument is greater than {OPEN_MAX}, or one of the *fd* members refers to a STREAM or multiplexer that is linked (directly or indirectly) downstream from a multiplexer.

*The following sections are informative.*

## Examples

### Checking for Events on a Stream

The following example opens a pair of STREAMS devices and then waits for either one to become writable. This example proceeds as follows:

1.
: Sets the *timeout* parameter to 500 milliseconds.

2.
: Opens the STREAMS devices **/dev/dev0** and **/dev/dev1** , and then polls them, specifying POLLOUT and POLLWRBAND as the events of interest.

The STREAMS device names **/dev/dev0** and **/dev/dev1** are only examples of how STREAMS devices can be named; STREAMS naming conventions may vary among systems conforming to the IEEE Std 1003.1-2001.

3.
: Uses the *ret* variable to determine whether an event has occurred on either of the two STREAMS. The *poll* () function is given 500 milliseconds to wait for an event to occur (if it has not occurred prior to the *poll* () call).

4.
: Checks the returned value of *ret* . If a positive value is returned, one of the following can be done:

a.
: Priority data can be written to the open STREAM on priority bands greater than 0, because the POLLWRBAND event occurred on the open STREAM ( *fds* [0] or *fds* [1]).

b.
: Data can be written to the open STREAM on priority-band 0, because the POLLOUT event occurred on the open STREAM ( *fds* [0] or *fds* [1]).

5.
: If the returned value is not a positive value, permission to write data to the open STREAM (on any priority band) is denied.

6.
: If the POLLHUP event occurs on the open STREAM ( *fds* [0] or *fds* [1]), the device on the open STREAM has disconnected.

> ```
> #include <stropts.h>
> #include <poll.h>
> ...
> struct pollfd fds[2];
> int timeout_msecs = 500;
> int ret;
>     int i;
> 
> /* Open STREAMS device. */
> fds[0].fd = open("/dev/dev0", ...);
> fds[1].fd = open("/dev/dev1", ...);
>     fds[0].events = POLLOUT | POLLWRBAND;
>     fds[1].events = POLLOUT | POLLWRBAND;
> 
> ret = poll(fds, 2, timeout_msecs);
> 
> if (ret > 0) {
>     /* An event on one of the fds has occurred. */
>     for (i=0; i<2; i++) {
>         if (fds[i].revents & POLLWRBAND) {
>         /* Priority data may be written on device number i. */
> ...
>         }
>         if (fds[i].revents & POLLOUT) {
>         /* Data may be written on device number i. */
> ...
>         }
>         if (fds[i].revents & POLLHUP) {
>         /* A hangup has occurred on device number i. */
> ...
>         }
>     }
> }
> ```

## Application Usage

None.

## Rationale

None.

## Future Directions

None.

## See Also

*STREAMS* , *getmsg* (), *putmsg* (), *read* (), *select* (), *write* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[poll.h](https://linux.die.net/include/poll.h)>* , *<stropts.h>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[iopause](https://linux.die.net/man/3/iopause)** (3), **[libssh2_poll](https://linux.die.net/man/3/libssh2_poll)** (3)
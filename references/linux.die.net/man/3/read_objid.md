---
title: "read_objid(3): mib_api functions - Linux man page"
source: "https://linux.die.net/man/3/read_objid"
---

# read_objid(3) - Linux man page

## Name

init_mib, add_mibdir, init_mib_internals, shutdown_mib, netsnmp_read_module, read_mib, read_all_mibs, add_module_replacement, read_objid, snmp_parse_oid, get_module_node, snmp_set_mib_errors, snmp_set_mib_warnings, snmp_set_save_descriptions, print_mib, print_objid, fprint_objid, snprint_objid, print_description, fprint_description, snprint_description - mib_api functions

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNak12TENIczVRREZZRUc3d0lkb3BnY2NnGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARLmEArXEGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3VWTl9mTlRlZlRfMG1xekhwY1pCd0l3cjZfWTRIWHlEMDhhNUJzeGs2eFVEb3BCbS04Z0RXWHVDVVhEZDhzUTFuS0x5U2YtTGUwVU82ZTgxUnZjVUJQN2FEVjgwUnh3NnltOG5sM1duemcxclhzTWNWQ0lFVlVPd1NoV1lla0tVNUs0aXJ2WEVRbkdmaEdpSm5ta0N2RWFkSnhIMGNDNU45RG00VkEtM3BQRFBESy1BcFJRTVVReC1sMFBoWkh1anRwTjV4ZlhRaUY3WHh5NndHOVpsN2hYaWo5VW1IWXZpaUdIa2d4TXNRU25Ja1Q0SU9GajV3aW0yNXlOb1lZOS16QXVYXzRRczVRbWxSOFpyZFBNdUhfVXhHa2xhTmFNQzZ6SHpJQ09CY3R1TjMwR0w5VFc1YkpjNHNJZVp6bVFWSW4zVDdHelhyQXF5NGN5OW9QTEV6WHFTa2dIWTBHTGxxOWdoYi0xTnZVNl80TkZpcUpWZW5USUNiR2dQU0ZnZDBwRXdoUGRFUy0tNnBwTnA1NWNHSzBydFRmeGZGekFsVFZrNlRfeVhpVDBMNy1mc0hTdE1MQi1RNkxBeHNFdkU5MVpnTHBnbFpCc1piN1pBTUhZMUhHWk9kcjExUjJ0M054UW9ZbVNrcGpyRE1FWDJjeGNyOTQ5MTdZZ285cG9GYmxKWnFTd0F4Qjk0bS1iR2NOZ1FmN25KdXBVNC0xb0ZhaXJSLWo4VlVtVnpBWGJxOVVrVEYxUFlzZTU5MmYyRnhYSXlJRWY1NEg1RmRxR1N6akw2c2Nmb000cHNwZDFyV004eGJDZXU1RzE3MFdnaEctV2xPaE1jNXRES2Y2Y21nZWRINTVFMmdFdnZtVHNTMUdia2NxdVdQa0s5S2czLWY2SERxTEVOVkw4Q1RXQWZsM1lfd3BGMjFCZ0ZWR3VVVzNqQjlFM2tsLWxjTHViVGpFMk5tNlpLbmg0Mm42YzJHakdEX2t2Q1VIT1hjOWY3Y3V4YW1LOEtHTFlJSHBRWWdhUDJoSnVOZGFQYk5mZDBXSDRPZUFCOFBxdTNFNjUyeUpwQktDMmczS0pYUENRd1VDbzNMYkxGbF9aMGgyYmdTdWtNSUtGc3p0aVN1Z3RIUnZWblRnbXY2bktGNTI0OGFOTnBDN1l3Q1NYUWIzQXd3YVpvNWZvUWVTTkQwdmMyX3oyY2pCU2p1Vk1scFpNVXZmOXZvQUh4WmJwbnhqZ2NQaVc5cWR0emZPRkVpZERnN0tNRzM5N21QOFpramtUS0lvZWFtdW1JZ2hDeFNxSzNnVGZDVlZlRkRVZlRhY1g5TzUyY09kX0MzOEttNHpJM3ZqenEtSHdnTFZCc3gyaWZfaXpHYXRTSm9mYUFwQ0c5bnUtSXVYcGtZSmJhT1lfdnk1OXN2Y2tOYk9MeVF6aGxZUXU2UFY3aG1Sa2dHUFJaLWZFd3FuRXg3MUp2aFNzYUw0cDdTWjhTR3JNcmYzV3ZIc0tLU1F3Ny1ISjJMSDU2Z1ZzWGV2NTlUejRLQnFZZDFCQWdIdFFaR1JKYnU3bFZ1QWpTVW9kZF9vcHc3LWhpWTd1TkRPLW9WdUFWNjlVWjBwSjFhMEYwcm1yZ3JVTnJZZENQLUtpclNLMnNyWS01OVlsNGRMMGF6aEpjUEE3RldndFRmdDFoR3hLdXhiMUdDV1g2T2l4M0ozRlFPRGtJUmJRM18yeEhDQTlnZ0FHTkhIbHVlVUlMeGl4cGhmMzJwUnRkQjNwOWx0cV92ZVJ5dlplZ1liNS0zUVgyeDhSN0NzS0FPcUg1UWdzVzMxRUd6TVAxMHBEZHFBSU45Wi1YMGRfakxhLXEyOWhOYUZYTUUmc2FpPUFNZmwtWVF6SGxZNllKMHhWUDJiYVYzMjYtaGU3dVVGMkxVQ3EtWi1aZU1xdWswSWVxdVpTUWFvVWhOT0JLVF9JcHVPN1NMbTlGMjVYVnpBbHFUdkw5TXQzTXZhSlUtdE1YU2NJWmNXQXRKeWlPQXF3Wlo4eEkwbXZVZXNSQ2hFM3BZeUxjbWF0WGNveGVYaE51V294OXVteFdfeFJGRlhLWmdXRW1mM0tad3E5QVlXUzYxOTVlNnkyOFY0OGc3VFYzVElsaXFUN1lJekNZWlZxVmhCanZvMHRZT3dNNUhmZXZtak9MM282dEpxZlEwWk5FdXZRNnhRcjZwaHNnQ1Qta0hCUDZGOTNIekNNNlMydXBPODRWbWxOc0FLMXRsWHNuTmlRcmFDUVItVG4zVkZlZnJBdnd3YjQ3QXRYSzNPNnpCempEQTJkWGxzS2lxUTJzeEZPSnhocjVsQW1sUSZzaWc9Q2cwQXJLSlN6TWpKZlQxaGwwb2tFQUUmY2lkPUNBUVMwZ0VBQmF1Z2ZRV0VHNkRqb2M4akhfb1VMelJFWUlKVWVYUDNFVm5PR05obkZmY3hVZ2tTeWh0eE84MEx3aFl3R3Y3YjZGaVNRNTN1MkQ4YklyUXdOWFhBQS1KeWQyS1otSlFXU3N0elRQeld3TE9jSjNWeXZ2SUktZUd2Z0FDSURQeEREUUNUTDExNHBrM1pZeWhPN2pTN3RjdFJHbmZDaUNuNTBRa1dkWjh2MWdGcG5kSUV6eHJQN1Jkd29UcjJBaXZTMmpnTmxiNTFzeFdTMEs5bVdKc21nYTRjeEV6N0NSX0wtR1BQWlUyNkkwYTltOWhWcVBYMVk2bW9KZVg2WUdHVlhvNW95Uk9VNlpPSU44UFYxVHBMTjJrWUFREgAaACABKAAwBDgAGh4KGkNNak12TENIczVRREZZRUc3d0lkb3BnY2NnEAU" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgE_6_b8CaojaM4GNvMcPorHykAee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE3gFP0Hhc3dPR80lMZaNQCm0hxzscmNwuYNG7FT848RJwsZS5D3kOSV2mWeymaOliKX2GzbbM1O-BaYJ43QnKYp6DkM8o8GhU8sQ7f4bRhZxrM1Ffu00VdtAd7b-F3UtgYB2ONOaByQdB_oubkI0G6uSPAr-T92lzTvqOnerseL_uzCDC87C02oKbBmUxVwj67CsRGWCI7Yv4MwBDMni6nfPWMqN965ik_cqOJDUS74nhiPF2dFZnX_DXlUp7pKarQZgXLpdb_LjgkC07FXHp6lxUM_V9Hl7stVRRHSt1XInABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliur7ywh7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjh0rywh7OUAxWBBu8CHaKYHHLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE&num=1&cid=CAQS0gEABaugfQWEG6Djoc8jH_oULzREYIJUeXP3EVnOGNhnFfcxUgkSyhtxO80LwhYwGv7b6FiSQ53u2D8bIrQwNXXAA-Jyd2KZ-JQWSstzTPzWwLOcJ3VyvvII-eGvgACIDPxDDQCTL114pk3ZYyhO7jS7tctRGnfCiCn50QkWdZ8v1gFpndIEzxrP7RdwoTr2AivS2jgNlb51sxWS0K9mWJsmga4cxEz7CR_L-GPPZU26I0a9m9hVqPX1Y6moJeX6YGGVXo5oyROU6ZOIN8PV1TpLN2kYAQ&sig=AOD64_1mnMnIPrne6-__xOy_9a5VXPVvrQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgE_6_b8CaojaM4GNvMcPorHykAee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE3gFP0Hhc3dPR80lMZaNQCm0hxzscmNwuYNG7FT848RJwsZS5D3kOSV2mWeymaOliKX2GzbbM1O-BaYJ43QnKYp6DkM8o8GhU8sQ7f4bRhZxrM1Ffu00VdtAd7b-F3UtgYB2ONOaByQdB_oubkI0G6uSPAr-T92lzTvqOnerseL_uzCDC87C02oKbBmUxVwj67CsRGWCI7Yv4MwBDMni6nfPWMqN965ik_cqOJDUS74nhiPF2dFZnX_DXlUp7pKarQZgXLpdb_LjgkC07FXHp6lxUM_V9Hl7stVRRHSt1XInABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliur7ywh7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjh0rywh7OUAxWBBu8CHaKYHHLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE&num=1&cid=CAQS0gEABaugfQWEG6Djoc8jH_oULzREYIJUeXP3EVnOGNhnFfcxUgkSyhtxO80LwhYwGv7b6FiSQ53u2D8bIrQwNXXAA-Jyd2KZ-JQWSstzTPzWwLOcJ3VyvvII-eGvgACIDPxDDQCTL114pk3ZYyhO7jS7tctRGnfCiCn50QkWdZ8v1gFpndIEzxrP7RdwoTr2AivS2jgNlb51sxWS0K9mWJsmga4cxEz7CR_L-GPPZU26I0a9m9hVqPX1Y6moJeX6YGGVXo5oyROU6ZOIN8PV1TpLN2kYAQ&sig=AOD64_1mnMnIPrne6-__xOy_9a5VXPVvrQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE)[天翼云-安全隔离版OpenClaw部署服务,低至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgE_6_b8CaojaM4GNvMcPorHykAee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE3gFP0Hhc3dPR80lMZaNQCm0hxzscmNwuYNG7FT848RJwsZS5D3kOSV2mWeymaOliKX2GzbbM1O-BaYJ43QnKYp6DkM8o8GhU8sQ7f4bRhZxrM1Ffu00VdtAd7b-F3UtgYB2ONOaByQdB_oubkI0G6uSPAr-T92lzTvqOnerseL_uzCDC87C02oKbBmUxVwj67CsRGWCI7Yv4MwBDMni6nfPWMqN965ik_cqOJDUS74nhiPF2dFZnX_DXlUp7pKarQZgXLpdb_LjgkC07FXHp6lxUM_V9Hl7stVRRHSt1XInABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliur7ywh7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjh0rywh7OUAxWBBu8CHaKYHHLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE&num=1&cid=CAQS0gEABaugfQWEG6Djoc8jH_oULzREYIJUeXP3EVnOGNhnFfcxUgkSyhtxO80LwhYwGv7b6FiSQ53u2D8bIrQwNXXAA-Jyd2KZ-JQWSstzTPzWwLOcJ3VyvvII-eGvgACIDPxDDQCTL114pk3ZYyhO7jS7tctRGnfCiCn50QkWdZ8v1gFpndIEzxrP7RdwoTr2AivS2jgNlb51sxWS0K9mWJsmga4cxEz7CR_L-GPPZU26I0a9m9hVqPX1Y6moJeX6YGGVXo5oyROU6ZOIN8PV1TpLN2kYAQ&sig=AOD64_1mnMnIPrne6-__xOy_9a5VXPVvrQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgE_6_b8CaojaM4GNvMcPorHykAee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE3gFP0Hhc3dPR80lMZaNQCm0hxzscmNwuYNG7FT848RJwsZS5D3kOSV2mWeymaOliKX2GzbbM1O-BaYJ43QnKYp6DkM8o8GhU8sQ7f4bRhZxrM1Ffu00VdtAd7b-F3UtgYB2ONOaByQdB_oubkI0G6uSPAr-T92lzTvqOnerseL_uzCDC87C02oKbBmUxVwj67CsRGWCI7Yv4MwBDMni6nfPWMqN965ik_cqOJDUS74nhiPF2dFZnX_DXlUp7pKarQZgXLpdb_LjgkC07FXHp6lxUM_V9Hl7stVRRHSt1XInABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliur7ywh7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjh0rywh7OUAxWBBu8CHaKYHHLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE&num=1&cid=CAQS0gEABaugfQWEG6Djoc8jH_oULzREYIJUeXP3EVnOGNhnFfcxUgkSyhtxO80LwhYwGv7b6FiSQ53u2D8bIrQwNXXAA-Jyd2KZ-JQWSstzTPzWwLOcJ3VyvvII-eGvgACIDPxDDQCTL114pk3ZYyhO7jS7tctRGnfCiCn50QkWdZ8v1gFpndIEzxrP7RdwoTr2AivS2jgNlb51sxWS0K9mWJsmga4cxEz7CR_L-GPPZU26I0a9m9hVqPX1Y6moJeX6YGGVXo5oyROU6ZOIN8PV1TpLN2kYAQ&sig=AOD64_1mnMnIPrne6-__xOy_9a5VXPVvrQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgE_6_b8CaojaM4GNvMcPorHykAee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE3gFP0Hhc3dPR80lMZaNQCm0hxzscmNwuYNG7FT848RJwsZS5D3kOSV2mWeymaOliKX2GzbbM1O-BaYJ43QnKYp6DkM8o8GhU8sQ7f4bRhZxrM1Ffu00VdtAd7b-F3UtgYB2ONOaByQdB_oubkI0G6uSPAr-T92lzTvqOnerseL_uzCDC87C02oKbBmUxVwj67CsRGWCI7Yv4MwBDMni6nfPWMqN965ik_cqOJDUS74nhiPF2dFZnX_DXlUp7pKarQZgXLpdb_LjgkC07FXHp6lxUM_V9Hl7stVRRHSt1XInABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliur7ywh7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjh0rywh7OUAxWBBu8CHaKYHHLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE&num=1&cid=CAQS0gEABaugfQWEG6Djoc8jH_oULzREYIJUeXP3EVnOGNhnFfcxUgkSyhtxO80LwhYwGv7b6FiSQ53u2D8bIrQwNXXAA-Jyd2KZ-JQWSstzTPzWwLOcJ3VyvvII-eGvgACIDPxDDQCTL114pk3ZYyhO7jS7tctRGnfCiCn50QkWdZ8v1gFpndIEzxrP7RdwoTr2AivS2jgNlb51sxWS0K9mWJsmga4cxEz7CR_L-GPPZU26I0a9m9hVqPX1Y6moJeX6YGGVXo5oyROU6ZOIN8PV1TpLN2kYAQ&sig=AOD64_1mnMnIPrne6-__xOy_9a5VXPVvrQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgE_6_b8CaojaM4GNvMcPorHykAee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE3gFP0Hhc3dPR80lMZaNQCm0hxzscmNwuYNG7FT848RJwsZS5D3kOSV2mWeymaOliKX2GzbbM1O-BaYJ43QnKYp6DkM8o8GhU8sQ7f4bRhZxrM1Ffu00VdtAd7b-F3UtgYB2ONOaByQdB_oubkI0G6uSPAr-T92lzTvqOnerseL_uzCDC87C02oKbBmUxVwj67CsRGWCI7Yv4MwBDMni6nfPWMqN965ik_cqOJDUS74nhiPF2dFZnX_DXlUp7pKarQZgXLpdb_LjgkC07FXHp6lxUM_V9Hl7stVRRHSt1XInABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliur7ywh7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjh0rywh7OUAxWBBu8CHaKYHHLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE&num=1&cid=CAQS0gEABaugfQWEG6Djoc8jH_oULzREYIJUeXP3EVnOGNhnFfcxUgkSyhtxO80LwhYwGv7b6FiSQ53u2D8bIrQwNXXAA-Jyd2KZ-JQWSstzTPzWwLOcJ3VyvvII-eGvgACIDPxDDQCTL114pk3ZYyhO7jS7tctRGnfCiCn50QkWdZ8v1gFpndIEzxrP7RdwoTr2AivS2jgNlb51sxWS0K9mWJsmga4cxEz7CR_L-GPPZU26I0a9m9hVqPX1Y6moJeX6YGGVXo5oyROU6ZOIN8PV1TpLN2kYAQ&sig=AOD64_1mnMnIPrne6-__xOy_9a5VXPVvrQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CgE_6_b8CaojaM4GNvMcPorHykAee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQmpAnVGdlCnv4M-qAMByAPLBKoE3gFP0Hhc3dPR80lMZaNQCm0hxzscmNwuYNG7FT848RJwsZS5D3kOSV2mWeymaOliKX2GzbbM1O-BaYJ43QnKYp6DkM8o8GhU8sQ7f4bRhZxrM1Ffu00VdtAd7b-F3UtgYB2ONOaByQdB_oubkI0G6uSPAr-T92lzTvqOnerseL_uzCDC87C02oKbBmUxVwj67CsRGWCI7Yv4MwBDMni6nfPWMqN965ik_cqOJDUS74nhiPF2dFZnX_DXlUp7pKarQZgXLpdb_LjgkC07FXHp6lxUM_V9Hl7stVRRHSt1XInABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliur7ywh7OUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwjh0rywh7OUAxWBBu8CHaKYHHLwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE&num=1&cid=CAQS0gEABaugfQWEG6Djoc8jH_oULzREYIJUeXP3EVnOGNhnFfcxUgkSyhtxO80LwhYwGv7b6FiSQ53u2D8bIrQwNXXAA-Jyd2KZ-JQWSstzTPzWwLOcJ3VyvvII-eGvgACIDPxDDQCTL114pk3ZYyhO7jS7tctRGnfCiCn50QkWdZ8v1gFpndIEzxrP7RdwoTr2AivS2jgNlb51sxWS0K9mWJsmga4cxEz7CR_L-GPPZU26I0a9m9hVqPX1Y6moJeX6YGGVXo5oyROU6ZOIN8PV1TpLN2kYAQ&sig=AOD64_1mnMnIPrne6-__xOy_9a5VXPVvrQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIyMy8sIezlAMVgQbvAh2imBxyEAEYASAAEgI22_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWYwmvt765_sgsXd4tu9qPg6ccr3oixS93RFU7-KK9juuqziAR3SkD5KsRZT_EKJzLr4LtiTwlgob0zQqYd_MDu8HUWAZH2-rbEuTJlGJV5cUBBqslKtQCTEG4g1l8Hf9fGaYSex_0y7HWc0Ygcv9Vsk11VeYjB6gDt_ziVH5x2N_kv1ne_XEgWcUbW57GpLoAcLzGRSJJfnGvsXlR9xSK7w1dAAielqv5LttoZvJmZgQcTDOBoKQJVzFK-2mPabH3k7x8Euvqqinpvti9bjpyGbRoPaYILmXJy3ts3UuQi4ZJ8UKbIgAmdfx_GSK_NcLSU44wv9n3CValEWOaBhzHYoUklIeGGt_UOgpm9UI8zyUhrkVHEn2CdW54uKVvRftIKqKzcoH2-8QGW0hLOzTaPEavEMOqCCu-_cM8Zi50-qSr7DHvRwAN0M9wwMfj3QxOamORzt8uf2kJu1gAHq_nnyPW9DOshbpKP4X1RB6kb0vgAUJguRUWNxtbnfo6LBtSARTVz5eOAJ16a6MB_wtVCt635zNE_vsfZlAoH7bpnMvVjvlsQu4elDJEg84PtEk1HfpBwkV2KKo5AiMmYT1FpX5NPrwxd0Li0PZTTfLBKznRGSiwbcKP4igiWL7JNmNz210fCFbrGZpNV-vm6n3pHomUdt6XxHnFcTPYHBuGKO9aUoq5iol3DoZH3_hdzPt5VDgHJoVa1xbvy6rJA_aaNNzmNw4KyfzDA-qOowRJMqbB8BTfIWwWmpK7aagCvlXSkCxcuoRdYFvrazEeJxqpDKpQ_Epque-IyckP0Xp6YJBUO2RztWClT-NfHbHFLBU4VLJKaZNn09iQk9aEHAqoZbqtXpoIOWFdExS9uKhc-mUJS7n7cNb9V6_0kgtE5VXzW64-VSs_Cfi00j-ioY_Hivb9-34fJpRC3FicZCcz3b9hWmYKqa9NTYqdt8x8V5IHYt8DJGzCjasS9Ke70cLxbYtHxiM0nbhv-GtGPITfVRrLvhpN1HnvqKy5_edsl3gowof0tIT3wAcTYz14g12dbcZvhQ4Ml6X_tFqmR9TB5Am4K6bh8nfxJd1SsBNVMu1hHjWXgo_ToiiYmL0JItRTNG5U11mSoy18TuZw1XuTlQehPJlWiyHwufETJDU1AAvn1_UW-AxnYLtPu5b-G0FQ6UYs37bN_UTVmNhc_ODw1XS-Hjt26zyOBudprXx53v1GFRUtK1aaA9NakZWhcGBUS_ctW-VSyXRNsjtsT89NhYmT0W1JpopOEk1zP3g2lGfuXA07XwPFXRVqTSLXg618kDRPpZyF7NU4oI1RTGly1Q9qtVgYRpGMGFkcfaqCZj9Q1ma6VSIoxBvdhtwHMc0tkXWM68I9YFJjvat63gGni2tTIuVnPwgh3Gd_JgM8Ad_fHiYBON_6VzWS3eJvV30zy6uUJOM2MfEtZOD75DQ_tx2vqn8Ct7R9iYS8GQ1-xzztBp-5cEWlnySOIIjagvlV_G3k-V5OypC6HWM_hAqfbGOVU6qrMWJS7nWcnxdHD3knIEZh6hYeSd4eF9eXX6royYf4ERxkZ5qpRGcifqudo_ZxYtB52N_thsEvblh44-7bcmX3a9cUVK4_AiZyoE9K47FlncYZq8PSg89XioDVC7VUPbs0isr9MgN-TxI8ogwDjqFfJaC74f5eZuMHfI4U7533t38fZC_rXIadnxXmc2rGMZaGCWHxoBZrqET4GG1kIlgP8lB_XiApbj1CMr44BMRLAakyeUHUdPyVxdBWtzNi27GknGt7I47S9JxtpWwy4_eSXVxOxhDPJeyvQLXai3AHRw3EHdtEZxiB4a0sCN0HJ4_MoU2UXmkuLoodjup6JTdYJoq2j_IMsSlXBgzOvKvYVX_bYkjZ46pu93HN7vZ3faRtGDN3QhxiatHSH9K0T8xOtX0qJCis7Byxn4FNN0-ADmd2kQPgmEyhhTCuIn3SwOCTrM_Nc_dMETYhrlABb0yfs-c0qmC8Fhr4neqDB2EuFRHm9VsSQISB4TZXnVqpKWzc1wvDPY0MWmRKSCXezw01fYpdT0xYyOJ1X05nwziHqA5SDELnSuVYv5DWx-FW0dOscvsCOmtAP0lM0zvzOzpjEPtAtN1bZrn9JjOv39d7v1Y8NT8d2CCoV2_DqoryG6or0aAMVbaO_MW0laim3IQq_ljFTDaZIucJ7etR0SlFPWkhQbC92ymJeExCot50Iv9_gORtgduzeDpwj4Wb6NlSAF_YuL3rclhdDNfeWeQeF0RPG-AbAmuCKoabYDOsKV7U65m6-8XOJsnw-UZwbl3swNzfPi9ZlvzB7stX4LqtdRoAVSawzuml6krrd090R5OQZxpXGFV9c75hCGIIg1z24LR2-f6Wk96PzeC9XfQ5ytudih8Iw0v2lghiKrKheVHJ98Vk8&opi=122715837)

**#include <net-snmp/mib_api.h>**

**void init_mib(void);**

**int add_mibdir(const char *** *dirname* **);  
void init_mib_internals(void);**

**void shutdown_mib(void);**

**Reading and Parsing MIBs**

**struct tree *netsnmp_read_module(const char *** *name* **);  
struct tree *read_mib(const char *** *filename* **);  
struct tree *read_all_mibs(void);**

**int add_module_replacement(const char *** *old_module* **,  
const char *** *new_module* **,  
const char *** *tag* **, int** *len* **);**

**void snmp_set_mib_warnings(int** *level* **);  
void snmp_set_mib_errors( int** *level* **);  
void snmp_set_save_descriptions(int** *save* **);**

**Searching the MIB Tree**

**int read_objid(const char *** *input* **,  
oid *** *objid* **, size_t *** *objidlen* **);  
oid *snmp_parse_oid(const char *** *input* **,  
oid *** *objid* **, size_t *** *objidlen* **);  
int get_module_node(const char *** *name* **, const char *** *module* **,  
oid *** *objid* **, size_t *** *objidlen* **);**

**Output**

**void print_mib(FILE *** *fp* **);**

**void print_objid(const oid *** *objid* **, size_t** *objidlen* **);  
void fprint_objid(FILE *** *fp* **,  
const oid *** *objid* **, size_t** *objidlen* **);  
int snprint_objid(char *** *buf* **, size_t** *len* **,  
const oid *** *objid* **, size_t** *objidlen* **);**

**void print_description(const oid *** *objid* **, size_t** *objidlen* **, int** *width* **);  
void fprint_description(FILE *** *fp* **,  
const oid *** *objid* **, size_t** *objidlen* **, int** *width* **);  
int snprint_description(char *** *buf* **, size_t** *len* **,  
const oid *** *objid* **, size_t** *objidlen* **, int** *width* **);**

## Description

The functions dealing with MIB modules fall into four groups - those dealing with initialisation and shutdown, with reading in and parsing MIB files, with searching the MIB tree, and output routines.

**Initialisation and Shutdown**

**add_mibdir** is used to add the specified directory to the path of locations which are searched for files containing MIB modules. Note that this does not actually load the MIB modules located in that directory, but is simply an initialisation step to make them available to **netsnmp_read_module** . This function returns a count of files found in the directory, or a -1 if there is an error.

**init_mib_internals** sets up the internal structures, preparatory to reading in MIB modules. It should be called *after* all calls to **add_mibdir** , and before any calls to **netsnmp_read_module** .

**init_mib** is a convenience function that configures the MIB directory search path (using **add_mibdir** ), set up the internal MIB framework (using **init_mib_internals** ), and then loads the appropriate MIB modules (using **netsnmp_read_module** and **read_mib** ). See the ENVIRONMENTAL VARIABLES section for details.  
It should be called before any other routine that manipulates or accesses the MIB tree.

**shutdown_mib** will clear the information that was gathered by **netsnmp_read_module** , **add_mibdir** and **add_module_replacement** . It is strongly recommended that one does not invoke **shutdown_mib** while there are SNMP sessions being actively managed.

**Reading and Parsing MIBs**

**netsnmp_read_module** takes the name of a MIB module (which need not be the same as the name of the file that contains the module), locates this within the configured list of MIB directories, and loads the definitions from the module into the active MIB tree. It also loads any MIB modules listed in the IMPORTS clause of this module.

**read_mib** is similar, but takes the name of the file containing the MIB module. Note that this file need not be located within the MIB directory search list (although any modules listed in the IMPORTS clause do).

**read_all_mibs** will read in all the MIB modules found on the MIB directory search list.

In general the parser is silent about what strangenesses it sees in the MIB files. To get warnings reported, call **snmp_set_mib_warnings** with a *level* of 1 (or 2 for even more warnings).

**add_module_replacement** can be used to allow new MIB modules to obsolete older ones, without needing to amend the IMPORTS clauses of other modules. It takes the names of the old and new modules, together with an indication of which portions of the old module are affected.
It can also be used to handle errors in the module identifiers used in MIB IMPORTS clauses (such as referring to *RFC1213* instead of *RFC1213-MIB* ).

**Searching the MIB Tree**

**read_objid** takes a string containing a textual version of an object identifier (in either numeric or descriptor form), and transforms this into the corresponding list of sub-identifiers. This is returned in the *output* parameter, with the number of sub-identifiers returned via *out_len* . When called, *out_len* must hold the maximum length of the *output* array. If multiple object identifiers are being processed, then this length should be reset before each call. This function returns a value of 1 if it succeeds in parsing the string and 0 otherwise.

**snmp_parse_oid** is similar, but returns a pointer to the parsed OID buffer (or NULL).

**get_module_node** takes a descriptor and the name of a module, and returns the corresponding oid list, in the same way as **read_objid** above.  
If the module name is specified as "ANY", then this routine will assume that the descriptor given is unique within the tree, and will return the matching entry. If this assumption is invalid, then the behaviour as to which variable is returned is implementation dependent.

**Output**

**print_mib** will print out a representation of the currently active MIB tree to the specified FILE pointer.

**print_objid** will take an object identifier (as returned by **read_objid** , **snmp_parse_oid** or **get_module_node** ), and prints the textual form of this OID to the standard output.

**fprint_objid** does the same, but prints to the FILE pointer specified by the initial parameter.

**snprint_objid** prints the same information into the buffer pointed to by *buf* which is of length *len* . It returns the number of characters printed, or -1 if the buffer was not large enough. In the latter case, *buf* will typically contain a truncated version of the information (but this behaviour is not guaranteed).

**print_description** , **fprint_description** , and **snprint_description** take a similar object identifier and print out a version of the MIB definition for that object, together with the full OID. The *width* argument controls how the OID is layed out.

By default the parser does not save descriptions since they may be huge. In order to be able to print them, it is necessary to invoke ****snmp_set_save_descriptions** (1)** *before* calling **init_mib** (or similar).

## Environment Variables

The main use of environmental variables with respect to these API calls is to configure which MIB modules should be loaded, and where they are located.

MIBDIRS

A colon separated list of directories to search for MIB modules.
: Default: /usr/share/snmp/mibs  
  Used by **init_mib** , **netsnmp_read_module** , **read_all_mibs** and (implicitly) by **read_mib** .

MIBS

A colon separated list of MIB modules to load.
: The default list of modules will depend on how the Net-SNMP software was originally compiled, but is typically: IP-MIB:IF-MIB:TCP-MIB:UDP-MIB:SNMPv2-MIB:RFC1213-MIB:UCD-SNMP-MIB:HOST-RESOURCES-MIB
: 
  If the value of the **MIBS** environmental variable starts with a '+' character, then these MIB modules will be added to the default list. Otherwise these modules (plus any that they IMPORT from) will be loaded *instead* of the default list.
  
  If the **MIBS** environmental variable has the value **ALL** then **read_all_mibs** will be called to load the full collection of all available MIB modules.
  
  Used by **init_mib** only.

MIBFILES

A colon separated list of files to load.
: Default: (none)  
  Used by **init_mib** only.

## See Also

**[snmp_api](https://linux.die.net/man/3/snmp_api)** (3), **output_api** (3)
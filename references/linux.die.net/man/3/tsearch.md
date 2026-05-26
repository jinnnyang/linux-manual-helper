---
title: "tsearch(3): manage binary tree - Linux man page"
source: "https://linux.die.net/man/3/tsearch"
---

# tsearch(3) - Linux man page

## Name

tsearch, tfind, tdelete, twalk, tdestroy - manage a binary tree

## Synopsis

```
#include <search.h>
void *tsearch(const void *key, void **rootp,                int (*compar)(const
void *, const void *));
void *tfind(const void *key, const void **rootp,                int (*compar)(const
void *, const void *));
void *tdelete(const void *key, void **rootp,                int (*compar)(const
void *, const void *));
void twalk(const void *root, void (*action)(const void *nodep,
                          const VISIT which,
        const int depth));
#define _GNU_SOURCE         /* See  feature_test_macros (7) */
#include <search.h>
void tdestroy(void *root, void (*free_node)(void *nodep));
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNPU3Fpc25QdFpRREZmSERfUVVkODNRQldBGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES2hAKyxBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2NmN4dlNLbmtZck9DcnZRYWpvY3NWNklDWWtUbGo2LVEwbXlvZ29ENnF4cGpvX2hYcFlfQTNpaDFSNlNBTTh0aWhrMHZoc0ZXcl9EVTRVV3FWMGwzOEVwN3gzTUlkVGFfLUpfelhCb2lwYUNFaXV0dm9yVUtNODNReHdrem5lNngzZ1lnSGVrNnJOcHhvN3d1XzlmbnBjTm5EYVFONE5FdUFnVmpnUGV6V3JfRFNTS0ZuYTgwVWdZTHE4aFdFdjI0c0RUQ1p1c0htWDhRSmdsNVhKN0pZbU9tUUZJMUVzVmV4Vnh5czBvQ2FPMElSaERMSHhQUzJTLWdLX3g2WnpGVTFucEgyVTJDOEc3N2w4STAxTElYUkg4dTlVZGZ2MWd2VjZIeDF5bTM1VGpVM29jdmpaZG1WRW1yZWtjR180YkUwYUFxdnpKNkdXclNkaDZTZWhhNHI0N0w5YW5WZWNNSVFETDAyRzF1TW94UUxSbGNpVXNCckRrcGhvbWJWOG5DQUd3TV9zbFNXZjVzaXc4TjcwRE13M0JKRDBTRVZxemFpRkxlOXBGWmlMdWtIcTlVSWhUVlJBUnRXcDZrblM1ellyYjhRMHl4NU80cm16U0F4cUJuVGEzQ0t5T1ptTmZvUG5NNFQxZjNYMFJpYURHWGcwbm5kdnY3RFRVQTh1WmJhMC1vd2laYUVsbDBlS3VGSFNmQWVkdF9DN1U4NkhnU2RxZFhfX1BKRVpmLS04Y3VQcDgwV1dOaXc5U1ByMjY2OWtYVjg0WlJsaEdfVW5QNmpBMjYyaXZpOUVRbmJTal85dTlhaS00VG9YdmdOZGs3R2VTeVgyc1pMZjl0OFZnNEVkdk5OUVRta1QzTmZkVkF5STRNaHVDMUFMQmt4VXR4N0ZpTTE0R2JtM0l5OVAtZnZyeEpHbTBfX0hlU3E5N0RFQmhGYWVRVXFxREU0UkkzamFkWlZ3S2VkRU9xWmxfUnNHQUlBUWlSTWxCRDhVS2ROc1RjUlphVEVYMUxxWUJWRE9EMUVQSGpuV2hIZmgxLXdISEdtTjNQSGFBM0pUcVFMaWNINC1DdFRIanpscjNXNy15VkFkR0RpbWRQVnhlQTI1aTJ3ODZCUm1ZVGdpcmNCS0FBNExCa3h2Y256djlGQW9SaWdhY3dvUjNCRmtncXlCS0I3OElZZUQ2YW5RbnJGMTRsazhxRmhYS0JTcFFOQUEtRjBkSzUzRzA5NFVaYXFfeGVpcFpUQkprdnZJeS1waHRqTFd4b2lVRDViblNvbWE4bThiOWZscWdldERoYXlOXzRXUzNTYmw1WkZHSmw3b1cyU0FqTGlIbkxiVkozMVJVTkx6X2FudHJuNmZaYzVuNjN2aElCMnNJQzE5elRTMWpmcEhRTjItbXZqbnF6N2NrQVNjNFB2NDFUVXhSYTNHMFZDU056R2JGMmo3aGIzX00tZnhMcVVFRlAzdDV1WlB4TzFCQ2NMeGVvb0lDY1otbjQ0S0dSRm1mMnZHZE1lZjdTUVpSS0JvUWRmYWZtNmd0RTVlTlFObHY4bmRTRnJhSGNwN1F2ZUFqbmM4UGZqOThCWDN1bEYxNmMweFFibzN3eDBrYzUxdHJvdGtpX1Y1N1k0ZjhOQWxubEw1Tm5mcnpvRVpydnVfRHpoOFg5RWhIZWowTzZISU9HbXlsaS1ZNU9XVEpicF9HcHBVeFlOSjlicVA2QkZ0eGo2VFc5RXZRUjhUY2hoQ243NjFNb3BVVURaTE5kck9UZEtjc3dPaG03WDRNVXZYeWJSVjdPR250TVZsY0ZNNkZiOE9qZUp6T05DYkRJSlAtdzEtc205MWJSdjdnJnNhaT1BTWZsLVlTMDFlMGFwczNZWlhBa203X2pQcTIyY1kydS1jYmk0WFExOXl5TzRrcmx5MmVEc1VfcFBHRHoxa0VHZjVxSFhVV2lXdFFZNkMyU0R3OFprRU9wZDVSc1JtY21TX19pdkJrVnlpTVRNZGpMOWV5SHFhUkFYeUVUclJJZDlMSHQ1cGJYU0xmZ28taTI5elRCRXdHck91S2ZpbFE0OGNmTzJST2kzQm1aTWlnSmI3RDZXcFRxaEdFMXZSWGk0aU0td05VTUpSTzdUeGN4M0QxRTQxMnF1cmJNT0JMNi0zTnAtSTFkakU0VWtTcEt1ZWRNTnZnMVRSbk5Iall5S0NVbU1zTHBacTRvTm1jNTI4d2FScWhwb1FpSmZ3M1Z2UzdLa1Bfa0ZIQWx5ZHNCV3VUbHVqVjdEWktaNjk0bjFjRDJKWXp2Y2hXcTFYYVBCcXl4Z2tJOXY4Y3lMZyZzaWc9Q2cwQXJLSlN6UElZU2gtbEZDb3FFQUUmY2lkPUNBUVMwUUVBQmF1Z2ZVclBvNUVCX3Q0RE5NaVlITlA3UktjVF9PQlF1cmNualhyRVNEeUs1Zl85MWs1YnR1dEZwcndyZnFBVGdvZG5ZaXVSLWRFQUVqVnhMeVl5TklOVEI0aTBlVmhaWUZxQ09feFJLT1FjR0c2c0Z2MzlVZjdvQXV4R2JsZGRtdjlwb2hnY2JuZXhmNGdLbVB5YlJ2RXEySEJTMjd5WTZZS1pUNDFDV090R0ItbEpsdE5kYUZLMFFHNWZpQUktWFFib242ZDNaaG1GWmpWWlJ5NjVOUUszOG5pYWFNUS1CZ2F1WVJneTN5a0hNUDBKZmQ4cFZEWXBnMVJlYnllNW9mSzFQTG9qUUh2dmI4cmhHLTJ1cHhnQhIAGgAgASgAMAQ4ABoeChpDT1NxaXNuUHRaUURGZkhEX1FVZDgzUUJXQRAF" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEzgAIBgEauSaEfGH998P8-mFwAWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpApe6sBpIv4M-qAMByAPLBKoE2QFP0LpCcVNHLOYinTn70yPAv4r-Gcy6VzAI1Qov1EteFGA5JnaDI8M9Rvii3vzNucAbeZ6-6lo7EGEPrJLCHMqxrx9KvNijh8TwAlwQmwWP66xRT_Ni-FdIavGeN-K6Cf8hS2r_tQigbKs-hm-3JNbPA4egc3h-ZSgfORhNI1ySUTGruhAKnFiFBklO4vPe4aFR6Hz6qw1LmzY9GzfWrMZgf4yStwQxp8A0Voo6fjLHMgAa13bPFjMaM5z1E2DOV7d1rYqki3e3-3B3yWOisePG46mtlpzbbDG-wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY3IuKyc-1lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0LCKyc-1lAMV8cP9BR3zdAFY8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE&num=1&cid=CAQS0QEABaugfUrPo5EB_t4DNMiYHNP7RKcT_OBQurcnjXrESDyK5f_91k5btutFprwrfqATgodnYiuR-dEAEjVxLyYyNINTB4i0eVhZYFqCO_xRKOQcGG6sFv39Uf7oAuxGblddmv9pohgcbnexf4gKmPybRvEq2HBS27yY6YKZT41CWOtGB-lJltNdaFK0QG5fiAI-XQbon6d3ZhmFZjVZRy65NQK38niaaMQ-BgauYRgy3ykHMP0Jfd8pVDYpg1Rebye5ofK1PLojQHvvb8rhG-2upxgB&sig=AOD64_0rQ6SaynizEUjP6-0NZdix4_noDQ&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEzgAIBgEauSaEfGH998P8-mFwAWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpApe6sBpIv4M-qAMByAPLBKoE2QFP0LpCcVNHLOYinTn70yPAv4r-Gcy6VzAI1Qov1EteFGA5JnaDI8M9Rvii3vzNucAbeZ6-6lo7EGEPrJLCHMqxrx9KvNijh8TwAlwQmwWP66xRT_Ni-FdIavGeN-K6Cf8hS2r_tQigbKs-hm-3JNbPA4egc3h-ZSgfORhNI1ySUTGruhAKnFiFBklO4vPe4aFR6Hz6qw1LmzY9GzfWrMZgf4yStwQxp8A0Voo6fjLHMgAa13bPFjMaM5z1E2DOV7d1rYqki3e3-3B3yWOisePG46mtlpzbbDG-wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY3IuKyc-1lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0LCKyc-1lAMV8cP9BR3zdAFY8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE&num=1&cid=CAQS0QEABaugfUrPo5EB_t4DNMiYHNP7RKcT_OBQurcnjXrESDyK5f_91k5btutFprwrfqATgodnYiuR-dEAEjVxLyYyNINTB4i0eVhZYFqCO_xRKOQcGG6sFv39Uf7oAuxGblddmv9pohgcbnexf4gKmPybRvEq2HBS27yY6YKZT41CWOtGB-lJltNdaFK0QG5fiAI-XQbon6d3ZhmFZjVZRy65NQK38niaaMQ-BgauYRgy3ykHMP0Jfd8pVDYpg1Rebye5ofK1PLojQHvvb8rhG-2upxgB&sig=AOD64_0rQ6SaynizEUjP6-0NZdix4_noDQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEzgAIBgEauSaEfGH998P8-mFwAWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpApe6sBpIv4M-qAMByAPLBKoE2QFP0LpCcVNHLOYinTn70yPAv4r-Gcy6VzAI1Qov1EteFGA5JnaDI8M9Rvii3vzNucAbeZ6-6lo7EGEPrJLCHMqxrx9KvNijh8TwAlwQmwWP66xRT_Ni-FdIavGeN-K6Cf8hS2r_tQigbKs-hm-3JNbPA4egc3h-ZSgfORhNI1ySUTGruhAKnFiFBklO4vPe4aFR6Hz6qw1LmzY9GzfWrMZgf4yStwQxp8A0Voo6fjLHMgAa13bPFjMaM5z1E2DOV7d1rYqki3e3-3B3yWOisePG46mtlpzbbDG-wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY3IuKyc-1lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0LCKyc-1lAMV8cP9BR3zdAFY8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE&num=1&cid=CAQS0QEABaugfUrPo5EB_t4DNMiYHNP7RKcT_OBQurcnjXrESDyK5f_91k5btutFprwrfqATgodnYiuR-dEAEjVxLyYyNINTB4i0eVhZYFqCO_xRKOQcGG6sFv39Uf7oAuxGblddmv9pohgcbnexf4gKmPybRvEq2HBS27yY6YKZT41CWOtGB-lJltNdaFK0QG5fiAI-XQbon6d3ZhmFZjVZRy65NQK38niaaMQ-BgauYRgy3ykHMP0Jfd8pVDYpg1Rebye5ofK1PLojQHvvb8rhG-2upxgB&sig=AOD64_0rQ6SaynizEUjP6-0NZdix4_noDQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEzgAIBgEauSaEfGH998P8-mFwAWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpApe6sBpIv4M-qAMByAPLBKoE2QFP0LpCcVNHLOYinTn70yPAv4r-Gcy6VzAI1Qov1EteFGA5JnaDI8M9Rvii3vzNucAbeZ6-6lo7EGEPrJLCHMqxrx9KvNijh8TwAlwQmwWP66xRT_Ni-FdIavGeN-K6Cf8hS2r_tQigbKs-hm-3JNbPA4egc3h-ZSgfORhNI1ySUTGruhAKnFiFBklO4vPe4aFR6Hz6qw1LmzY9GzfWrMZgf4yStwQxp8A0Voo6fjLHMgAa13bPFjMaM5z1E2DOV7d1rYqki3e3-3B3yWOisePG46mtlpzbbDG-wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY3IuKyc-1lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0LCKyc-1lAMV8cP9BR3zdAFY8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE&num=1&cid=CAQS0QEABaugfUrPo5EB_t4DNMiYHNP7RKcT_OBQurcnjXrESDyK5f_91k5btutFprwrfqATgodnYiuR-dEAEjVxLyYyNINTB4i0eVhZYFqCO_xRKOQcGG6sFv39Uf7oAuxGblddmv9pohgcbnexf4gKmPybRvEq2HBS27yY6YKZT41CWOtGB-lJltNdaFK0QG5fiAI-XQbon6d3ZhmFZjVZRy65NQK38niaaMQ-BgauYRgy3ykHMP0Jfd8pVDYpg1Rebye5ofK1PLojQHvvb8rhG-2upxgB&sig=AOD64_0rQ6SaynizEUjP6-0NZdix4_noDQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEzgAIBgEauSaEfGH998P8-mFwAWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpApe6sBpIv4M-qAMByAPLBKoE2QFP0LpCcVNHLOYinTn70yPAv4r-Gcy6VzAI1Qov1EteFGA5JnaDI8M9Rvii3vzNucAbeZ6-6lo7EGEPrJLCHMqxrx9KvNijh8TwAlwQmwWP66xRT_Ni-FdIavGeN-K6Cf8hS2r_tQigbKs-hm-3JNbPA4egc3h-ZSgfORhNI1ySUTGruhAKnFiFBklO4vPe4aFR6Hz6qw1LmzY9GzfWrMZgf4yStwQxp8A0Voo6fjLHMgAa13bPFjMaM5z1E2DOV7d1rYqki3e3-3B3yWOisePG46mtlpzbbDG-wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY3IuKyc-1lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0LCKyc-1lAMV8cP9BR3zdAFY8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE&num=1&cid=CAQS0QEABaugfUrPo5EB_t4DNMiYHNP7RKcT_OBQurcnjXrESDyK5f_91k5btutFprwrfqATgodnYiuR-dEAEjVxLyYyNINTB4i0eVhZYFqCO_xRKOQcGG6sFv39Uf7oAuxGblddmv9pohgcbnexf4gKmPybRvEq2HBS27yY6YKZT41CWOtGB-lJltNdaFK0QG5fiAI-XQbon6d3ZhmFZjVZRy65NQK38niaaMQ-BgauYRgy3ykHMP0Jfd8pVDYpg1Rebye5ofK1PLojQHvvb8rhG-2upxgB&sig=AOD64_0rQ6SaynizEUjP6-0NZdix4_noDQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEzgAIBgEauSaEfGH998P8-mFwAWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpApe6sBpIv4M-qAMByAPLBKoE2QFP0LpCcVNHLOYinTn70yPAv4r-Gcy6VzAI1Qov1EteFGA5JnaDI8M9Rvii3vzNucAbeZ6-6lo7EGEPrJLCHMqxrx9KvNijh8TwAlwQmwWP66xRT_Ni-FdIavGeN-K6Cf8hS2r_tQigbKs-hm-3JNbPA4egc3h-ZSgfORhNI1ySUTGruhAKnFiFBklO4vPe4aFR6Hz6qw1LmzY9GzfWrMZgf4yStwQxp8A0Voo6fjLHMgAa13bPFjMaM5z1E2DOV7d1rYqki3e3-3B3yWOisePG46mtlpzbbDG-wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY3IuKyc-1lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0LCKyc-1lAMV8cP9BR3zdAFY8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE&num=1&cid=CAQS0QEABaugfUrPo5EB_t4DNMiYHNP7RKcT_OBQurcnjXrESDyK5f_91k5btutFprwrfqATgodnYiuR-dEAEjVxLyYyNINTB4i0eVhZYFqCO_xRKOQcGG6sFv39Uf7oAuxGblddmv9pohgcbnexf4gKmPybRvEq2HBS27yY6YKZT41CWOtGB-lJltNdaFK0QG5fiAI-XQbon6d3ZhmFZjVZRy65NQK38niaaMQ-BgauYRgy3ykHMP0Jfd8pVDYpg1Rebye5ofK1PLojQHvvb8rhG-2upxgB&sig=AOD64_0rQ6SaynizEUjP6-0NZdix4_noDQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEzgAIBgEauSaEfGH998P8-mFwAWe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpApe6sBpIv4M-qAMByAPLBKoE2QFP0LpCcVNHLOYinTn70yPAv4r-Gcy6VzAI1Qov1EteFGA5JnaDI8M9Rvii3vzNucAbeZ6-6lo7EGEPrJLCHMqxrx9KvNijh8TwAlwQmwWP66xRT_Ni-FdIavGeN-K6Cf8hS2r_tQigbKs-hm-3JNbPA4egc3h-ZSgfORhNI1ySUTGruhAKnFiFBklO4vPe4aFR6Hz6qw1LmzY9GzfWrMZgf4yStwQxp8A0Voo6fjLHMgAa13bPFjMaM5z1E2DOV7d1rYqki3e3-3B3yWOisePG46mtlpzbbDG-wATz44vv3gWIBe3r-41YoAYugAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY3IuKyc-1lAOxCZXH0yzIyfNHgAoBmAsByAsBgAwBqg0CQ07IDQHqDRMI0LCKyc-1lAMV8cP9BR3zdAFY8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE&num=1&cid=CAQS0QEABaugfUrPo5EB_t4DNMiYHNP7RKcT_OBQurcnjXrESDyK5f_91k5btutFprwrfqATgodnYiuR-dEAEjVxLyYyNINTB4i0eVhZYFqCO_xRKOQcGG6sFv39Uf7oAuxGblddmv9pohgcbnexf4gKmPybRvEq2HBS27yY6YKZT41CWOtGB-lJltNdaFK0QG5fiAI-XQbon6d3ZhmFZjVZRy65NQK38niaaMQ-BgauYRgy3ykHMP0Jfd8pVDYpg1Rebye5ofK1PLojQHvvb8rhG-2upxgB&sig=AOD64_0rQ6SaynizEUjP6-0NZdix4_noDQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI5KqKyc-1lAMV8cP9BR3zdAFYEAEYASAAEgIAY_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXCl7zwBJw4McwFc-VX9UnzaQgtEJKvNzeuLyGVAoZGekRMCAncrEpLwp62KNP6Rhys6svtyOBbRU78B8ahcLSJa_K5EN625mS1riT9ZP0PsBGd62GNrsf0bcZMuyvoHG4G9Bl1QK9goUUbrQqnE0udzY-SJisG1jaj3CqUitX9Q7umQcq1-Nfo57aU9rexfJyzV1dxEmQOOstgvYfDm2IibWM7zXjt5HPnbxMHZkEcFQofWfLjOHVsZFVD50sBLASpLaUOyxFhfd-cz95YFI_hZl1WiC4uamDqP2eBsrMREh5Ilj8gZEWcmIyWjB2EWP6CpKJzFEpAQDXL32WeTCTvJnFHtsF1szMkbU2QKzmlOigcfhF1Wxt0lR6dCTMLpKj4l-hodMR6YSsfw-e1UhfQl95sXfDCH4zV94TxIFq6-ELZwvuuC0kPH9wY-B7RnyCL_904chWJET-QhYqOeZWb5Df2m7IbGaLwRmSQ6-KqR3D9UeWAMYLIH_3Yx6xhz_2NSleFBvCMLCuU5QCwF8iASQ9B6etrh5nTYlOB3vPSOdxBx10XbEoxUCIW1GGwXRITkIbT8Cjuz07ohNNiIeun05tuWtdI9Lno6_zf5fGY5ViqVD1SokpDTQ97hfe1-X8jpssIv8oG-llQ9Sd9BNWrAb9uNvsM7o2JG0A_cRO6wmwcdrlwnwm5hfUO-pLSaxky42Pqvq8KVKBRsrss3ltmqIvE7TKmYmVAv97-rBBjOAn356uiF8TKXi6cQkWMD-CZPxthszZyB4QQsAdNfHO8gW__4r32FYuzAfC9v83ORsXuEi0b33UAXcrocuT717X1Jpq0BCZZlbFGCl_A3HLq5lez-6TVg8PuKo6fOv4YUtQV0rjrPKmk5eEaWnsQ3B5KlxzSljQSFxx2M8bpedSOPPb-ZhikpJ_3uP-hg_WFxeDDKXAOwdb--qOszvk3pAO8krVn06P5ubw_TSRNp6U-L3AjBrYWJ8wNqryBNVr_u6U52Sexj7CLRwdzD-YcJc0lJqBW3uLaLTj7B5jk6GmsPxezWp-UmxsiBOrXf6mZHO8c1AenyCE6VXZxsIOInRQbCojqL35XRAthkVRpGtib2BshYZyIbe-FdMSr77nw_j42gnNeX5qKlVPw9tyc5_PuUWa6aqJVgi-li-J-6T9zltqfkxp9D0hBuEx0PpUhRZxezzPOUg7hJZ0avFdz-8GaTaNQdEr0rr9pqPjPLqgyiEOiE5dK8alyF7KtM-quLuEeU1hUSfwZn8bXDOLdc-JoS_bHXVcR1FaGwb894OxmzVBP_1mmV03Dh44_eDP-DT-Z7mSYn3scXjVuSE3W0aHG9mK6Ogijgi0ho-89ehyWPCmeGv-BNRSubmWlib-ZX_rBzCwnRG3L9I4SOgOh2D-hRAVRTHfARbfiOWGm5Ufl2qr7XWcXvkwXEHfUMp4iUEdOgg37oQte8tXFMD4461R22vqc1PYMo6BktY9aw1I2xHxvF6w9VVyhupJ4Vaz6k7VBJ30Ayb_-buzZCz8gdh2ISreXZ_9G3rwNtNV5Y11iEszDkA63EzwgLHa_Jtgkhpx0fhOnyxCy53OdVVIQgnMq0_RwyOKJKoa9_4ge2Ns59cWLAqywMDq3HGnUEKIXCMSGbrZTKWn3nJ_OcWDb72jjZLfUpNa57BempvEOLzWMT4qZ0JAVCNYGX1n7lPV4yIDz_QuDOjLQ3UocBw3lLwFyg4MkDHlXltCwWTIRq6G4xDW2m2nUkggHzeMyUBK8y7_g2CfzdnaUQ774SD1n8AMzyVq3hHjxRoD7gw8eUFLHWhdqLxrhduuHtUp_ifEJZbEW6C1Y4AYMXaYDCv3Yrbo-7CvGiZ7nvn9baSLy4CmlwwU_As34vDqPZevZ7fkRXo_8nHwSIWK-MPQliwg4a6MSD4J-dyCZAGfqd_gL4GyfkQfcb0-y_HeXwU4wTpB6HzlwQCdk0t9FjlR6vfD01WoQgOlc1veK04Gbqf-lf_ROiojW6V-FZpQaMpoko2ixxwo5hiUT5R0XH5Ppvzya-Ma6UM8kWPPQZMs7Z6ZjZED2CE4UF2Jf7RIsvcDwk2GhT_2ju6nmJgXA-wJ4SV5xiGcCyFC-qLmWmxwSgc0DecO7PmVvgtHDsbGnqTxDciMJRPYsTCxNXAz_qOQHhD0ePHN69DYNkhOLvztzDScPtDqHu92RaGOuYEPgua-OyAglK59_b554F-M4WmgqNO9ZP3KOVuBD83b4m_EuldWIEuMDEW_cKA3cjIP7lDIaNFjTRHe3X--oP9p072SDecnAXcvk36_nv86enUGE_Mv3F5715O0F302qljKLrgPoBuiPXDiaAOJHY2USKWcp1Coip8fVIhqDfGBPdSGr_PpRJLg0usvvtk5o-oYApSD-iTpAJA&opi=122715837) **tsearch** (), **tfind** (), **twalk** (), and **tdelete** () manage a binary tree. They are generalized from Knuth (6.2.2) Algorithm T. The first field in each node of the tree is a pointer to the corresponding data item. (The calling program must store the actual data.) *compar* points to a comparison routine, which takes pointers to two items. It should return an integer which is negative, zero, or positive, depending on whether the first item is less than, equal to, or greater than the second.

**tsearch** () searches the tree for an item. *key* points to the item to be searched for. *rootp* points to a variable which points to the root of the tree. If the tree is empty, then the variable that *rootp* points to should be set to NULL. If the item is found in the tree, then **tsearch** () returns a pointer to it. If it is not found, then **tsearch** () adds it, and returns a pointer to the newly added item.

**tfind** () is like **tsearch** (), except that if the item is not found, then **tfind** () returns NULL.

**tdelete** () deletes an item from the tree. Its arguments are the same as for **tsearch** ().

**twalk** () performs depth-first, left-to-right traversal of a binary tree. *root* points to the starting node for the traversal. If that node is not the root, then only part of the tree will be visited. **twalk** () calls the user function *action* each time a node is visited (that is, three times for an internal node, and once for a leaf). *action* , in turn, takes three arguments. The first argument is a pointer to the node being visited. The structure of the node is unspecified, but it is possible to cast the pointer to a pointer-to-pointer-to-element in order to access the element stored within the node. The application must not modify the structure pointed to by this argument. The second argument is an integer which takes one of the values **preorder** , **postorder** , or **endorder** depending on whether this is the first, second, or third visit to the internal node, or the value **leaf** if this is the single visit to a leaf node. (These symbols are defined in *<[search.h](https://linux.die.net/include/search.h)>* .) The third argument is the depth of the node; the root node has depth zero.

(More commonly, **preorder** , **postorder** , and **endorder** are known as **preorder** , **inorder** , and **postorder** : before visiting the children, after the first and before the second, and after visiting the children. Thus, the choice of name **postorder** is rather confusing.)

**tdestroy** () removes the whole tree pointed to by *root* , freeing all resources allocated by the **tsearch** () function. For the data in each tree node the function *free_node* is called. The pointer to the data is passed as the argument to the function. If no such work is necessary, *free_node* must point to a function doing nothing.

## Return Value

**tsearch** () returns a pointer to a matching item in the tree, or to the newly added item, or NULL if there was insufficient memory to add the item. **tfind** () returns a pointer to the item, or NULL if no match is found. If there are multiple elements that match the key, the element returned is unspecified.

**tdelete** () returns a pointer to the parent of the item deleted, or NULL if the item was not found.

**tsearch** (), **tfind** (), and **tdelete** () also return NULL if *rootp* was NULL on entry.

## Conforming to

SVr4, POSIX.1-2001. The function **tdestroy** () is a GNU extension.

## Notes

**twalk** () takes a pointer to the root, while the other functions take a pointer to a variable which points to the root.

**tdelete** () frees the memory required for the node in the tree. The user is responsible for freeing the memory for the corresponding data.

The example program depends on the fact that **twalk** () makes no further reference to a node after calling the user function with argument "endorder" or "leaf". This works with the GNU library implementation, but is not in the System V documentation.

## Example

The following program inserts twelve random numbers into a binary tree, where duplicate numbers are collapsed, then prints the numbers in order.

```
#define _GNU_SOURCE     /* Expose declaration of tdestroy() */
#include <search.h>
#include <stdlib.h>
#include <stdio.h>
#include <time.h>
void *root = NULL;
void *
xmalloc(unsigned n)
{
    void *p;
    p =  malloc (n);
    if (p)
        return p;
    fprintf(stderr, "insufficient memory\n");
    exit(EXIT_FAILURE);
}
int
compare(const void *pa, const void *pb)
{
    if (*(int *) pa < *(int *) pb)
        return -1;
    if (*(int *) pa > *(int *) pb)
        return 1;
    return 0;
}
void
action(const void *nodep, const VISIT which, const int depth)
{
    int *datap;
    switch (which) {
    case preorder:
        break;
    case postorder:
        datap = *(int **) nodep;
        printf("%6d\n", *datap);
        break;
    case endorder:
        break;
    case leaf:
        datap = *(int **) nodep;
        printf("%6d\n", *datap);
        break;
    }
}
int
main(void)
{
    int i, *ptr;
    void *val;
    srand(time(NULL));
    for (i = 0; i < 12; i++) {
        ptr = xmalloc(sizeof(int));
        *ptr = rand() & 0xff;
        val = tsearch((void *) ptr, &root, compare);
        if (val == NULL)
            exit(EXIT_FAILURE);
        else if ((*(int **) val) != ptr)
            free(ptr);
    }
    twalk(root, action);
    tdestroy(root, free);
    exit(EXIT_SUCCESS);
}
```

## See Also

***[bsearch](https://linux.die.net/man/3/bsearch)** (3)* , ***[hsearch](https://linux.die.net/man/3/hsearch)** (3)* , ***[lsearch](https://linux.die.net/man/3/lsearch)** (3)* , ***[qsort](https://linux.die.net/man/3/qsort)** (3)*
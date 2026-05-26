---
title: "malloc_info(3): export malloc state to stream - Linux man page"
source: "https://linux.die.net/man/3/malloc_info"
---

# malloc_info(3) - Linux man page

## Name

malloc_info - export malloc state to a stream

## Synopsis

```
#include <malloc.h>

int malloc_info(int   options  , FILE *  fp  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNKMlgzNGlPdHBRREZmLUZPZ1VkZ1hJbmNRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES6xAK3BBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN0MTF2NGFzNWh5Y3d0NHRTbzhvRU15WW43LWUtNl9jUkdHN1pCZHFhRkJqdlZqcWxiVkoxTmRzVTJSQUpfUmNzbDZNYnZLTTAyeEVrbU1FcDJwV05YS0VXOGQtRG9fWU1fLXdnN1ZTckM5NVktSkZYZ3d4UE8wR1VrOEVlRlFTNlk3V3JXbDYyekY1aEZJRHluYlRiM1BlQkxfNzlXdXpfVzFNMExCZ2R2aC1jMEFsbE5MNjdFTVEtXzZodDRLTlJTRkZ4eVBxU2hzaEt4WGpaRjFxV2paUGh1LUt3MWFKeGlrWGZKLTlEOVc3djBlQkNGZ3NMMUVIVldOdkxrbmtxQkM0NldPcHB3Z3lGMDVoWHpYZUtuSGVrN0lWZlBLb1VjVVUwYXhwb29BUEFzejZEd2ZRcW5WVmhxYUF4NzNpVUJCTENCMm1BejlyTUtQS2x3RHlEZDVKXzJ3NVdkazVjbVRiN002N2VZVEZ2VzAwNUUtdWZCdmNUZGJmVXg0MS1TNUk1RF9wNnlKYkZFOUJERnVnem5GTTJISUY1akxla1JycU5yRW1EaUtHTjNmalBuRlJNU3RaT2N2N1BHeTAtZUF2a2tzVmxBd1ViaUg1NUVtVk5hQ3pCdFI4R29RdUY1QTdLcmZsWUpaT0UwbnZFdnhOcm1YRXZ0cUlmc3cwSUtVZXQ5c0FlOUgxZ2ItXy10ZElTYmZhZnFsMVJVNE1SZ1Fibno4cENRdnVyejlTQ3AzVzNwRGkwclI5ZllJSWFmWWV5X3UwRV9YN1hUM1BlT0hhOGRGM1V3MUM1N2M0VmFhbTNQMG9aT0V2N3FLdkcwbWxYV0JNT3U1c2NpSk90OVNJVW43NE0xb0xoTzMtV2NQbW9MdGllakJ2TV9ydE9NNjhMMXhHREdTSXc4cl9Od0NKOWJxOEh0ZFMyUllQYUswOVBYR0dxRHd2bGFqVGVxR0ZuZVhuU1pzbThXVVVYa2tScXFlWHJZQU9sNnVTc0YyWHBiMWNqNHczWVFEU3FEY1g4aEJUM2FSOGRjaU0wYzRyZGUtVjJGRHZJdk05MVotVWNEZDEwZXpZM04zOGdGano5b2ZQdzBucm04V1hORmNIVEx6b0JoU2MwN2wxTWkwNXVSdEZEYVdxRFc3UC14Ymtxb18tSlFiZFZIdEZlQXhnYVlFTXVTaHZDbFNCRk5pcU5WMlhvUmZFdW5ES2hQUVdSNS1UU3lqSlJOemYwWkJzZC1ONG9UN2MtQllfOHExcUFYc1dRYVl3UVpwdm1PeFA1TDNwTU5pUjFwTUQ3UW9uSU42elJBM2QwMGlkY2ZUU213RndPeF9ubXFGeW5fbjNRZk9pLXhwYWZQd3pHQmhndTc4YU1rdjJQNXB0dTkzaVctTjhJZ1RyODJibGoyUm1ZczZnZ05lYkpwUkdMSlNtSElyYWNQN1BnM0lTc3FWelV4cFA3b2VRekRUa3k2WW93ZHNhVkpNZmNMVmgyZWdfdWF2SlNsMDhyeGRzZDdMLWJMTFA3aHlHM0xxRVF4MUhWank4ZnRkR1RWSXY4ME5DQzkzTkFxazFZN3V6OWdfRUk4a29DZnVoSWZqVEZQRjZFVXRsNkVjVUEzNmppc1JQVjM3MmdJS1FNOURIRzY1OXU0X25Wdjd2R0VTM0w2alNSRnBuWEQ4UlpKOHVUYjNnb2dDVjA1b296RDJfVTlLZ25lX0pIdjhFZjZ4ZjM5Tkg3WUI5UDR5bFQ2R052cjR2SGp4QXBJa3ljZ0FWMV9Xa3ZFZmw2eVNyM2QxRVV1NlJIV3lCcDFKVUI3cGpCdjAyUERWVW9vR0VSRzRma3AtQkVubDljY3lNOUw5WHNzTFBJcHYmc2FpPUFNZmwtWVQ3b1ZHbGNDUDI3enRxUW12MFlHQzE0SmtiWFl3ZXRnaUU2Zzc3ZDVkSUo1c25PVDQxQVVQRmtmZFI3Tm5lNFctajdxaEg4Ti1Cb1lBVm9DcHVHQVIxYVptalhIQ3M3YVVaaHNUMU8tQVlIWkZmOU9rLXpQTkVtMU1WSWVFd1pycjJBUWlQZ3JteWhDYVZsOERHMnQ2R1VDZWhzUEZZQ2tEOXJkVXd1c2ZfOVdIVlktVmJmUklJeUNvSnZLNnItdUptMjJiT1VhakljQnppSEZGamR6Z2swdHdNSWxtenVBckRtTG83NXZaWGRzeHJtLS1JWXNXY2dBdU9LUlVoUWN1ZXl6VXRCUWlTX3FscEttQUh1anFtYzF4SVp3UGNaSHN1UW1nMVI0SVBZVFgwaDZpQmVGZnhiXzg2ckxNVTNOaTlTbTltek5BLWdNdkZvZEU2M1R2eFRwSSZzaWc9Q2cwQXJLSlN6RGhJYmZDcTNkaW1FQUUmY2lkPUNBUVMwZ0VBQmF1Z2ZVSnFyNDB3T2ZtZm8tdTd2OWk4MVpVNnpSME9iWTVRYUJIX1pRYkNLbTB4NG5yd0tCbkhsVzY3NXpfVnU4TEo0dDFpWlVQWHVZY1oybVJVeWlReUtMQWlVTTNOWUk3YnJvTWhtME05dFd6aWplNXd1OFZWUFprakF1SkZfRjhHS0hjLVVoX0tYTFg2UlctOUxvQUU0TFNiUzZJdFEwSkR1TV9WU0lzYjNZYW5FZjk5dUR1N2t5YmFOdngweTQtVHZULVZ0a0Y1ekJwUjN5TkZ4SUxxMHh1eFZER2t4eUg0c2VOZW8yOXl5cHI4TGxndjZiT0FzODd4ZkpRSHVEYWtYdjVYbS1NMVphanFYTTVDblZVWUFREgAaACABKAAwBDgAGh4KGkNKMlgzNGlPdHBRREZmLUZPZ1VkZ1hJbmNREAU" data-ifc="[[["10, 10, 10, 10",null,null,2]]]" id="square" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CsmhuqFkEap2jMP-L6tkPgeWdiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAlVuRRm-woM-qAMByAPLBKoE4QFP0M-cPXSiNhzXcCVFOdOdNcgmOA3lm93fZO742QyAsQ6ZI7eA5wR2Hmvc9zmf79Nhuo_1x15eAJlE21luBmZax9QcJviEYx3IWgiBLnb25oncxVCjIL0tUp9lY6CTSgy9UZdQZT3U6SAdduvgDwgJuiufjJz7nkqBWT7dx4Q14LrCEsyJ6OnLjWmAc_xj0Wjst3K4X_C_0i1G2GXh9reMLSMC7o3Sn1cdsmtwDneXF1cpDOk1horVdfsLKz3lxYuJ4agkjF9qbceplKAD2UXA_S-h2ldLAq1nP27kExourzHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliq896IjraUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwi8nt-IjraUAxX_hToFHYFyJ3HwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE&num=1&cid=CAQS0gEABaugfUJqr40wOfmfo-u7v9i81ZU6zR0ObY5QaBH_ZQbCKm0x4nrwKBnHlW675z_Vu8LJ4t1iZUPXuYcZ2mRUyiQyKLAiUM3NYI7broMhm0M9tWzije5wu8VVPZkjAuJF_F8GKHc-Uh_KXLX6RW-9LoAE4LSbS6ItQ0JDuM_VSIsb3YanEf99uDu7kybaNvx0y4-TvT-VtkF5zBpR3yNFxILq0xuxVDGkxyH4seNeo29yypr8Llgv6bOAs87xfJQHuDakXv5Xm-M1ZajqXM5CnVUYAQ&sig=AOD64_3hwUPiG2cSxTyxEj_1zddiC9f-ow&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CsmhuqFkEap2jMP-L6tkPgeWdiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAlVuRRm-woM-qAMByAPLBKoE4QFP0M-cPXSiNhzXcCVFOdOdNcgmOA3lm93fZO742QyAsQ6ZI7eA5wR2Hmvc9zmf79Nhuo_1x15eAJlE21luBmZax9QcJviEYx3IWgiBLnb25oncxVCjIL0tUp9lY6CTSgy9UZdQZT3U6SAdduvgDwgJuiufjJz7nkqBWT7dx4Q14LrCEsyJ6OnLjWmAc_xj0Wjst3K4X_C_0i1G2GXh9reMLSMC7o3Sn1cdsmtwDneXF1cpDOk1horVdfsLKz3lxYuJ4agkjF9qbceplKAD2UXA_S-h2ldLAq1nP27kExourzHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliq896IjraUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwi8nt-IjraUAxX_hToFHYFyJ3HwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE&num=1&cid=CAQS0gEABaugfUJqr40wOfmfo-u7v9i81ZU6zR0ObY5QaBH_ZQbCKm0x4nrwKBnHlW675z_Vu8LJ4t1iZUPXuYcZ2mRUyiQyKLAiUM3NYI7broMhm0M9tWzije5wu8VVPZkjAuJF_F8GKHc-Uh_KXLX6RW-9LoAE4LSbS6ItQ0JDuM_VSIsb3YanEf99uDu7kybaNvx0y4-TvT-VtkF5zBpR3yNFxILq0xuxVDGkxyH4seNeo29yypr8Llgv6bOAs87xfJQHuDakXv5Xm-M1ZajqXM5CnVUYAQ&sig=AOD64_3hwUPiG2cSxTyxEj_1zddiC9f-ow&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE)[上天翼云息壤,快速部署安全隔离版OpenClaw,独立  
隔离运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CsmhuqFkEap2jMP-L6tkPgeWdiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAlVuRRm-woM-qAMByAPLBKoE4QFP0M-cPXSiNhzXcCVFOdOdNcgmOA3lm93fZO742QyAsQ6ZI7eA5wR2Hmvc9zmf79Nhuo_1x15eAJlE21luBmZax9QcJviEYx3IWgiBLnb25oncxVCjIL0tUp9lY6CTSgy9UZdQZT3U6SAdduvgDwgJuiufjJz7nkqBWT7dx4Q14LrCEsyJ6OnLjWmAc_xj0Wjst3K4X_C_0i1G2GXh9reMLSMC7o3Sn1cdsmtwDneXF1cpDOk1horVdfsLKz3lxYuJ4agkjF9qbceplKAD2UXA_S-h2ldLAq1nP27kExourzHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliq896IjraUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwi8nt-IjraUAxX_hToFHYFyJ3HwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE&num=1&cid=CAQS0gEABaugfUJqr40wOfmfo-u7v9i81ZU6zR0ObY5QaBH_ZQbCKm0x4nrwKBnHlW675z_Vu8LJ4t1iZUPXuYcZ2mRUyiQyKLAiUM3NYI7broMhm0M9tWzije5wu8VVPZkjAuJF_F8GKHc-Uh_KXLX6RW-9LoAE4LSbS6ItQ0JDuM_VSIsb3YanEf99uDu7kybaNvx0y4-TvT-VtkF5zBpR3yNFxILq0xuxVDGkxyH4seNeo29yypr8Llgv6bOAs87xfJQHuDakXv5Xm-M1ZajqXM5CnVUYAQ&sig=AOD64_3hwUPiG2cSxTyxEj_1zddiC9f-ow&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CsmhuqFkEap2jMP-L6tkPgeWdiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAlVuRRm-woM-qAMByAPLBKoE4QFP0M-cPXSiNhzXcCVFOdOdNcgmOA3lm93fZO742QyAsQ6ZI7eA5wR2Hmvc9zmf79Nhuo_1x15eAJlE21luBmZax9QcJviEYx3IWgiBLnb25oncxVCjIL0tUp9lY6CTSgy9UZdQZT3U6SAdduvgDwgJuiufjJz7nkqBWT7dx4Q14LrCEsyJ6OnLjWmAc_xj0Wjst3K4X_C_0i1G2GXh9reMLSMC7o3Sn1cdsmtwDneXF1cpDOk1horVdfsLKz3lxYuJ4agkjF9qbceplKAD2UXA_S-h2ldLAq1nP27kExourzHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliq896IjraUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwi8nt-IjraUAxX_hToFHYFyJ3HwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE&num=1&cid=CAQS0gEABaugfUJqr40wOfmfo-u7v9i81ZU6zR0ObY5QaBH_ZQbCKm0x4nrwKBnHlW675z_Vu8LJ4t1iZUPXuYcZ2mRUyiQyKLAiUM3NYI7broMhm0M9tWzije5wu8VVPZkjAuJF_F8GKHc-Uh_KXLX6RW-9LoAE4LSbS6ItQ0JDuM_VSIsb3YanEf99uDu7kybaNvx0y4-TvT-VtkF5zBpR3yNFxILq0xuxVDGkxyH4seNeo29yypr8Llgv6bOAs87xfJQHuDakXv5Xm-M1ZajqXM5CnVUYAQ&sig=AOD64_3hwUPiG2cSxTyxEj_1zddiC9f-ow&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CsmhuqFkEap2jMP-L6tkPgeWdiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAlVuRRm-woM-qAMByAPLBKoE4QFP0M-cPXSiNhzXcCVFOdOdNcgmOA3lm93fZO742QyAsQ6ZI7eA5wR2Hmvc9zmf79Nhuo_1x15eAJlE21luBmZax9QcJviEYx3IWgiBLnb25oncxVCjIL0tUp9lY6CTSgy9UZdQZT3U6SAdduvgDwgJuiufjJz7nkqBWT7dx4Q14LrCEsyJ6OnLjWmAc_xj0Wjst3K4X_C_0i1G2GXh9reMLSMC7o3Sn1cdsmtwDneXF1cpDOk1horVdfsLKz3lxYuJ4agkjF9qbceplKAD2UXA_S-h2ldLAq1nP27kExourzHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliq896IjraUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwi8nt-IjraUAxX_hToFHYFyJ3HwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE&num=1&cid=CAQS0gEABaugfUJqr40wOfmfo-u7v9i81ZU6zR0ObY5QaBH_ZQbCKm0x4nrwKBnHlW675z_Vu8LJ4t1iZUPXuYcZ2mRUyiQyKLAiUM3NYI7broMhm0M9tWzije5wu8VVPZkjAuJF_F8GKHc-Uh_KXLX6RW-9LoAE4LSbS6ItQ0JDuM_VSIsb3YanEf99uDu7kybaNvx0y4-TvT-VtkF5zBpR3yNFxILq0xuxVDGkxyH4seNeo29yypr8Llgv6bOAs87xfJQHuDakXv5Xm-M1ZajqXM5CnVUYAQ&sig=AOD64_3hwUPiG2cSxTyxEj_1zddiC9f-ow&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CsmhuqFkEap2jMP-L6tkPgeWdiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAlVuRRm-woM-qAMByAPLBKoE4QFP0M-cPXSiNhzXcCVFOdOdNcgmOA3lm93fZO742QyAsQ6ZI7eA5wR2Hmvc9zmf79Nhuo_1x15eAJlE21luBmZax9QcJviEYx3IWgiBLnb25oncxVCjIL0tUp9lY6CTSgy9UZdQZT3U6SAdduvgDwgJuiufjJz7nkqBWT7dx4Q14LrCEsyJ6OnLjWmAc_xj0Wjst3K4X_C_0i1G2GXh9reMLSMC7o3Sn1cdsmtwDneXF1cpDOk1horVdfsLKz3lxYuJ4agkjF9qbceplKAD2UXA_S-h2ldLAq1nP27kExourzHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliq896IjraUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwi8nt-IjraUAxX_hToFHYFyJ3HwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE&num=1&cid=CAQS0gEABaugfUJqr40wOfmfo-u7v9i81ZU6zR0ObY5QaBH_ZQbCKm0x4nrwKBnHlW675z_Vu8LJ4t1iZUPXuYcZ2mRUyiQyKLAiUM3NYI7broMhm0M9tWzije5wu8VVPZkjAuJF_F8GKHc-Uh_KXLX6RW-9LoAE4LSbS6ItQ0JDuM_VSIsb3YanEf99uDu7kybaNvx0y4-TvT-VtkF5zBpR3yNFxILq0xuxVDGkxyH4seNeo29yypr8Llgv6bOAs87xfJQHuDakXv5Xm-M1ZajqXM5CnVUYAQ&sig=AOD64_3hwUPiG2cSxTyxEj_1zddiC9f-ow&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CsmhuqFkEap2jMP-L6tkPgeWdiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQmpAlVuRRm-woM-qAMByAPLBKoE4QFP0M-cPXSiNhzXcCVFOdOdNcgmOA3lm93fZO742QyAsQ6ZI7eA5wR2Hmvc9zmf79Nhuo_1x15eAJlE21luBmZax9QcJviEYx3IWgiBLnb25oncxVCjIL0tUp9lY6CTSgy9UZdQZT3U6SAdduvgDwgJuiufjJz7nkqBWT7dx4Q14LrCEsyJ6OnLjWmAc_xj0Wjst3K4X_C_0i1G2GXh9reMLSMC7o3Sn1cdsmtwDneXF1cpDOk1horVdfsLKz3lxYuJ4agkjF9qbceplKAD2UXA_S-h2ldLAq1nP27kExourzHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliq896IjraUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwi8nt-IjraUAxX_hToFHYFyJ3HwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzjQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE&num=1&cid=CAQS0gEABaugfUJqr40wOfmfo-u7v9i81ZU6zR0ObY5QaBH_ZQbCKm0x4nrwKBnHlW675z_Vu8LJ4t1iZUPXuYcZ2mRUyiQyKLAiUM3NYI7broMhm0M9tWzije5wu8VVPZkjAuJF_F8GKHc-Uh_KXLX6RW-9LoAE4LSbS6ItQ0JDuM_VSIsb3YanEf99uDu7kybaNvx0y4-TvT-VtkF5zBpR3yNFxILq0xuxVDGkxyH4seNeo29yypr8Llgv6bOAs87xfJQHuDakXv5Xm-M1ZajqXM5CnVUYAQ&sig=AOD64_3hwUPiG2cSxTyxEj_1zddiC9f-ow&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMInZffiI62lAMV_4U6BR2BcidxEAEYASAAEgL4cPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWOZCyC8s0_CBZiqJRjrpwhwmGJN0olGZEfUsLjHe9jnApz8hHD_6ZKVV3Xh65jPDVcsnopApUhwmC9vy4t6r4HEwKQfWO8s3WT9mQaAo4aa2q81cMehls77UzG9p9733GqC7MA8H2wzOdpcZAJ1VOON-FmQ9sriZGtVlg8HTvokzGXVI2XmY2qzqJVHYwgxKunE-8-MnNpO7Ukn5t0Jpjv4LyOYLsgYmjiKQjsaz1WNDxppf8yWLrotie23pusKSw_Vjb7DWkP2ISCTrPQ3qMMK_qXqF-eOxnHjP55O3D1xhOvT6GYqJjnHmuKtCbSoNgmlwAUfEDWokA9VzfXxdbJJGH8pG_dwml1RSuoX6D5WJgHYFC0dZCRhPtISnAHJpWwm1wNp-ow_KM_36VMlM6OB_hsKwEAxlj7ew09X7iH2WuaNHwhkagSsOsCNKmQNqxMlFt3ptV_7me1ujCrtd42JoTtYB2AGyrE7Cp8L87ci1kpQe7kxAZfdMGUdeQR1O-YrJdtujN4Dpu5DT_2IvBX5Z-i21rGm1zi2x-9Y0RO-_h5-n8qzkOEQ57KdkKrjrj6SDoS2Vfnb_VzLPXSMbLsFBC0HGGYGv9ZGIpXVzMBaYkZHYrY14zChhGq4PzM-KVHFsq6M6RylK7abtA3DKNfSYqOy8Iu00YKqMUnZrG7EhJbu5cpgpbJJDxEbWGVhpTgf60J1qHggYhArXaXlcCCOp3Jv6jiIV18xbg5V1qFkpqzmKtT05PZRiflHAhhNvaNNCBJoYm2ed8AKqgRNDCFsTgm3aI59JytB_Y6EssagpY7lWjwbNXQN6nBe5oX00uikwYXf67o4NgJ9xgXgaglORjvg7mZaUY2rpjZbYLRgVE5Mpr_su7o5EIihW0EV9FTE46KZAuU77rYcqqOcnu7-GFW89XGGx6Nxb-yScPxxsC8oKZDcbkPeJdDblWEuSeQND_XHj_HCn48_QCWyWGAMIz1Jq1jwgrFNU8ejE0_nD0MlhkVankPSW4AzzKnAwnRFB85s2rUXZ6zHTcomPHyrd_rySC2wxLK2jmFmI8la4_CeGOt-x11wSo27-7Npizx6HJw3Pm2m_0HFlsDpk-E_myY0osoxDeiqjUC8lPXpOLrVjn_9btyq9g-14976jwVFsZ9OioxxL_ML6dFB1IXmjH47Y6XAEZ5K18kfxSiAUTGfpL5mzqKGh9NvBkO9Kk8bIl4-nTp_D0tdhF_olyf6HsRN4GLvHjwRad42VNpp32Pc71Sv2hRhKz_pnhUVbzSwP73LacdIMKzGo8txNmSSuFCfJq5D3RREKcWh4ISIAUHoweiBX3pCpHG_co6fRY1ce6uyn5qxurEQ1UEGAK8cZxiNE4KlqUEROtErQ-HC4zi43WAUmjoRrLECo3e3JabPAWpLLTSkjcgdNDGQE7XQw1-lnCHFjdv7Klyd8jPhj7d88Ow77G_oV6ni3tZvO9TkoxWqKW_h4MKalFEXJEyWWTTcqkBsAP_Kh-mzEQ-Av4lyKTtsRDMvdgjvO-0n_9xuGLFwLPnucl7QLjZusQv6yvv8YXu5a31-GcKqBfPHDoF_lqiiGRiLj40yAAIVIhmxMr5Z2rNKGr5eJHWOlKhKszyk_IjNPI4xQAoqAQjieSIOEB0ot6VIQd_5e8k0dUqinpV7qUt9Wu_T8TviXyccRZLliLgMAUFk4Kcn6xu_gFB8tlsOkg-9EShkXRSRZkradA-Nh34Pz3lWPHNFjSfQs8Q3xoYYzUWnlbELEtSo2rzh3n4J0hxirlraIhsfDMFKOB97pBdTCLYj38V7rFE4wjMEVD5YNqzQWpcN2Lp-VFJshENxB5mZCDfJeyFyibE8Wd5n-gFZeiLUqem0TMun5bQNO-kdIARO_GkUMh2vwC4IEReNkCZC2y8KlIaywZTuIsjJXi4hKRRVmq_pNSepEGos2LM7VD0y1LO5YE2PqltYPcuAU432h95hGHJdzFeFri_i7fv4zrLzeA96BswLLWKE7oyO58t7tG8ff1sEzF_xCORKB1TWmYoCeam6WCfm-Hpg0T7-o1ir875WqOAEHcUZzyRTXV4JZjXItwwyZQbyNc5DLgxW50JQyidmTsIAFQIoniSmiMpp8cx0B2iLdIi-N7E_svMckLSv1eYTNhxzKIQrf-FokRCPNo6MwlDQrSEeDIBhlIEmGa8Q82jSIx4KK_ONJzKHYnl7c6E0lWCVga3Wi3qy_QiMwKxL9KBxIG3smnGD9Wq-CYBNsah1xVOgMVpymgUqUmTtBkwhoTNB0dTwupoe5WrKZjnYXjbP4N7inG-u3QX053T2gSCcsC_vmtt6SAHjADkt0JFVvtiuPG55na0_dCOI3HFdBhoOno9ako1JhyQItcbuQbAcq_WH3d5ZHVRjmeg6l3qUOwU0zkp0MXje2j7Ag&opi=122715837)

The **malloc_info** () function exports an XML string that describes the current state of the memory-allocation implementation in the caller. The string is printed on the file stream *fp* . The exported string includes information about all arenas (see **[malloc](https://linux.die.net/man/3/malloc)** (3)).

As currently implemented, *options* must be zero.

## Return Value

On success, **malloc_info** () returns 0; on error, it returns -1.

## Errors

**EINVAL**

*options* was nonzero.

## Versions

**malloc_info** () was added to glibc in version 2.10.

## Conforming To

This function is a GNU extension.

## Notes

The memory-allocation information is provided as an XML string (rather than a C structure) because the information may change over time (according to changes in the underlying implementation). The output XML string includes a version field.

The **[open_memstream](https://linux.die.net/man/3/open_memstream)** (3) function can be used to send the output of **malloc_info** () directly into a buffer in memory, rather than to a file.

The **malloc_info** () function is designed to address deficiencies in **[malloc_stats](https://linux.die.net/man/3/malloc_stats)** (3) and **[mallinfo](https://linux.die.net/man/3/mallinfo)** (3).

## Example

The program below takes up to four command-line arguments, of which the first three are mandatory. The first argument specifies the number of threads that the program should create. All of the threads, including the main thread, allocate the number of blocks of memory specified by the second argument. The third argument controls the size of the blocks to be allocated. The main thread creates blocks of this size, the second thread created by the program allocates blocks of twice this size, the third thread allocates blocks of three times this size, and so on.

The program calls **malloc_info** () twice to display the memory-allocation state. The first call takes place before any threads are created or memory allocated. The second call is performed after all threads have allocated memory.

In the following example, the command-line arguments specify the creation of one additional thread, and both the main thread and the additional thread allocate 10000 blocks of memory. After the blocks of memory have been allocated, **malloc_info** () shows the state of two allocation arenas.

: 
  ```
  $  getconf GNU_LIBC_VERSION
   glibc 2.13
  $  ./a.out 1 10000 100
   ============ Before allocating blocks ============
  <malloc version="1">
  <heap nr="0">
  <sizes>
  </sizes>
  <total type="fast" count="0" size="0"/>
  <total type="rest" count="0" size="0"/>
  <system type="current" size="135168"/>
  <system type="max" size="135168"/>
  <aspace type="total" size="135168"/>
  <aspace type="mprotect" size="135168"/>
  </heap>
  <total type="fast" count="0" size="0"/>
  <total type="rest" count="0" size="0"/>
  <system type="current" size="135168"/>
  <system type="max" size="135168"/>
  <aspace type="total" size="135168"/>
  <aspace type="mprotect" size="135168"/>
  </malloc>
  
  ============ After allocating blocks ============
  <malloc version="1">
  <heap nr="0">
  <sizes>
  </sizes>
  <total type="fast" count="0" size="0"/>
  <total type="rest" count="0" size="0"/>
  <system type="current" size="1081344"/>
  <system type="max" size="1081344"/>
  <aspace type="total" size="1081344"/>
  <aspace type="mprotect" size="1081344"/>
  </heap>
  <heap nr="1">
  <sizes>
  </sizes>
  <total type="fast" count="0" size="0"/>
  <total type="rest" count="0" size="0"/>
  <system type="current" size="1032192"/>
  <system type="max" size="1032192"/>
  <aspace type="total" size="1032192"/>
  <aspace type="mprotect" size="1032192"/>
  </heap>
  <total type="fast" count="0" size="0"/>
  <total type="rest" count="0" size="0"/>
  <system type="current" size="2113536"/>
  <system type="max" size="2113536"/>
  <aspace type="total" size="2113536"/>
  <aspace type="mprotect" size="2113536"/>
  </malloc>
  ```

**Program source**

```
#include <unistd.h>
#include <stdlib.h>
#include <pthread.h>
#include <malloc.h>
#include <errno.h>

static size_t blockSize;
static int numThreads, numBlocks;

#define errExit(msg)    do { perror(msg); exit(EXIT_FAILURE); \
                        } while (0)

static void *
thread_func(void *arg)
{
    int j;
    int tn = (int) arg;

   /* The multiplier '(2 + tn)' ensures that each thread (including
       the main thread) allocates a different amount of memory */

   for (j = 0; j < numBlocks; j++)
        if (malloc(blockSize * (2 + tn)) == NULL)
            errExit("malloc-thread");

    sleep (100);         /* Sleep until main thread terminates */
    return NULL;
}

int
main(int argc, char *argv[])
{
    int j, tn, sleepTime;
    pthread_t *thr;

   if (argc < 4) {
        fprintf(stderr,
                "%s num-threads num-blocks block-size [sleep-time]\n",
                argv[0]);
        exit(EXIT_FAILURE);
    }

   numThreads = atoi(argv[1]);
    numBlocks = atoi(argv[2]);
    blockSize = atoi(argv[3]);
    sleepTime = (argc > 4) ? atoi(argv[4]) : 0;

   thr = calloc(numThreads, sizeof(pthread_t));
    if (thr == NULL)
        errExit("calloc");

   printf("============ Before allocating blocks ============\n");
    malloc_info(0, stdout);

   /* Create threads that allocate different amounts of memory */

   for (tn = 0; tn < numThreads; tn++) {
        errno = pthread_create(&thr[tn], NULL, thread_func,
                               (void *) tn);
        if (errno != 0)
            errExit("pthread_create");

       /* If we add a sleep interval after the start-up of each
           thread, the threads likely won't contend for malloc
           mutexes, and therefore additional arenas won't be
           allocated (see  malloc (3)). */

       if (sleepTime > 0)
            sleep(sleepTime);
    }

   /* The main thread also allocates some memory */

   for (j = 0; j < numBlocks; j++)
        if (malloc(blockSize) == NULL)
            errExit("malloc");

    sleep (2);           /* Give all threads a chance to
                           complete allocations */

   printf("\n============ After allocating blocks ============\n");
    malloc_info(0, stdout);

   exit(EXIT_SUCCESS);
}
```

## See Also

**[mallinfo](https://linux.die.net/man/3/mallinfo)** (3), **[malloc](https://linux.die.net/man/3/malloc)** (3), **[malloc_stats](https://linux.die.net/man/3/malloc_stats)** (3), **[mallopt](https://linux.die.net/man/3/mallopt)** (3), **[open_memstream](https://linux.die.net/man/3/open_memstream)** (3)
---
title: "qsort(3): sort array - Linux man page"
source: "https://linux.die.net/man/3/qsort"
---

# qsort(3) - Linux man page

## Name

qsort, qsort_r - sort an array

## Synopsis

```
#include <stdlib.h>

void qsort(void *  base  , size_t   nmemb  , size_t   size  ,
           int (*  compar  )(const void *, const void *));

void qsort_r(void *  base  , size_t   nmemb  , size_t   size  ,
           int (*  compar  )(const void *, const void *, void *),
           void *  arg  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**qsort_r** (): _GNU_SOURCE

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMaW0zX3VPdHBRREZjLVdPZ1VkRVhFRC1RGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES5hEK1xFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzelJWYTJ6bkNWd0hkV2h3dDlxckVhclViTWxFN215WWg2U1loRGR6LThZRUZMa2JzQlhzTlJsWFRfVmkzaEZ1R1k1cUhwUWNKX0JDT2hvclhxaWFQUEJVTWVwS0l3QzhMMHFET29IQzBaYjQxbkN3NTJnYXhtcHFYakFCWFk1OE05a3VJbnZ2cVBQU2l2bjczanZqb2xBQ2Y0WVJrb0RSbjZhMG1Gai1wLThlQkpSVXdDdGJ2Yy1mNF9UWFlraERURDVrSTNaOWV0UTVVcWpRS2FTZlFGdXhUOU9iMldJTDMzWWpGSGFlMUoxT3B3eE1CSmlLallEWVQzamotZjAzcEJBa1VxUzQ5ZFlrZllROWNfMWhmWTVaQ0FBcjllaERkbHp3SFFZenlhNUpfSEtIc3otYWRqTGg5Sm1lNTRkWEhnYTVNbzJ0c1FWc1ZwNk1aYXhtM29HTnZUUUhDRGdHMl9GRWoxbHVqanFIMVNEQVA1NWctNThPRW0wbnkwdVBBSWlONU11czB2b1VNS1hZaFZuZ2puQzhhZDdOS01Wa3EyLUhHV1RmUkZ2RktNa29PUDJYaEhuZ0Z3YWh2MEhDYnBVc0tSNDAzSU9qdTFJN2EyOU82OTJQMzFzSnFqdU5NNTFLc1VXb0dEWWtGcG5Jc2dzUFdBN3M4Q3piT2w2NHoxa3pILWNKZzhGQXZjVmFrZExra0c4U05XTjl4YWh5TTlhQk5zcHE1Y0ZORnRRWUpuaEsxaXBneHJrTUs0WjQxOHlDS3NwY2RCTy10Tm5fVjdTSktCb0J6V3ZVRWtlMjQ4c1JpNUEybTU3R2JoNFM3UlFyeFl4eWVDNWdUc0UxajdtMUwza2FnSWFGVzNET1VGV0pjT0VJR21NWlpGTGhlWE96U1VXdnFqVl9lOTAzREw1Sk5xZHFzNXM5ZTluT3laME45cmVlOFBrdFBYcE5YaGdBNTRKMDFpOGpwRFVSZmlIeW1xY0U3OFBscnZ4cm9EU0JoYVh6ZzE1MmNHSG1jbkhHYXFuWGhrV1Y2SFBGOWxjOHc0Z3RLZmZXVnQ0UERZOVZ2NWlQZjJxbms5WjZsZWM3N1dhc05vTlAxQXIyeEExWVdqeHZOS09nNmk2eHlGSXc2ME0wU1p6VnpSWkxTbm1ZRHVmTzRSSHllR0RzYk1sNUx6Uk02bTUydGdvRzAyQzhfOTZRSEhzbHFWQm9sbmREQWVjNUYtRlZoUUU3UHNaUk9kd2JwWDRyeGtrekhGTnFPX29TdFIxS1FPcGF2aUV4eG1wUHprbzBSWVRCOU5iNFdaa25ITHpmUDlVRjJvSlM5NFduSHJwMTgxV0VlNFJfdXo1NjJCdVpnajgzZ2xlblRZWGZhNWQ4LWk3Unlia3hCVTI5VjhRNGNSZW1QWmRlajdSQ2cyeG9DUENMbXVIelZqQUxLS1F4WXdwSk8zczF1b2NXQlJxR3lPNXl2TnN3X2I2Q1NZUjZoaHNBd2NVQThhdnFFdXNudHdFbGhXZFRDU1FJdlU3WU1ra2ZtWlUweW1GUTB3QXQ4Wk4zZ1ROaGJsaUU4MnM1ZEFrZjdaZ3M3aUdmaTRuWU1lMDZHZi1wdjhZOFBIWHd2Uy1LNE1MWGZBUXkzRHJTVHhJQVBsMFBHMkppV3YtcWJYYi1vOUh6Y0dEalZxSTB5eUw5Z3ZoNzZpS01RMG4xV25GdjJuTWU0S3UwbS03a1RZLUp1UkhWY08zWkNleEZzRDNza1pyUGZUS0prQ3Vua2hCM2MtYkN2U2l5U2JaWVM0RHdrTzZmNERrS2NfX0JJa1c4bnpiOEFOMS1mTVlIX1FUZE5OSnJqZFlpVUJEb2Fsd09RUnZBY2w0WUFJUmZ4a1k5eGpwMjdYUzNFSUpwUTQ4eERBS0Emc2FpPUFNZmwtWVRQQnM2M1lwY25GOUNtTWpoVnk2ZHZkNmxqQ1JOcmlTYUd5RzhraFZHbkZGRVRRT19ZOFJHVmJHSE5qMHBPcmxlVnprNjVvelktT1dkUHY3ZW1lNHk3LWRIbDJDZDJOcFZQM0JHVlNvZVhtclNubzc0WXZRcG9YN1FmbkhGUmFjVE1UZlUxd3pRX1ZVM053VXphSHZBSVppclpvQmJobm1FX1UtYW83Y1VQSVBjRi1kLXNiTzE1Ymh2MG81OXRvTmtiVGlXVGpEUDRManBLQUFoMFpwYWh1Rnc3NHZKclNqUGVQVF9Wbk1UV1IzSXppME9GNkZmaktJUzhRRnNkUWhHOV9QZU1DenlRWUNyRTZZNGJXbnNFTWJCNHpYNWFIYXV0b0hDajFhazB1dGlFcFV0NXdMbjJzM3dnck5udkwxT1pxSUVrbWYyVVFMNGdwMkhmOV9LRUtwRThTd2dmVXN2dGdkbFd6STY5WVdBSFo0UUphLTVqQnNpY2pUZmRMQTczYUN6RlVnJnNpZz1DZzBBcktKU3pKdUtYOC1xR1haaEVBRSZjaWQ9Q0FRUzlRRUFCYXVnZmU5WDZXamFZNlpHRHlWTVFqRUc4NUNMNFpzbF9NU3ZGT2FsUm4yMjJSUk9YdFU5N2FSVWxZWWd0cnkzcnRBNDVYMnVpVnBKYVUxZEwyZDZHUk53eGo2X2FHOTJCYUdKWTRlSzZuSVJGSU1HOTF3RjlRcldqMGt2Y210cnJscldEVll1d0tPYzc5RFlRZGpJLTctWHZFYk5tcUNFc2wxZ202aGwxb05IOWtiekVqa3lqZ2VPeThxVXBaOGlpU05RZ3dDV1pkeHlmZGc3aWVsMllxWWJEdkFvWFM5eHhLdkI1YmF4SE8zZnBRWFpMNzIwUE1EbUlvWWdhTDU1LTBZbzdNME1oMlBsbTFISjBHbE1xNjIwTDNoT1Y0YkljUWZQOVBaQmdfSlhyLVl6NmhGbUQteW5hbU83UVhSc2xwU1Q4eGdCEgAaACABKAAwBDgAGh4KGkNMaW0zX3VPdHBRREZjLVdPZ1VkRVhFRC1REAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CdOf4mVoEavj1Os-t6tkPkeKNyA-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCVW5FGb7Cgz6oAwHIA8sEqgTzAU_QwS5X8G2D_whSNlpfR6-5bvKrsZ9jC7HDQaW7bb5Zu8pyTMZvC3ZqJdNi058Z7nYHltC27Fiqrqo-qEQ0RCeiV5RE-S1jXi1hBimRStWmOXOrXNqXR4W4iNoL4dWtuxyfX8V2Y22-jDLzy8cuoqHgMBjAJER30MV-02CwK66x4hQRzQvtZw7l6Qzw02aN2Z3hD_yrhlIzfqcZguNayhl84rnGbzF6gJK1UlhBC1yB-HKakAemchLquW4DcssjxqhnWOosXFVNeG-sn43SjJ0ne-sW-tZP25RFPzBTj4gjdjUxYQ3mTROSfg5dizGVjrBOdMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM-B3_uOtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPmt3_uOtpQDFc-WOgUdEXED-fANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE&num=1&cid=CAQS9QEABaugfe9X6WjaY6ZGDyVMQjEG85CL4Zsl_MSvFOalRn222RROXtU97aRUlYYgtry3rtA45X2uiVpJaU1dL2d6GRNwxj6_aG92BaGJY4eK6nIRFIMG91wF9QrWj0kvcmtrrlrWDVYuwKOc79DYQdjI-7-XvEbNmqCEsl1gm6hl1oNH9kbzEjkyjgeOy8qUpZ8iiSNQgwCWZdxyfdg7iel2YqYbDvAoXS9xxKvB5baxHO3fpQXZL720PMDmIoYgaL55-0Yo7M0Mh2Plm1HJ0GlMq620L3hOV4bIcQfP9PZBg_JXr-Yz6hFmD-ynamO7QXRslpST8xgB&sig=AOD64_1ks2Pv02Px95S2nOcvAkzQyyVb4A&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CdOf4mVoEavj1Os-t6tkPkeKNyA-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCVW5FGb7Cgz6oAwHIA8sEqgTzAU_QwS5X8G2D_whSNlpfR6-5bvKrsZ9jC7HDQaW7bb5Zu8pyTMZvC3ZqJdNi058Z7nYHltC27Fiqrqo-qEQ0RCeiV5RE-S1jXi1hBimRStWmOXOrXNqXR4W4iNoL4dWtuxyfX8V2Y22-jDLzy8cuoqHgMBjAJER30MV-02CwK66x4hQRzQvtZw7l6Qzw02aN2Z3hD_yrhlIzfqcZguNayhl84rnGbzF6gJK1UlhBC1yB-HKakAemchLquW4DcssjxqhnWOosXFVNeG-sn43SjJ0ne-sW-tZP25RFPzBTj4gjdjUxYQ3mTROSfg5dizGVjrBOdMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM-B3_uOtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPmt3_uOtpQDFc-WOgUdEXED-fANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE&num=1&cid=CAQS9QEABaugfe9X6WjaY6ZGDyVMQjEG85CL4Zsl_MSvFOalRn222RROXtU97aRUlYYgtry3rtA45X2uiVpJaU1dL2d6GRNwxj6_aG92BaGJY4eK6nIRFIMG91wF9QrWj0kvcmtrrlrWDVYuwKOc79DYQdjI-7-XvEbNmqCEsl1gm6hl1oNH9kbzEjkyjgeOy8qUpZ8iiSNQgwCWZdxyfdg7iel2YqYbDvAoXS9xxKvB5baxHO3fpQXZL720PMDmIoYgaL55-0Yo7M0Mh2Plm1HJ0GlMq620L3hOV4bIcQfP9PZBg_JXr-Yz6hFmD-ynamO7QXRslpST8xgB&sig=AOD64_1ks2Pv02Px95S2nOcvAkzQyyVb4A&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CdOf4mVoEavj1Os-t6tkPkeKNyA-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCVW5FGb7Cgz6oAwHIA8sEqgTzAU_QwS5X8G2D_whSNlpfR6-5bvKrsZ9jC7HDQaW7bb5Zu8pyTMZvC3ZqJdNi058Z7nYHltC27Fiqrqo-qEQ0RCeiV5RE-S1jXi1hBimRStWmOXOrXNqXR4W4iNoL4dWtuxyfX8V2Y22-jDLzy8cuoqHgMBjAJER30MV-02CwK66x4hQRzQvtZw7l6Qzw02aN2Z3hD_yrhlIzfqcZguNayhl84rnGbzF6gJK1UlhBC1yB-HKakAemchLquW4DcssjxqhnWOosXFVNeG-sn43SjJ0ne-sW-tZP25RFPzBTj4gjdjUxYQ3mTROSfg5dizGVjrBOdMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM-B3_uOtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPmt3_uOtpQDFc-WOgUdEXED-fANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE&num=1&cid=CAQS9QEABaugfe9X6WjaY6ZGDyVMQjEG85CL4Zsl_MSvFOalRn222RROXtU97aRUlYYgtry3rtA45X2uiVpJaU1dL2d6GRNwxj6_aG92BaGJY4eK6nIRFIMG91wF9QrWj0kvcmtrrlrWDVYuwKOc79DYQdjI-7-XvEbNmqCEsl1gm6hl1oNH9kbzEjkyjgeOy8qUpZ8iiSNQgwCWZdxyfdg7iel2YqYbDvAoXS9xxKvB5baxHO3fpQXZL720PMDmIoYgaL55-0Yo7M0Mh2Plm1HJ0GlMq620L3hOV4bIcQfP9PZBg_JXr-Yz6hFmD-ynamO7QXRslpST8xgB&sig=AOD64_1ks2Pv02Px95S2nOcvAkzQyyVb4A&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CdOf4mVoEavj1Os-t6tkPkeKNyA-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCVW5FGb7Cgz6oAwHIA8sEqgTzAU_QwS5X8G2D_whSNlpfR6-5bvKrsZ9jC7HDQaW7bb5Zu8pyTMZvC3ZqJdNi058Z7nYHltC27Fiqrqo-qEQ0RCeiV5RE-S1jXi1hBimRStWmOXOrXNqXR4W4iNoL4dWtuxyfX8V2Y22-jDLzy8cuoqHgMBjAJER30MV-02CwK66x4hQRzQvtZw7l6Qzw02aN2Z3hD_yrhlIzfqcZguNayhl84rnGbzF6gJK1UlhBC1yB-HKakAemchLquW4DcssjxqhnWOosXFVNeG-sn43SjJ0ne-sW-tZP25RFPzBTj4gjdjUxYQ3mTROSfg5dizGVjrBOdMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM-B3_uOtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPmt3_uOtpQDFc-WOgUdEXED-fANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE&num=1&cid=CAQS9QEABaugfe9X6WjaY6ZGDyVMQjEG85CL4Zsl_MSvFOalRn222RROXtU97aRUlYYgtry3rtA45X2uiVpJaU1dL2d6GRNwxj6_aG92BaGJY4eK6nIRFIMG91wF9QrWj0kvcmtrrlrWDVYuwKOc79DYQdjI-7-XvEbNmqCEsl1gm6hl1oNH9kbzEjkyjgeOy8qUpZ8iiSNQgwCWZdxyfdg7iel2YqYbDvAoXS9xxKvB5baxHO3fpQXZL720PMDmIoYgaL55-0Yo7M0Mh2Plm1HJ0GlMq620L3hOV4bIcQfP9PZBg_JXr-Yz6hFmD-ynamO7QXRslpST8xgB&sig=AOD64_1ks2Pv02Px95S2nOcvAkzQyyVb4A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CdOf4mVoEavj1Os-t6tkPkeKNyA-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCVW5FGb7Cgz6oAwHIA8sEqgTzAU_QwS5X8G2D_whSNlpfR6-5bvKrsZ9jC7HDQaW7bb5Zu8pyTMZvC3ZqJdNi058Z7nYHltC27Fiqrqo-qEQ0RCeiV5RE-S1jXi1hBimRStWmOXOrXNqXR4W4iNoL4dWtuxyfX8V2Y22-jDLzy8cuoqHgMBjAJER30MV-02CwK66x4hQRzQvtZw7l6Qzw02aN2Z3hD_yrhlIzfqcZguNayhl84rnGbzF6gJK1UlhBC1yB-HKakAemchLquW4DcssjxqhnWOosXFVNeG-sn43SjJ0ne-sW-tZP25RFPzBTj4gjdjUxYQ3mTROSfg5dizGVjrBOdMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM-B3_uOtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPmt3_uOtpQDFc-WOgUdEXED-fANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE&num=1&cid=CAQS9QEABaugfe9X6WjaY6ZGDyVMQjEG85CL4Zsl_MSvFOalRn222RROXtU97aRUlYYgtry3rtA45X2uiVpJaU1dL2d6GRNwxj6_aG92BaGJY4eK6nIRFIMG91wF9QrWj0kvcmtrrlrWDVYuwKOc79DYQdjI-7-XvEbNmqCEsl1gm6hl1oNH9kbzEjkyjgeOy8qUpZ8iiSNQgwCWZdxyfdg7iel2YqYbDvAoXS9xxKvB5baxHO3fpQXZL720PMDmIoYgaL55-0Yo7M0Mh2Plm1HJ0GlMq620L3hOV4bIcQfP9PZBg_JXr-Yz6hFmD-ynamO7QXRslpST8xgB&sig=AOD64_1ks2Pv02Px95S2nOcvAkzQyyVb4A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CdOf4mVoEavj1Os-t6tkPkeKNyA-e4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCVW5FGb7Cgz6oAwHIA8sEqgTzAU_QwS5X8G2D_whSNlpfR6-5bvKrsZ9jC7HDQaW7bb5Zu8pyTMZvC3ZqJdNi058Z7nYHltC27Fiqrqo-qEQ0RCeiV5RE-S1jXi1hBimRStWmOXOrXNqXR4W4iNoL4dWtuxyfX8V2Y22-jDLzy8cuoqHgMBjAJER30MV-02CwK66x4hQRzQvtZw7l6Qzw02aN2Z3hD_yrhlIzfqcZguNayhl84rnGbzF6gJK1UlhBC1yB-HKakAemchLquW4DcssjxqhnWOosXFVNeG-sn43SjJ0ne-sW-tZP25RFPzBTj4gjdjUxYQ3mTROSfg5dizGVjrBOdMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM-B3_uOtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPmt3_uOtpQDFc-WOgUdEXED-fANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE&num=1&cid=CAQS9QEABaugfe9X6WjaY6ZGDyVMQjEG85CL4Zsl_MSvFOalRn222RROXtU97aRUlYYgtry3rtA45X2uiVpJaU1dL2d6GRNwxj6_aG92BaGJY4eK6nIRFIMG91wF9QrWj0kvcmtrrlrWDVYuwKOc79DYQdjI-7-XvEbNmqCEsl1gm6hl1oNH9kbzEjkyjgeOy8qUpZ8iiSNQgwCWZdxyfdg7iel2YqYbDvAoXS9xxKvB5baxHO3fpQXZL720PMDmIoYgaL55-0Yo7M0Mh2Plm1HJ0GlMq620L3hOV4bIcQfP9PZBg_JXr-Yz6hFmD-ynamO7QXRslpST8xgB&sig=AOD64_1ks2Pv02Px95S2nOcvAkzQyyVb4A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIuKbf-462lAMVz5Y6BR0RcQP5EAEYASAAEgIpu_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX34MeroBq_fC_p9YUjziiMiQPAtjdqdRRF5jpF6fOqvTmeDzNFUqdubln4MfCiFWiuwEQ4JQcbqOnQyd3wW379VPavUHa-vhjxJyLIwRjbtWg2UR5MXv33uwITgTqtTYP_2sXDwMZru5HHvH88V7fH99Ml5PkWwAw65YPCfxWV8J45lba1RUhisUwA23mzDgZGqKZyWDeJLrqbAOXoorzSmDW-J0tAPC79fzbqCgoM29Raff5S8F9froWnNJsxzxivvaZ_zb2VMgBsaKdxVmKjajxOeaVQ5-sRxBzj3nTcmhAPFLtqXEBTWKZ9nK1G6Vttyq42n8vealH6ndqdxdvL5EhlRmteyaQkGKx7XfmC4JejBUL-UgcZf9q4X0F2LU_1Jf8L1pHEWTDFC9OrSxIRKkVHpTG4QdqRNCOTc-7PF-ZDMIyJfm4jZfvDuWj-ETxm0nPjdPkp1vgpJM3N-JiXOe2VUMtOW4pmNsiB_n7gEFiKorU0RTZr_GJgMmZpUesMGxkJsrCOZbedfhbYCjdxhoU9Z5kDl6jWYML6QMyShSmxe5vauVQXiw1Mf5ucZCDtBkNze8-HZh-9hk5ooT9-lVF3voYsW4G6s8qw1kR7BFVeHSK3OLpfpaVhjZu5hGDQsXUbW7GJ7mTo_qfymREgyDInUFz91HFOUp3jxDH1xSNFjWbcWSfEhVYCj3JXdtGxj9Wzj3HJxZDYTlpFQlvwPt3ehQJnqDhnkTfQU87yPnfsPRbv-sNNCkH6cvr7re6e6l3YZKQ74bL1gKxkMMsU80xXA-pImfkej-fNct129AkNsJSoKEozxleeogJk2CfLUytMqUdpRYfZRqfLXbIkWVEAnu0VAcMJObzo8vacszswNUyUUkWGaA93xW0JlGjAr0Xey4UqK3ZX41X45KFKaL1U1C8lpZy8t_0_A2J8C5hHcHL67Evd5D_1FIBOel7A5daXKGBAKy9Iz1MfulBB8tWPyskhgV5u_iVdA3SU4hdv9f8rjd7DL4SmCDILyXpBRyVpxxjFv1kE98qnVkoASHNttFshbePNYg70lTyNEUSFaGeIu8xEnIv1QyX20UqQgtpkewo1hFHCe8rcCp2ndWwUSnKTw3BFhUmEN9HOrfYueKHnUqP7kt4QrzzP1hEyVD3GxePjyw8a-AruiFTVEGD430VOcH82owiHGee9301fX8zfX8z-yj1uFETg36UJ7bF4YEAHJCjBhAhFq7LES-_xwZXLiBdLVvqATx293jnGYmZc7aUdTSRu2dl29oiJVcVXJ7UfgskSMKdO126R3YTAAaRkELR9_p6vGzt7rxVcJghlsy8VjbsCP7SMHDZ3GbwaYY1mBaWahmygpO6a2-a1I4rX-MheXEFnwnuPAgSNyLUHvRrBaiYtjQbXspxfEOhGWDSiP-G_k-PDNstgguIca0VdOVRl9Fs0XQxLVkGhS5aunbJTt_uWlZWJeeDXnDj5dW08h_Q8_PVx2GloYg7CmsbpYQbReMTzStYV_z5Zp3mdHxcV2f-qB7ecnAzh9GBHLJ0LlClCc7jSEpnmHz1DfbURrVppGeGo9g310fIr3GFPo4YrjZDMad_yZ5iPwUG_anE7OEVSpSuZgbm8-Z_8yhQPrNKRNCAm0tU4wSa0sJ1YWNAbyyAZa-kbsynG8vb1tg4LHOJyUCzgLRBXb134bZQ7d4SxxluGYhdfJDXLp4Z15LawYMoZ0RwAXF9nzMNDCQ_v9JZx5n57hbmlD-Oop0C8PWNAaiCN1V2RjsHBFomVWlZqGJ-82eSvQ1lFqpYVaikB1E5_b1_ohUzjvR2V-I5AyKDhqnlI3KneilzTPa5mHYFdgpHQ7ylgzHKn1l-93wHleQtxJnIVj3dmW8bYWztO7hIfepvyuIClKPGQIzK1CUG-69a0_jRcFjVrLn-u6dOmN8kexsEeV9lbbKdckt5q4u-FesW2JLLwsa6vRrhvDlTTNSx7uMgEPAgJCXVzgJxj94b3Kdd1PsfbzZzxEoB75vTI-LbC6Pkf86lXY56Fp--Kocg_v1xKzz6TaCL6EqG5lH3--F46FT3tpT1Hv3J05f163HLwiDPDQznC2f1VnVjEovyPfPhCQQCN9mf6Af1PKeESTKdhpKHLjEq9Zv1queYGIwnztHPVUTySEsDUyKnxu_gtKOI9ZkXnLhwcW-H6aklsfmyM4dc0ssmQYxHpXyB1l4JlYQU05QHbd1Ii9FgNBkprabNNjri_0O8fkNPO2gTObzIR12ZUs9Vj8omiT-OgFR3Dr_s-0y6C4OfSZlyyRK1tfWBdzdpx9dzmBFLmfMrZOqzNWOOz71DUDob6xuU19QlPHEXf3Rms0EEezBnLpLrmb_gdLaVvk6oiw5FFtfxBqgp1xU4DVhlY8n4iUQ3G7WEGd_3J7H38RYWtPnW3R4BklFvI6S1QdfMqp0oUKNgkkBiv4rlR7gRxgpLr9wrKdu-9U3rmd3IjjS5yhzF3qRSKimQ82hGsq9IdiR8HyWpJwY7reg&opi=122715837)

The **qsort** () function sorts an array with *nmemb* elements of size *size* . The *base* argument points to the start of the array.

The contents of the array are sorted in ascending order according to a comparison function pointed to by *compar* , which is called with two arguments that point to the objects being compared.

The comparison function must return an integer less than, equal to, or greater than zero if the first argument is considered to be respectively less than, equal to, or greater than the second. If two members compare as equal, their order in the sorted array is undefined.

The **qsort_r** () function is identical to **qsort** () except that the comparison function *compar* takes a third argument. A pointer is passed to the comparison function via *arg* . In this way, the comparison function does not need to use global variables to pass through arbitrary arguments, and is therefore reentrant and safe to use in threads.

## Return Value

The **qsort** () and **qsort_r** () functions return no value.

## Versions

**qsort_r** () was added to glibc in version 2.8.

## Conforming To

The **qsort** () function conforms to SVr4, 4.3BSD, C89, C99.

## Notes

Library routines suitable for use as the *compar* argument to **qsort** () include **[alphasort](https://linux.die.net/man/3/alphasort)** (3) and **[versionsort](https://linux.die.net/man/3/versionsort)** (3). To compare C strings, the comparison function can call **[strcmp](https://linux.die.net/man/3/strcmp)** (3), as shown in the example below.

## Example

For one example of use, see the example under **[bsearch](https://linux.die.net/man/3/bsearch)** (3).

Another example is the following program, which sorts the strings given in its command-line arguments:

```
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int
cmpstringp(const void *p1, const void *p2)
{
    /* The actual arguments to this function are "pointers to
       pointers to char", but  strcmp (3) arguments are "pointers
       to char", hence the following cast plus dereference */

   return strcmp(* (char * const *) p1, * (char * const *) p2);
}

int
main(int argc, char *argv[])
{
    int j;

   if (argc < 2) {
```

fprintf(stderr, "Usage: %s <string>...\n", argv[0]);

exit(EXIT_FAILURE);

}

qsort(&argv[1], argc - 1, sizeof(char *), cmpstringp);

for (j = 1; j < argc; j++)  
puts(argv[j]);  
exit(EXIT_SUCCESS);  
}

## See Also

**[sort](https://linux.die.net/man/1/sort)** (1), **[alphasort](https://linux.die.net/man/3/alphasort)** (3), **[strcmp](https://linux.die.net/man/3/strcmp)** (3), **[versionsort](https://linux.die.net/man/3/versionsort)** (3)

## Referenced By

**[checkloconorder](https://linux.die.net/man/3/checkloconorder)** (3), **[freedup](https://linux.die.net/man/1/freedup)** (1), **[fts](https://linux.die.net/man/3/fts)** (3), **[libraptor](https://linux.die.net/man/3/libraptor)** (3), **[makeindex](https://linux.die.net/man/1/makeindex)** (1), **[radixsort](https://linux.die.net/man/3/radixsort)** (3), **[scandir](https://linux.die.net/man/3/scandir)** (3), **[sortlocon](https://linux.die.net/man/3/sortlocon)** (3), **[sortlosig](https://linux.die.net/man/3/sortlosig)** (3), **[tsearch](https://linux.die.net/man/3/tsearch)** (3), **[xbaematrix](https://linux.die.net/man/3/xbaematrix)** (3)
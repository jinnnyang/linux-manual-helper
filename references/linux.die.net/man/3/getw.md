---
title: "getw(3): input/output of words - Linux man page"
source: "https://linux.die.net/man/3/getw"
---

# getw(3) - Linux man page

## Name

getw, putw - input and output of words (ints)

## Synopsis

```
#include <stdio.h>

int getw(FILE *  stream  );

int putw(int   w  , FILE *  stream  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getw** (), **putw** ():
: Since glibc 2.3.3:
: _SVID_SOURCE || _BSD_SOURCE ||  
  (_XOPEN_SOURCE && !(_POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600))
: Before glibc 2.3.3:
: _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE

## Description

**getw** () reads a word (that is, an *int* ) from *stream* . It's provided for compatibility with SVr4. We recommend you use **[fread](https://linux.die.net/man/3/fread)** (3) instead.

**putw** () writes the word *w* (that is, an *int* ) to *stream* . It is provided for compatibility with SVr4, but we recommend you use **[fwrite](https://linux.die.net/man/3/fwrite)** (3) instead.

## Return Value

Normally, **getw** () returns the word read, and **putw** () returns 0. On error, they return **EOF** .

## Conforming To

SVr4, SUSv2. Not present in POSIX.1-2001.

## Bugs

The value returned on error is also a legitimate data value. **[ferror](https://linux.die.net/man/3/ferror)** (3) can be used to distinguish between the two cases.

## See Also

**[ferror](https://linux.die.net/man/3/ferror)** (3), **[fread](https://linux.die.net/man/3/fread)** (3), **[fwrite](https://linux.die.net/man/3/fwrite)** (3), **[getc](https://linux.die.net/man/3/getc)** (3), **[putc](https://linux.die.net/man/3/putc)** (3)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_getw](https://linux.die.net/man/3/explain_getw)** (3), **[explain_getw_or_die](https://linux.die.net/man/3/explain_getw_or_die)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[Surgeons: This Simple Method Will End Joint Pain & Arthritis (Try It)](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ff82a6e58276d490ba2ee01d901d3d12&acid=28511&data=lVbygjGCNYSpWHI_Hjiku59Ysqcfmk8Ps72ez0Z9zGHVXhsEdicTBegdrr50XSGXiWm9WeEmKyiFmUQLuJofcWAUWIgAZHNMUJmKwVHVPfuNaK1IDYGdwsy3BnJ7iGArrlWMf-vXnz_S-eNm_5d6gsF5HIB7DrMZewuCHRnO6jtrY1UjXlWC2DfNNCyyJSu6PR37mWLoqTVHv7VODUok3unEgIte2IiI_-bRJ0f7lxzkMCxCQP5Qy6tze0Z260P2HNa4_BsblsI1t-A9yQ6AfJhknmOTt9QUzekFa4hS1xJoodqCBAB-0bRKTbHWeLBF-G-0i4bims-vQfRcc_fNEsD7PaQnlI1JQzr98KznzfyI6xkrboczjrjsRHueCN8GdAd3fyVXsSfV1rnWPcZXWhbS4bCRJqRXIemXjWqo3_EAgJmXyst5kQE3luYsmF9UfC1wlVfulsahbVaem3oKVwjTDwgh249IKn_WitdTXxwlyA0S_Z0LBZjQN_hzD6XWwyd0yr7S3Fg7frKKPNUSjsXUyhOGZHB5fHjsWMuaE8uf5fyzHaVr7z2Ty7ZIZZLJgtkOB_sZygUT1wIUoFo4wbTuHJm0GjOiOxkRqPd7T2cS-7xWRD2ENW-Nu3nFwJ0PhTGSXhdLHV7G_sgDuvAiNlSJetilKFso68yQcliPCHOD10N_kNnj9RfZPePQyTjIXgeoQA1g80fyUv9HhAcFGMcO42pGas-8Lli_jXWhojuDaOOL-054iQMVKmv7DMg2Lgce_AacnsWT-Jp4dqfK7Q-_TY-TIPtDSZFoydJ2m-GlA4KaGWilKTwy2SX8JXJhf_W5ieStEw0eT4KWoUzsHliTsolJgwA0nQhXiRmHBA6V9QNyFS5sejm8DfOfi4o_qBe-6YhgCLSqEBNke4G633_dDAkOqEp7oFVIeinAq9pi5su1amdkI9G5Fe4sA6-_bq7EMt_OtpIino2VNVYPB6q9AB1i1tXjd8WAqxCrIAc1zBeGoS7hF59jYQq_s4NRNJD8oHbLG5Fg8hUwaewIHDV5usY47PeubZA6LGuZV37IKE3YAp-JwLHOUd31vD72WivVtjv5YWcWiPEAzsyuEkwKku--v5yCk7KICyoUlgyLlmR0P58ZcUkYa4AvYxPiGVsAcoYdy3Bt3gPcC6GdQiDVXQXzwrmxEPls5GagODPdLxDaTK2A5zvSyDHyEat31ptjC709ADGS8e4Mvbfq1sblok6tQ6XomvZGWlEvwt92W2EgiKoUORPgbqIFn5HF0hSF32adXCQoSajdwhKtTQLXtz545hXhUOeLvJPcYH_jw9rMspQtbNt33beVuEBLzRtvhFu7-f_qgTmamHYyYnEeoUUL-hVYMGK9z4NCtZnKKj1ZlOpakyJTAFRLe2PwU6Z7QnOvURNLo7TfYX6YoP7ehvBnRjGohhxn8lFyFYRy6RFmZ4lHVgKWsqXpQ5ulzBRUFSXv8qP2ix3rmBMUHQXirn41jeQ97foNAJ8s4RM7YCwvfSIZM9alQhSbF0BXF4mJsoAR29gdDc_GwFrQ87Tu0QMUZkxy0aJh-R0Z-UNpEBKbz98hVqkQ_FZqYW1lumlSfeGfDRM-RGHdCNtB2IJB2qquJAT1lUtdHCIh-zy8bXPnGUFse8-k95u8dmFqPJyruk-lODTCSEkq3bTHgw_bMN2qFopd3rodcfjf9gMjADsxyJynqXwFHDdiROvkUgnBjQ4GazFkJ3wjIdfS_oLw2KKO3swU9VQWtYQ8CtBQXYl6qw9xOiY602UmZvDp2Nd-RNBx74og5lgvOFTshoXyqTP-97a35LBll8lp_orFKi9VBscsMEf6-UsXoNc14rdzPR48wA7qKsX_sB7LCy27th6vI22mkQna8wSxWGh4-rXNDNpAdNB_uxv0Fduln9nvCHQQvaA2y6D1Hk8kwFfPBH41przXrL2Kg8o-WHAdSrm5OQXZ66YUtPVvWLxq-p9n380bCQfzBllBKPciyL4ejB0Pmj1fMXdJJOQ4Zecf20LeVCzkmfCq8v4Aluuxiz9U3f4vBtEJooA0HM6NcK2n2XHtM3dM9CaxmzhkOxdXqZpq49sp-zvclbfCN_netqKXehAlyk9DvKDuPLCZAbzfftjETTyNZvENoV3v01jhIVWx7miv-NmIMRhr9Ff0&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.053493&tid=102&gprice=I5LZcJTjJbvEzb6YVSsCikqlhrzElRUQDvOTReavWZg&campaignid=5007947&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCRSN3134CavubKv-K998P1tHt-QSltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSAAk_QuU6YWZAwv_t_WICT6RFLVCLsNt1UUzjhOprRi9frGKnUz6tTVBebDXs-1uAJd4KS8BgpCYH7gROVX-RlW-0G8psV73zP7OmjPj77qSzmZto4xYCvM3_YiyS8oIIqsFSWnAjAMt75qFEbVl4BFWOu_aUHl8X3CxqvuhtOEkviCboCKJnMsLvDNKPasM27IIS6sZIla5-JZqt5TEkqe6aIr1g4U87nrk9eL2Sp1MDrWp9LDbRWpq8JNYNX4TK_6TSQa0trNTDt4R1Th2ceTEY_OzvGWXADbmP6UOTPHFUSIGmz79XbajUPuxlTDj-yLmck6HRkNVNEQf5bSAblMj-ABsnmmqzR58-qpQGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljGvtqfybKUA_oLAggBgAwBqg0CVVPqDRMIlOzan8mylAMVf8X9BR3WaDtPiA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwkDK4cWBbTkQBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_3V_gWyQP1w0vXY9gh_od1Zr0jKjA%26client%3Dca-pub-5823754184406795%26adurl%3D "Surgeons: This Simple Method Will End Joint Pain & Arthritis (Try It)")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ff82a6e58276d490ba2ee01d901d3d12&acid=28511&data=fcqUtpnjGjsvW6NhGv07pWd1u-NinTVBXJ7gSs1WsTdHlukZm2xByLcBrRkjQKR-RUNUHGIxurUdowIastn7amdlDMUAX1mQAJctIVy1L3O3UXawDNO9XkZF9O8RB6N9ku5HzXlurGGD-8kOLyhq6BHSedKar5zsTgvvG3QE-jBQ__K0IB8Fv5eaqAWtdw_EZ1TjaQmi0QTEreqgVd1iSPHQPidR1wS7dbJOPNwwI0NTIKHVCkFCsLnV1-2wjYjF9KGzuhhOOPP8ogVZEZWZfAg8WdwjrF_0r-wRZ688L6K7liYV6nlI90OVMzgMjzQ2rsRNrwN9ZO8Q8iIpenSdjiNOXcKd-Ktheih13GTHUWipIgSuxxZhj-J-XPID5dGQuxdaOqFBrwkGXdFr__56JMKVr6VmhAIgwTEgc2Gd1hc-lpKXpC8I5tG5AmxhNdFD6L89aXQPVcgqckOWhLu4NVazkzgyPwavkKOoIfBTyxw-XX5O9H6imzLIt9E-ugwqsb3zko46qzERPg10LOZWz0_KQgtomvfVzPkAr5g55eTwfYXQnSSFnlpJYe0HCflvrluzOI3U1nN46FlRRREwom2VRt2WUzkMq-qHBFyekFwzd6QIpfrqOBThKXt08Cez59nxlYezY2tHmIzMfExrykxxXgatNXeMWeqBy3JWQQ_U9NV-oyxPSLkywlryVPdAl2-KspO06DfrCC8QUucam-7OqDX7GuyPYJ14Zoe67W4ZJbj44hQUBKS7TJxxC7Un4UXquXOW06-weOcikYqHvIO03uWojmgS_9OuGo2PB2zJ1KMXnlwUcUMuRc5beaEg7McaOE853U9GLjEuEFKCUpPVyE6c-1E10KNTed4LQkyiHJyUM-os_peGFaGi9w1Zfa8AbZMnUOqQxDnqS24xyOnM0vqJcGaAMFeMJN577WsSqFIdFvEFDlGfZT641z2M7u1Beqg42EJVhZ-vF6ij4MHp6l9IgW210tVdKnQOHxzM7cNOuMzhyC19pHv8h5GrjxMn8S04Lqn5W4JG_PgqhYVmcZnvSax-RKruUEJBOP23y58PbF9gr9VCdkOSVBj3jKK2YsG0ez7mQSqXvGmvCMEGOaEgACuyinlPm8I8k4kJSRu61z7Q4mkiz4urMeY7hqlu69P39BBjJacyPVjBfkslbeTasnROk7AEXHghl83FipzOc1ne9qSoraSm2tBmK_bPZzj0fL0hPz5ttpqtgCxyb7VbEZuByQHr4VKGlPneKgH_hPiAd7e3l_aIiZLlYw3qfGe_BMVvkk0LYPBA9ZgJ_z2vXymJ0p-iAZrY-5TUKVpSh4aC1PFWxc326fr3bz79X1wj79K5eskRx2rtTOlfjKviYjTOdAfFHQhawb8yNel3eJKxkvBxBXXescixXTHGpFUQREDxwDP4FKJr-LYE3Cz2Pdl_UPtR0eXtF0uu4oOYn-o7awR3v-quXUES_-T1mgAVF308_fv0aHnU8pqpFA4DU1ZC7aXq_XsiCIfm8y9R44fscbOGx7-gAshI_4ES9gWkqSVP16zy2pZwxapZRQHhkUZh_ANtQJD1UkSrnqAc8JrffIsoom0JliIJ2EHWclXdc1Tf2yjIqT5ElQFUP2EhEQFBfjwq8O86e4ammt6EG2OIqy0lOWazy3vMzQHjdfr9ms-5gtj8ZEzPBkHUwbMxKRpI3cUk-gzp0wRAU7C-D05N5xaPPqMdwcjn&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.053493&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSD80YKoAZ9B51UtrQm7CKrucXubmuKjfzX1gsyilhjPRD5Jdyf09jB9H6MzYcivJM__L6ZQp3kqeaPtE099OVpRCRaYA)
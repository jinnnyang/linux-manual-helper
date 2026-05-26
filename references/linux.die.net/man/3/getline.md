---
title: "getline(3): delimited string input - Linux man page"
source: "https://linux.die.net/man/3/getline"
---

# getline(3) - Linux man page

## Name

getline, getdelim - delimited string input

## Synopsis

```
#include <stdio.h>

ssize_t getline(char **  lineptr  , size_t *  n  , FILE *  stream  );

ssize_t getdelim(char **  lineptr  , size_t *  n  , int   delim  , FILE *  stream  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getline** (), **getdelim** ():
: Since glibc 2.10:
: _POSIX_C_SOURCE >= 200809L || _XOPEN_SOURCE >= 700
: Before glibc 2.10:
: _GNU_SOURCE

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://imagesnep.admaster.cc/ML/6bde742944f7357073c9fb53bce0a813__scv1__622x368.webp)### This 12-Minute “Trick” Relieves Shoulder Pain For GoodShoulder Relief News](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=e55be66dc077292757d93527cdcbb103&acid=35131&data=-hxQG-wtSabyV85kohFD18ISkfq1N0M8ZGM7e9wX6nmHre9jPDy09lME_3mHypXc1R9yofVbrWHuJsR4T6xu6FYIQ_WzgF12sBT5GrozxCApLTUALlK1y3r8hOwhAntTk4_Tf62tdADwgj0YtCCuAi3T9-BRCTZYHzAF9tiVbtL7Br9IpWumI9hCUwAO1mHGLTyYuiMfhR3BBL4cb1bkcdGu_-CDKqgNdqkP3lBZM9dd59q6eqnNKy2o5a2qrIJEgaF0owhiUke3LZGISQIJLPTVORV1CvomJQttONXkT2PeIsJTyevTbQxcvjwpFHODC774PeDL16LxW4LT8tMPeA5DdsP54FzLSWU_gz7EoeQbbUz5O2tIry1qWbzMDpka3DW5-2VFmk6kbrNrhmWp54olE6XOUmcNeOGzY5BrPn8avRZ_ZXynajdcOlEzaOXlOFdSctWkzay14TyYPbXdPaazSUBHWH5GYpk9Cy6DJ-8Dtg2jz-Kf2h5096dp2OeRkbBLHAohITzosJacSa1HQHF8EEFXTa45kw-H2rrIgmuhCjbYaRuZkG8MOqeruzj0ZL-H3HRtN4FbU_TnPXw7qsd1te63fnJEvlTXuSQUVVajufrJN1hVzmJ5Yva5z6eI1RCXgZ93iiPZUnbs5VmzQuhvsKOnRQ0gkDhOcA77Atsj4QhA9L7QBhVkVtReayFugQMboweCryVTovTE1H5LglgU0W8ngPhhvfmzQ-24oTos1RW7M_RXzIggRxQK7jep6FoGA2hunEjJWFctW6mAGHXlwcCVmixqYEF2sWOrLqWYLNNc_ZlguJ7gAPX8jhLogzZmynS1PEoih8cVGj40Kl-q3szTsgwsrdr6nfTANrJqiGk897bpIPqBF3ws_NwqrFvRjDp37G5hISMm_rJHqjlKkQWIrZzA6NnfdWQGdBY-RCARw2QcnIFvQFhL1d04eP62fykh3SOXDcF1CcpjF4l2ZxYS5P35_Uqhte6q5eNKI1Jzt-DhFMJaP8A1wJlHzGdGo7ERDri4xy_4-jZPD_XX1RJowZzFPpF7LQBhAVu_GMAZPV87wlUi83nODH9U5NlxGW0wJJjLV1gB_moVo9PClX-XRZaUHn3lg6XWK30_J0Pf-M2BlU58rx0Q4vnAQ9kXp9tNz0nz1nP6B79vD90vx7Dc3CT08cuieDvWW7RlqaAiOPasusRHQ3SafADOdOQeRYsxFuyxxVUjKh4ujlaUv3xGx3NxWcWObU7JTr6IouhAQmdufIeUk8qdqI0G_8p0LmZLbvT7235_wY-ZnF5yRlL2fnKqpycy_mpMZN1cPdEaaWIvTT9Db-8DSB2smnoq1PHxbGkrS7B8NYDVg4ZxrcP172qSljtc3OjzwobNc5pO6xBZ2kf5rx8gg2G7ch2lK5uVdbP_xzUKxe8D8hkd0UqZQ0GOCEelIaZok1tdVXKZ7vnArjxut4hTFuca2fjoMwBEKNmRdRnG22Bqr34eHRJpfnJ1wATVjjsyx87_9MhvEC7TaPkrLuN2o0sQ6JKyIOuidRJ0au5QLexPMonTj_Ej8HAugoSyYkE0D20W-6B-hxBvFdE-AjfHUjqe5lEbWfzim2q5IyE0dFhGt-nrqgilDwk_o0UEeOzRBHVV8XoaUdAmUMgbonY8V8oBCKvJOFH4cCvKf-ehNHKOouIx2EmwvGB-erUKyFeBwM5N9T-a3UuwjBKtEE8eEmUkP-ykmpQVSfSnyg-jbWtUUt18pykYHICpb6ymNxx-bR48KKjOI_zgeLvjajmQouDkBxt5aaPNHMsvcqU2d1NXFIgMyLvtLkGZZP8Rtr6KgRIF8Yq6FbLwgppqIR1eFWVRjO7rn2wWO1oS1oiV2eGx336m3t99rEFCm13f-MlqUrvtKW7s8PvQ8UGkhG0pNWxW6_0PlTqSSfSF6o0fDjKXvO1umN6z96xda45lNfGn5aNzP6_zuDpEKYozl_98dfCp_c7TSym0q-DoBJ21myQR7qPb1hAIl3BDw2gNC_1qblJU0ckwfgFe1Q8EEOXKlaENp4PXBX39Xs55Mw8179D_hSkpud7npwPoFPZJIzDh9GaQe1wACNCqe_GJyM-UqRCbtECPH5BJk6xc5ZA5Y29_FvI9sj9lZJ1g_XTAG8kLa1aSvL2qWNH0-WBK38d2wZDnJ0C2t4yiWaWYmeUIT370YI8P-XIM7cNKTKIfPDyZUsVfaB0SCSjPAjpKzQtQ0UAXbaY22THEouDux1Y6U41D_w&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.022441&tid=82&gprice=9Z3-cN2937h3iknpkVO1MPwhTcf_N5aFhH9DfXjoK-4&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCELWWfnwCav-JKsOKvMcPr9PsgAyltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTJAU_Q9_e6ORvOfn6uUlMabVq2d--JFeeDKwKwyYNLxZwMyV7snBYypIbpjTFjilB1BF0klbo63a16uKrgJQfS5S6HfeTB_JeJNN9EXFdAIY0HDcG0B-47u7ui-H5qL-uoDPEOQPTrUl7Vk0gQVdMeUMXQRkvOAdrSilKZbabRZHPs9BuNHC-dqjMNxjl2-36D-UUytc-lynWqrZHXcp-GUzcTrr9I2Rd4afprUJE46nMV5uvBRZg-kJ-Ad4WGpPgQFtT-NlZMws7frYAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WJOpkIHHspQD-gsCCAGADAGqDQJVU-oNEwj3xJCBx7KUAxVDBe8CHa8pG8CIDgnQFQGAFwGyFxAYDCoKMTg2Mjc3OTY0MlABqhgXCWMQWDkEMNFAEgoxODYyNzc5NjQyGAE%26num%3D1%26sig%3DAOD64_2WuHb89bSPH9dNULZEcayXcNgAnw%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=e55be66dc077292757d93527cdcbb103&acid=35131&data=W5SxQPNfPKjVE6KWQv2eq7-WGCc-p_B4_Lr9iP7-d7S9WFDwk3K_wxK9Yfb4Gzyf4Vh3VZWgNnZ_e-PFNyPKNAF4JXT2vgBtyv22mgD44VPOZEXVWZdDAV1o7atPokd-zKYPvOhpeKEi_yQBHec_Xpa3Vh7Tsn0QZeMkZNTVoxhHEVTtNzmagEbIZiyxYXKIhev3vE6EF2m7GKc3HA2k25JPu5QRys6L1wuAi3ipa1gWs7fZSFGf--RwNk33LPOg5Rpt32eOxJrFy0R38ijMYI8c_varQM6D6ZNWiv6vgCwQs__9Sf99fEnE4lgOF-1m928pPDn0k0BrwagDBxZxyacGA9R73eij-ud40bRwmYYLXEsQHcesJKeMRgoaduZSys_nJjFgOf5ShsNNxIAIdhGR06jpCynS_xvnBt_wFfkzpDwGAYe6C8TUSXhMUaaiwRctgDaCwozRdPeJnVujvLb9noGti2mV4YbTVGsMaSGkQmKD4lmKTBkO3hdkH40r32DQ0kF5En58fAupi9_4XcQCNUJjvKvovvFCVfnIg7C7673rgdLL5NnQ27pIaedkXNIrO80tNIB8vv3Gsm_8giHSd4LmXUxQFxPZlarxFHY6YfKnoX43KnwKCuYXBtXaV8NfpO6zLronp-mWLoUdahfSmsYqhtQszi-GKSbiBYf2l5_AmYYQ4TPaa45l_V6ja98yvvE_LiWF-CqDkpxCqMsHwadcGokIFnb42E4UE36kGSSMBgTv6cYeRlbyEQsIbEIIOgllkFNzOnjTMN0cuYTmkkbUkRPZQXEHxzhPWymwQi4aXPbUwrfE2NaEJDJqneXE2m18YV8Di_6ZiACj5uS-BO5I6P9Y-88WUHFOytB97SCMtc1EO7fk_YVYV7W6r0z4erI3vrzyKS52Ac9D45JL5Viae-pnCo6UFfzFU-mT4lZkob2IWd2knWKdjZY3nLlUzE4Vi7UoR3f0V92nzKJBYbmaR2XexgENfj0e1GlSlkp2BH2j8I_9TFOT1vgE1H3sFmFpvzK2emS3dyzflKkanWVb1f9tbkibN8a73MuFtadJSdfHnAOMZz4APBd7nlAL5IUalqDGTa0Rsd3XQTJTzmP4VcCAP7wMDH7vwlyIgebxSk0s3-0vym6WuILtg7eWdhTJIYlLzB3dYeU2_taalFZDxzXsk5F7TaOp4G4wSeUoMO5xuDT7__3J15Z9Kb__rYJQKdnjYqEDQka13YH5o61QyU2f-8ub0-qvoRamNmlAuBduICvgnfL_N3BmG_-rzuVnQEnX7AhthrwAPYW1bMPE-vmHTLujqOA4gGqm-Q3dLD-h0Ten9YO4kehhVGJmw6QTQ8GqCham-r2SGGoHfpSn_M5nThh1fAHOTJsnuCZAWHmA-CWAT_6O7qV8bmz--WkNBzhlmpUB9KedCabUtdH8WAty9tyYz7AiAXsl6ftNBiIatfvyjA7NVUOQR0r3gjzf2aqbyJW34bzULmJBC_6Gu3UcHzwVU94U_cUVUWbLPYULkoPFZ_CpCFerVdSONcvMyXQZjkntgIY_WUavam-gweVbTDfUk4wRiQuBqquKp-d1MzPeUgTptLzOnNX0BGfVZRMN0oYrVt6-PHX0E2MkTSz0O6DFDeoPXHgfGhw-pzCsD3YRneVbJRCPEDTJA2-7zTNAMD5h75zeJ9QgL_6azK-n2lRnGOHey242i9rDV9rQcqEO1u5gmZjKh0uMOvdy90Htk71mU9ZImw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.022441&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQWD75jJcvD9tGY227n5RzWFs9ZYieLT1R8DLibXuk-QYxOaLZCNN0v9tnn1gYgAvTsPusmJyaOyQjpyDrY5oJwqkwBCg)

**getline** () reads an entire line from *stream* , storing the address of the buffer containing the text into **lineptr* . The buffer is null-terminated and includes the newline character, if one was found.

If **lineptr* is NULL, then **getline** () will allocate a buffer for storing the line, which should be freed by the user program. (In this case, the value in **n* is ignored.)

Alternatively, before calling **getline** (), **lineptr* can contain a pointer to a **[malloc](https://linux.die.net/man/3/malloc)** (3)-allocated buffer **n* bytes in size. If the buffer is not large enough to hold the line, **getline** () resizes it with **[realloc](https://linux.die.net/man/3/realloc)** (3), updating **lineptr* and **n* as necessary.

In either case, on a successful call, **lineptr* and **n* will be updated to reflect the buffer address and allocated size respectively.

**getdelim** () works like **getline** (), except that a line delimiter other than newline can be specified as the *delimiter* argument. As with **getline** (), a delimiter character is not added if one was not present in the input before end of file was reached.

## Return Value

On success, **getline** () and **getdelim** () return the number of characters read, including the delimiter character, but not including the terminating null byte. This value can be used to handle embedded null bytes in the line read.

Both functions return -1 on failure to read a line (including end-of-file condition).

## Errors

**EINVAL**

Bad arguments ( *n* or *lineptr* is NULL, or *stream* is not valid).

## Versions

These functions are available since libc 4.6.27.

## Conforming To

Both **getline** () and **getdelim** () were originally GNU extensions. They were standardized in POSIX.1-2008.

## Example

```
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>

int
main(void)
{
    FILE *fp;
    char *line = NULL;
    size_t len = 0;
    ssize_t read;

   fp = fopen("/etc/motd", "r");
    if (fp == NULL)
        exit(EXIT_FAILURE);

   while ((read = getline(&line, &len, fp)) != -1) {
        printf("Retrieved line of length %zu :\n", read);
        printf("%s", line);
    }

   free(line);
    exit(EXIT_SUCCESS);
}
```

## See Also

**[read](https://linux.die.net/man/2/read)** (2), **[fgets](https://linux.die.net/man/3/fgets)** (3), **[fopen](https://linux.die.net/man/3/fopen)** (3), **[fread](https://linux.die.net/man/3/fread)** (3), **[gets](https://linux.die.net/man/3/gets)** (3), **[scanf](https://linux.die.net/man/3/scanf)** (3)

## Referenced By

**[rpmatch](https://linux.die.net/man/3/rpmatch)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ba02de5c29d5c7dfab9be7ecb4f58cd0&acid=35131&data=cCN7pM_cDx7o9ArKq2DNFpfhJITgxegU_CQYPqzCBYHjBNblU1FfFNnYz73PC_VynWUNS8MID4TezYGdtvaKCUMVzCSLU_m9mqtb9BJGOaxu0NXLnmZWpAqRx-icfHMYrDyalHknebBacYMC1oW9sDxFap5WfVw9DRfxPSjWLMnf0Inn_LkC5UpTXWy1SC3jePUyhlbdwoq_Juqf61PqlHV2nVc6O5cMFwDeuRXZdmtnLab1El6ZpF2Htm7q_t8Nmtvh1sKDV4sFpJ2nwqnIMA6F9t8YhJq6U1JUKk-6tAQNmw6dxglc6V5wcOkv27jqOENKvRjCu_n17ob4rwG_072xIU1KYdjt_2V6r920H9na8J2xxLB_pEJEflbYNWYjLN5XkzqbPeAc4WRuFKTdWpxk0x3lo8drGUEkFf8jRVDa0DCH8ttGDbZWdJveGtWK0yb5s0TnAC0scTmBTwbO9AQEPrFE3z_RfyrPI5IIfMv_KoIwU7uoLwfFCzuFoPD7v_hf6aE00Xu01qi9u7hHxzRyONML4Q8mgeryuPmjjZIPlkllDmjrG_rnl1H1q1iZMZT3Khj6mUZLC3V2vsNy5rKWEdqdOhGmdGTpBe5rA8AGPcXcdu6VetvnJvRyXQkhb5EKXZsvHAGafnAm2Zb1NGsWmAu4Of4sA6iGVQ1COwXptc8EJWEzfkUKyFf_-aI_P5i84lDQk8FbxjedpdRaVxQ-v44zjN46D_elAyDj2-BIUj-aF9Y7pPMf8HBE30iFDKzB1AVBA531HOf2PX5HHDzhj3xmp7kpguaMTmqIfsWrzPfZfXUo8Vkc0A6av7MEzV9GJBq3puWTgT4NJexL7G96oyP-Cei6Mu-MGEpXMp2FV7fHY67wrcjyx1Xa65Ogy1TkD0XIn6YSBuohbxnLe8e1hCHgM6FBDKINicpxiT_m_2_Se6Geuf_MdCEoSv73gPS8MXLSTs-2YWpNdaImdzCG5UMmNc9_RMOsRCyfF8uK0Kz6emf9uvc89bAFSHGPhSQXVyBnt2Qhjeg_9E7ykTaE3A2VVF9WUi8Lne3nHMMg5u7s61T5JbOnnUsd6kHugqnWaBs61VeyZUAwXfW25xhh3_iu-b1mstT89p6hiyekPzDOTZh-DxMGcvIbpDhqUXO12n-CVzbGjSeoLlmF_gSdQ_stEE6eIRDApqgJYuVDFDZ3NGo1Ery2fa_MWNdC1RhWDt3Xyfqa2EP7uUF3d3EwGej7FI0KN1a3DvFcUwbUvIeKapFAzyTF4bFEEFQZXrtdNH3BllFA7s8mPtCwY5Ic8hIVQ4Wo76b7h-mr6HiNQLUOURoXGbAejuJaacfHj9z5ulwngOd7k8dCPCPEIXuZF5mqrFdR0vCLgVyeyY0ERxMChEQ9fMIHEGsHJJk1tYhFwsfRxbSmTQ4TATEPk5fBlDmRTzEzocp7VjP-NTgOt-Pe2KTlC5w63fXnyx29sHZyrI1HphFBEu6lljWmir2vAaavhxNFC8Z7uFAzj32TBTdGv0EnVNgv78wm9ybCUhxGxtFElMBSW7VCmX8G2dNz1YGva-6Gd28VTPgMyKCDhtbYbcrwUt8p6YuCzrSAlo5YQT4GamyENc4iCk-Dv97nRPcbezbhaICi6ngBlXihIMNArOvhZ-3F9JO1JFAnMW9dtiMdMJmUTgSsC-a0IxyWSdVMbfzkBrYGwkf-swPXoBBmGBxfU6M4oOd91uqfxDNskC0-EdaINkYJsK6steqGndpj2AgPc5F1763nCzNQbxP2f_UqlInhL60NHAStU6HdSeYgcRiGaFDw5N7AN32SUZ7R1XoLjb8bQEOWpaz4badC97Z5bGotT8XL9oCefcK3OMwD8kARKBJWz2tQKqWWMvvl_V57aNeOz6Z5VD74TCSGwjPQ6ME3X3loZMLMPpgU196DmTufXMchVLJXC6u5CA5QZKMXczCByvEfZFgQhH2pdTRYqlTiG0B_TSlQMspOWSDl-6QfViFRKSiWJO391DiscW_qW66HyxVB6GS1RaTI-OR0e98yRs02e_G11ic7AcuO4UWY7qy4MgV3ycmrbdzzjQhp7k8EE0za_YdwLW4eSmKOhoQUDMzA58jYoKjSlljQpi0efN-uG3LRFNi81dEPe3rrj1IlJ1tu63ZHIUMz9sJlFiIqJlTpzouNRWNvkpuboEFEWotlFhYG_D3UDY0lXffgJcmCXbm2JVYWLRsENB3jqK8JsscacULHpZ2SIviq1rs7iEYB9JPpQg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.020323&tid=102&gprice=wXQdpbY6ex8tRv9ve03pNjIFwME81CFu52gdcBVsXCQ&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCesxFfnwCao-yKuCMkPIP5J7kqAqltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTPAU_Q6t6WB-xQbt7zkGP-PSoz4dIhviV-MXrw4VK3u1ggIQeg9hGY7xR9e_rK9-BjKtxm7nFM3aNhXKotGzmGL5GIPnueRV2dN-tuaM0YqmhA8Ml317-pT1O_HGNVGzu-F5jI6R0BCUXMeI41_PRX_IibNBlKBtSe1HVC0vui6CXyHCcg_OPIqMvOd-9YroBSstJ6yJjcxNSPvG0fIodk-KL_pqrZaPb82BuQSoo-uRis6EvNmFgyC5fRgpcEfn4qiqEsbgF2y_AD4Bt1tncHS4AG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WLTOkIHHspQD-gsCCAGADAGqDQJVU-oNEwjJ8pCBx7KUAxVgBkQIHWQPGaWIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCeN6FK4HQM9AEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_23t5t-mVcGdC7lzMbXKeCT8LZDhg%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=ba02de5c29d5c7dfab9be7ecb4f58cd0&acid=35131&data=jISmTfl4nHVxOKu0eIatU95vC8qdHNyNWwfc_gtmstNEIQ5Tw0eQLcbGXWnvNZr2f-00sLJNjI1Lxssk39Y3Rz1ii0oNp69vjA6V9IyEflk4_AHcAZa4nLwsardMKGAvoW88cW37S_DHYBf27tDnBWCsv1zXeIo6_O9ph1s1uFwFjETbVRFUDkWSUyIo1nYC-FJglIT4TiHGL4iXBOuSAYa6kKyj2XYpNp-wCC74o4bU83LGAr4GPhKaWpNOMwB6psNbyxXRlunpTxPx7vhpBsCBEbG1XSbN1TZMlhR-mAIKQka2lXoNPelmpxxiVsiRmzVoMPMEE31TOfw7tGp08QKWQYw0pnLdJT_jP_g9ES8W-QixUgRtpVP-IMI_BdX2F7bD3e1n5fnY8bQ7fNmt0HzVUnA5tQ6OVommyxmjl25HLejrS-Z2soUFdJIYMj1JN6StEOAzrDAR0hYbdTkA6QIA8ryhySVupCvFMBXJ7DMQgMZkIazA04nqZFoO7IhGTXWrMPQ923BHf1m-sz9-DmOVm5tY649-nnRyoEan3edim5VXdyOxQWB4b8qNp7PlFf4ud2VT4QFiHFxQgWyO2qQfZlLZapTi3PoYY0yRTCdLer0AK1BzAQLatl0PmLmzjunPAyn_-f57adgjdMsduZyUGnKkRZ98sbzn8WVq2kaqMNwrnuppjFPe3StPQ1_ioQFYZzV4JAyPcXJ7MnFXp3Ed32jwNlpC1VX_kCcfDMzNbMmM9mRK8jZ2GBxeAWfy6Wg8FjtV_ScS4CD6XTSa7BSoF-hQLnFtfhWnOXqeFPEJP-pyowQT72gCKY0jnkxh95_x3fT0ELFqW7rtejjmLKTaJLhDy-qelPFzY5G355TmqbhHTfICeHjxyFZ1tgV1Xz1X04AWejUn4z0JtCt5talqAHh1gnzd8Z-zhwAFYybiWM1UQcqI-cu52TJ5yHizTq0SX8XZNVLZ2OuOP3aTug5B_E0wrgMqsaCxC9CDW_8kgK_BLfM4JdpjTX7K4CUkCcd8LfLNQy1FeJTDGUP6XeYmRzkJZu9Ak5uPGvYenUAbh_zM-walPNZ5QWMig6C0604bpcAuVM7l_DqBjSpAK2t3ei9RADMPTF1oontHQg5Yjp7L5NBjMtgiXcEL0NGwtIN2XOykt8OEktsbedHbYy5J6CQjzbVa5-OTRdTIxUhwuYeUAp3h9AbbgcEs0A-bl7vtR9WR3jZDQ5KFs6rP2rvasTbTft13BpP8_C3IJ70IeI-aI3xMOI51kHT_I_kjLiU-scvC_YQ-X-tf2zaUHd0oyM8Rk4wS2FITcyzN-T9Wx2_UrwW68O8PrAtuzmNLETZvepurbsCdlj2lvffEBWxHUPN9YwLWVCJTNiMS9eumWCHic7C-RS1gnUMISEPJA6tLT2WM7owPZ9Wm10xRjeNp6_YOtQLAPAv9Yp68THlT4tQ4ziITtGaulO4jfU3xK0VFx9MrxgrJL9XEh6lmpAESYHV3mjOMVlWYWDPiBJ4bIZ-yNHBDEaFCEQcXHK_ydkvArMHRXOM1KN_jYi-rWkwuIKrso-udlsZ0mzFtNaRppUrRMuUTkgmKYzRCRPjPBzVZSQNmUFOCCiFLNuhnVf_mNcMWOEkaFeiDR708r_FaruECsJNrch087shtTprGITwYHPGQKsAQ48v5i9ELH6BfbA2SiZK6Q3bz3tNkKjVOrOcs_Gm4AdDSyDQFU73PgOOOJHU827kfhB3lfHEHww&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.020323&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRRDdcZy-lnSKtxHJnHOA2YP7yQFHcEL45kbRL_x8hs3QBFfKIZm_F5manwMsN7yCxu4M00P88yK8DmuDt4MihFzKz7BA)
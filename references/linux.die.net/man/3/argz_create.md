---
title: "argz_create(3): functions to handle argz list - Linux man page"
source: "https://linux.die.net/man/3/argz_create"
---

# argz_create(3) - Linux man page

## Name

argz_add, argz_add_sep, argz_append, argz_count, argz_create, argz_create_sep, argz_delete, argz_extract, argz_insert, argz_next, argz_replace, argz_stringify - functions to handle an argz list

## Synopsis

```
#include <argz.h>

error_t argz_add(char **  argz  , size_t *  argz_len  , const char *  str  );

error_t argz_add_sep(char **  argz  , size_t *  argz_len  ,
             const char *  str  , int   delim  );

error_t argz_append(char **  argz  , size_t *  argz_len  ,
             const char *  buf  , size_t   buf_len  );

size_t argz_count(const char *  argz  , size_t   argz_len  );

error_t argz_create(char * const   argv  [], char **  argz  ,
             size_t *  argz_len  );

error_t argz_create_sep(const char *  str  , int   sep  , char **  argz  ,
             size_t *  argz_len  );

error_t argz_delete(char **  argz  , size_t *  argz_len  , char *  entry  );

void argz_extract(char *  argz  , size_t   argz_len  , char  **  argv  );

error_t argz_insert(char **  argz  , size_t *  argz_len  , char *  before  ,
             const char *  entry  );

char *argz_next(char *  argz  , size_t   argz_len  , const char *  entry  );

error_t argz_replace(char **  argz  , size_t *  argz_len  , const char *  str  ,
             const char *  with  , unsigned int *  replace_count  );

void argz_stringify(char *  argz  , size_t   len  , int   sep  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DvBPsTwdHiLOp8zpaVkbXw4D8WcWjtalUzIAkQ-nLBuM-Q3a2dwMi-1sxK9IKHmkjZQXlbNmRz0RnXO13xDvJAXIPBe9hpoNF6Bcxc9hfljYHUNrU)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsuL17hcjaF6N0sP1MYT-yE30AZ0tWkx989osqXUhBfHgMXoWFwonPprTzBzkVLiqdWdSzv5bSx3mAYX4cqU5Nx2gzAAnKF1YgbCS5tyLecqw3nRsf28TcfbPyhOwRMfOZLVfSkROCkluUmVPz5NbLlFb7J-hQqmnMmMYUGiqbtG5DIQVGSmKHdUSm5FaIGX47Nhyik_-Sjyv8a8hsxIZsqqkocIwUihmDvets6DriuhVkd_6Gw3BbFvCw8L0Y6HOFFwQuynrMU6wkYvv-_S980hq3q-NBHwJCJBglS3_5buZR9ebz0PzzErLOjo5BAatGozqRnhOv5xOLfs-E2ebowZjWH1a_snGxN-vW5mLfdw4-lISYHW9Cf3uIEhyN9Gya7El_5APyNsBGMUlJPxUNhm6EZ5aRxdP6oC9ytnqiRiANjU6buCbFNpZ1BgwgJFvhh-Uxldgj9IacAPQb5QUGMH4b7tIY0Thw1NNX7SqVofKajfdUz1h6jmf8I7r3zZJxvnmn3boh0u06pDJaN3RqbdUMWlbwNTK7k2IbcNkM_0MNDWomG2m-dGp5PZUR4TSyI-AH-WfiJRlWVa6v7uEI-qjr8SFhXXScHfZ7mNULJkH72jIZJ89uBXPiX8Od_B6VQDGDRN1Wlw3EDrbPHw5TBVx2kmoYqEQOvbe6pFunMV7W6-FX7YFJaCyNjDuO5osjDFIVeK3xm9GU6vkP6RNnQ-YxJ-u1KOyu9BDv2J2VpfLe2cWVHFlx9KNi-fW8A-_rfxSSFNnXcdZRM87h1BL5ry4lcbzBCG9uCiCnbRfaanqicGcLcq852Wb7jfRlznZ9mlTHz17876ME2igYc5C8UglYMk7Dupma8ISaMQHiJIzG6s-svpmQG-sKXfxWFKlwaYpaj2gZO-rETtb1pc4f8xo7CyLTIK7tSnu8N1s60ZH1DFEKbPSGEF_Gd0UkJZTbaszr5OCv2mUUnEWsC9h4TNzreoF-WjY84JO4hJk7gGl295Gmn88cM1jvRvGtxLYni1h55kNcDZQryKfxXzWVuDgObShXUim4YG0XNXIwfGD-92v5_fdVD9o9Xc0olRg7jDLvoPmaCjaiqu8x_jCd4ujXDdEP0NihmbfNJgLTBdgk89ayI7e1NwnkGT3Fk2Qc945F4BfysavMjfa_p59K1ooFu2SIVQDKDkSWdgZB1bvoQf9rC3IzfP54oVXNo0GrVA_mo3f_xk_X5vzwcRPdVzwYSsESbN4yF-X4YVQXn0rmoiZYINAsw16T_QrwA3WDL9TzCwPKsRd9FWV33gNLj65VpFt3rGobeZvJ6VyaOm0nyRRHCzVmIbUdYsJcD1Ra1tAkDKlegaWizyAhl3i6Yd18NLz80Qyv9cmvi85giitAKqOrMCCjjimAbT2RyInlIbnSYBXp9c1KChQtSC-TFHbaAU5_ifvy6tQ4TEqEWILOFJJj0_PBhsIKYQXETfkTJK7M7MvcRywVrZWTGb_f6C1OwI75lO4s8wJLzSLhOGOi7RmEd7Cycw3I8KleVEtvv8NmrKMLBvSgNQi0VIqDWFQvc9-y7UAN9iuY8mERGCJhRg-gn2H88eI1O8jQYAIGBiwvHVarm0h67VRFKCUgmMSpikjpM5oNTv7lNfYFz9wdq4Wfas0k16rZEgbEowLS2kocVOLG063KoeeNJRmCAaZ-CbJW68oLbM0rVuGa2loYBJ6u1F46MIhn9Dwsg&sai=AMfl-YQOFfl7bC1rQYT5ozTHlrnGUZ62HLhDvfcGvt8S1LGbUfICR68QSmLxFf3ezWVSOKig5IHF7W7xaToa9VV8IrOIjAZcgC7POgWKKSeuEtFzYOtwxjmcGRmGol9RldE2nqKZgy-tcR4jLf4X43nGmwdt6uOGzqCa-U94XlTmf2H7BsuPkW6IK61Oi3TqvuLIc5mGRJcoukuzmMbzxfaNSmzoC6LEnAoK7QzYOdku6h80RNkLUqZ5wXJxKp9JP0FcFMN5vdeSV9306Q8c4w1mOQjhWi80bEguNjcf0rZ5y3jL1iGcVuAdDtXSZQOy3HR_7gZmU5tT_E-kV1_q8U8ZUkj2Sij4WZmyd5zFmsoCibLAnWDN0z86bWy5cpcG9omwWVOLPzk1fWbONloM0Hy75qb-BIrLIZEACtsI0hJf0lP-jGDk_pWiUHsp6eBmlhtaZMnqEt9SoLvNAszSEvGVUt37FRXOEGEwpGoFWmj1GFZortC5W0Eg20Kwvj85KAwh-w4C5dPwieV38PQklU6JI9sHT1HyM6AAVq7yYsgYTGFN8X9s9kszU1Gw0IOosuUOBfO7MnHzQGVjE5eT0RHTPX7GvLX4pAg-udlIcEMaJ4addjAR-MQrS0uSLlhViqfiFpj5XBQqlAQxPR1Iz366pCcHf-wdA7mwJg4wxHTX_gHD4lhbsTPCYIg0D-Xr_-zlShr8gVH4A5Ut1v-6G7LJizDQybXNuff2BGGARiLxtLd0BrOtP9CiR2FbPDI8ypRHB2hXIbs4VM1x70M93lHreFLJ8Sl5gwkNyV6euwfsLKAT7yZZWIYAVnICSA14iSVhiOkIR1L-3Iq_ITJ0QYX4TFi6s7QIBZZahBrJ1mUJ_M2jzqg&sig=Cg0ArKJSzO5P0VkPfGYW&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVN2VqQs7MTC_FpgDpm3mAzUqLY25Xk90aw-_m7VbWvBsW0uTh0gyjk_UqbSuH6srTJMkspwlaqD1jya5CIHLgUtBg1weethmYZcSKjfCwflpXvJpHw5ev4Ry93oHXyhBLL_NZboC8gRdfuPQZxb0eSRGdDryZsbN-YmdcWxmFjpzQ7P-lwAPq8_Xnu5as8poD-rJYkCjQZLrfjYHKrnaDxv0gxKv6RKRhoKwo9PkoPuePxNAwAdzsc-1RSxhi1vu_ZG0w3EYU0MZrBfUjdPndvj4CoCN72O_LUPQ5yiHHCRcO0VH37tWznY7w-WjhtD2pFuCJ60mBidqZHY4hPND7RuR8vUMUPNuRPvXpuIOARjefhesWFqdEGep9ZUtwvRziRD2onkTo0kQHge-97ktKEL9U1X900BNDeIzV6xdFO1HNkuMuTCk0nXRZHxmF2sg7s_90vUQOMW61qbQ2jVEHySZloTzpqjvCb3g2s4ydmyK417ITLDU5UcqlwrV16rzSsSbc9eYytLzBgVxMVgf2cltHxrExubq0wqAf3ZA_JDwBmWKo7dEQSYUEz5WkNV1FMV9zgeTEJX6K6tsCvE9UaWkWq6NUeXVIUj7mi1uoox8CpxjpvM_F1zgtCAhgEh4u3I0gpaG6k55sbxOnJZqZ7ljYf0SKhWFS_p6SAFOIHCfZd6A2SNmGyQdzLbsNcRb_GuQbCpYHZi7lVeWK9SpNy2BRkcURIsBaQSJUSr0COz9FTAFdLbhxxXFnnJWTsRgG1U38Hyad2Vp0eAO-jRXcIBGCwDRilalMAxkeLyYSNjFltRhuIzIXezUVa0o_z0JiatvkP2ISQ-w0cxMcz2zGLJQkhUIK3PtVLTwrHeIKapyF0jGLqdLBZMdaUoUfIBGyBA6BQ27_V4xompLSvo0IRIuu8e3aTAGYX7mg12ojH6ciRjvxFp1T73aDpvo8Nh5AYV7xruvKweeds7crGENSuNw1JSjc1XifwXY0rgXMIa9W6NVcifHmkOro1GA7rlXqez3w8-7uw-73vE7b-dQuKeVWl6neH3ZOhjoOQyCNmzx_8AQjlwSdTH4m3Hrp4rYw8jJRhFHWI9GHATYrMBevvWxjerxxpZf0pFXjds7tTmTU9U6cbunMyYCMpX6M6l8hRseCLT7MDQ8JHWcJnCpf9DHkyhtk6K0hq58PKS_nUvfsJAW2Cxq_M4p1oMiP8PYaZHluchuW0lTneP6NoUsZlAgps8b7FhOEtISWf0AiP3EUp8a2xkTI1767YUM03ib-i7le2JwU-cfmuMFzXDFQuO9HMJBQDa4zTk6uvTRPxKMWge2RAuXb0KqqUo27twUpggJ_QGnh2OMqxPYBLutLeUGI2XhKIo3PQJDSG-o6tlgrGUFZFNXZZHVpk2dNgC1Ja44h1i3hYdxQiF2b3jj0rphuq2lDRXoA4OR0KwsCC-knBIWypPGilbhkPA7k5uyKW1x_aOeZavhqHCWQOByrVKn6kPViaz4BI5TMKju3_7J7zajx8qg2vSrbMinBqNkciuOLcnwo4cF_tuyFwR2bNGcZzxX23bWrBIGD7WlANfs1ZLI_1NK0Sp-VQqul4VZRX9AwRZ6JyqTqKXnHaLY88LQMkITWa8E0yC7TeVU9Ewb6wxPk22xqo7cWbHfrsjBo0ICARMj4Tozjy8Hq0wNn331rb_QYdxNcJbtEXzzrarcxKvNbngVcCyP8G7g0Hwc9e1wjbDA3RCmOE1QgyWKl160b8mcjZnaLpdMovzV75mVA_fB5pW8qFd8ygexJYd8Uxgy6AmHkc9z4anZjSH9zFLs_sC-aRWI-11oSjhwysCUAWTjwDcFA_KCKAsSP_7J1r5H_jNd1pQ12K8uWrV3kxPtI2lZP7jDRWFjURdZQ92jhfRVB6Asl_xUjQj3s19HZDFjzuc9ehNU-WohrLZjjbuqzLmR7PhLNEYR0z8x1MmQu7etm26d9ULZ7MFPQhqL-DnHRrSiN-EfVolsQttEl0PxUTvLdt10EiRSBqPRsBv2mxy4WQeKmMONFQLr35jpoQhAiy152F6IbEDA62hA63wsfsD3dxfysgNjwHu6ENv8qzxQjpY7dyq2jD5BDH90N5HlwWb0GBi2Fl2X-EWCT2NrvqR49Ol-_l02c-qZircjTbO0AE8EfPB7MnwxmtJRedAev4FGFanPpU1oxbFMpWoor0QdaRyBNAFESarm0zVuvsGid4xxTaE7A_uPsviNLfa6EKlNG3qc4hnJ5UPOxqUiZ5FKgurmg2kOtaUw7okAuj3b6cnhigYCG6B0kW1DDj5GQT114s94qrIqLOJWyjHaUnOTvRBP6LensOevP1fwAjLWHnTbZOxwsJJ5kfW5vM2oLM-fcOWCbecpVtM7O7YiJUK4pIe8SWu3ytcwH_M3StWTV4czUQysCZl3t6epGnJ_m-Lln-d5dtzhZaccc2)

These functions are glibc-specific.

An argz vector is a pointer to a character buffer together with a length. The intended interpretation of the character buffer is an array of strings, where the strings are separated by null bytes ('\0'). If the length is nonzero, the last byte of the buffer must be a null byte.

These functions are for handling argz vectors. The pair (NULL,0) is an argz vector, and, conversely, argz vectors of length 0 must have NULL pointer. Allocation of nonempty argz vectors is done using **[malloc](https://linux.die.net/man/3/malloc)** (3), so that **[free](https://linux.die.net/man/3/free)** (3) can be used to dispose of them again.

**argz_add** () adds the string *str* at the end of the array **argz* , and updates **argz* and **argz_len* .

**argz_add_sep** () is similar, but splits the string *str* into substrings separated by the delimiter *delim* . For example, one might use this on a UNIX search path with delimiter ':'.

**argz_append** () appends the argz vector ( *buf* , *buf_len* ) after ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . (Thus, **argz_len* will be increased by *buf_len* .)

**argz_count** () counts the number of strings, that is, the number of null bytes ('\0'), in ( *argz* , *argz_len* ).

**argz_create** () converts a UNIX-style argument vector *argv* , terminated by *(char *) 0* , into an argz vector ( **argz* , **argz_len* ).

**argz_create_sep** () converts the null-terminated string *str* into an argz vector ( **argz* , **argz_len* ) by breaking it up at every occurrence of the separator *sep* .

**argz_delete** () removes the substring pointed to by *entry* from the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* .

**argz_extract** () is the opposite of **argz_create** (). It takes the argz vector ( *argz* , *argz_len* ) and fills the array starting at *argv* with pointers to the substrings, and a final NULL, making a UNIX-style argv vector. The array *argv* must have room for *argz_count* ( *argz* , *argz_len* ) + 1 pointers.

**argz_insert** () is the opposite of **argz_delete** (). It inserts the argument *entry* at position *before* into the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . If *before* is NULL, then *entry* will inserted at the end.

**argz_next** () is a function to step trough the argz vector. If *entry* is NULL, the first entry is returned. Otherwise, the entry following is returned. It returns NULL if there is no following entry.

**argz_replace** () replaces each occurrence of *str* with *with* , reallocating argz as necessary. If *replace_count* is non-NULL, **replace_count* will be incremented by the number of replacements.

**argz_stringify** () is the opposite of **argz_create_sep** (). It transforms the argz vector into a normal string by replacing all null bytes ('\0') except the last by *sep* .

## Return Value

All argz functions that do memory allocation have a return type of *error_t* , and return 0 for success, and **ENOMEM** if an allocation error occurs.

## Conforming To

These functions are a GNU extension. Handle with care.

## Bugs

Argz vectors without a terminating null byte may lead to Segmentation Faults.

## See Also

**[envz_add](https://linux.die.net/man/3/envz_add)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWg3BkEgdGIThND4eVwBsLKf7lWvCwu_Xf9tLmwQ6Ujai73-I-y0SkMqG0BpDE29t_PcZMM_pTwrMrfsVKQJXXRO8jYDvrexI4EzwkciqUrCkWRQnzhq_JorKvXs13h1EM3Ry1zRFiD9FqbUAOiauBG0At7TgA7S1SGqOyd49iw53z9TASBoD5wjzPEUwhYOZXhCSFGEdMFiq74_jCVcTq-nw6TYnasN-_6vBjcAsMa2I0YFYe4Na4ite0NdF9_7Pl35um24CpPVbSrCCOTIyURZvk6Unz-2LgrI6d89lC-EY2IuSaYGF8D8uDq9dYeW6hhQndLE7n1jL41aczr_X-rdQAFDHw7v1Rd8Tq_eRziBs6KAeikU5nUyHqYVsp8RWvZ8eBH6IL0IK79eOkJUOVE_XE6YSBaKwtkGcx54bPjEOuShGkuqKi8aEwrLDaioWTXM68vpE_bWeMkxip8Ljvmofp3X8KNIqJe-1NIc9E19nFrsPBYGkTshp1_Fn-gXyTPtXfTQSfnad2iknqVrhxDjYoKrhA1TtF73fFTb3YvHqfbfncN_NMlkAN1X2EKz0_dYIHE7efRDpZBTMObLSTM9zngAejL1uiYTF9E6LtsomcT66aTbkd1QLUgh-mD_FKRPYT_Yn6daXilwnJofZormkD8n8eFByBRE48xQ4eDC-zd9YA1KYotLOnolovvBDU58q7O9A2BkTMpfvm5ozgJyfYUR-Q80o0cE5Er4FT3LrGbxtZ7vS1Sd8FmQHwh93Pn1Oz_myZscZPKbklF6Iox_6-syWaibkWg3O6EMLWTe66PEsVps4k3-t7smZtofmPc-b9zkco_dbRF8s0-ISOxRcx09XDp0YAXV3EsuPtewpASgMpFN38iNtgcw1l3ZcdkGr4yb6z7aLugm_VXDzkPhRmrnTVusfyse_X7EqNtOPCLiRbN8mBc6tMqz5uv8p_opO7FlzS_Ttwbw5H-79kjhwDgr4ZNV5hizgxrNKY67fxxqpVeXarXvFaNXCJwmNKeprq5Ul6dTCns31_RwiiYKTU22LNWKdw2lef93eA68P6bexnctfx3GYsOMFSv85io7MiAGDt56s0AyuFKDb_6M6j4Sh7WQ6RxR4mUgKMYmmtJa61IBTjkUjFE_rQ8lkzaPe7_J2kqb7WBfvHQ_891t2H5eu2BamkC12FHMvrtqWCE3yLe3zpRk6mUr2acNBNvn8puiZCfSyQO2pqwST39ZeNk0PFwmTds2RKv3A9gNAfr-4MmLVWfK9tWqxa1OeHpCrwZ-5B8Zb01NrTzCY9TirerjgSe075KvOHLRCpDunwR2FgnmLfLzFjha5NDqc-BmWX5D-x1ZH8v5p4sVPRk69DA79hVrcUiaGBNgs6cmuG16sy_hd1wUgJykieD83-WKVZb_N4-OBVvG4QdGbyUKVfM4prpcwMgSQJHKEIerexVFajF7w6cf2Q7V8_QfOxOW4XTapDb-PIT5pCfII66f93z70hzVnBQqkF2KxVIfZHj7ltAsh1LNVuVh4c6ijTQHBoRQdLsep5HsQkP_M4uB2zp6Iu3lTNY8MyIYvkrqBp4shESk0TZg3yF9M9Z5vW656UIf9uW0sZYBkCZw3EaTfvATJtaZwEursmHsIo_fhySaXmVpe7xmY_H-Ccy0lxsdvuNz1oN_Wb6r5x1-00hMaVnpXaafMpSEBAd0bgzHWbkf729CHnD-yWv483KNvKpic4XwKIIqR-oKp6U8ooVphEM6njcX3OLDJE9iB7nI0zAfe8ccVYTINkAbkbbT2rwumx2sz8S9GbbM4XdW2leFtX3ZtPdGacGYxPc-_TFSjzSDeye70enj7lXL96ax6U-ugQJGv3rTYsSSgTMc5Sf4gsJNW1zKI9zW2B00hrZ7QCpDa4abf7ez4Lk0BawZuzbpmG1hwsvIsjf4IHEoykP7umKuHKd89i_VHyzVNAPxcO0DRDt1jc8hdehChzCgWV9iCBmhTEZed_VW_BUhL_5qWsXem20FwJnp1BkUYR_ubnHOkjVPGbM_AFzNr-VW-lBrR4KLvsAP85zmMBJp4QF5gmnFRYZdvakoHdpV0I9vDcRix4g3TMwFGNanuvnSnnJGNUsbmf66naKTECQxKaJanlY0zHzmaDhrJB6h-AkHCRHpRfMueqTw3gZ6efYJKfqsieZ5V1KYxlHEEZ-eiHeuarhE5v4QEYZBGn4ZOEusfGdM0qA-h4yEvk8srtIeNKyiN4xfUT7cSg7iKTNPls0-YNZoIpqxe3DWNu-Iv4CTziAxb0qWtYTWi_js2qBrmRwKFpnl0Th0pIdtmUy9rhtI7cVeY9N5-vDK8KjMzudy0vX9CnPtLCkym1vvdAEGcqAK6wKJ0YWGqcUya9f7j3BmTIsLtZ2aIgJFnT6iFuws7YwsW1M6y6s0Ei9maFFE-odhv9f_yOVhn2JzbQ-0RpbbKlyO9bRIC6sAgJno6LUVrkc_PaGvEIte3a5OQfgqSCMdaE8xFVddWxM4CgARvcU0rEp&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRdR4oDdVEKN5ss5anBsB5Q2MWZmGw2BV59Lg3MkMmF98nJDlxKo_Gc05o2VlSj7s3OpA6KQDX87kBfmPwz-O3YSz35cA)
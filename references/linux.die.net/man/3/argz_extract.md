---
title: "argz_extract(3): functions to handle argz list - Linux man page"
source: "https://linux.die.net/man/3/argz_extract"
---

# argz_extract(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CX6I7czEFUGHvc11KcNcey0qDjY3jtQJlV8gGSZ8VaA2-dWP6MQMNOTUErdGuVbaexgY2eLlijO7GdBA1TvOnBOGxbLUDYCozYmwPFJPw1tGywrqM)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvAHmvabetxyCtPTgs0AJRvomCBhMRUGLpUUD1Jrvt4RLxx-lgghVppcSfVek7XjSa8V4yR7n-6dK7oXcMpwGWS0dPUl6KpDJeqEY3SaedlqdsgXJ0t8UiP7i7g8i9UyI22o8SRCNS4QmjnNsImQk8fC4BDC5MRjaVL9NNJ_yLfqGDxwcKIB6j-EolMWEIYsO92g2_qwkjF-3y9pes1h9h4xpuY1AH2J1yumTud1OGPMAc21JKvJn0SPVlfcAvZAp2f4GFJrMM-mVN9bxpc_pY3-S9MDW6eQ6ijQySYajoZvBSHnum0FHY-cnRcIqUQsDRaSKDXc5AYmIu--VHkwY9l5tKTIKaqLfzuBuhbAqMtMsNFUzqDbmNBbHeIemCnQjAbmB4tY8dZCENQ5sNZZ2tamk0fThrFdHmsr1VFqS6de9M5zaK1sjDrRiYeaEbb6epWXa2M4XF9CXX3XBKI-jSgVk8MVUSLaih88hiRD8JzCUzdhhgfNBnB8X3skIS45It1yMQ46JkCtipw8YUgH2nTq9t2U3TKqS-G2pOC7jHfU1JzpKuBZr1ExXWyG8BPTqP4mjnvHKF_uWlG7AtqzOYqG64VEeaGK5ZQg6zWM1aMJaaFWVrsK3o2yu8TzQj-WzdSnN5n5VCpSng3O0w9HDsbyAYSN8bjZgyNzL3oDH6wQnaVIDsv1N_gMAhcxBhcukn8wNW4d4AGbLfkHciSwVP4YJmbd4wvEr8MbR_RMTT1KCAIf77WtjJEvmLPuNAqDV5nHJ0N6wJ6YSVkikm8ePhpPa5lnAzhqW7UKRJWWRkdoKBcZuOjfYAmqavY19exTQjNbsv-truuLBQOgt2Gzxa81MmIeVXBFnEJW2gcVnTIiQjxPkSV7TzH4APnF-_dM0Cb9ZMAdOBbOdQtWsAka-fRk6Bk9GU_NkJUN2vxPYjjxiD9uqAzUzWGt7SvzoTlSG3VzaNPG594eQy--G0XOU4ukdOLuScIpcyiXDpwA21NJDrt2OM3eB9oaGskLnur4CBRSHZp8aj4vNQ0GPOcBnPTNi8Ypz_eKtZMLWvGAnFULIdqM5Z8oVVrdPfLYnmmu7hRZ1zgQlAgDP04Rlik_U5AU55e0aHyoD68fvoxsGZuR-Sotl2D5wtlxExSeOAFrAIqUUJGDsCbePQmov9zhm4PiRjRLC-hd-MutcCZudMpewpBLpNv_XtTV1IAp5mSlLpQGfXuCThDRbwmS1MjuE-ZmAhJNvOERmiczi8kt7LLQj4Uy4BjD5S0Kd2kxFWojODdyskPBtQv9oY0fHq29UDe3iQa-qdQsr2A-ua29TDGB4GxRJIzirAuA_rdIPwIVDv8wLD47RhbnugT4HNwgYKGub73QTxf43yv37H_U71wwsJa8ikZL-pOvLWEBiYUw6760m5ZQHswiM2Lx3kxd5Ap_2YvP2X0i12JDBDACqJrTVjX42bKMZYj66CGupPqHaSAEjyq0WO_1pZz8V0_O4-0msccNduyc2M0QDFgUjhW55P27bJnMJ0PBF7bWWsVtfCsE9zdpAyjf6wi-3UawxfOA4gPDUrUGSp0cUMl7HfIYVsMyn2xtD0vRDulWWHSnk02pAEf5-yXOA86UzDSFI9MWsd9Vz3IYHItm8LqIt5iRQ8vPjKWJzJ_FCM9NbIOnS4I_9Kk8ZbNj_DO-t6S6TnsxCPKf1kq_iCv_N-3ufD6uECl974PfYg02gSr7kYWR6-F8UBZMmjPhR0&sai=AMfl-YRe6ezOHnE7aYKEhk-V8Ygfg3fxE1JDQcwdTZ6NnvTLsV6w1ODmZ5iLIiSPHVcEfaUGzRtLrRNJ6HETBPPlemz7LjXrrZkdGIn3P4NOiHoGmDh3-hvMWsM2x0brpHna0y5fmhgC6ay10bhDe7YQ_CY6tsBN43cp9Mj754YbJeQgIesn22NtDGY6A6mQKxzEmMPfvFobN-L4HB4Ygj8qXAfZ5piBrrI2atG-dy8gGGqUyColjuwSjEjs7T5iY_6hDa0mve37ZRXoWDHWwSI3Gkw9DjP5G7HdME-5LQgHwnjMW--dAIS3Ni8qG5k_nOIZOL2PXfTBCsemvy0bSPU_JbeWx5uugBngvnT3qBbgCepgfHujBIk4cZyEQcUvEhsbpBcj51SkJUQgQShnB5YsvpHXSMP5x3epf6K4tc8eELXu3jpfLXKGJX0fJ5Yja8kBdWdS2fohFKMZytH_lPqlR0mAbDrNDQt_35rztUFl6JVAo_801wgoH6kHRIcZkLv3I-GjndlR1d_FyaazJ1sDZbsG78KfPgU1PQJiWud8JC_YMD-t3ws5mwgvbqbSIRWaJ5uO9NvO7r-alAjScrUo-z5F1vdaKLJF1qiQqjzLW8JhubfrPk4f5z28v8j4ro_LhciYNPmSrNAxRJowsbanLQyCVpsfIWH-JjNoNAbnrf_fCLFY9wVipghz1F81lYbt2vpQAM12JU9bIvhugnqOSVrAtTH2fT-rG_eRHvHqRr4FZRs3MJnEQN0ZMQTe1CE&sig=Cg0ArKJSzErq9vEIJGcj&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV1KDprIgas6kLnhGoRd_XAUFxUEjMDSjjiZHylPba5OWr7bMg_MKVpRXqrYK3CCKNt7jEi4lWNlR2i69L6C23hKxCrcXcjPz-RCB4aGqBlOhD4DpVlnVZ8FTe8W4fCzu2ObWHUg2GpR2GORVkRJZqU_hgGqLKDNFhqnIwOgjcXFzsA2HlILv4kbq-KHhcZ-oLdaEJyV5tIbIUJouLy1LscN_qM67YeeMzIfBxul3G8ktGSbOexlq5gEap6NpZXv0FkNKWz9dm0mrdT0dXzK9MWj52JrwgiPTCYHPc0MuYF47bOPtsNrW9w-HG4U5SzsnktO6rTWKbg5ARJZunVN7alSDCu9sEnMMkfykwQLkFdtbo1XkdLtrNI0M4Wf6PJbNjwrqUNjw_96vOgVYxMI5OI1EYHhQQR0TqyKvmmODeZbkzbBrEduyOm5LZEBFrTOGIeYpVAzPHopWTmJO2rZuhUqx9UwFY5xa8JyK_qtQY9wW3dQ8-AFLCZGrgcDuwcE6EypHpziDUJw5W_YUoFUEQpQSdyKFoFlX9o8Fc3qG09fx6gOeoiBHNoRR9u1sa4wLOMEV-DuXmBtPmPecDlaTNKoeN1aWCOlZ2yY6l0dhdgV-p46otU8GlEnAHheTIrZoxj2e2udlk_gZKTLAfBXfPJsD81T-CtxxTz1ytK8n_T8vvqDcz9heRULSEbxHq_vRRzy1hZCo0kOFgAOmdZ0QXsSCKTsIvcZk8lhJz8W5VQPUZ66Md9pVoO8pexkDJdHH4kCoQEOjEsANV7oeKYWDL6JXMRtZWZBicsT3lVsdWZ0WXlFKhIniItqo4ZwwOf5p9JGKEZRyGLO5TrDkwHN1x6unGEPv5S2I-Os-4aJJgTP7kb8KuyUfzM9_xuIqJJZSU3-tQGbfRMddBLn2Yqn5N76QP-RoB2dTrWoFtVAFSvt1rJZSxYcLpYxo5G9rqTswD3zG3brHXlQHQ8kcUD8D3lHk5_zwpEvRLPYnDUy0IaPJZKA1if95iv4KpSESbOWrviseqtoEHyfWh7LT-tT_iX22HLB6ii3dHM8Zg_eoee0dvr6zrB80mmgJoL_L85hJSq-32Bon8PuSe_bQeSg5wDd0VwEuI7Y3fYn0RUb9G9eHNwb5d5uVNIebjwIFg4tLb4ZShgwxI0T_mXOVicg0XybIjOxiD0oOWxawzxlZe5YhghyY8QwLFuNdsSyDZh1v4Qk1-qHJjE2CGn-0vw5AmmzPK5BAn7XzdGk4-cbnlKi0y-CEYzCH0lZ7GNXkAkpqAe15TY8gGFJ5kTKTJ8JJVOr-TOioCOMKUBbJRsGh89MrBueHx3-IvUjTovOeyGCl3oTCF0iYKDjw2XGTDp18dZyz21w7MSkwkRVzh2pzjBAJ8yXIdYFbe_fNajFqOjWzkKF9nVWGj87iAzb79l8ClJ4WBlBBshCOmGfTPy57mo_nfyG0S8nQi5uILKCRaq9-qTD6y1gV-n8jlX1IpgSiO90k1g5okGLNkpuRw9Znf0AdzykxudnsKbyXc5Adble-Vzpscdg851R0VUgOgB5ukia1Xz-LHl2tlfF8T1Ak_OrvoDWoFJPvYVIq8d2ggcul5ReGMQpwh1Q-YrAxddEyiuLFvzv2EJLHTc4Mq1bYwAwSkfcouHaKkSoSjdjyeoGC7NQY-OzVrmBcZ7MAJKwy5l8F-BzZsPBhjTCjTcpzVWjuWJESgoqsrWTHP0R8-5FCeagOMHZ9wqppZtggNgq0D1AdywdIss12iZLSgfPFnOgi88t0x5vfwHwXh8fSWHQQRtpVaDYLV7qf3xMJkzyWnmpVBbaaGntge5Fsclo79dAJsVWyI1IU54B1gYZUxpNucwxItij5w0_tg7GN_y607xocTW6peYarPAOfQ-keRlkHSWgi3U5MxQRR-XutYaDdc0XlVfLWbjjqvqdhpw-gxcGCqHR0iR0BoUNIBHcEYl7A6SxAQhFBO5ic9zTfV0xdd0DSME_QKtUm3Zbkrfzm1xfPAxy-XN_tHHQ0CzO8Ca2qzjKH0x_yUG1f5TPOEXzqOlubGpFHfpTBuKoUsZa1q2pXHhrsz4QxpUKyaaQ09pk9gmI5zhBsy8Xo8GzptS_EgvColEPK-QSNm7xJ00QwnhOxfV40s5CmQI1Th1JjFkfNl7Q7DfleiHRA4_lrNCNUvON_v7PxCEvK3rJMmW4qTB75AOtxovcUDkLeousAmlHexDWBrwTA3xeqGw-n2W0hWQEgAH7DIPVjJyp-wNGvryXXzdjvOb20DSAnJPOLKwNphlifQvcuAVwPzh8RxMfSfbBf6ims9FtM1vyzwU-ta8eHTjFetiao90FMJzSzfQshYMuGhofNZXZAIEmlE8jZoHDoN15ONlGDTglYo-ND-OmYDbyAOkbU7HdlyB)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT5C-DE6KF7cD9Oqpd_nX6Cc5tMi1Ut61gM_J9CeuXrMNcvn4eODyzI3DNMo_OR3n34-PhuiYOCbNjEp1Ms05Yc-bCneg)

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
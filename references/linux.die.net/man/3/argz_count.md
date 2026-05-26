---
title: "argz_count(3): functions to handle argz list - Linux man page"
source: "https://linux.die.net/man/3/argz_count"
---

# argz_count(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-B6Od4-c8fZ6nXp-nhV1F3fIVMkELZHu7ONmWE2vYUakDvhOOtBUk9CnLv9jb2Vx6_hZ8PCP918lb5Zl1HrpxMNpt9ktc-2pYV2M0XufzjMQHiaKOo)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssXQXP7h1llBO8hdBFdkjT6Bq1Ub_T1m_9EGzDkRmKNoPDHi1k7jbplIxcmFCbadF-YwBfB3QByME_ylHkmtZdZtdvEeDfXewlWW_eUOL57ZxbXTy33_pXGvDH9U5tbmL-ZG0OjLf2E17Qc5JWomx3y0B5zkSmpy8oNqoFtbY49FbcJMHdUQFE23_NOY1irLusoOnb6ULrAb-5W3OefiuaS342TbKPGQwHEclPz9-s5toODN_GpLkSr8ge203MV52wlI6fzfd5vjXcat6_DS9J1OziTCxFViIW9vpilw4g4O3VjXYYCKzmxiiaQN9zK59xQEHZoM0ZKHl845BFN9n6Rtmy6h5EDPBoi8l8hcmx4iJ03HLMeldaUakOSvNa2ygi3_Bp6_GPMHTSV0vYW1zutJRG20Y_eKYPc3f--f7RCtrMvUawc5Jogj77wfeyvpl_AafiNmtBdPWNbrXsnR9PuXn75AoI73UWqzcl2MONc5zsaTMy024D4cCQT0qdjrDD7Ik_j_UMDuZ4FaDykckOSCROPOB34TiRTykFOrpHyJ7-R5mDbZmyMLmm_7YJUszysPgH48NGBU2SjzEzd800AN3Q08ojlRNCELBKZQh7LKBEFm6EtO5XbcinfkbyYDaQIOZD7v76jDs9zOUyW1tDX6D-1oKoqgbdX48PlyXEzCR90-LQ0qW_VGIOcxw8XnU_duLd3Q9CDH1-HJdC3drhLtCBzO37_xGjrTHkxnj9Pxf53OoNu6HlUwBTZYAKzJKwUfGJnCSOR7PkkeLJRBIyGL3qabNJSvSr1F6KZC7PD7FIt2neGdnqHrk2Lv-ux1JOJ4dpxo0RkGJXSydx5e6cVruTgGkytBIAKXZU4LfurlehEsehspmwSpBas9GMq5A8pbvKI1MRaRk8RNgL2hPoulUwBic0xfDCc_MW9OUzll23yzvZULR2sw_fey6jplc1yKRyB6oBRXEBUwFLGFfyN2lsEj9yjHUpw1gyCT1pxy652ptHN1CjpknWaXs43UxC0s_2Q66nJFYRQiVqqSJ2udzYmYrCx5YUPGEnCTI8V-qMyDMJRZV8wJryIYbda4ALeTo3am6HrYouXGcmK8ZJgqbJXLO9sGKU41XiZc6JRONrMuzJt9wW05353XryXOj8HEo-8oArwY9b9l6FnTEomJuKJvP6w8ZoFSh3Lzy9wn7CIzC5gA-TA0mcuY3OdPhzkEbmH37LrB1pIyTV6qFXGo0xI1l6oGecmpxwwEhmuQwN1r2WV1Ys1znmdm6Pjc47ktok_bquK8uRBS9wml1OUIPRX-8Fii8bsmLk-YaLnpANHeQXnpqfP5sBPRKAQhaImOhrD8syd52zpULwcuv9ArNXAAe-Di8vy847Mmtg8kBB9ZstlzYKWMuDgYck0HcrzSkxprAX_AsN3p-lgN6xl4NZRU90g3b1jLH9-VWOKNlTe6FpasML6UuNSBAudtB0yrmuaq8nS5kOjVlPNQTCuRrmvZ5yVSu2JU4aMBY667fFxx6U3poLTcW1tGJXePP2Id1R32r_XxkZ65cIDK6ILyDLdcwO7dNv_YXJ2d9LfK8o1Rw8h7pKVHmPh3L15k2c4XvVG_3vKXuwCuKciu0mk77T_WelW-xjT8VH3SAMxdlCszpvtr41Hl6j2VQDxrBYjR4ke43SaQMZMvscv_2RKZgycJdbcPGl7ZUq8O_1BqpEsfX6Ao0jU5AGdOC8&sai=AMfl-YS-sjUZYAQLIIf3AJqJazlId8jSlQO3-1np4ACNeVFO7ar1Sj0uLHDVpjYWMa2TEbqAHp60PG3gGELujApzVnsXKNINX1u4N_P_6aXacAopenSBk0mSsDGsqFg1xTmQmP4unzg-myKuVbw-z3O8EBe-xIUTjpfSskX8935dmrJkPCNnPRf0AkT4VUW2AX-6uyOsYS2hsSoBh-WhAaR30DOXaO7SYyki1T-_0_TKtc55pxyC7Shp3ihzMuaqQ4oI5YF-lpm7xUvCqmTZa1a2MiC9nU9hk7h9fEG1z2INnDTtFzZAvXyfbB1eYiSH3GLLFCQBZYH0Dpee2xnzcE_JDWt8ZTMrvXZWvpDPIGtEXplhEssmePN6ZOQxJYMEKKO4m2QQhgmF3-8HS2-06M1G_-_6xSq6W2CcEYrdfSryjqZj09jqgvCw0BTwYLkVdqEqAgm35QbooaR1StGOGcMyRZNNnL-A9NxtKXt3Y9erQ0LGcb7zpOok7Dg42jhwusgPqzkQjUb_9LbRpE6fkI0mcMOvnB_3CrnuVr-n_YLysUlMkwpp3rNzPpozU-ie40l3Yhw5cyisLOm42h0YlvP1X6x7-CPFGXWt0DU6gK4u58nOrOIu1GrVTNYj2jy8SUGqx0sgrwdmBUrR-jRopseRpnAUIfUTIaSPuDYGAwOxwyjGFuZh8z1Y2xZN_2iXPnnEooFisnAVyM50uFugUfuAhlp6wO5hNzwfabz2B_Zh41cemzmZgUwm5FADJvKTNBpENFs&sig=Cg0ArKJSzHBpZtTLF3fN&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXm14S4NrybN55v8z0a3x1mcwOAvFsXOV4fg-5tJycipu0jP7bJwd8nEKc_LyH1Xa3LpGS1UnRxrFpMjI8pN-7jDXEnwEmVz__AttRNsuDrsGsYAf4piu72vV7BEiTHluFB3aFVK3t5OdWUuULevv4hbv3M_g_FTGlVwNLak-ueq3q_mLWf10X0Z_IuvgQJVcq_qFrttqrKn4wKbKfBrYVOSxsPu9rzyGldN8DUwMUhe3VtFfWK1WcjMVW-cxFF4DSaMl_rJiOZn3NKgW3HdGiJ6toDM4SqfKWPUMQpvqt-7fR3aLoi44TppJ7kg9DHtXSL9I4IesZppk8SZI_zwgluFz2XaIOu-7bFnkuSp-EtOJ94szc-gY1HhhA7FnkQQS9xz6SJX67F9FM3fMSbxI3vCLq1hexv6oy8BRdxhwQf14aqn7LCjx-wKBtXbRenonUroLMjZy1XvG2DyJhPLwQ4DwMVv1qrEtzOnMOQlUTjzI5Ui1tCOTZPw0Y82arg1W2w0etJfHnGdLa7Yg6hwa9QKurE15zD8W262g484Mknv0SIa2S1Wrzz2IKwNU-Np2QDiqIsw6eEhW0TXZ00FHhhEmMP0IW1VITpEmc3EWHHXNS8QaOnHb7fiya0PyjkYaWTINUsIXFWajQgRcMK2sjuLvUgRkxVsF9t_ZneZxYg1f9n9J0oQjWqOunXp2fm7ZQh8eirmZ0ztVacSWE-sE6VYpGx0chX_6lXUc_lLgbV9STr7P2aj4J-WKfLISnCjrmK-AijCEe0NNNYY8iIFEh5Gj7GfsM_MLUeY89fAneaixbciv6NPzLtjMUIyQ_5Oijkq8aDuZ0A2w_pV_vf6iDZCPG5b3ZJRLJlPNOVWuSTI8JJlyiFfCjkSxUsCdBxrFOOt1DLSvnzBSwCUaqjmxh42fAwy7zM96S6-_UmMtFk8Nbwzcrp98iGycDCPfFBkeno3WaCwP9l70iq99TOHfbytFK7BLnUH6gvEDrUc3bq7sGPXNVyXRMjZm7M2i6l_3hlR0QTwAOedlDuRhEaRsj4J0zQlTdO72WB_1hVKpGVSDPWP0hYfb0HXSj-Zn49I-KJj5L67QDNK7fn-JH0U7VQx6MjG4hbs4BmvT0JNjh6w5xdYN4cCOMDj_JpoNVr2oWK7FqoyP-U0zRIbMUdnt7duJzDNkEZDWaIGdJ58e8EGbMOMYPfmlhQcoszEzOqpYcTXlm57AJp1iO7Lg5xvODUn0PwtluDXX06fwdeNeVKOrlQUZgOhdpztCIF2mLt165LCI5rjvNGXAxet7hNSqB8lXzdRXedcZU8i9ayEWmcj1xfxrXGu9sHz7kg1v626LY8rIIRtQ_Gq584SvQCppB6fIkq2AktQHIveXSAYhJcwKTKuGmuv1itC4xshBPBnT6GBEKlejXtGRVVfQX1Ns-qUDn3En_gIeL5x3tId29YhVO4e3jUAEHsWLeS5u-kqk8NwOcGrP_gKoCBPZKDM2lhF1Gh_fRP78GiFc03RChTu_sdLPkUj4TAyEKLmhPNeFMcOBH19w9Ms6C7PZNC1pQrafZUxPDbB_tzofsnvEImHoDMUSlkQTcRACG7uCKuxVnVTINRBmwF4IswP1KexVxCs3jT8BF9Aro51brQ-773l3OL1p_OFDAVtfhhh35PDRalso2CpeL01EYKDHDAab5BAYQH3SGbhekLuDbpQ09YpIee3yKkJ0goNwwJFJiiUJfn0iJUxrwKJsl3Q7uiwMjsZwVzjxXSJl0WVcLBwmPVUBQIayYgA0LdeV-o7WUtIA1sqe7QQb9tIVIsyemcw3VamokAleAMW_E7y2kA1NMEUdmR74424wk5HF9y3YyT27Ya1kUUPTwKN_nZAZUVcx_PX4tKoqygJRwbPH3eOH3R7464VFjkzDD1-M3zcbDtFaCL_vM3ppXyXornAHYP10JWsPV6TtvtJUCH-7syFm0qPKBlYC_JVZ_vT-2W-QtKcpcUXyr9aX-69MC3SB6DFBdqzRhg9AB3OetSkJg3-IEea5gWj4_OunJYpFpFzjVw3ohnN1shbJ3dUMY5ILOq-3TzHoDfSYZLJ7iod2Km8WErId37bN4XxOKIOXgsKma6rtEiITBqxKRqufsIGSrHGpj5b3KgLA_iqdwkt1SePV9hXmCCqkgsrhKg_uycsss2n2-LT2MK6f12_YGfAFkjue5VDGRgFCNIx-Lw7z3mvEdkOn_1SjobtSDLLstZo7hbjz8_TYiXUarbVcKG_Z7v__cK75eWdGt-ql-xSTPn0vHzarMBMYykqnz6mp4CCdy3rnswz5Xv5uQHT48i084x2aSAOeZP4t15EZrn-mxmfPbcQYY9UbCuf0G84Z-8M3_zxdoIr0pzni9sKa4YdICK8V4AKtM)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSRFl_pOO4aEv_QpSjwXTiW96KfCqM0VSgG7mt3NGXimHWWqLmQ9fkNO0-lMmUPt3M7fYunxEIhsZO1EnNI4ylAXQmR9w)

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXzbQ4ijtarsOHBTIaPoLkrH0vjVTTZML1kxygKNFkqUIJC1ntSHejP-H4POX8DHhSXaJXc-uyLd3cyySl2mz8fwULCXFn1hSual_1OZQTH484pCrIohf-5nhW9l9aJYwXEsNPgbQ4mL8-W4EmShpxmtZbeLIlR8gyhD7wFZEkju3GXB5tdg2GvNrtMbE53yVNP6nVTinkFCmUcXJ7zjhnvIcuVnkgeqN_o7VHkXwxIcYCs3xO2BO7QFpLKH0IEARWLbAzz_nsjkebVfNWrsZD7BYZ2v27T6g3_TqsEfdYIYPd02cU3TIOSLc9HxrZwa0H-OP8CNm0Ju0xy54xFkWFBr9RQj8f5uPw5nCrZAa0L0RmpTl-3EFoP85-iQtIBV1zUT4xSqHtyC43qLWbn6MtVUqU7yKFHBeTgEDtlXxSlYbgkQ_W3Qrc8b1sEPVa9ZMWEjH2emIOKERoWBmKevRGyFaa5IhWhRV8g1q6jXBew75TZm5ZLi3W-JhT-5VhK1eTv1yl4iA2yaQOslPuGGt1E6DLqFIScTP-M2bVyPMhdxmLdwrVQ9OHVTlUGebgWCWVHM4UtvXgHdO8RDIvzYkUA5TUQ2IxxScY8VZ1_E1Th_vLJx9KuwR9S79jddBzLTTqc-Fa06SssIL7CgH9BaSrnKBvbInR7ehMFqKhjtcu6TlvuyyixkSUN3yOG5pvpmAP7kFsX0ojHe9g8KgzX6vbX4LrwssjcL7LZwRzTue6NBhIk3UC4dO377xiaRXv4Tud4627-UlEfykJqwFczR1xUKsmgypPCW5J2YtkFYYfQdfo5R9rfjxIFig1VGoPm1FC71cA737DsAC27OZdcb9s5yStm0GVa1DtrNoboyZo7V7CagTOQAau_pcQxL7dSJoBHbWt3pMwSE8rKIQVHR1WvHHINalNDRFfpH3x8gMQh1cskj7HUu9_S1vWVlkM-CuK7_sRW5g0kH4zt02okeN9yj1wkGTluOkJGUj_B1OKCaq8aK3mMwQGEJYMR3BMM5Ajg7Da7O9YXpq_vow5jcwcYSABpDtSUvqfoT8liZ--QBxCKu6U3ewIdCEeWnk7VcclB2X_6VUfjeH7dPcFR6j3lA2CRvGzHeDLaPGzs1Uo_4mB1V9Wb3JdUFtRzCkuydCMIQs1mAo1ZHtOyy9CLf1SGz-XQ_ih5VPJwpgfGCCc3NAxJUbnhqBhbZCuJoBsnhDgWbNNuqrD-ni2DwI9oox06sW0KtHksxJa4OiIxNJYxnDaRtFXKA2-26ldMXvx4IXYkMUPKwaTnns0nEeRrMS9Tn9Km8lR_sRjMK3yqdGkRPU80pgjYmB9_DvNmA4OLpSyIbW6jkf-UxRLJtk_D2EqFZMm69U40hbYA9mJRXIan30Zf8_sd0BdITN_em3JZ8YUMIYdd1E1-m7rsT7TV192mJCykPyAB1xrnQ6BQDZeLTPo42QDSqjzT8yLKBLpqbyyb9h97K75AwWf-WBauHDEChPGSqQQNGsmxACd0riVBgVZrWjHvK-zPPvslulYGjQ6kWZ5UtMFZsYfuT42dN2IsUdqon775Hh_hUCiL3plNp6xUG5_Ni273pUj5bPmNjSVktEKvEXltUV2gxD3QP3rloTOZQ4ecV26TrT5oaCZKzdsjK9vNcj01IywCZ0ZL4VTG9jU_c_EOOQK7S26ARlHOp6WZyffHognK-Ab652cwYecM-ZFM0aWx0CG4LQD7QiofS05sen3iczc_noiZ0hNqNPYx8qQ1EP9yEehc8TrMFyIesry_PBJhi_ukzpFWObL2F-GGYi8wWfdInsPBWoZvLzwqn_RVjVUZtAYwWqioGvFfy9zscVGtzIrf3yz58ryXU5XU6WnLINSUfGVgh6euvdDXXwZp1z17lzCTYNYczRAOYxZH1Rd8l8dRv8UfP_knmvTUuNHL5ueDeeDfIZMycn2Ng7AgBJq3xzLWz-wYSF2DxllWynlCEIE4Y3AyBY6oEc6CGJUkEukE3mYhyGkI3uqPbBvMrMzP9rdfo2kW7X7XTbq6BxmxSS_m5fSzfLiDRbGcMKaP3EeKeKs4FUSXbZKjHCuuclmAdLIK9n8mSk-5kbu-cI8lZALq1CmIM1e75f8_fq0pjp6VEZUJuM29x2Et54I_oOziqLxnFraaP_JPVoUetZ9hDff9Q5LslMaqsn4AwoT1h0IBYFEfT1tB5ku4a72HrrsDZdEWy9PhpP7wMrPErXE731v6wKCA297E8CE71y9iWl-2c60iFU_ooPdN1l8Syhd8-niLshiscVETcXPCyFZBpgs5zkuGUnfjX0N9R9q0ZTWSsD7eFoa0pGq98R10fgVPRySBDeIUu7kemoLvmGEOelcRgMkvKYdIFHS1e3Rgvx8H1x3abuFYPFomBRy8J7eFJ42UxWyNd1k-Bf8NfPm9NOFmYThXFK8G0yi7W2uPCJypoCdqRDbRNti6PnGOeoFa6mLMPBjdJteKVfC7qBMnCjDxK8_EVAbwqR3nBLWWJLFU0yduJw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSOysZ0k9K0g_ioVyIjzFYOeJUOhrc7y5O3uxg7OD-b893Q_buxXoaQWkxDUDKPAeSnjNGePrYtv9f92z8I3-S6yUjTHQ)
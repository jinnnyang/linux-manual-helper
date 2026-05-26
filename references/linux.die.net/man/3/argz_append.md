---
title: "argz_append(3): functions to handle argz list - Linux man page"
source: "https://linux.die.net/man/3/argz_append"
---

# argz_append(3) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW1hbZpe4LEnOP35tSyZiLOfuxgg6f_GfNCMETNn_29ALFs5ZDSTM4JfHpfnufycy8le-rbR-Cbp4cBkm3ulr6_rPaMAOdgo0C9ZZq60bXmkdTzgSQ1HvtEYx6L6xhtxCGXihCuWDUMDu4rh-gh746rx-cwk0x25dFmftiG64Q9pnosjUwe4gU3Nsyhgafo0KZyjyJoFcoaFUNw6BXh_ECykK3LxvW0BBmNvHjcm0SBnzGJVkzkasegFhOknvRUoG8QJ69IlKLWSEJpG_-jLd96A8llvJN4VLPcPWe1L6Jh5A7MhnmvWbFLNsssL4MkGyz9ZJNldh3aRjKWEvVpwSmWlF7tVtQEo7NqwpwLyrVDw_pTTcZKYBnTU6HLZjSWUpvXY8Ad4VCGGiiODK_0z4RJZA8ECkG3JnJLy-kQKBjOwVTjUawzy0wAQ3wBdaJ6AE2fj41FFNQesi0XWXM2Nb86Wr-Kx1T3Em4N_RwEbpx4pqMab7WDkRw_RDWPfyuc1twjQ-JX3ZAo0NMfXbMDP86mRGt74O8QdDJ2-I0ZkGnT_oqa1FHCaMTdRh6G3G8BTm1YW8QoqB7tEyE6ukktZnoG0-p5KjIklOWfwSVKynJhTHOLO_-RtCUoaJiOWip_FtAKwME2qMisrXb9gDddRoQTQclKLWltuFH14FsxuGRX0ndzQ617yirIkbIA1BInRWtURBnvFvg5-YWbrgG6Eu7M1fVHCIoSFwTJqcMo4udIX8Y6Q5RhgrsPQOn-BA_mzGEteAwt7HZcIEVapktf5Z3YzHbJsDTbNbazEqksEaf8wO6oJywpbVmnwM322L7FtNq6OXAfHmOA5BLANF0TpnfQBaI8VJzXCtuJbDtjz-Q7JlytavmtTv6w9tQcQ_oWq-hkiSSunyj_5njfc1c04PSPC4wD5wi0qYBwSspCoHSaTXzTGxLREIfVCdGTr7ehMiDAcWqKYdnnD90q193hQ6T0lyN_d7tZcnmZTZx4SqxyFkxcRWMmQhOAaqCREKFLAR3OIQhTFEk2PYw-Qb6MwNwvGJ1fLBrJHNc1nceGbbny1kfUHeWVpYH3VEpJ_ND5cSmFQLse8ddPModWHKAwy-I6lU7bAs74AYdIv1blqSaHgSqhkVObJ2QA_3JcVmo6Kz-uUE23FSc7YDRSLrrLI3LVMcUj-ehPhmjzMQ__zCjPyg6hi-eE8G6wYbdAo_FBckQDy7Pwu8rddYc9YpKSMJ7Fja3elmogsVObWAR13UlTh9ywwXGMil5Hm1CrdS6LaE5mFvhoCo268zNX6RQKMJWo_h5D8b2GvHb7u0PQcQiXBzYwTV_cBh274aiQnZmtK2LwRhjjmpI5QE2TrkdLDkwXVUigypHAqIvwLDjlK_WwaBbQfr_p50MxIMiqWHKYJEna3ehEfFZwKI5HfDNsGoVCULklJt7aFetwuOQFbJ6pZNZZtch1aPyJORp-pLoxuLlAHxmOQlUNCBnGCZJbXD0ZFHVs0YF-cmCj2AsQNN3KOjyrMQj4mwKddcT4x-zgr1s65Bwz3d3pH5S2FDzh3FEOQXmZZRY3MhMJMf0LcDQh6x0mByE00rHEB-8jJZif4A-3x3tw8lOsG9YCw-SP8Ifhd7WwqlEI6h2kHEmdGgKJBSAEFgUErswprBgWJ8Osc9Jib67O95GVdxuPgs5ossYidDzBecUoQ99EXo9aIHMmYeeRlbeY-VdgS-OF03RSpHbvkuWBl0k6uEyJsc3EUz71TZsc7-ATPJGYo2oPISjKPDqSJT71CFzwR47sy_SYvqcpuJOq4XHM0x6p_7EN1KZTxFzOp71tuLlX0zevkFMa4tMBmyguBF4b_4gMfYnfRI9WRAvYLiuUIgsXmSMSroTzv878_uFwPJAMlEui8y9mVj4cE9UQQOoFPeD3rfwQwkQgoHx03L-z2kzUa_K0pIwDpQ6WlZmHCN1EUKeaUHeGaN1yVk8auQWSxWjLdQh2WHnCbKgwmE_lbvuqCMQa-OrQiKg1aWRchw24l2uEEDeWLLqd6ltI10B5UpyuMCzXFBFq_EaUPXo50YASDxLNAgAHKwcp8PMSU7Vy42RsCIKNJuQ7IGEmUCpysvzPXuaFbisYhj-fWYyNqdnAoDQKZdJUrhrH2G_LqgRv6jKXuqIuEuSjs-eV7YSrOJGWE7_VnNXrdObiYXoVOo5Lt0r5BkFV3ypTsEE-PzvYYZyAwUCI6nH1tNLIZtrV3cdg9Y3n7I2GR6xc5oz9a8LfYQus6LUSTbOf5ZcHkh85dDQ4sJplVYdtMQRHUmXlyNdeiUQHuqhzkwaqoLjx94HhxEKxt3TNB8PFfONL0q8jji1p__VlAbGTIpMq_SRfiy1RbWF03sCW96VctY7ahebnQaWdhS7miwEoqE9BwZBXpMyarWozqxWNLJvyvn-jng02GZV1b8IgUTn4vekSI44W6IDb2Fp7MIwhQcx-NVWG_ZxEeER2QMItrlA6YwtzAkdgQyer7ECnmVMdqDuhYxU68uAhG63w6v02&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ_UbLh62YKXVlvjucQ3GA2hfns29T_FLt3ZQWRkj5pUfULRt2tyJ06rq4AIV4LpdEewt2zZuWooGc84a_hkSTXoRn3Nw)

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUvbmdvjDj8KOIaRsFuB9th-gFKEuyFo8vkCe1alAtn6UQmSRkrGLXrl0edqAmDL4IRGR7hUNq0LxKEnVdj_Ep-FmWOKuyXbGs4oNO3VswV_aK2B431BIJtreVcqr5EXtmGwfHsSotMTD5Qrh6Xp2elXcs_RJqsdw4hjub_AoUtayXCiJO_Z4_jBZhbtn_AxtW35As7BhjvLxgp3eECyp8z9tNKLAduA0T_4vuz9CcxR1yqLlzkaTpJGmUmGtu-9mmNE6V4yj0nCJodAZ7N_u3HoxatHgvzjpvaTRnObowf3EUVfvHnRwxui-tifQ8YM2vufpIGvmuQxM9ovmWamiuhbp0o7T9cMuBOznoJUVpOq7ttzFiSwdnVHA9hKv-3r8IMgtwOSPbUVIO8y4cWN4tDoAdbZUnSGGizlNnhfoGuP0oI9uswNCJu5MKBouTFMWdXF0_ikJijXPnyTw6jRP72U5q-6vK-htQOpNjgxqFlx522bchfg-B2I8uZqp-QLyHoT_kyjfXFaXX0V2PpI0R1W-k3-vGxHRSNaJCsCUovgp4kteD4Pukjr2xuzS1Bzu7xi9ur54waGpzpUWnFnU-4jRLvSldflWiXmwzlwbIy1onluH3IeLu9FMD8erAnlUk8p8IP-qQluTB_TBK7EQgnRkJ_1R1mu0PvJScVSM9QqUj_vmFF4x5SUlq8gnpg9X6n65XzZfE1rCZja8FzJp9o52dCMX5bLXuW5FOq3lGU3pt_czKc0vjqhCR70chCWtgbGDYvcTpe0ilXkPwYeVu7iLt2ykQYTeK_ti4CRbViT14KELPeV5j4ANoahMVd08HAumyzsNnpq6kz1FFMfMaHlOzE715Hcmj5Q1ze0I-YyBbf2mBoN1mJukzB4UP0YO2fEt0tRk84J4bCKy8aV8xSrPiCvV3Jca_ZQ6A5SnUra77xPNqy3SxmTfr12--DlEVWm4xKChuAeDY8z0XPZw9UMTc766XKS2MkDzHkwFuo2WedAhphhb8IPIeXZTg94NaK1pUZUGA0e-nSW1E2Y3Jh2SHBDEZSGygEbxnOhfOKI05kVB4xrkNpQCIVeThDzgCxi6vM7I8LKxgis8r67ro4UayTvyLhpTgkJKM4MhySWiH7MkPwjAzJ4ojAZCheZWZJ9iJUqtQP9ViK6FjxLX42w2hSQA48h8bQsfqTvz8CioIc8bc8bbu98M4kp4wozIJn_1ytWc6LT8inPg-0gTCPn0YFXPlZXst6NOJYt4_V_ELjDgbKWQ9SDRiOXb0bo8Nh7A78BZSUJE5rDXDNV93UogjoLCSaCa4yBLEJgYyPhZ8ObpnpFMBoFMIZW-J4MG6CuAV2er1zoHxdtXyR5021Gg18uSoEUFiGJkwiE8KOwVxxzQ8Y6XtN-V1X76k1iyZhW5zfv6e0iseZqACWLyixMq5yd3ZONfjO62nq0zwBee-mulCadKYU_t82C__KMLBpcpJp6th2Qs7eKVEy01V4t-B4-NW7a6OhkmUzwHtobt5pB8XJ-qHrddavtzgtIiNhabSLF99OkhJdpz2bC6GdGGqJ4v-KBO2et1dk26NI5tobrvcmB40KEcf6NWav5rxU1HOPgO6SGc1IVtzlpa5DTZxBIfLI2uRPAS9BB4qDYbWE8K8dpC0Lzvm2OkpU4mb0-oLok5MHSuLnyH6TNIzPCXgL-7y3zuobYfYMle4OIwelHig9I4JJMtVHDWpoEd5Wo9P2SJiEeq1SAjWB7lrjQkGjtnUVwqyMYmnvmshAZbXZee_w2PluONBfzwhvtTPRdwoir2SDEXPFgBLZTIQDPRJGqup3Cbvdxp3aS1T_flSXlzQII4h9D2E9eHdsNZQtp0G0jMFeyo2D8XPJZilzN9sBm3ytHGZ4iuKt-sEpchPQSGPDmxAtn79QtLXCFPCOpzGoTqHZQ4Wlg684x05Hg9_-3hS-M7-7EhXYv1yXdpqS_q2d8pvfqAxqVjgE-YNjSHY4oqW8Rv204__0AjN8ut2HTXvadMlI-9Rr1ysrZkVdUzbV8lCIgpRzwWadwBv-ETlC4rzrKV7dTNrY3BEZGP7VWVQ89xGw8czAFfjZ7n_JHICLlFr6hGCf3fU_Ukc1UeFG3QMY7USkppdRZtX1rBVCuOxAvS_K5fGnAdFvNoZ_N06ArCf02hVwMz_wsti8VI1S0MZ86Z8QAbkNrgUYC_Sxx2UrcsDCyobwjJsSAzYQbPzuYO_go3GAiD-kUxSB_Zx1YYP0dH2k0lmJULnmZFlQyhb0BXuy2t1QfcC11z_LvdpXTg_t9_aEKnhh_kUPJefGvNCax9VXJl37jYm6HgTWbiS_Y8jyw9RvLA6fL5R3OAE3QLfzvVuI9GV02-eZHUYuD8ClOYTKKoHOdFbm1HY-3tiybk3SbyW3BEBf4iW3IbvDtTFtNDDBjbpKZr0lpZmaPV2WbLCBcj1gSBf24dFYnMN8YD4DWvrTXWrl8kW5EscIiqrv2xUeo565AxdBtj86Jjb_bWcZxmWu2Q&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRnUA-_90-6CXJudSf2nDIEXKShVaaKZgmbiigHJC40TMAjE78TLiGopDhvSW8C5-KRLA18ZJFABJB02SyNvOdwMfs4Sw)
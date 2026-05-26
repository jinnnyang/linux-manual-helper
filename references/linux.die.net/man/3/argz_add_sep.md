---
title: "argz_add_sep(3): functions to handle argz list - Linux man page"
source: "https://linux.die.net/man/3/argz_add_sep"
---

# argz_add_sep(3) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUwbd3Kkop7g_ejQrculdbIb1xTF2v83_s0uO7qtRCBT-1yDlecKa335QaTJd4EBjp7HAdqsKzidmCMozYJZzfh4aLuLbAjWMiJ1haWKEjhJg5x3D2rRjBG72068vbTekQuRWAbQCa-oLpjy_WCcZOYVgQ43DB4vpVOS07Leqs18rujcyIyNQ42wKtmsKpBp6bsfYgNNwfaLksPdVQtlKB02tpEHR__KSqCOtxDo-Wa5pWRIwEYqptKB3TUokUZww_l7F1V6S5B_rvj8fUbjdrazxEMx4qYGxiqGH9BEXMa02Vhawui1xbsUhGsMvUTnY0QGnkK2b3UnEfSwNSv2apGTn4QAAKG32nG1cU5ZjJjrhDd6gZ9D3aOMojaEQxcCVfMs5UYwcYCTRupyGyHUZP1Q4xZQmaC3TKOS0Rvsbr6ybttebwVHROVylAWXc7e6EjYMItoHa2JxwBjGA597Mqvd8mzroHlMo2NsNOFSAIONZyYlI4N4z-ylLA-uPHlRnjKRhzlucFr-Vzy_0Uno2XwA8ER69WSpRlFRG9l1vKrAW4EwRWLqUl--fBacUq2qu7T9-6WU2NqTEU20EG4VZyeTm3giMJR8vZ71yw0QKESis_6ItvG3-fbW5nIQhllbsjqwGHHNURzEQD1T14mUHlD4gOqzTXlxZQLOvhiFor8UdW5-2qP2C8w-rL0JdnvhTa99vx6_pWV4FijAOUxydHXloYW5r-h_nnUqwXB2RScYl3Ckavg7dh7jdscESRnqdYwyfC2q-JsnldZRzLEphpBygdn1Md3NT-As-57VCmhDKhNo0TIyR4jralflQiXz4Qt-Vy00kuC7UIXP7K807NCEvBUry21ztp1eXby1s3RNpGAtYSR6qIwjbTFHsiHljlPJ9FH8dVcXSaFiplxm1z17BEE5pXAFgIMRexiqxpULt5DkR0fjSC7DPUd_HrzFgoy1mo8v5r5kJOW6QmtFvrkT6d0jq8KpGFQk0ZFFZylWubGkqPiIDgJs3j30wQ7YJblVQyk27RTkq5Z23ncPV3xhomuHULMOYtB1xH4ZH9j2mTewZBUBF2aZ_BazdIfFJ-Yx--SinCPXjQwlkUYOL0iS8Rli0lnA3AHmS4Qs6dUfXHiQk8C-OOZwZHllDPT5Hm5VhpMe3y5R7IHrWd3pelq6kI0Y5ef0sLkMJIZTucJP2dNeKas9AHkfCtyYbXeFirMU5p8pKPFSXZfgdaowUgMFACnJUiOI_uHOapafxYBFafCGjU8ifX-aBX6LZd-tomoyjrPfC6KWkUiTLBh1P4g4OpW-0-dI84mcBeBQeQ3g9DErXwls4abApnOce_s4UdkXg412rCkMQkgEj_JHqb74JZcMEJ1ygL_qzHOVD1jBwEOfIx2L6uFpy2tpvdM1guAnIuS--H-Hd6-6CDnOcVMMysMvJAHGjQYbQ44OABnzSFWiSD86go5LqrhNPbn45ej7udjP5167dKKyNsxbnSwEMStOmGm18Iv5SCi1GebaS93DtobvFryHbyjooO_2drsnMlk9oLOXLE19bR5RVe_HQxyLkSnKFUxBoPS9vsnpqx9Xekvn_1COea2_1QlYxHGdEgNLEH6jpKh3XrOqcKVMYGARnmFxkk0eHcGo_STnDpeO398fbTeK6k4FwF_RX5bQhgx9GFlfmDY_iiXC7-njhBRmFaVkja5HZF-eLajhfpFjLS3D5RJXbmpSiB-8XrPUHrQN3uOVo9OqQSlr2kwMlNbRxmNfLuLFB3TlSgXBqoYXJuHFH0eh1ivvi3P7Wvnjqs6vuM1ia3fWRM5CXcbEYDSpECKs-nT_F33KZ3523LFB_nKx6a6lzl4JluIUEDw9i8Sf3evhOXPU6OVi4WXnx3wsXTqq4abKwOu4hyK0O8ka80v3H513pUCjxthcMD9WXCWJwN2yOTaZdYR_2xYAR_GlEdrwr8iKKcippysCKJbp7QWhm1w7U9g0nMBzDLi9J528xac3wfuvWdxKIF90pG3YNudzDwNI-BYvj-lTP7JxhTCuJwAosWbWB-SryU4Gp67oj_AMpnglDYgJcW7JLb7WkfxmxlYeGHuglL5xcc2j7I4OqQhOVMNcTJHlJZJPZUg-I175A44CR7S_kuBnrwa3xoOVzx_XqN15KPpH_AFOJHmap_Rydje_y16ZMDPJSIQ0wvXvwSTncqaRjK-ZqWbZuQBiNSi45pDFL042ftSbBpD1WYbEVYBr2tazMQPpKAkZFAgpQSdd4bw9q2PGrl4E2aISOZIEwP8fe0Tvauiv6I6H8y5L97CQNp7P_IFLqVdt4NxfluoPYAQlX1OVtaNSV7k9CAOGu2zFu7GMJk-uFOENoW9vATAIaliRvjnrzOI4iG_pxSvKYBWWYxkCNQpNjnwYz7nIhj49ko06rmWZmU7KfQKmG6NP6so7rtnE3vONTLV0IjcX8fiv9vqIIKjSrqNpjhAVMH1mLHKGeKjGU4IGpKexrHujJ3Hz8Yz1214Q_-pCc59-CPW&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR6GBW93NMtLwIbIeUtbnVof4zrzDx0nPDCnNl-bOBJdXI2Nv4PYI3n3_CvDN_n2FRO5ZeJh-tr9YL4FBirn8mg6UN6eA)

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXqqh764LRKN-D3x9oPK5IZD-aw9VxXP_6XyTqFxmyCwAHFeTANyGYhvDCqDi66grXSV1j56yKp-8nfhCFryu3NEuQ6NGqTwTK6Vl2MVqZXqrzOHvHHHgA_Y4Ry9BRQbyf2wjO0fB_5XeHPsafP9DnWfYVgA81mfZtQ8fvuz2mIwH-kLiVPmXkgQjKqa3p2awCb3BRfMkoQyhZR3TMozRkMWy8YSMBfeFPkRBgI6sFyFmyQsW8S7M-Cap4RWaATtJWZ5i-Tc3pcyi8zpYNmUXfX61zJifWM4zv7hdMSCJWwjEW2JiNIjHRKyHvTR9fhLPjgQ8cBP_CtQdvh7oz3moKTXAsbh78dd6dHWyv23D-pSgy3zhnQRtHlsfLtpFsVAMx1sKU4TouhsrmVS69TnJe77GJTsROAYA0XOQPs6BvFls34x8WCnbuzJXzsACTrMWppMLUEf6fnKfzZoYnDUUjkxzuxFknWN8IL13K05rkcso9wxSAMgQVdhMWwR447feEx0bgUAnndkTop7ORgLLzQDnRY6J0RSf_NmdBS7ziZe1nV2TlL1Cz3cBhVbqhR9okyAcNsuERDuWgaVAYj7dk0ago0w9R_uZ9F8l-6ronReazFvfKJ-8P3Hkn3SZ7zUmAvn1kcyowQR9YaD5UInR3hKJzz-5PM_ozZNLm-T8pW8KiNn6MezR10905IY4a5L9dLYxIKnN6joIWDQrOv58Co0ky6VQkCFwTpDh7caqAO2sqnxees0I4SvhkNZeffuWj3GLOhzMPz6CFmfO44s9q_SZJRIhbiY_lIcBPuiJKEBB-G6PQtQdwgC8Xk35Q0ZRZB-5I-jIE1O9_2nw00wVKGaTSD-3N7sq6scAi3U7Pf_PqfDQcY4hk116uuzqTfcuLhf4eP0pGBDVwEEqETl9kFl5MnJxQxE1HHLkP8_QBqT2edpwZ89YHY05uqpxsGIQ9_-niYcvge907Q8RcNa_Zr0gHNsbvgAsPjQ9qHGot5wAVTf7bavtplMIXRr_q_XdcCGw5gK7LLv8rVSGIeNKzBNPn6Wkmd5aAPjko2BLG1QHroAa7TTAXHXMyB3bNwA1rTjDsce5nxBtKjCkMvi13N8w9pVsoGW4ALhEdH7vI44kR7lZAz3DYy2GxZBdnKONt4SJXHNcz2V8mHZgap87ynEvVaqKJ9Dfy9BItZucQ25qxTq3-CrJCg37aNHhrFDk5cCBhW7IA1AF3ZgjWHNiD2sEBDdhusBB_DbYcSs5-IwSSjfmlCNnmBf7DmZpFCyMe43kwc15XVwO977KGLG6qRpE9adH81QE7ZakYZE3I2E6el3xPE_78q5oLD-YOOtt5V4L6Cb-qTK_pAj1EQF3HvMNwMqwTsdpzZ0ge0Prl0zUCn1Uv6c4AMCeO8yebtUHKN6N7s7MZ3FMw-uHU1wXg5M9w8rCpy47-QXI9q7xOa-b5_Z6z4cmudbBCjml_oleuizAt-S3eWervSRcVbog8CZmoctxg_8OeXNt1oq-xOnGctc1D0YJU9H0ZJOZwSCPbo9RkOnwOrk1Ze_V2L4fobT-nGG6PvMQd4U-1O1CZJffX-TSPHnrLmb05xSHcIdCm7DBSqdZnfpnYx7dAldrQlZTZxOqfpNvcwXAAyg70ersn5zBkunXCoqrluyxM8p99aMCef530hkBAOvTzZHZfuGeTVeLDgCnNoFom-OuNBmvEKHhUztQdzec95kzG2HVP9Siel4cnCfJi1XdRSwhUnZaacwV46BIWjDdbXJVnelEMPFCTfWtTfGeEKUpdj4Z-jXjTFVe7o_MX7XNYQrTjd0mMYIz6hD1IJlQ9VRm1U13hYLlpv0sTZe0le39xtN31hTMNjsvWhK-Wfu3KBljegveoE4KCLvHwnjp2bc0cxZd8zRQ8mZb_fP4NQBsVAiazNgBEh8I02qMPUYVxWKM6RXopNeD4oZ_r2Tabig4fXqsbsxGFpUA2hi1IqWM3ochkuAlTEF9-nfOgW0M-PHAucb0lb6MJpi5nUkaGcIErCvotGytr0CUXudu0Y8DXJ8Og-qWG2c_I1uyRCZsmtwL6MX6zEJXgej6BqhsLrovp_snBhqwo_Fb5ZDfkYlw8r2d3-8O4zV8iJb4HOuSVUkBNztUIAnS0qxV4bnWIb-EvCOnI1CMrR1_d_Wbk9H2eiSvGD-XRbVSi8OnU5HHiRZ8YjG7Fdh5nzP8gEKUB0F9FakxvMe3lmQV7c0lQmWUxVz_wzOCmmQWCruJ_sqmLh0U61dWMrezgP0DTUjbFP-d9GH7rXSFzk3m8ZdP3qalFWs_ENWoRXT_VtdA10vUjNVKCrLJz8yhHWQnWxN9RD2xNM0YgdC_FLX8hrBHWceGvs8InV59GYBWM1xWukjwIgJlevMBwuS2y2ln5uQX21LpvGiDgIyKaqiMjdk34tLOpobEiPNYjg9Ofdwu4ySMnMLPNkdVp56qYfucg4g14sJ6kj111vCVxkS0JPbLIqfNn-ypoV7P40UspV3qZRTAGdPA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSxotfNE2VOoPAcqR0O-FKgnGd4GEDNcOBoNjgBEmnyDDLKnYaGxdUkhFEi0NuaP3kaFWZ3qXAN4ue12aaslR3b-WBbnw)
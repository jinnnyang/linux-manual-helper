---
title: ber_str2bv(3) - Linux man page
source: "https://linux.die.net/man/3/ber_str2bv"
---

# ber_str2bv(3) - Linux man page

## Name

ber_int_t, ber_uint_t, ber_len_t, ber_slen_t, ber_tag_t, struct berval, BerValue, BerVarray, BerElement, ber_bvfree, ber_bvecfree, ber_bvecadd, ber_bvarray_free, ber_bvarray_add, ber_bvdup, ber_dupbv, ber_bvstr, ber_bvstrdup, ber_str2bv, ber_alloc_t, ber_init, ber_init2, ber_free - OpenLDAP LBER types and allocation functions

## Library

OpenLDAP LBER (liblber, -llber)

## Synopsis

**#include <lber.h>**

```
typedef impl_tag_t ber_tag_t;
typedef impl_int_t ber_int_t;
typedef impl_uint_t ber_uint_t;
typedef impl_len_t ber_len_t;
typedef impl_slen_t ber_slen_t;

typedef struct berval {
    ber_len_t bv_len;
    char *bv_val;
} BerValue, *BerVarray;

typedef struct berelement BerElement;
```

**void ber_bvfree(struct berval *** *bv* **);**

**void ber_bvecfree(struct berval **** *bvec* **);**

**void ber_bvecadd(struct berval ***** *bvec* **, struct berval *** *bv* **);**

**void ber_bvarray_free(struct berval *** *bvarray* **);**

**void ber_bvarray_add(BerVarray *** *bvarray* **, BerValue *** *bv* **);**

**struct berval *ber_bvdup(const struct berval *** *bv* **);**

**struct berval *ber_dupbv(const struct berval *** *dst* **, struct berval *** *src* **);**

**struct berval *ber_bvstr(const char *** *str* **);**

**struct berval *ber_bvstrdup(const char *** *str* **);**

**struct berval *ber_str2bv(const char *** *str* **, ber_len_t** *len* **, int** *dup* **, struct berval *** *bv* **);**

**BerElement *ber_alloc_t(int** *options* **);**

**BerElement *ber_init(struct berval *** *bv* **);**

**void ber_init2(BerElement *** *ber* **, struct berval *** *bv* **, int** *options* **);**

**void ber_free(BerElement *** *ber* **, int** *freebuf* **);**

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVPRnOUPrYgqTyi0Qi_BREPICri_CFtJbloO5JSdkAf8GenWAsYO7IgtyLWc15DJDPV7b5fRr3O0hlUU5wVdSVSgnqYXxP1Z1XGlEeXR1lqXWtrGBSZH_2pvN3CcTnfmEc-LDmtTs72U0pIKpdaoXwfg3wOz2rc5mNjYb_HSqS0eDbefsc7B0I1uvgp2xr6-2OrxzLBTW4rZHwcVU1QZSMW4Wj8WMRtb4Xd0nFgZf8Q2bFfS-S-ehKKvrUDX6KpV7jVnR-rNbsOHdv42LzD6a0BahDY5FY6x9VN9Px6MoJXwiUog8WPWbfQn230XKsMyQ3tjqkyhNOlxN_GLmIvGdkQfzwf-U5f4RsskNb8i5cTkXwwxcvwdSoEBeVcBhB-PL91OkWR0d7erdbWwrt6zCkGmNTDsA0MsVgMW_vo34sIYLum5CNoPCV0Hf995k4KINyRE7q9zcqXeasorSF5r6dZ28gHw35-5DA9O8HQyNttXNpottI1s2UrIW-wXXa_Ml4RRP06xabv7qh-WtYub2zth4V0xpA7DzOnCWhxZSluGy2B-MQh3mzgazWcfW8r7tuINK2-16DWHkPulh3QnWGeCVecrnwT3MpGxBSfFUJPaBfOuQwKt2sHGy28WYL2eErePcGqH_DC8LJuHTqSIbECR_i5SjCcSOOTez2HLPezWQO1Na0h4oXzm1JsUuvC9fVeaSw1yud2jAq4I6cWk2--yaqXOoxEIdiu1EZJbtIcym28Jqn8FPC4oMesMUHxdWMGJPx9LeeMTniVi5COclfsJJV7FduhhTxy2ZNRDWOF3E2M3Svgy-FGZFWqbUobfKPlYzh1Nvi1ptlkJkez9kJ8gKMPs0HgzU_U6T8qlvnCwRtImxFFV-Dnv1Vsuqy7vawh5eYKeJaDnYSjj5apg-MU9SlO-QX2gBgiUDAqRRbofZEMjN08PvOZ0QD8LxbfVXQ46jV1HYqsH_yUfPHP0cynSllb7_9Locs6m46LizBpGJzG1600vtJaeTLP7KlJD1MN6xTGGNPiqFB8fkIOBanSzz_L6NHZwW9DQfOd_1PY-32NMxU0T7X-JEckFT64mszveI6TUfNPiPslhlOMFp1UFWq9reqE8A731s_w70NVijtil75KC-7v_k_HukCelPi7S3N9sYYnZ_BzsAgx-wG08qSjPPesCvgB9mOC5C4UFUIhVkBGrareemnFUpKV2mlxeAzCvcY7C1FlDTKpFxt017aHnyC5uHnRPtdUCSkDP0QfuFCKOUodz9jrF_Yo2hq2f20grjPvOa6XtbpRmSHp7GKjIRdAgo3Muc75sqf8gwDVx8yMZtyWqDtNvh5WtWbn3uR_AlCJwsm2UcJu0jJEQdwQo3EBEiL790_gz24jZPvG6OHvnNY98ENT0jR2_ipVwGD5hcftwr0aUT_2BbyepHEf9xe78h8iCo23rjNbjkqw07jURjCcxasGwUaENx2cI4x9GAAPd9t7aCoAOhRkhZ-B8k8hinIY1HcJxxtThn-AThDVG4Ieib9kgZYuDt_mgBtpktExcsvoz2UnEQv_jvkU6f8d02Qhel7oLpFrA8HfgLilInFpV2_dmz7lPpJYqu_WwPcPxnbPP1fvF-MJthV0eMogBXSEvnVnAJY9ZWN3N8jmfZPnEYRDg8IUkBntGEy4YMTvCUAVV0IOxoLFLuklMvYBCyhbH9bJBkQQVH5ZRSIAmpgAu2p29HQssgnROzBMXd2olZ1jQHSxet9IYeYQ8579zsBBEavLKQOkR4nEedRaiunMI5D3GAmR4nKLlJWJXbDLDrt93JK6JlxfqZHaQ66gQYHpYuFSMuhupTJ2L3j9Icjqmdkcc9fa-l6XOELiOaCkIn4FyYieyzS47K5CModOEB5x4OTuG4LtZke_qIgReGmvvBqZE3carxc6lgFLpegm7Ai3xc25KEFaX8Aqw7joPiODkggW9LQggzB3kFvu8BjxXK3poi1NWAQ48H4kCKbltrLyoltra9T9IvccpmSlCbBQt2Gfg2AsEaZtfN5yTCwaKNpvsssqe0gMg1t1LhiALk1l17YCh4orPB5KS3g1W33-AhgXPUAWp97QZccsLE8NxylNwySX94ZZ1z68CgM1j8CG6IxuZJOJbTCAMBl855GX4i5D0OaMcFASRBOdh16FOXBs_UUucTFyU7uNAoYz5pqriizlskSnqCVOG4oybvQCbcbcFF79jJEHA_sv_2fkHNmYK9a_5dzP6urEaIb2GVUCFPpMVHLYRS4V08vDFuxYuAfJg_zLzHqY0MZUDGaowT8Do7zkOEoYfSlJMfVs7LYt_1L7c5_fMYlM06nSGfCsv7l4-e9AbmNXEwQgyz3oXgzdKdLh4VjMin4-IFEzMZIu9maAMtLT8PTSpzjBfCNliEWpiJK17X4Xis5TseTVP9Z-gH5uikPAPeebfxhwEWaxcLcEbQmE9QinsahWvvddFAbmIB1X9h6e3uBAl_6n_G6J_Q0OrGaHllubp-3r3VRdy2tALZ15bIten75W_RYB49xqbXbKrMwXfS7vZYSjqIQ-yuhV6Ym0i-kZGsc9mK5Y98s3aMmG00cjql3zrbyZ_Mk&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSJDtX-M-ZScE0URe6vRK284MWXWmc8AN74nbhA5TazgzDjURBXCHuzF57Cx5UtCkDB0GXa28f3XmF3_8U8W3UYefvL0w)

The following are the basic types and structures defined for use with the Lightweight BER library.

**ber_int_t** is a signed integer of at least 32 bits. It is commonly equivalent to **int** . **ber_uint_t** is the unsigned variant of **ber_int_t** .

**ber_len_t** is an unsigned integer of at least 32 bits used to represent a length. It is commonly equivalent to a **size_t** . **ber_slen_t** is the signed variant to **ber_len_t** .

**ber_tag_t** is an unsigned integer of at least 32 bits used to represent a BER tag. It is commonly equivalent to a **unsigned long** .

The actual definitions of the integral impl_TYPE_t types are platform specific.

**BerValue** , commonly used as **struct berval** , is used to hold an arbitrary sequence of octets. **bv_val** points to **bv_len** octets. **bv_val** is not necessarily terminated by a NULL (zero) octet. **ber_bvfree** () frees a BerValue, pointed to by *bv* , returned from this API. If *bv* is NULL, the routine does nothing.

**ber_bvecfree** () frees an array of BerValues (and the array), pointed to by *bvec* , returned from this API. If *bvec* is NULL, the routine does nothing. **ber_bvecadd** () appends the *bv* pointer to the *bvec* array. Space for the array is allocated as needed. The end of the array is marked by a NULL pointer.

**ber_bvarray_free** () frees an array of BerValues (and the array), pointed to by *bvarray* , returned from this API. If *bvarray* is NULL, the routine does nothing. **ber_bvarray_add** () appends the contents of the BerValue pointed to by *bv* to the *bvarray* array. Space for the new element is allocated as needed. The end of the array is marked by a BerValue with a NULL bv_val field.

**ber_bvdup** () returns a copy of a BerValue. The routine returns NULL upon error (e.g. out of memory). The caller should use **ber_bvfree** () to deallocate the resulting BerValue. **ber_dupbv** () copies a BerValue from *src* to *dst* . If *dst* is NULL a new BerValue will be allocated to hold the copy. The routine returns NULL upon error, otherwise it returns a pointer to the copy. If *dst* is NULL the caller should use **ber_bvfree** () to deallocate the resulting BerValue, otherwise **ber_memfree** () should be used to deallocate the *dst->bv_val* . (The **ber_bvdup** () function is internally implemented as ber_dupbv(NULL, bv). **ber_bvdup** () is provided only for compatibility with an expired draft of the LDAP C API; **ber_dupbv** () is the preferred interface.)

**ber_bvstr** () returns a BerValue containing the string pointed to by *str* . **ber_bvstrdup** () returns a BerValue containing a copy of the string pointed to by *str* . **ber_str2bv** () returns a BerValue containing the string pointed to by *str* , whose length may be optionally specified in *len* . If *dup* is non-zero, the BerValue will contain a copy of *str* . If *len* is zero, the number of bytes to copy will be determined by **[strlen](https://linux.die.net/man/3/strlen)** (3), otherwise *len* bytes will be copied. If *bv* is non-NULL, the result will be stored in the given BerValue, otherwise a new BerValue will be allocated to store the result. NOTE: Both **ber_bvstr** () and **ber_bvstrdup** () are implemented as macros using **ber_str2bv** () in this version of the library.

**BerElement** is an opaque structure used to maintain state information used in encoding and decoding. **ber_alloc_t** () is used to create an empty BerElement structure. If **LBER_USE_DER** is specified for the *options* parameter then data lengths for data written to the BerElement will be encoded in the minimal number of octets required, otherwise they will always be written as four byte values. **ber_init** () creates a BerElement structure that is initialized with a copy of the data in its *bv* parameter. **ber_init2** () initializes an existing BerElement *ber* using the data in the *bv* parameter. The data is referenced directly, not copied. The *options* parameter is the same as for **ber_alloc_t** (). **ber_free** () frees a BerElement pointed to by *ber* . If *ber* is NULL, the routine does nothing. If *freebuf* is zero, the internal buffer is not freed.

## See Also

**[lber-encode](https://linux.die.net/man/3/lber-encode)** (3), **[lber-decode](https://linux.die.net/man/3/lber-decode)** (3), **[lber-memory](https://linux.die.net/man/3/lber-memory)** (3)

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW30F-kUHF7o3POq4u9cHQS9e7ozZw10DwtwhCmZUWxyZKCyrvVu3Bimcw3MzF6uUa2c2HJArLv7mfxApzBEBFARR5w_buA-JypWNPdUMCmjW3XGhaiEidfaWKMgxzizLbqy0Gv3-auz2-3tQNqoBtQDrZfyqdNxzxZXCR3oqWggHwJ1TCfACGtL5akt2UWG2yI9crSgsIotSeobEueb98HGgxhoql_M3FlNvpm2oxgSzSLl6evBF7m2u_W-Nfyrta4Kbg_857NXwuLOFdyby8GjjD0QM536ipTrEZGa-Q6FgIGL8W4BJHXAucgxguBNP1e3UG4j0ysn1GRoBnVIsHKLu0Tu5kEsD7V0vnWgwz1xTjXsShcOHNu0RXLQYYeLD_twFcbJpWTQePTEibTsB6pDMQJY2RfSCJ_ru48D77InoVlY32LuUmT2D2aeOHwF_EyV8Kj_M3jTMqwCIsvi1v4GHYSLH-XLrLxTmx8frf0ewhCBPyP9AiCLXSY0gD23cDNaC1z6OCDLNgW5w4yv35B1uQxhlS_givO_05OU98W-i8P47o4OrPPdQ-dDQ-bqCFTbRIFVjOPBJ7UqygV9SCCue-DKPgLHw1VOVUWYvIsCg_2Mm_lEdAxrpJ61iFF-xSqM865FTeNe1X2mPn5gpbYT9QIwhxG_R5TAiHWT38iirHeM7wOAZ27csq9bxASTgsoVJu1vwfRsqY6CiVpopAjVsBrryBHzk8HDN4xjj-eXmbHyZxzoje6uelAdT2iW3528Oy5OkH_9ciZOxaiBeepMRWWrVZ5laLufHv3JC1WLZQ7VFlY5_1gqF_i__JvuSZe37a9pceT0gdxGT3wCHPo6v5elb3ABPTVrc3v_TE_GR-fGboQzyKaDnyIzlxhUpa3835usi9dstuuHqEdebavqOkj6il6xMKSXj2R93W6dadDOrwlF1Vlktv8fBGZozdR8gdymonP2OgjQNASM3UvwBksY6Ucuir7Xwpow2-e4vRSMNwBaHQmmsIRamManaUC7Y8T8IuAGfpCa-E1sUIh0N4QS-_a2s_pUDWzjfWi1AOkygS5OhjN1nxayBlsZRe0iUkGGE1YHHXE40EeNicdYeNT77XtCArYY_WTgDEyiLpxifg6PIS09T1EL5NDCyH_2_pqV6plfuoCwaioi9H_Jj8toyMDJGzKw1cK_18RQO-Tj6ZaVHrUrSn11msIq3_fxeCzAGXukXUeIRHsHhqKpkAxrGQM9QgaLx9ejV-OkuZT85iKweAsA7Nde0izwPtsRBqfmi-5uKmAeRgGxQQjaXV9SYIwd_oGcEOC-hJ6nKXCykldwIOAj5JqqtO-Xmrn3g-65TGEeB5EcAYr4ZG2KeJNtTm692xNpNbgtKrefEO85FH57Uvkhmu1AhwzAuy1DquVor08xF-s4jreWM3uE8XJJ062sqblCxRD9u0_io-NO3rorDENwosrTGrME0GHKnkBFgyclrUzrNc5rf1AIgH991HPR7HEaQrrbA-spFc1L9Ng3pwhtn2xpZTxqmUkYWggf-ulVWuN603Cvo4rfuW1WM92iRihH0vd8hJp8wmafYeKzTiPcwW-DKJMD0-1W0oxEky-paT_yffQ1snnMZBQkORG_6b8Sk_Cwp_1PAF5H_EmCsiBdzRrB0PuCQS3S4Ki9MmXPYj_lbjMPPNGGd3OHNbUgIsEditV2SgTzgleiidmKcZlCFUYdLli35H2Ekg20L3xQ9ZN_ip6JN27rp0f4di4JVoPmqg3-yEMPXbZ4Qp7DCEGgkkYlTZcbx12bPt8KWod82gGFz5GZ3j1F49AK1oUlfQAAjPHI5t4ZQEMNSOejAr-xlGQl6WcPqR0Up2bSekI2xjOYDyHvRaXqhhCu8qrSlX8eq6JvwMMqWJAdNd47u-1FXo3-oRtvYDjnyJc_wzNl40VDUW3_r7CLUho8TnVJDlYuEmHpdMyBZv66LzQdlSnl_nSEhDhqSKCeBVbyfhbYUaCPSXlcsjq91pYHuUECj2-LEJLOszAoRBD0fV8f1A6cuiESHdr41K-oVGlgPh1SMKgI_WHiTUPOYEQo6lU2t1or4vOCJTeyBepWksP-l7_-UY4fv3FtYGnuE_TgJ-RGCXXEFbSo2iw8dvKleWtkWhJUk38ZzPCnyB_Wqj_xpOiPbVBIF2PHqf_PCjjN0EQo_e1YrTzEbui52LTQcHYw4S7dmX40ZUIMP3j47Opd37XgwuFcnpvdlNdcn9_Xy5VXwfxCyQZeYpn-Xj4D2GP9kyyussSOCdMDqFn-x-_JEhLJoUAsoi8ROr7QYejB9t9Sfk_qr9yPtza5vgd8jDGZ_udiRGvTPkukRxVx-e0Nzhr-DBPdM4cR1Z2OA7o-hU83lJLgxnPNxsv2ukemrlBbaXN84zuoObpeDiW6Ym51Z5NgkICEjK1yMrsuyzqvQeJAQWDlm66Jb87GnUDuoFeyXkt7o1DAlUG_493qLICjmC01dHAjvfPJXVhjsHfGdybS1lG_ZyGhYkkuH_B831Bybgxwp_A-4Y&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQqyIKz47_czy7NSLP6QuuU3-Axy1UaG36mfcf6rq53n5vfU3ioJGKEoUIVX5CFQdQs5oR4jRbGCB66tDZgtNXoaCWYHg)
---
title: ber_put_string(3) - Linux man page
source: "https://linux.die.net/man/3/ber_put_string"
---

# ber_put_string(3) - Linux man page

## Name

ber_alloc_t, ber_flush, ber_flush2, ber_printf, ber_put_int, ber_put_enum, ber_put_ostring, ber_put_string, ber_put_null, ber_put_boolean, ber_put_bitstring, ber_start_seq, ber_start_set, ber_put_seq, ber_put_set - OpenLDAP LBER simplified Basic Encoding Rules library routines for encoding

## Library

OpenLDAP LBER (liblber, -llber)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-B3ywM6_nB8yCeTJMvoDa_12fCMLTzk3W3RjFslttkbz-izyRZE4EpXKMVYMM5pqxf8DU-JzaCBMOoQ_6wLt83FvyekFQsxCb8KEMUWyBp7iK1PqAM)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsum6kuf2etjpVcAt_uscRQeMlOvZvDlyk8aM3F_qNiZap2YFqLnrIYO8ZjQDheSUA1o3Gp9LjyBAIcvCrSX0PPnom5H3VoXP_udwCRAGPq0b-PYO46uA0giuIq4HqNtN1qgTTUiMS4446NDbU_pwrsUS8SrOwECzNvb0zWHLIyHZ11FnCaiyTem1xK2-GQt49-cIWN7m0PXN4c7Q7P_E8YU0qcBRdwdBL6VbxwNPCHcnP-V3ML3B1U_XcVJs0yJbXsxp2GVNcURCJFsxAr2cUGDgZ25rgtPsjRfiEzrPYqdZVcaNuo48R8_yafnljex9ffWnVk48ODbWilYQs1qCZY6ENLFL10J2UsZ2i9NcDMrOsbsKoVDQPfw4k9db1fvIZOIn1jDkp9ZF0m1OW3DiF_Dybe27zr6K7Gb05oskHWVkyW9t3cbdutjlz6XN_jY2g0zDpQWIQSzC9kIkvDHroxUcmsBymDsibwUqvAiErrcMQSu-XoHuwfwCtpij6tPiAVORi9Pk5vnyr-dNtz1ZO1Yyg9INwBlb7EyB-pKo1sD85VqXa8dxxmG5IRSK3qaObZcKxsWCSnZ7SruTmIDQK5DAfeCotKEvjKKCKTj6wHxv0L3nDSD5u0tyr5PWDYYhdjQ6IKdrK0a68VljebO2XWBEfOEhVBBXc00t9B7AyjCgbW8bqyJ_pmCFalgWBeKKpdGwjvlq-JOao-KQ4XyGnoXhqPHUALDtapsa4EeX5WS2dYDo7nFVMBQYzzj4UUFch5egWzNlSNftDJ3XIHZyt9v09pNb_9EMTozB346XaR13d4GtjUhFQUv9kmtToVoijUwTpLeCDlJRp9YG9WsA4WQlAJjDSFpynNPv3TLVKMLbuUEZ6viJphTCilwhXTAzj9C4RDkWE_14j9lW0ZCpn0-Jg_4ell3aPCHOnq9Xlo8CACK_8VVNu-kfYDwwmfgH-oeDZer0m6HephzJlrDUQq76COHowaOgHNBxg8FFMvoOLUfK8dCqrGhYscJf5MhdclTLRZW2ouxnDV-OnXL-DS-haymG-Qlcx_OraAtKrK_qICnDDIa_kVd894TheXR_xSysqlJEFG2KpmsobeT_xu3AyWt-mYGq0GF0ZZh62mcqwraaY84Libi1IouO4PurHHZQqDiqTtEqN-Z5qFjjaRKDBOf9Yv5H1SzFqj4sKVOsmWAGmf3SgbTJWmM4SC2qdbWwgMybjWvCriUvqHd4wYZ4hL3EyB0N3HRLZ5ejDxZDyDFU89boUt8oU3d0VPjdAL4ZTbMOPHhc7J7cuzNnmVJo2x1UIoWfqtOnktGan_WNZlKrnWiOxP155U7Sbb1s-TNzLR8gOb3s9s7s4ms0d1bAyBQDSzA9H8-JIL124Z6f7y2GXohpfLULZP7RmFVh8g4tHBthZy1iioxA1M4Q2TCSEWs5FkcpivnTlN7mrWlJOXmohxJiwvQ0FI6jI18HAHN-udAx1ZCMKhYDs4hd6QjZem0BlU0UgIoseVD14N_p6Lean-GoAqYzSVJkhw1QsETlexV1ljYwF2M0LvVC65kzKODzD79ZqqXD1WL2xytSrByZROdRes8DbYDkkLvTnOeuYKdCyoxnLd72h88IEgtYcSXJK3l5bAMHPwmZtIlK-sZ_j3sukauA3n-vmUD8GXyqn9IZhboq93yoZrI0QQJPGFecEc2xaR7tOFgrsCE_W_SOuI&sai=AMfl-YSb_Vnq1a8JzFS4ek-875QwwJVjW81suXHAkXcbpx6XI-STc7ypLCZGRiX0DTUqAThKxcA4o93mWQKHn8a-mpDuILIfOsrDWan0jsrn5_hGu6r8TFYAI_lC_sF2SCLCAC9uhLL-Skh5BZE6BZnHMDE98gC-k2XK9pxvLPjbYtRQ6oYIZN5BOiFfIdGbCTnauKYMfLRG6btmz5nDjsFeD5wwu6j25Uep3s6IDM30CWLhrx0UreybrI807pmpouKWhikuF3g1pjDuykXJGWl0CVnLLVCus86SF5SScTXaL7nLLYqY-Ap_tnAc_BLoWutIhiIULudUGBJKY2UDBPUCV7B--njwQ27DfiJEuoOmpi0EQWF-bAdEsPW1E6OcCmZtwZojAGmTxhhX0H54Bz94mhkF7OWp9E3QxwHEuCqoFwdXc7D55giSqHhEwX-xPt_ClDbDpGMM265vSAhsIKcUEXrlrjMI6svZCJYdNsSN6txl6zeGzQvBsXQqYqdlD-3iiqiBotICWDEQsYjL-TgO-lfxTy6Nzgxs4fRAMV4Ie9g1DjnxWyv6eryXdE3MEdW-ciw0RPL9nvzRvX16wStJcMYlDkX45B8rUsdqm_Kiu3AkJD0fvfamDl5vtjeG-bUWWCR3RndkwUisxXVe7g_aOjAm6kBOxZWWYqIMIKkAGzvZRA4k2TPOz7u6jXECPZw0fJ_3XPnjkKeHdvRpHJ6Qa9xobBqryv66TLy6mc1REFK2l8fxMpSBiafg0pRt37BbwwCUHh7fiGmmKB_qgDTqoJimGQkhWacICnjvP8SIZuOond1GUtnXad27ZtDLPK2CCFnw885a_M2eG5NodXoH7hLFFbXekUfWYA_FgWC6DlxR&sig=Cg0ArKJSzJc28xhhsrYc&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUcCi89NlUZfI-6365dyoUPQyUrRT-O9U4s_eDMEUk51u5UipiWKjAtCCh0Mpl3glDsxjW6P3LxWDFLflLrmkfDOPFmbgNUjUylYsuXwP_fBJlaVqvV3SPzAQvK6ztgFEfBEtV2nGl8hRwyZKXxryzApcmoRfWguYWHyj5oxN9tILsEY2BNnXxT-m54909EE9sl7mqlvP_lES59yGYUdKF45y6wfGoaqr5rBEiNc67zKk2yPj98n9-8VGuJPop-Vr7HztoBTZzsw9m3dpeiSwbc9mPTvfgWToYSkKiSLyG7xycki1eFamV0yj3PFLCK843ItKrzVrBcV1nHSnOg-Dzp5xy3FPKsm25_uSZTCyct5dvZvXIFBB4QFgvp3znpsls6JrDH7XDmosVkaNoiIessE8eny6tu6voFr4wopvv_IyozmO5TSJtyOkSKcLAaIBnFmsChAl-k-ZcZDUXLKRAJm0x-SSNTFkw1PO--6g-VtNHZpTLJFemerDhnql0bXOJARwA-R2qZAquU5FOleSQlPmY6vWSxXiE-L9xlr-s1EtPOpNu3rylEKEhFE1VtATLbD8cbzdtg593HPBFbFRyIuNWDGLmoumucE-kAkkLTmvLr_ScXPJCRWMmR1rlL_JZ8YWLMpEvDK09j_G-2phLc2c27sEu6vQQZ7_XeZuB6bKTkwtYpLEYMeAbxb6QpCs7jw12H4cxVXLXQz74raYHQO95Gn5F_46Z6TcwFVkdatJp_YKsHYE0W8cyx2q71SAfEBRbdgadwgQOcymtcXv2-r2JG9WNKQrczGjbd5K2R4Dcs16_8zF1DaaAihjfS5BmZBwPGPAwLYRwjDEeoGnLdpp9hXV1D-sdXCjJhL0MXkHTwQ-Y4t5k7eKZznyfBqJ8iUgJ9UJUegbNkx2jLQUtpjC1RbIkqpqDAjldHuUmPmfKACvr7LAN0t0sz1znMFX018YojLic72xEX7xvB3FqFtKDuUFM4PIAxPQVye2tq8wojnWvWeZVGDBeDapYCnaoNzL9SXehw1p_HOG1-9uZVUny1KKc1m-VPtM93-FUaujQ6S7srdBMpViRk1boCe2rZ-1Ffgyvgbt5ZCKPJmLNdRjbh69BJu35fDYZECWImxnAxEUHqVC45ORdvcUeXRhsGwBg0I4urnvHVC-nKx5dAfrnN1tPHZ1OCkRwICDuwAPDiyHKW6JI-xsKhc5FvbhjVw-t26NGNRT1m-2XXrchiaprr0cnMRa9Cuw9fCrb1y2Xwawz_kg6xtPmq11fj4pm-nJWLv2soLWUC0cU4pXUXKh3ADfkGMVQlSsYhvVZwe-gj95juCZW2VPr1d1E-Z1dDG4DdTLpNbzUSuiOV4eI4mHuPq4SORK7OSo38ZLWzGY4NHsKp8JwPa7_TTmPJQjISVPrkKyNKKmNrNWFluGg94bVXhr3Z4_FQZph78mmwwvZT60gn8JnbXuuAbXgTU7EUTTp9N33jMwFfQueC_J8a3yLeaHuVcApV-4D1eCz82cHUHlPCus5F52cuXGYYTpVSXCV-LXHCnktsrT3SlsawkTqhFh0QdeFDB-uMTH8iJ6WZ1FWa9zaAw4FpEQoI9xquGuQYsl2l-FEiIrn7ZL2Zdw9S0vdSR3wkIS0qs_gyRhiREVBu-Y1kfBhmWTYSkixS_86cnPT0wmzf6KicQywj0lQ7806zUOFE5fAmHrDmQ3WuSkQcslgMeB8yG5ZF5X_DKNXiG89f1z4Rvb6rKefP8SUblc8Pswqk04uZMqYBrbqJnaYIg2Dxj35sPOwyn3sH9BjanRm6c_g8RTBjTxDPpVEWsOQkRHKrlQkOJSmXKqdPfWRdS7-S_W2e7bexNKQ3PeA9_ZvigP4nhf4sHHw3XwNsfJa1BVOm4iS5qvLlIEI-KZMUYCloqR4VsmRx9bmSthIA2-CKhJjgtspurSZ1TQXQyvLLJJQOQLpIGR68R10befo5tcHGZWkuC4IYelPv1Jc3VetLV3dYeDs7Swt1Gn8WIiUXg0E1b8fngqJRDetd_gTcSRXjWm9npEGerrnhbTa-xE99OwpOOy7KvfpLN8W0v0u7Rq_0VJdHgvrpIDS2OYaD4YB5bsR1tzkKM61HgFF8D8jkdc6mMoDT6vWMR0ApV2mWR3-RW3XWGQ64HqO7hTvApedp8yeTEctQX77NuDIoSeHV2Uzr42X9Z_up6HhRCov5tirbfiqzYSOf7M0XYGfsrl2zl6zRtpXtCCXODkqOIhO7VMGmPvbOGNEn8qT1V0EicL0aVOMsC4jRSBXJ4yxuU_-CCj5xnZS6AW2YUt2jEGIfZibsYtAJmSqwVaYFMp5Tn7-hFRqXFf4EJZhSninSx3Jn4EUrn-nXVmxffgTyB3IvRKAMNs6CjUITG5i55BOgw_Ee67z7MigX2gVdl0IMQsWeLgsAl-FMAU2PK0xne021eg)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRg82QxPk1CYZn20MSlfwQte4yNI6qtghJDvmMKoA3b276n4-M-varmI6vryrG-tJCFjckH5zzOCxKaU4zyf79vz0OadA)

**#include <lber.h>**

**BerElement *ber_alloc_t(int** *options* **);**

**int ber_flush(Sockbuf *** *sb* **, BerElement *** *ber* **, int** *freeit* **);**

**int ber_flush2(Sockbuf *** *sb* **, BerElement *** *ber* **, int** *freeit* **);**

**int ber_printf(BerElement *** *ber* **, const char *** *fmt* **, ...);**

**int ber_put_int(BerElement *** *ber* **, ber_int_t** *num* **, ber_tag_t** *tag* **);**

**int ber_put_enum(BerElement *** *ber* **, ber_int_t** *num* **, ber_tag_t** *tag* **);**

**int ber_put_ostring(BerElement *** *ber* **, const char *** *str* **, ber_len_t** *len* **, ber_tag_t** *tag* **);**

**int ber_put_string(BerElement *** *ber* **, const char *** *str* **, ber_tag_t** *tag* **);**

**int ber_put_null(BerElement *** *ber* **, ber_tag_t** *tag* **);**

**int ber_put_boolean(BerElement *** *ber* **, ber_int_t** *bool* **, ber_tag_t** *tag* **);**

**int ber_put_bitstring(BerElement *** *ber* **, const char *** *str* **, ber_len_t** *blen* **, ber_tag_t** *tag* **);**

**int ber_start_seq(BerElement *** *ber* **, ber_tag_t** *tag* **);**

**int ber_start_set(BerElement *** *ber* **, ber_tag_t** *tag* **);**

**int ber_put_seq(BerElement *** *ber* **);**

**int ber_put_set(BerElement *** *ber* **);**

## Description

These routines provide a subroutine interface to a simplified implementation of the Basic Encoding Rules of ASN.1. The version of BER these routines support is the one defined for the LDAP protocol. The encoding rules are the same as BER, except that only definite form lengths are used, and bitstrings and octet strings are always encoded in primitive form. This man page describes the encoding routines in the lber library. See **[lber-decode](https://linux.die.net/man/3/lber-decode)** (3) for details on the corresponding decoding routines. Consult **[lber-types](https://linux.die.net/man/3/lber-types)** (3) for information about types, allocators, and deallocators.

Normally, the only routines that need to be called by an application are **ber_alloc_t** () to allocate a BER element for encoding, **ber_printf** () to do the actual encoding, and **ber_flush2** () to actually write the element. The other routines are provided for those applications that need more control than **ber_printf** () provides. In general, these routines return the length of the element encoded, or -1 if an error occurred.

The **ber_alloc_t** () routine is used to allocate a new BER element. It should be called with an argument of LBER_USE_DER.

The **ber_flush2** () routine is used to actually write the element to a socket (or file) descriptor, once it has been fully encoded (using **ber_printf** () and friends). See **[lber-sockbuf](https://linux.die.net/man/3/lber-sockbuf)** (3) for more details on the Sockbuf implementation of the *sb* parameter. If the *freeit* parameter is non-zero, the supplied *ber* will be freed. If *LBER_FLUSH_FREE_ON_SUCCESS* is used, the *ber* is only freed when successfully flushed, otherwise it is left intact; if *LBER_FLUSH_FREE_ON_ERROR* is used, the *ber* is only freed when an error occurs, otherwise it is left intact; if *LBER_FLUSH_FREE_ALWAYS* is used, the *ber* is freed anyway. This function differs from the original **ber_flush** (3) function, whose behavior corresponds to that indicated for *LBER_FLUSH_FREE_ON_SUCCESS* . Note that in the future, the behavior of **ber_flush** (3) with *freeit* non-zero might change into that of **ber_flush2** (3) with *freeit* set to *LBER_FLUSH_FREE_ALWAYS* .

The **ber_printf** () routine is used to encode a BER element in much the same way that **[sprintf](https://linux.die.net/man/3/sprintf)** (3) works. One important difference, though, is that some state information is kept with the *ber* parameter so that multiple calls can be made to **ber_printf** () to append things to the end of the BER element. **Ber_printf** () writes to *ber* , a pointer to a BerElement such as returned by **ber_alloc_t** (). It interprets and formats its arguments according to the format string *fmt* . The format string can contain the following characters:

: 
  **b**
  
  Boolean. An ber_int_t parameter should be supplied. A boolean element is output.
  
  **e**
  
  Enumeration. An ber_int_t parameter should be supplied. An enumeration element is output.
  
  **i**
  
  Integer. An ber_int_t parameter should be supplied. An integer element is output.
  
  **B**
  
  Bitstring. A char * pointer to the start of the bitstring is supplied, followed by the number of bits in the bitstring. A bitstring element is output.
  
  **n**
  
  Null. No parameter is required. A null element is output.
  
  **o**
  
  Octet string. A char * is supplied, followed by the length of the string pointed to. An octet string element is output.
  
  **O**
  
  Octet string. A struct berval * is supplied. An octet string element is output.
  
  **s**
  
  Octet string. A null-terminated string is supplied. An octet string element is output, not including the trailing NULL octet.
  
  **t**
  
  Tag. A ber_tag_t specifying the tag to give the next element is provided. This works across calls.
  
  **v**
  
  Several octet strings. A null-terminated array of char *'s is supplied. Note that a construct like '{v}' is required to get an actual SEQUENCE OF octet strings.
  
  **V**
  
  Several octet strings. A null-terminated array of struct berval *'s is supplied. Note that a construct like '{V}' is required to get an actual SEQUENCE OF octet strings.
  
  **W**
  
  Several octet strings. An array of struct berval's is supplied. The array is terminated by a struct berval with a NULL bv_val. Note that a construct like '{W}' is required to get an actual SEQUENCE OF octet strings.
  
  **{**
  
  Begin sequence. No parameter is required.
  
  **}**
  
  End sequence. No parameter is required.
  
  **[**
  
  Begin set. No parameter is required.
  
  **]**
  
  End set. No parameter is required.

The **ber_put_int** () routine writes the integer element *num* to the BER element *ber* .

The **ber_put_enum** () routine writes the enumeration element *num* to the BER element *ber* .

The **ber_put_boolean** () routine writes the boolean value given by *bool* to the BER element.

The **ber_put_bitstring** () routine writes *blen* bits starting at *str* as a bitstring value to the given BER element. Note that *blen* is the length *in bits* of the bitstring.

The **ber_put_ostring** () routine writes *len* bytes starting at *str* to the BER element as an octet string.

The **ber_put_string** () routine writes the null-terminated string (minus the terminating ' ') to the BER element as an octet string.

The **ber_put_null** () routine writes a NULL element to the BER element.

The **ber_start_seq** () routine is used to start a sequence in the BER element. The **ber_start_set** () routine works similarly. The end of the sequence or set is marked by the nearest matching call to **ber_put_seq** () or **ber_put_set** (), respectively.

## Examples

Assuming the following variable declarations, and that the variables have been assigned appropriately, an lber encoding of the following ASN.1 object:

```
AlmostASearchRequest := SEQUENCE {
    baseObject      DistinguishedName,
    scope           ENUMERATED {
        baseObject    (0),
        singleLevel   (1),
        wholeSubtree  (2)
    },
    derefAliases    ENUMERATED {
        neverDerefaliases   (0),
        derefInSearching    (1),
        derefFindingBaseObj (2),
        alwaysDerefAliases  (3)
    },
    sizelimit       INTEGER (0 .. 65535),
    timelimit       INTEGER (0 .. 65535),
    attrsOnly       BOOLEAN,
    attributes      SEQUENCE OF AttributeType
}
```

can be achieved like so:

```
int rc;
 ber_int_t    scope, ali, size, time, attrsonly;
 char   *dn, **attrs;
 BerElement *ber;

/* ... fill in values ... */

ber = ber_alloc_t( LBER_USE_DER );

if ( ber == NULL ) {
         /* error */
 }

rc = ber_printf( ber, "{siiiib{v}}", dn, scope, ali,
     size, time, attrsonly, attrs );

if( rc == -1 ) {
         /* error */
 } else {
         /* success */
 }
```

## Errors

If an error occurs during encoding, generally these routines return -1.

## Notes

The return values for all of these functions are declared in the <lber.h> header file.

## See Also

**[lber-decode](https://linux.die.net/man/3/lber-decode)** (3), **[lber-memory](https://linux.die.net/man/3/lber-memory)** (3), **[lber-sockbuf](https://linux.die.net/man/3/lber-sockbuf)** (3), **[lber-types](https://linux.die.net/man/3/lber-types)** (3)

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.
---
title: ber_start_set(3) - Linux man page
source: "https://linux.die.net/man/3/ber_start_set"
---

# ber_start_set(3) - Linux man page

## Name

ber_alloc_t, ber_flush, ber_flush2, ber_printf, ber_put_int, ber_put_enum, ber_put_ostring, ber_put_string, ber_put_null, ber_put_boolean, ber_put_bitstring, ber_start_seq, ber_start_set, ber_put_seq, ber_put_set - OpenLDAP LBER simplified Basic Encoding Rules library routines for encoding

## Library

OpenLDAP LBER (liblber, -llber)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-Dn-xWIWtVoDj-zBVWJqH-WRVkZf9ADWdeGpH0-Q57BFvUFhlFb-7baL-qdCIDUOw8FFOBfgI4_x-2SUifsnBh_jcr9qfZmVEYOsN4PQiUgXblfB4w)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssamdD-dBO6C-VggkVnKxShstYoaFd29kOJ9GzC8UJ83JrYtFjXeRHjU2MsCv_MwDrvW_Fk0u19enS7QRtqdr6ZfURysHMoXiEPTILYfte5Ziq0hFC1ogkrCtrKU0--jS7vOR4Ghjkj6D5ljJ8UKdyQO-vw23_JQK43FidXEDYjxFaJt8PXr-BX7vtMq1pV0H8QF_teoADemq0u59G8B46Ys5k8ZDU1c_B6Cj0IjJTvDc3-60rIMpfLNMVlw_PewWA7kNEV832xgv8mxdF9rnGsF0KS4OIsH6WzZN6DBS1f0bEOhHqJi1egbSWPknOwe3ofNi3UTBCCjHVC93M5JQ26sNXzUIc7AykKmlgHJK6uzOLVcYYTbMWxYXnByySU49knb-ZrdeinmO56__kzuo1tlr0Ph6RF7YCl2MtG9S6TV7xY-p-syeErSYEoMwH87sZEU2yPbF5rsisjx1gsFa-fHp6VBODmFmG7uDRaQsgCx82cTuOrXBHkcaiCkc284z5Zg0A1L7Z9fzCc3uTx46YaoiVprTZh-YcfVo1dl6FcLti-d3smWTfEpT9XKybo-DZEyfUaN7soZwL-8LmQBY7Y0WrkczrxAi6RKicORLBObO-rQbXX4LXYfZUwzMw2vdKWnFAK7fO0-SAXE3_UDI95clPxpp7Jr5t0k4Y6FPyQDR2hK8SvwSVI2-FwFm0zwukx4xvRpBlT9h-JCADjt4HzKFGK7FzhUW_OCUV9I5K5V9IYS6FtuSTtM2bSOu5WpufNY0tO66gUbI4vXf_EbhOFozyc5VNQpB5i_l9YwQrXR7HpeJlISQyOh2DksowtJJyRr-ME2HGIfpi11Mz53JgCkWhGNReZdAKnShVZLRWX3pUlmxXt-XkZg_fXNwa91SNpQZ6f8vLQvInSl-ZqD9KsEKZ1TKA8Peo3a2ewuWOronuz8Zhd7ZWbBcoSMk1PSh7vZWafEUBQYPeSBvIXRZJKxTL9Oceot7Va0ctvEtoer8y5gDOvxZigCQ6jkKe_54BzSWGuMfp_NDhJl78UbC-kNlW3_KZbWuM72E01nFDz_wJR4wZ6myIB_C98OV6rYLuQjRiMoSp1pfs_WqEKvKJwEx2zNjtdUE7o661PCR89XRUmg3KFaXlqZuqgRs2lH_88T90UBXaQVxOFqpgZ5XQTipoEozqdOKmcJBGVbJgW49Qsf6jZw9f4BU2pkZAI0_K_X36XqXSMVx2oJJjdszoL1jDc_i0gd12XMe09o7UwyV7I3UnStkKZsaKxgeoJZXt76hPQk8kO8aIrtArEnphbx0TYdHUtdlVzAQCGq4VkBo7_DTHmruwFaAluvSevF6XVmzYzd_Vc8C6lOVrwSTBjVjtH8CJk_VpP7s2xjpHoX-6q3t1SU-5MIqveH_1fCgTh7WzVpMEKTYVyqOK_irpwNws9Tem3exHx2BwWXExmBGq93061puKYKKFTkLEJm_jGvluWiqoDX6plfZXlYbOcZkSCDApf_skk_SetljlaRA54W1rFOSugxHK-cJ4ELta_-nCTZyd1Cz9XS9RawsK-FIqKFMPgAprwLzOK71m4o9Cgc_vJ2ONSn35Qf82JwH2Qpjtw-6uT_3al1SOi1ssl1ehyjLZlp1nR8f--afgqI0SpOaj0JkBzdJt_SBDwEFDAgPSvQlJ79Nkul0jFLt_MqI8Z2h2qQ3VqH6WmezPcpMJ-9OSw&sai=AMfl-YR3PeGks1u-Oul1YbbybzNTZTWgQ8M5U8E3COm9q22jlUcd9wA7zgKrE0NKS_7iD3EHVW9B6TheBFlT9MMGTGh1-seo7s85yXu2dMMzD8Ra2PkAo99tCCZ__Ef2oLVU-xF0nwXGfwL05bYqebokU1SV05_Wugp3I-tf67sPgO4gxCpQghrJuj56pl2MxszSqVPdoMf4Kz8v6VyMGpXIWETIRr7bRuZYcWoKSw4WVZ-Lt4dlVWTtwzWnzOJhVCPw11n3Tj42VUhb0l3G2lcXmh6ibUZyvtQSvETux9_JrDoqlArN_4-nUnJx_vKu_aXQTHlsfG3OzhKct8aGzr9zyTUniyaJhRSqcJDsUyTJ_4a4OZFGO8dcga9tBLBvF2lUphD0dR2HSUdlSqt20lZXPf9BN3K_TGrL_ZOkAbzZfELHNfH1XBpKH42bVNZz3YFfibTjjJyiCquZ4wWDBAjtMkdwqec8nV3JUN7eNFyaEVJlEtIuhydwK2n0yRHt72pP4lL3j1V632jR0JEyyR_K0Q7Dg97UssWz3j4HUykkI2Vs32_WRzNu1Ytelva8-mhNIknWwhIUDbWD5nYhyQ7Ivjo95SwG1EqxdHMe3Foesh4uBbRXfnSFVSCUz13B9e1M4gB9jKuEhG27UmeOSGUrQ5mLbWMf8QK0l1p9_b_KuG6bXsmMDI1RWq1kQpuYen3j5Hz7qjFXBhLFsP-SjRop07D8KbNEKQnGtAYeYaL5YUHPgiBfSq-AwHKf6vi9QQI&sig=Cg0ArKJSzOBmhfvt5r6A&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWOZ6wuJ-sw67-BUjYSp84ja0QT9BmwGVhrbevzopc7of1egBEfk8ClIihDvHa9y37u70DB0fu7sxRCX6yMkpjnyJfNu4lq23p9uRf3B84JNR_BWS42DTerrTUz5eBYHRMZRwtw07QokeJNu5D0M1S5M6z973_BMtwVN48sU_j37Jt386WbrCsgpltK2QjfaPqOypcxsxk5Ro40QaxEUPnZ32H4dEx-nwI4958s-LuFaO5j2fnN8zfNhPIdTXRthl0eIP-1a20pFySsXNxFRZLOXS0Fz-ZqYkU7PxGvlavouexisdPM5AOtP9zlWsqEQ94mDDMyYkK4Gqxgf6Upc-8MmWIYLqyX7ob5xpKUMl0Yil1GutSAIlV54rKvP7fFOlg5vP0k5feIs9iPeskI74CFPft2SB4JykpZftih0zhOMhnH-kYUWG_PlvNGwaWj_me0lFpXuNVD4qyU9f5gxONcw12QdZFcjXI2BZvsiJTarcR1wmBcULj_pTk2ZdfGJzfT-5Cz2P_eLf0mGTqLKGqu8CK1dPqnHD2raiojfcII_REGN1feGke28XAkP6QP25RlumruaWkyYi1x6GiaCctyUu0FXqX6txP6FAxkpHDFdZd-APSQ7yN_r9uy4k0BxqGqRQFmi0P56B3SUwC6DMkY0agZJ0iKs8gt6DtQFJMTK2kq9FUfPg6qfxrGch_u2nRCDoLlUhZYUe1VyCLmYbeV986x7jzBOAFj6xUFOKMKxP3MfIr7K6ebyRqo1BgVwKqHwGSR9tH6GjM6OIMCMbdzkwI_CNJlCUuEKv8HCpdgKuwC3Xf56kJROhh-gL1rxr04tKRP2aVUJVy8kLNpWFzXLiEw3Xcmi0L301tOnYljZxR7DDHk83viWnfk9AriqrcJlDilP34zPWC6e5Sv41hJTMPsgOnkkcB06_cjkITU34oqrs1pp-vAOLGmI7xaGkr9S6cj1JYbayR6-YTorHT0IE7YCbz7Yo38Z6mffbdn6_SD1b8HKbZWVS7llk-BPzdaRGK5nMInsQxQGAOJ-Jb-Ih8_SFNsFxvoLw_W0S5RFa4LJyIf0CJPG6roVmR9KmpAa1tFylsuXkh4sUWAunzug1RqNqbLD9a2c74qnH5VldYgtoh0d-F8X3l0CA-vPrFLNZ2Z035MN2QJk22A9HFqdXij3M7-r1R4_ppyE8Rmg4cAKeI0U9XjD8_47jS7QVPADB2HT55qgyPErxVbcni0d8olQJOKNKo6a7LsGDJN2lAD5s7zqRWCBfLYqvPb8bw_MAn3p7gfZtDgxKrf2aSArRxz9ZZibEcUIbzP3_ZZlsUfMe9WtKalvrd_ISG6Z3gUkeiDTyEtaAD77oOeNWtVJfUhIECQIdaFD0uqultkFFWivtSFq1-dhHFb1rCR00psn0LD9rfihPIBzZoCpxN7tt3nRGenbuR4KYDiCWMx52sFmZRobdmZLY272PxPAww7_kFvSTmrKv_6Bycjdz5allUwYh2WyPfbJe6AZXN1cCjO6mYQhZCyH4OYpVwMEGJ2w-s_CFLM-l10Btl6bx4It1SZt12yznjPPc1y7cMrML2GjVteA6yd0YkzSujIvIVFmHgNLELpAUELUTAsu1eX5V8l34gNYz4LqBKPvZLd_61C4JXNm_UFSgW5OWhL514QR0WhIHn-CM89M4joGjfuYL2rnKCOASgWtoY1tNSl4dp0PfPIA8x1w0XU6vGHWqnHUOxlKQjruq6PFaYglKfPr1jT1HXBrzGSTDxJgoJZ4UvAy5G1xMZwAc3rnPSBnuSESoNXl-ga_PvHalHG8jwwT_MzU18omp1ub4AOsjB5iTpB90AzlqlLs0RT6TRmFbBVnCJPxFoKAdSzO_yWFnJQUfGb7v1OvZkW1PZJMeAVMAZS4mrttOt_Ky-v7IAQgQb9bh2mOG2exzRjVYicwfv_wiYiBWgL_Tav72yJyJPyNVc7x9nh8EtRxHiiEhYiS41fhQs9-iffmJ76PGGFqQ6tRDpKznE0zU_ECf_dt95GU0xL0nds56L3lBDs35u9paUv0-R3MvsoDE1M0BK3FayfqazXTfF8C5a1rEy4Tk-kgeg7hYN7txbJwqnfG2gl4MC6PQEAg7JVMjQ-znhi1573n9KmTHyM2PemoQNnIH3eUhsC_p_AL6eHEnTtYTb0Ut2O5mdnr9qPsmzPf-_BzD1zeUlpjqAWxdGHBbltTWWtPEo74R3StuJULbmbODdkG71nsZeAopDPBLh--xl92KU9ntht5btF_5fKq_P6GyhsGa2kfpMhVKcSDP4aGIjA1vp2k4UMgavKe15PQhLAHHWmS9qrMkq16dmrSIwapPsIVsa85-Tt3tmK4AHSqySm-XGmrPuBLwpchTqH)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRTujfja3wfq3Y9rH1ZVvnf1kartxPI5zicIW3t0XxysiTK75M9FTK6BddVaUveJKcr96SksXuAiUYObFnslm2FQMmBxA)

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
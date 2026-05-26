---
title: ber_put_seq(3) - Linux man page
source: "https://linux.die.net/man/3/ber_put_seq"
---

# ber_put_seq(3) - Linux man page

## Name

ber_alloc_t, ber_flush, ber_flush2, ber_printf, ber_put_int, ber_put_enum, ber_put_ostring, ber_put_string, ber_put_null, ber_put_boolean, ber_put_bitstring, ber_start_seq, ber_start_set, ber_put_seq, ber_put_set - OpenLDAP LBER simplified Basic Encoding Rules library routines for encoding

## Library

OpenLDAP LBER (liblber, -llber)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-ChkE5mMmOYNwDCwkJfsxmVwdjwZO75HZ-kT_b6C8CR8pc75hLKSczlsldU_Nvx1dYgAOajYuVH53AKB1o9SYqvgVm9J4reDFYhJiU73g04e7n2rZY)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsu_kykpOwxJxAxcmx7niE50RvbiJxEbDc2ygy4dYgOQpDPGl88IVnSbkavNXkevZGhi1sWkjM0Jc-sFN2rXjHFoTu5WJG0lXluAuQ-hMxDbivOJIr9GvuOl9ykrMPJK7Y_tx5166Z169vLyAMhlycLJ0QcpGKVVJt-32Ky1kauzaIDxw8emUGSxbmHyMbkmII19oHBtW5xgVpNXGSiiZk_QLIMpAFeplxnyPjyPgsPAwxiNwVv0HJyGqEoAr7-LceY9Hv8Tev6fAmblgmBUAzyhQJ6tv1ZmM7r5wa1XZpmBaYkheeJglXo_XWC17wEatkvpiD62QmHaC38uPCpzzRVKvZrZZDRpaoxAkEbK5LBtDpXrfRPZk0kAjSJDbi9M98S6M05R6ewD9QKqJGcWHx1Zxe-qZE_9ainZABVnsfJM6kN76FMqMoVszoRgFjG5HEJE1FfOIMjro9fS31WdMlv0e5XTsyukcIjL6oYkxhwVnfcNvbYUIxXeX69nzKfSl_m_l6Io8hC02klwQKSgjESTHs9wC9DtI9VJG0fXYdidBf4M1SzqTipPhNwnQi_Q4zs4p_aComZFM37XuPUsDNSXnunahlB6AwjE5F4ETTu6sQ9O3SPb2rxVh94FIIRb4QDnT5z7Eayh8JwIKntqAy5uPXeFGK8OvDLMGaePsHRhOWlAHEjUlk5h2SFs9YFo8PDZG3F1KSBavYMP3G3qjF_EyY0iChFl2YZcbPkPsMGT3K4NIXiY8VzeIj1g50BYz-Nb3IT39GsUBLdNXKx2bPSbduajuPri9SxsRP_2PN4WPCKL2bHE7g3K4daE4IO3meQWqXHLk9_igabp3ur8oEzG3Zh5q6mXSJwstJBYHg1p83rU7o9TqcMWoZf4I-zL1WiwEn3uwqqjzSSxgHr9_GWBxMzLVGUSMs2GfGAbcUy4_L_euQ8plBUoRR-bVi_luMqRd5PlxbDxW713Ao1BKz9fF9AES7K9ItuOaWOizW9sYpBFZAdkgr5jLO1r02o9zr-qFE-JUwqU4nNJCuACie-nPcS11ewBmahozmomWAcS86iIS2vvN0GgxWfMArP_ivtU0HOTT72lnNKuN-LXHks9kYG7WuEOtFxMWJpXNiL5O-ZQ2bzBBRlTNe8WtQGans_b3nEOjYNo43rfL8wycDFwFpE9CjcTtxiR9sakiZnYCh9GIv4utZlA_hhGJq0IGoMT5iQlpA7n8V7aDAJyKwtLqmFTfjQYL-A325NQpjRZwTNwss6ARnpDvt9XMzn5obn2qk-5TIBPOB_2WkO1K7Kbj6438odboaEfyi-GQ6cmeyCM0l12D5DQEXe7nffBCwIFe6BUDVeN_LvtlUQeutcSByqBeLXdk5dRJpZ5S01Op2vrPVxQ3UVWR493M74dJ3ojzxdPbX1T6pfRM4ci6qyuNAx5wfo-D819otdIrhW9ocX46Z6JxuL_6BOe93X6uQI-JgigdZrJd-5M6puO9yDhoInsPCXzVzO-t2bNa309cm6Hrk1aj2QyZ3d_OLAK8nHzjIRg7u_Ptc7SAh3ftyXq_ksSA2D81wanV9dDXzBe3nHXDMqc9SOiJWvnwzzuzcWNl9GaONu-AwFynR9XwAxaIvtC6SrdWPZITa_A258hZeHbPSknyiJkr8BvuSFo3byTJpTSrHqTRnixCUxdaMvUjhnui3rL3SozpmrRcv_McFu1nIPR&sai=AMfl-YQpSvDlu8_KIeqDc0YetRR56-samB4V0OgwMgrMo092aZd0H8IfbuIev7Ipo1tKFc0CRMC7EpVAy3riECobaqS4uYpyCzLtr2TvbFDzexf9gyocVvAJlwrzU5F6V718ZB13VWfAE1kolWZ74Q7XbWuwbc6036t2u3ntb8YRYAzO7f_hZ1TdcQb53kkcwvVdyUJTfGNeqGgT13nYJAyaWG8Jw-ksLBOr7K-HsT5tvcjas5ARYFgt-5G5Xr24W3CGjvOya_7QUyIeUGj2qUTcqVTFArkTUt9gQv_QWqRF5zUnwPZ5LcKosGUhYyULvI7WkiGQtkyn3NjEl6vbT-wxdfOE3lu-k3fn1rZ0Ci0KEu0y7GwLLS0sBZBMrMVPq_x3KTEy-qAMkx72jm5tFGUoRSy3M1pZnd2v_OzQNbE4Xejl90AOSJjw09DSEfZPQKEgTkEF_DQoRaXQMtDegRAVI_FWQJR49Gfk3TbIAxpcs4loVaDCQ0wykNhbkAlEN1kCgzQEoa4m6T9xJQs2f9-p6UJn4Eno8j8Neecq6S2lxOHwfZPST6Ydd-uq7qNX1sTcoRo2jBBB2PGbhNVPtf5YZr0w5-NPumnq6a47l7M-UVdkQIUTbmGYG89aEg_NxaZwgkfqoFv8NddC_5kCF3nSHgOEpjDgQXzjSNFDcS0g1Zljd-dzMAgiGI_CdisKpO2FodPm6o-3HSbbpgbW8Rjq2ztFOc9BNuD7uL8z3Lb_5tfwfeqYa0xlCf8g6saww6s&sig=Cg0ArKJSzCqy3wm-K0SZ&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUvISnZZ7Cwv_kICBnXQtaE3xEx8NcJiU_GkrFCoAbVlpXGfoIHnPcuy56D5tYXUN2dvq5aI0aLuiCZsn6jIdy-_ph-HTB141-DE-ieGM2AmAG2JXGZB733HFALGmULHRvZX04kFiaJ2WKh_cB2NMh5y5ztV5eUZFWnN4-Z-AYZQWhI1o25LGd9erqfdpfn8LQ8oO94TfmxTAJls8qEdwq23rGlkl06-81amK-URV2Vs0AcENH_XkkdkDBVS071oTUp6xtZ4C2IW1lzDTZQlT8bzwjKUvP5FWcBXBfc2_cXe9gd0YlXT_TbKis8_Kq690LEy_XHSmZq-BWSKVM5PEujouk2GQfvH567kB92zenJzStBSPekS0PjlStAQIsOtpzf31CKFVzWhOazd5NsdwmMoETyXZy1FpE_qeoI802hFIv8FnTtVxuAWKUwaphxRxsT_q1E8UgMUyrkDd94f3P2_3DerNclumcq8n5yhm8UbXMDWNg-MC01cM4_g2AKl9sv5CVusxTZTHTap4F69zzYOkJ0m2lO1IyyHpLTuRsxmkhTAe7Oa8k_DQQkffjaZu42AjSix_yhRUB-i16ov5J6xHFCTTUdsmyN_ECUaVxlUt7H6xXTMVHRtzMoO2cGvM3T5zZtkHd_KkSqs5aTgzAV8YvSwmIhZFINlgEgcseeL9Jm7qXdHMnSL0xQTcOcFBxqTMAYKv-Yn0kTWUkvig1fglAIWyoWmqaxTTRl88PydAjTTRAkiFV3Ny-75Lgy5GRS2zbSgW96no_PvXlAIk8caBXvcDCpCqGfFKbYdOS6wfr0PqYAeg_IWo7Gu4zpT1_bZ2GpmF0SghNgQp1aqBkAbr2XqmCFQrlqGzoD4EEfqeWYKkNvWGdgoxUANOlrIheXtuSLyTphHglZJvh_YDtxFaK6fIkfM_FddSQy5Hv17nEPavOpTGxl_7J6CWXaxhcLMTnguQ_xwFRyJ5gKTzxq8bAbANdeMM48gMqiQmQA7atVNeFg23kp7FP5MDbZrfRDPyIq6np9UAls5j4ApC0vY9X7QkzpTxiLTQppQRyr6y_QPYWBoTU3BFscLauAjv_D3YRFM42tjZ-GKUOeF43lg2Qgk41Nn0gp9yoalgefzyKRLoFOtfbKclgnDzhtrRDdQFfOlWkQKTBQZIcYDd0YWvoeOyG1GEDKISfTkurqJem83Zc4m54c2DlRZc98C1odTHl2cWjClnenM3FCr4G1NWcH0cDM128hScUjj3op6uRJtWf-VyUsoikOrv-62B6FoVAwliV3WfRkx9oOscIT6eaICd-6uKJtXE3gsJFFYHAp1Gmx1Qjlrrpb6wWt_q_2pmz55WOEwKWkKUmL53SiBwbA5tyn2GWkVZT9nHzFMXVJC0ON5kKfLKKb-3Z-bDy3ixUb4n1EjrASNzMr2XR3MmNPFa4xlScsPmM-ABKZpcqGQJEHJO8t7AnKITMuwHAqGzL3igKz22Nej-xwU5eKUZt3nBngidLHJ2ToDzeaKepXn429bRo2B6ODErYqPLH_TMsC4mbgcdxgUiDBTi4-NzYjaUGPBejYLLryKER_c3W_tdge0wHM5zlWSQVC4_0PHHf8jhaoG950Es6kupvW7j9deTT9jDUHdmKCHnx1dPXpHuWvKCtywOL7w_pxsfu87RZDtpwPide4YsGCnCqzFsolBH8r3QJpGCe2_m5qRiDpTiY23ZjOxxx2U9uYBTqqnWwvGYLIBAGr2ZrJuiSQEw30iav6em2HfRzKxovIy_3PeK54VlP__jB0ZKiDS-HDxoR6LhrdGxC760b_n1TM4wGlmxgtmlvUYjrLsmjaKyGsncXONc_G4dLLnZ3EIwGN4fxMV04yKKnfG798V_CqtYvQsyhUwadVCYLoMg8ofMEUg7cDTKymQakEYrZvfl6-L-wuRS-J6t2-bJv3KFW-7C6ZvodDbttawvpWd2omlPdj9ijzt_OkLl3h0XIKAeVnStiLilmoXLdd1JmQD3R-eRnUjq_QJpzWJeczof7FeEShExvRFrO5uv1PxD9ynYF90ytewuYxuV7t22T3r-BW9WSLjmXr8fGVMt8CvVXMNpU4FouXmX_dmnWlqTptYhXz77zJQIy5sLI5tQlOzaSb3EmaBv-haroeu_yspxJ7NNnRuTkl1x7vKdMqbI4Giv8qTsil5dxuWpjrfpcSiVC65FvGX67X3SHbc4myPJBSbqBa4bpFyf4KhS6F-zYarfOxU1lGHMpkOGNs5_ct_6VOib3R6zGmbY7HEHFFyzmv0muc45ErUmNva4d5omkZ4MWFV8-weyekbaCCbWY0qyCSiWjFUUmu9nqvpmXg0Ne9kOPg-Hn2RLd6YFpWw1JAWDLvQRyETJuYBg)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRRSy0ZrysPP9TkeagsaJBMyGxpv92iP9oLOADXGQdXqfatGc0rwUpXmTFsiVrt71oyJYuXWsNNhwYmlu_hgnou5Lmrfw)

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
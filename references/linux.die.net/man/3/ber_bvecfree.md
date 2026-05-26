---
title: ber_bvecfree(3) - Linux man page
source: "https://linux.die.net/man/3/ber_bvecfree"
---

# ber_bvecfree(3) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUC8QBQSsVUxWBtICXoVhkq1LKNsFbKGRk2GHlN25ZnbBh6ZYFKOPctDnbu0Sgu_GoStuOyh_PgwCpzCINCmocY4rY1JCAA0F2qhIFi_FiquqavaN349oUj5ycO7byNC_e5Swz0qd01PZbAZVhwTN6TghFHHD0HyIR_6ygPasIQIrYAqdszZCAmMd5Mg4MrXPlns8_6on_o19uyni31L4-APolMGpx4SI-paikkWo-Ha-RvWBi6Cl-gU0ecU1e2TadL1ZN06sjaahimudaSzh-0Usof5bOYT1JskFTp_rjPx_5Cqof6K7Z-G7o-P098qmiVeW3-T2GPYmdaru4VQ20vNt149NBWDid9JAaX3oi2Y1S1GxEHTsoXU7TiyxHOyp7YCVBfabVoh73r3AuBVXKgzkdtN3tuTBO1HCLIDEK9EWrsNtTFREIoKI2HspkD9A08sOv4kqRDqLGMx27lVYJ9BvKkm0S1jAcPpFt2b1Ray8To_XENj6I_qErSTUumG19WT2k1AC7NuhX2EPttWT16-gp99TpzrgeB_jHdi2JD7lfPKkET1NzjCg8HvjADsGy--Kjb0x0ttrnO9RwJmNO0X04OeUndOL5z4tuFyA3P1ustMMVNlZUNn02J4PEhqAqen676MPjT_BfYn9K0js7mpq2UkH6Y51Ee12r4J14D2_TQgKtiY1-8wGHb5A7TFjADMmJ3JcFKjOdeRiHXEGCOzovNm1cLZ9L_jzBbkgvBcUa2ygYFCdj923f8xyoZp5TafDLOpk7yNMrJ6AZ8QNISJstzeisZWWKn-uGYVPHZx3bq5jDB5etfrfoIu9Qq55Xx1nF2HTduJHr6IGpLZm4Imc_PY7TgROnKkRvFb-mWwpUHcwxp8CI7dbpJ0d_tLNAvWBNfQNzLnmtzzIO29avsSUeH-5QzjPc91x9i4GHGuLIQtN7c_FOb5aypu5vZcEO3JS6qN1cl01eKjoJ2pCKFT4x0cTg_yVSiKsJd-dRWdOaeaVU1I5oTsPlB3xtMHsxG8jrrviiNQ8GUiSaG7CC2RzOW_hv8twDET0z65ubOYYkLO2X8RCdjlKVGYTWq56V-NaUMJg5v2YSd1PjdYQitqX3oBGHRuBDKu0PBesrWeZBCmsFYX-CSdxT2WrSKAKSpW_x1NKZhkl_VuL9N5CLWBsI1fldWbLoFq5SFAJhbWe_AjcRaEKxs1Sxg-q4-AA9KwFeNYDqxx6F8Q-sxYgmHY87kA_0Os51fu7xHEK5caBXnvl0qZiG1wws6r98CiYdZlPJV9rrWXAWwlRFm7SqyNNL77pDYVvdAhRFguZjbV8FQWV0HBYNHwQYG2IvDDNltDvQWsdolrN-xmRQ5gTyHODkrBvd3q_55Cj3jP6XlvXJ8aOjSy_JMSvtccuv6HMc5vCBF7jvO56IzIiUBrlfYKt63jmO3ySoC4Y5LclQ-pbwVXWoJQnQP_4MDhoRlOA_yQ78UbR06JXTUBXUt6h402ct0ppbwbOqCpL_i74crnWeM2IoRT6NbH6l9R74D-wy_1J0sNNJVUr29G8CtAb7zO0ZYzcwi5ABEABi1SLkVZynhARqWBm6xGUJSKKYISvBNNHzclCQoFasTjysh9OHcnsKC6L6eSEQZNKE-Sg0bIYZwgxddOdTmc7pWfoMcgF4ubRwxsELbY0-z0N3YKNLaSaxucVSUuq8RFnHQSyz71S2lKmv1ien-owLdgQSP7UuhcnLScP-DDWhHb_zNqMrwmU7D11f4xks-Ols50eSJrD2dQl0FKkrjozPsiQ128nO5CBNoogM4vhcRQO_BcVgmNKNl8nDieNALwwEy-U2h-u9TyCCjxC-RImPLW4V9TpjQRwGWoK2pFxpfzDYmsIvOUgkUQkHia2A5HLS9Jk9SJ567-FiMAQvS_WyxEU37VVuWtvYrD8YGSxWSLF2ay5Jx65Ab3Vohc7wgmXx5eVZyMCjevlyvCclB6gQ1vuOlnOCVWIYyv444YcaOg9fQRxs4pBFxWyYxFvcY2uoEe2E80b154D1Pp4qHxjgWmA0ilIViRAEx48JbxInhw_xRWnpYfSfOWEqyoLGtF-0kYWLjsG6sIfGYmWQQv7RT0-Kta7hy8MUR4vmLjfhZWz4PuIjl0eXPm95QKwu7n-NbkTFlY4hnqdgXbIGvmhzvFaLpZRJT7K-FLXBwAkcR-zsLlEuD66aZskfBRk1PF9IaFoOuAG0a8I9P96YdshpC8H_8_MCvaFtDSl2ZCvQoo7tNU6cnTCs9xXGQihyB0PYSHyT5leyDUof0wZRuy6yN1QxbsdSwX3Jz1FsXaMKyy9wg1OTY7PVQD_qviI4sah_dvkbOE8qr8Jo1EUQrPmam_KxCXWN-vWxhHWmoTOpOaZuoGwtdQR0sKoyIR2_Qgh_0sApzJz10sHM2ECdBGOJKwqon1XyEUakpW7GIaeobUlF6BhQT-ks1g315co1XWNALnPL2AjpyDaus4XDLtZ3K6YZ_oXoNke_5yUxmfDG7ZNWPpNCt8qmwJjlqP6gumavKiG05gAT8NfUFDc_zvWFtv5p7hTwp11-sGatAdZyKSMxK7zrdmNDWs9ey1aIhNlhNPkToOmmy9KBPubOPB7_8AOow019eBdc0mQdPgGF4bq8iqYweKmYYguKVzYMx4kLCtbULeC9BI-CLdU039QDVHaMVP_DZhWrwtGnoCPBRVhYLm_CAKqTc67pfuiYyJIREHXDGGnLQWnMWPy0OujnmOaLZrKuN4pM2PtLkHkmCR0ewitu8MAlHbmjE_e7KtL2PlUn914BwkTu8I2jRk10CU1-V40q8UtWrxM4cVJARZRa1DrQz-QqplyoeoNBqZaQEJOALxyHQT1z9lu1yHFhjBbjq_PBdlbuQTYWJW_6J-NIaxox2zx9beowVM32XIFT4UA&opi=122715837)Learn moreReplayLearn more
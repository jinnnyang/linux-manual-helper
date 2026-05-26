---
title: ber_skip_tag(3) - Linux man page
source: "https://linux.die.net/man/3/ber_skip_tag"
---

# ber_skip_tag(3) - Linux man page

## Name

ber_get_next, ber_skip_tag, ber_peek_tag, ber_scanf, ber_get_int, ber_get_enum, ber_get_stringb, ber_get_stringa, ber_get_stringal, ber_get_stringbv, ber_get_null, ber_get_boolean, ber_get_bitstring, ber_first_element, ber_next_element - OpenLDAP LBER simplified Basic Encoding Rules library routines for decoding

## Library

OpenLDAP LBER (liblber, -llber)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CMefxNcM7zf9ytR0vh8UpLhYXVns412dyAPiC92JGPAsZL9SJ6GBlEn5u4T3OsDi6liIXfUhd1brpfLNoeXxAIjLBsrRBOremcd-PeX_IYZR6GIDs)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsusLPcvSvVWx-2vX-CmdIdUssq5Qes4zn62olG0osjB8N1EToQpBRA47Cx00raaq-OucSyS7_HII74PTuD09gHLntTjIFU108oFfDsq14pEaPdW1SA0cFJaLSLsMVHB13AnzjMwgbokk_KxWHHdrDNwv-gPIb-79NxKlixvL_oxgFck-LTs5Mu5DBppgH3K274oA-dT5QhyzO-3x_x2_iBMPycuydN949cWMFa2VX7xccUTSfHWQZRjAZGptLtVhuwQS1CmYbCJq1cEZl5f8wXG8od44NO9-w-6var53NNVq_2ZGDkLOeJvS-aNHQWa3I8h2-8F_m07k4cpYgqG337eTsZQpe3KIzuKGp94ZvZdWE7iRLK-mSqmU5DFMa0ktc0cc-ZIPEczX8QxxOYbBINfwjrAFU86d9BZZQvcpq80DwypuOvOGIIFoiiV7RPwl9b-kRoH0lqbjAyEbIR4iWEvd4qMxDfjyxUXOoypPA05Bwx0KmZIkzn3TBNDbzzSq5vCLCpdWqebIuktqRcbIS1SSnfTyYf5Llt9nQnHZZHAGPKQYKaR-O2spRM7bXMl2tF9T0LmwDoPlmQVUHATWj0X3dJCnN4RGLhvbT_MYOuizjufZ4Oe2oE86yPyNmBzsNTiQzd-8_Z7e6rsCAcoQ3ma7bqzpXxmgeqCsoFaeB9Q200M-6d0N1vLvkyhK4D8z0Nvub89vExhCBSYTetZMssrz2mFNVgBCw7fh2fffVxyX_E8IMfnMonXm7rsdgDwRd0OPeqIAVclmdSb4nZjNA-aQyQKUXjP3UnX9iLNOTiXlSloCR1qai8Q1-jmARq8ztGCl7tPDeg8F_yGyWMaw8zvyP25Spg_0fj8DS5QzCHisnGDmJTZ06_icxjJ3qfPzvM6L4nTzEwqldSw-Ymk1M-S3BkVbHXXPkED1ajOvyQg4mJ4aKKTIie1PGYUDxjnqpQ7OS-ykbBv8pOfASwW_Q3ZTM_cBdJ46DOBavkjzPIAIC4y9lkzbSyYPuJz4RNKce_7TKeeGcNmG587KDuXTO166bubGqyIKFc0h2WytBBVWUyGL6O3ltn7GuvxIc5L83ZrvrC5swpv9cDZ6Fm-mEnnGJMbO6NzP7fTE_B1VpAOWlPhzJGJ5GKG3BGOBmLmYAmvj-tKN-wPd0nZMGvjjorLchK-1sfjBo7_x0E9eNMzS14JgURhiBim-uXAxQnHbndbuRJWD4YvwYfVs84BOK_nQdEkn7fh-FzgW5DjZhDqqXswB-eK4bfna4k8uznfaM3rF8yQdtCA3Nz0QiSohIxmNwTeWaSziw7tEo0y2SFrWz1eF9rPlZ3ScXFFgEdjsk0Z3wtKQrbpNxvXRcvkbZpXTqldAgRn9PHtgZnHdvqBKwltmhpLfeCdOHX1dfC-dfDvj0aHq4avWgA5LE1_Hl-y7nbCR2RLPQwFhmG0IHi8QRM02KTz2tFihu-Us1nc7f6622QL3z2cXeqomYAJLIs8ohwSZZuQsC3leDqwYQ22IOIjEnhk76KTvEdfYzpLRoVc_GiE5U9uDT8sbJeBmwL_7LBcBYu1flAHKstZC4JH9ADQ_CUyJEL0YoG5aIvbHMOP4bkSPKkMquwjQmBF_atYwHkJaHDcrHtbBIjktr4rm1T7pQy9Gz7zKNWu8l9gy9_qlmm9SnO_shK58aWsCohYorR9Dmnx8yIpdBpVTbO5CQyua3vI&sai=AMfl-YTH7XzanhjyCrfHWmmslXsUXT4gc7GR8rgKXMMjD5s6_e3WeQhGlkUFnACZNtmjDz8HTiAdhWJoGKKXkzxsDG7eTFaWPY0Wiaxr9CAfFAgibDoRxWoZ-QihcByJhl-Rc02ah4aIqfmlGlC-pTMzwxBuhZh4s9MmwOKNx3cZtqFXoH9yKXYEdxNvwonK_X3bTuZJGVDxGuz52cLhRIX3eu0fXigLv0L4NtACcxAFQxv3mgRsfkYW443cw_-_VQPhhykQDWUfEIPP2Cy-cQD2Vtm1P5sWywevII8VjH9XIQg8Zp0cS-u_KyOs9ekzWdX3IEO-EbHQL19UNk1Kg_QrBJS72op0HZv6UPZMbSWUEzblfAlKcmP9-mb7st_uvrx3UIMBgwWC5y78yx4u9e9iQaANUhRSaXutjOAeHfmChKNkG4CkzCqZti4QJjPvE18i3jxlQL5rHYdGEGhJxdId5TzZNaOpNM_odPNLXrhwbirQUu1J-oG6Bm_wGjYusYNDyZfozZlxTxfn35ndoQDxVcnP1ZPNs07fh6a-UFxXjw0Dp-OwRtTWfq7byfq_ziXoaLKWVuHSzbZ-K1I6ybwUmnhTY9e_2rwlGtDlNYKDfkyLGAR2xJ79Li-XfzvqzPKvy13z3oCQcVnvFZT6jTkqnfs3DTYBHfnZ6ev_FXOICM_1z--A_6WJoh4K-ZTUt1ygKhwKhQiBoLhSWT_jTxq9mB9XDRpHQD6Sh8VXU_MjCFGO9wnCcY2bSsa1ykjNPQQ&sig=Cg0ArKJSzEx4f2lAxkK1&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUE_bap5__ainQ8IVE1YkTJbj2rCwHxSwtfOnlf0cr3A8lhL1kskbrSatoSvArNIkn6ltKZFI6Gw_aQOoNlKCBpmWqAoQwTO_LcgAgiYqZYmPITTx9jT5AQYxrZMA0fmiR7PNb68Vlfqg2edIKjxuF32UjVqjqQU3iRIlr5sX5wgS9zZWuqZyjXra4rli-1eGUHb6U8dDlbRohIKTsHDDMiaPX45NWZOiL59cltydMaRiM8JtVd4StxKp2gU4Azkk4boSKR-E3nhgtJS2sJ5bDjO7j_mGg3NrksnZD8IaKN8Dl3476aJovj43HdkpU0fxUWJmTVSv1IutyVfKvzjy9ZGysyS5hgDRTmzcp8CfkpewE7kUJp5YhbPUny2jHkq4MdbERHnN-em2e8mRyvpG9XJpdRp4J64Pc38FsLxGNGbfZwsRRL3vb6b4mEf8J0NDMawOb9BHqBVKFfpUg81IN6OduTTGmoYFoWT9-KfORWvdGOJAyTkBn1DTo1UkJzmtA25PPoR-4PUXvUZvHzwtS-KYF8d5jPnoxxuW6bFfm-nruB3OIj4c2cWc7IlqnzLsCRupDcLV-UPc1iG5ncxTKy3undln_-CMxicCLcDjlns1_G_ba1yGYelR5zICAkxuMuz4Vk_3DaOCcHeMWGcq-UchIfzsuT-jjlk9Z8Th_iccIiDp2sEyJntrTemiHbBCv90iqgWKNptZpME_e3yU8dXRCIl3S1FXCLPPX5F7jTIlNIgAUOyKPPHc99wpJ9JnVh6Lr4M79b7Hj7-_QUsr9D6X-Lw5s9aNCPdn0fYprINfxYC_WA_XDyQJpoecpRqVuzqvMyB-_ywTZUsWKZqualTLIcK6tvm5YCajzZYPw2kBwdoTwG5Ybg-obYXpe1ikEIXSGtNvXZXR5IjLhGD259z_yeXKZNmJvhD7hnqr_2c0R740jfXpMSxOHTDXlJ8sqmd2UqN6PlEeNjIqKCODr1ybxYSun64byIjbfz5mTxyHsXYsblUqxOi9tEPk8AvESNQO0-9Ud67PZzYnAzlsYefmLFlgQn8UBII-AjD7ngyYbTGV85vvi7D0uO86y_Kyq0GHN0TcHkZAbgD2wPLDkm8Z9CVBEe1urp5ko5faGwewm77rq0Ar91dTH6v9D51okc5ROVaFwj2GCahf1uL0XuKIYenJJ1zk1TcKK495PsGzHpguSoH1Gu6Nxowr55648RCvPFcXy3sbgeeK200uc5bBU0uWbXB3FekwO57-HNpQWd4-mSBsvuAG_zXX0W5amgckoSZmIHiN-WnnDGQ8ByVUyfa15XqSrYcGTKgA_UzrkELBuXFeVvErNzNzMPoLl1WAYGnGgZicbRgppIXwBlQWiZHvJU4Tk6x7KxVNrnuQObESetojTwnY9b0qVGVQLuIPojKx9ru5j6w0f-4l1Bh2-LeQxDqBLoS7srxvNfAro2zl5AYp8UjhZC8Unm9lE939BeJUShByFr3rnpPWBiq0HgTwbnvNRH4fFfMhMcIJy5es3Kt0ZxuqPJtiQl1EIVLnwA1XKmlJv5NuAlGvPVynfn2xbh-fEKT60eshycS0H_O7H43dI89vA0lMk8NoUOYqrAPZm4_H7REZuwnTvaBFYc3uCyeOAULwJe8f-w1PKDGtyanSGvCItb63O894dpRWYli1612IyZ5ot-P4P7FtrinqvyIRwIK4Zm-pdeTrPHTYG7c-zucpbQGCdagQoXNmhQrdSfPOT17FvsaqQ3nSRnyGQVW4WjzRbi07h734paqpv79w2CM4Nn_ZB9lvPHTocKJv1ymO1kTn-vj5jAcycWXCFjPNMl8QoMRcWn0EJdQioSfXhB3O0dKNte3hRs5OLjm-VhX4B5rFeR6ETMiyBgIwLvLLQ1muozMRgncV6DcnArhT4JEIaTeko-6cXSfjX6bBqXWx-DzRmZen4V9KDXp-g0_56uFWvP5cMGCDUub42IyJjXUX8M9T1E_Iqb_HZD7p0299o27bK9hQ8oozP2S7XSacuetjo3DiPUlYJGKMi5KLqh2sqSNDgVFNKKkfV0cokp0-CQgMt-koichHbFVAOpGzXP0fNC3jkTjd5Vyavsac4v96d5rU1FII9DPi-28haFDJ1FTq3MW_lBXCY_aayVbZd6iWVqmxRLNqbYXQM7yboVdaxJJO83NM_FbCUDkZmYdfpojqb6rIANDS1d6alE32Or7wCko4x65g1wv_y3N-taWhry5MvawheyEz6YSIS_Z9zmSwUTk2mKtiDZeuZVEVuaGzFjFKwZ43jHll-dKwtus2j3zT2uJoFvuoPJdr-lR9GKh-dWrqRxS4YkExEkPbfr_D_ex-uIyFYv8V0Q4xJ5kDPtGIa68gsrfZ4pid67B8NG)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTrlBOPv0M_anL-WDn2fAqAjO-_HzsdKUu8ZEFpKgIM-lsaz_PaQlPnCOCRcYgubuISPJez1F_NkQXhUG-mFSvwBBFczQ)

**#include <lber.h>**

**ber_tag_t ber_get_next(Sockbuf *** *sb* **, ber_len_t *** *len* **, BerElement *** *ber* **);**

**ber_tag_t ber_skip_tag(BerElement *** *ber* **, ber_len_t *** *len* **);**

**ber_tag_t ber_peek_tag(BerElement *** *ber* **, ber_len_t *** *len* **);**

**ber_tag_t ber_scanf(BerElement *** *ber* **, const char *** *fmt* **, ...);**

**ber_tag_t ber_get_int(BerElement *** *ber* **, ber_int_t *** *num* **);**

**ber_tag_t ber_get_enum(BerElement *** *ber* **, ber_int_t *** *num* **);**

**ber_tag_t ber_get_stringb(BerElement *** *ber* **, char *** *buf* **, ber_len_t *** *len* **);**

**ber_tag_t ber_get_stringa(BerElement *** *ber* **, char **** *buf* **);**

**ber_tag_t ber_get_stringal(BerElement *** *ber* **, struct berval **** *bv* **);**

**ber_tag_t ber_get_stringbv(BerElement *** *ber* **, struct berval *** *bv* **, int** *alloc* **);**

**ber_tag_t ber_get_null(BerElement *** *ber* **);**

**ber_tag_t ber_get_boolean(BerElement *** *ber* **, ber_int_t *** *bool* **);**

**ber_tag_t ber_get_bitstringa(BerElement *** *ber* **, char **** *buf* **, ber_len_t *** *blen* **);**

**ber_tag_t ber_first_element(BerElement *** *ber* **, ber_len_t *** *len* **, char **** *cookie* **);**

**ber_tag_t ber_next_element(BerElement *** *ber* **, ber_len_t *** *len* **, const char *** *cookie* **);**

## Description

These routines provide a subroutine interface to a simplified implementation of the Basic Encoding Rules of ASN.1. The version of BER these routines support is the one defined for the LDAP protocol. The encoding rules are the same as BER, except that only definite form lengths are used, and bitstrings and octet strings are always encoded in primitive form. This man page describes the decoding routines in the lber library. See **[lber-encode](https://linux.die.net/man/3/lber-encode)** (3) for details on the corresponding encoding routines. Consult **[lber-types](https://linux.die.net/man/3/lber-types)** (3) for information about types, allocators, and deallocators.

Normally, the only routines that need to be called by an application are **ber_get_next** () to get the next BER element and **ber_scanf** () to do the actual decoding. In some cases, **ber_peek_tag** () may also need to be called in normal usage. The other routines are provided for those applications that need more control than **ber_scanf** () provides. In general, these routines return the tag of the element decoded, or LBER_ERROR if an error occurred.

The **ber_get_next** () routine is used to read the next BER element from the given Sockbuf, *sb* . It strips off and returns the leading tag, strips off and returns the length of the entire element in *len* , and sets up *ber* for subsequent calls to **ber_scanf** () et al to decode the element. See **[lber-sockbuf](https://linux.die.net/man/3/lber-sockbuf)** (3) for details of the Sockbuf implementation of the *sb* parameter.

The **ber_scanf** () routine is used to decode a BER element in much the same way that **[scanf](https://linux.die.net/man/3/scanf)** (3) works. It reads from *ber* , a pointer to a BerElement such as returned by **ber_get_next** (), interprets the bytes according to the format string *fmt* , and stores the results in its additional arguments. The format string contains conversion specifications which are used to direct the interpretation of the BER element. The format string can contain the following characters.

: 
  **a**
  
  Octet string. A char ** should be supplied. Memory is allocated, filled with the contents of the octet string, null-terminated, and returned in the parameter. The caller should free the returned string using **ber_memfree** ().
  
  **A**
  
  Octet string. A variant of " **a** ". A char ** should be supplied. Memory is allocated, filled with the contents of the octet string, null-terminated, and returned in the parameter, unless a zero-length string would result; in that case, the arg is set to NULL. The caller should free the returned string using **ber_memfree** ().
  
  **s**
  
  Octet string. A char * buffer should be supplied, followed by a pointer to a ber_len_t initialized to the size of the buffer. Upon return, the null-terminated octet string is put into the buffer, and the ber_len_t is set to the actual size of the octet string.
  
  **O**
  
  Octet string. A struct ber_val ** should be supplied, which upon return points to a dynamically allocated struct berval containing the octet string and its length. The caller should free the returned structure using **ber_bvfree** ().
  
  **o**
  
  Octet string. A struct ber_val * should be supplied, which upon return contains the dynamically allocated octet string and its length. The caller should free the returned octet string using **ber_memfree** ().
  
  **m**
  
  Octet string. A struct ber_val * should be supplied, which upon return contains the octet string and its length. The string resides in memory assigned to the BerElement, and must not be freed by the caller.
  
  **b**
  
  Boolean. A pointer to a ber_int_t should be supplied.
  
  **e**
  
  Enumeration. A pointer to a ber_int_t should be supplied.
  
  **i**
  
  Integer. A pointer to a ber_int_t should be supplied.
  
  **B**
  
  Bitstring. A char ** should be supplied which will point to the dynamically allocated bits, followed by a ber_len_t *, which will point to the length (in bits) of the bitstring returned.
  
  **n**
  
  Null. No parameter is required. The element is simply skipped if it is recognized.
  
  **v**
  
  Sequence of octet strings. A char *** should be supplied, which upon return points to a dynamically allocated null-terminated array of char *'s containing the octet strings. NULL is returned if the sequence is empty. The caller should free the returned array and octet strings using **ber_memvfree** ().
  
  **V**
  
  Sequence of octet strings with lengths. A struct berval *** should be supplied, which upon return points to a dynamically allocated null-terminated array of struct berval *'s containing the octet strings and their lengths. NULL is returned if the sequence is empty. The caller should free the returned structures using **ber_bvecfree** ().
  
  **W**
  
  Sequence of octet strings with lengths. A BerVarray * should be supplied, which upon return points to a dynamically allocated array of struct berval's containing the octet strings and their lengths. The array is terminated by a struct berval with a NULL bv_val string pointer. NULL is returned if the sequence is empty. The caller should free the returned structures using **ber_bvarray_free** ().
  
  **M**
  
  Sequence of octet strings with lengths. This is a generalized form of the previous three formats. A void ** (ptr) should be supplied, followed by a ber_len_t * (len) and a ber_len_t (off). Upon return (ptr) will point to a dynamically allocated array whose elements are all of size (*len). A struct berval will be filled starting at offset (off) in each element. The strings in each struct berval reside in memory assigned to the BerElement and must not be freed by the caller. The array is terminated by a struct berval with a NULL bv_val string pointer. NULL is returned if the sequence is empty. The number of elements in the array is also stored in (*len) on return. The caller should free the returned array using **ber_memfree** ().
  
  **l**
  
  Length of the next element. A pointer to a ber_len_t should be supplied.
  
  **t**
  
  Tag of the next element. A pointer to a ber_tag_t should be supplied.
  
  **T**
  
  Skip element and return its tag. A pointer to a ber_tag_t should be supplied.
  
  **x**
  
  Skip element. The next element is skipped.
  
  **{**
  
  Begin sequence. No parameter is required. The initial sequence tag and length are skipped.
  
  **}**
  
  End sequence. No parameter is required and no action is taken.
  
  **[**
  
  Begin set. No parameter is required. The initial set tag and length are skipped.
  
  **]**
  
  End set. No parameter is required and no action is taken.

The **ber_get_int** () routine tries to interpret the next element as an integer, returning the result in *num* . The tag of whatever it finds is returned on success, LBER_ERROR (-1) on failure.

The **ber_get_stringb** () routine is used to read an octet string into a preallocated buffer. The *len* parameter should be initialized to the size of the buffer, and will contain the length of the octet string read upon return. The buffer should be big enough to take the octet string value plus a terminating NULL byte.

The **ber_get_stringa** () routine is used to dynamically allocate space into which an octet string is read. The caller should free the returned string using **ber_memfree().**

The **ber_get_stringal** () routine is used to dynamically allocate space into which an octet string and its length are read. It takes a struct berval **, and returns the result in this parameter. The caller should free the returned structure using **ber_bvfree().**

The **ber_get_stringbv** () routine is used to read an octet string and its length into the provided struct berval *. If the *alloc* parameter is zero, the string will reside in memory assigned to the BerElement, and must not be freed by the caller. If the *alloc* parameter is non-zero, the string will be copied into dynamically allocated space which should be returned using **ber_memfree** ().

The **ber_get_null** () routine is used to read a NULL element. It returns the tag of the element it skips over.

The **ber_get_boolean** () routine is used to read a boolean value. It is called the same way that **ber_get_int** () is called.

The **ber_get_enum** () routine is used to read a enumeration value. It is called the same way that **ber_get_int** () is called.

The **ber_get_bitstringa** () routine is used to read a bitstring value. It takes a char ** which will hold the dynamically allocated bits, followed by an ber_len_t *, which will point to the length (in bits) of the bitstring returned. The caller should free the returned string using **ber_memfree** ().

The **ber_first_element** () routine is used to return the tag and length of the first element in a set or sequence. It also returns in *cookie* a magic cookie parameter that should be passed to subsequent calls to ber_next_element(), which returns similar information.

## Examples

Assume the variable *ber* contains a lightweight BER encoding of the following ASN.1 object:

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

The element can be decoded using **ber_scanf** () as follows.

```
ber_int_t    scope, deref, size, time, attrsonly;
 char   *dn, **attrs;
 ber_tag_t tag;

tag = ber_scanf( ber, "{aeeiib{v}}",
     &dn, &scope, &deref,
     &size, &time, &attrsonly, &attrs );

if( tag == LBER_ERROR ) {
         /* error */
 } else {
         /* success */
 }

ber_memfree( dn );
 ber_memvfree( attrs );
```

## Errors

If an error occurs during decoding, generally these routines return LBER_ERROR ((ber_tag_t)-1).

## Notes

The return values for all of these functions are declared in the **<lber.h>** header file. Some routines may dynamically allocate memory which must be freed by the caller using supplied deallocation routines.

## See Also

**[lber-encode](https://linux.die.net/man/3/lber-encode)** (3), **[lber-memory](https://linux.die.net/man/3/lber-memory)** (3), **[lber-sockbuf](https://linux.die.net/man/3/lber-sockbuf)** (3), **[lber-types](https://linux.die.net/man/3/lber-types)** (3)

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.
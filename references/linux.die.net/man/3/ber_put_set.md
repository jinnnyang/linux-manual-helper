---
title: ber_put_set(3) - Linux man page
source: "https://linux.die.net/man/3/ber_put_set"
---

# ber_put_set(3) - Linux man page

## Name

ber_alloc_t, ber_flush, ber_flush2, ber_printf, ber_put_int, ber_put_enum, ber_put_ostring, ber_put_string, ber_put_null, ber_put_boolean, ber_put_bitstring, ber_start_seq, ber_start_set, ber_put_seq, ber_put_set - OpenLDAP LBER simplified Basic Encoding Rules library routines for encoding

## Library

OpenLDAP LBER (liblber, -llber)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-ADIeSFFUpcEK-fzzJahH5G7S_UahqIgSuIjRp3sa0UsgUJVNUVTnnu11oaSZcpL_1-A39SF-ZN01VxmHb2dcL-0DkzQdkTjFglK4iCG6BJzRAYdOU)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsve3Qhg_TF-CXIUzZZShGb7bW7AvGVtVReZlFtm1_Effwm5tqOoKvXurqYd7hwo6zazYPecRoMavObKWcsdDG0V0DmCtlfIEXwKhcPhIIS_Rw9M-wWujKfaFefRL0OzIhpVtI0m_tBMDVgyyGgA-HMEOHJcwBmPLZob9AjqJ8veLe-zdNk2y-BEY4bRI5qXx7t6WzhYqmyChUPK5yHZ3Yyb1jl_xAAqXT-KfEGk4EY_8V5ofWIn3xZdyiYzwOepzhyo0YbGKBkGN9gKyho4oIhjVtxJcZCFnYirRUmmszWzWWa15nZGQFurik1AifC7W-B4uxZb-eTRNboBmhpPrDqB6LllglKBZZt-Ddx7FSY8iTz4ZYFSIQZtx32VzHA8ZjLbUUBTD-oRKWzOh6BxL7tIYnacQ7tL1plJiP9jwBO4tlQ79oHZT97zR6fFvfMW-suA5iID_jm4xeQvgaI10fno8o9HG-iQYYQ1fA4PjOeNLfX6NDgm6D_0zoR9ySX2bxgTnRcGGZ8ceSjjaPX0_hWClw69fMD4Cir6IZjyZWPT_rGMcD5pFZ6agBwG18zftDKhWPJ6SpPCmf2iDls8FdR96NKFiyxxImBiW734IWj1BhM3etP48iT2lqDcQZ_6EGQGW0kRDNWNTundb_BgFrN9AGOdsGOA0s_42YtPLaEgoBesZ-gS0cKhMz6ai6ZibDro-pBvpRdKDXolZ0VFKFCMEXAuRGPNp29ooHUq9d3RyoWg9hBSFYn5dFozRTcZH19IusrTHp9ZxvZOJcU5bceLNoxiFsWiCK5a5fzLKmDN9AWVfvgV7uGTzg6UVriqHWdO6hHN56xkp7n_LQBYkoY9TBqkaKkVX-E5vRJxNUDNj_IXB7azKenMHEGxWWD0uEZJ9pJSNJxiAQ972r4cV-JYMMDp82AWAU51Sd6OLbYoi1qnD13kkyUPTxnPWx120LK3wjR5eBlVeCc_m7ZX8WjgGUqZrKFFTKxWX3_bN8awCpddsjBrXScbNLCIkjKG6pz7Agna9AngLld9ZWrZj-l3c7qM8p4OmtrrK3PEYy8B3vKM_SvQBEEr_W0wnhrFA9NpyM-HQgXcEDHfLczYLYZza0L4Z6xXhqvNKANzx2lJu7h3SiO8Hl5KFof3lG3ovR2lCtAdeqs7A2JCyIEntPd5_lvIQbYjKHm0ZHND7pQAwKn2gYDMT3otlja2HJCNwI0FdZm1dvEHYJooif8RoQumBqrOsW8Gv90IjmSb9Bvsv3VYtZeS3z30mjO04iLVb7eOu_flvRr2H5MAfwD8yky4bZ-xGFuxg82kKGWxr5mDN7GRwi67cfLwrOT1ixigEqnfriZi5E6F7x0BOQZXL3whlnNTlvrPEl604dL7tRTA9aMXlblOUSh7ljs0Xm8FvkHAVjCefAz8rba7pAJuVnW_6GmovFv-o6kCJfQ_2UPaumN8kZDzQ5TJIoXXFr_MDZyGKMPOcrRld_x1YcnQooYoChXn5yMTwa9aO3dK3sUX1dfHQ1skKHfSQ3F6mbYMBlugeax4Hy1YMZI_Ho6QHngbAgGVUxF6UDbP-hDw5CW6YKZUuDKJFofLyVI3zvYiY8cCETrp_4VYBJzGDp9Lw7CcWHcgPQ8m-y4qveYgzhROME4yxncKrNDeALr8StqpSS1xZ9tbNOPMZN4MU15l3T4m_7gkGBezF3_h2YVw50IJHF3gEis9&sai=AMfl-YQPklWQjs62D5aAnGvqpqjNyoGMBtkiW6EPPq0PTzWDRmHtEYEi7XHEi51K7bTq7A0SvIoLPh2c2mdCq5J-6636Ut26OFw7tutT01ZESUc4P9H74vek4oEZBaoNnElM5bQ_yee_At7nv8AMYmXH1BFgENoGnNu_fIzCimRQPA-ihxuLuinpFYG_nUzb1F1mQ06djO41IXEYefMiDXbSlrXdQ21i4_XMd1VUb6HaXrrRzagSSiy6lrmrF7DCkqCFeLH2ZZfBIPFBZFJ0qy4ROKlvUgP0uEapj-fxjbMp68C7bXJ0l59oQ0xlDlu2p1kKrAUasH-u1gJbRcliasZrSTFzod1kfc4wKPEywqvF8zRnZrOsg_wiobcxgXhJ79f_KGrwxuAhDBzdMngofwVzbpWGfkyp-4PcOEBF5mJFj4l0wBUDnptFagk5c1LqGruKjDXoWa5_reM5XlWPO9Bu92HvSm8ABiMKCVU5S9XLZ_dX2h3_VybBsoy8ejIAaX5DmsK1gAGSxez_J7qbAORpqSFptcl3uVjCtyTGY5FSwshm4-ceXkBukCc2Bq_sWYsfSYBrXm9C_NKJuvo5BcyUHCBI_xW8eLczuSqfcVQPoSfriIFtN-8Sgr7rJd5g4hjipZ0tycyKf5DZbhNDbgb-D81dI6FTWdrnAYB4FuLYxck2Nkz4BL0T7z1kc2Qk1kssZSkYqP-Q3cnypu4_JfQ_lskn08in_xuizfDxviLA1NoGMpnusajx6qTzQbA1fGY&sig=Cg0ArKJSzIXi9Ezqvgym&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUotdfUKsbRCoY1s7ZJm0F9AEbsyGFwbtyOZLDIEgAYISqNcfSn4zvjeC4N24F6OGQWuoOYE0ne6VCFK89sP8IBse3VRFwcvwQd5iTLAiajGH_N9zTpzlqW7j5oCVe700k0YyVEf_GnbMZtaAIpHGih9oBvmhbLOFjH3a3jh9N4Mk3ZaMnmLvfdP1RpFh_WO0KyaCMSdbCryjTVOXOmHPBGPdBe7Z5A6NeDcHZPka8J9DaVveeXfwKKe764btGqYOAEYb5v6rV0ttUNyCOfMW7tYkyEWRQr41hiN6AqmZ6gxQIRqAURADITNMfHaQL3QE2yWO-oZYXv_LU-IelHRy2HSplIBXv2_GA7vvMVVpbQYEktDMu-Pv_rKiXYy8PKrvx-IrfJSMyvgfNTndWmAiT6AYQm5rIn_t7IKLOvHimDZwHay2P9oTEs5cfR0iyUKFuZ5sS_CHsfnyYauxRXSfdz-iZZAv0gxaUNtHZ1PicvY-RMWrAZN6Jqx4t0SNIicwXerA883E15bWvWQ7hNzmTY2XqyAxDVdW7ACz0TJXGR2D3MlfzJUFsYeQiurSfTWEzjPwXZ4WIJ-JWsjXZ0cO-h69NALjPaokT59u16yEVNKuvrhqwQvVwG8P6uGvftE4kKHcx0xOrtZQnydJM1gfswALkyJ_JiQKkAkandpC6ADtmRVrqEeMSDDipEhds5C_uDv02nXbOOw9EaMQtl7WX09l1uAfHkvM89JkTufI7kMXZuWG3Dk-fddH1f4l3ZGE3hefRiy3oW9eomPacf7cWL9uzwdp2nAJTztGHooPcH5L7Ru6MSsa91RirC-yf1089bp4Rv8gmRgpmi4MvZy5k2phlj-uNJiyoQZ3tX1S-ZyDwi9TbXnKay7ZsuTcToLPgk8Y_g-Oz9DDKHwgSxU5bXYG2CY3FnCGzQKUN5qz895K9XTF8xNvv6i7y3OVHhNdxK0vTAKJZUmX9O7YM2yKffj4JnsjenBFs7dh6FVNqUzvubdpJlNw_hJ211CDY2iFTUjdiyBBLZLgF2zi0n056CSTkYoe9BLSWDk_NJ7OwzsT_LZx6Dot-4kuyUwojV47CGRiKx_tUWICCS2SD_RME_yw63C00OgwKfx2uPqfjEkTRveYfsaOPBEjpwgeuo7-Khpt5EXRBmSfgWIvpLsOpHWeG2bwMGeggnZ9uGyeBozuT3tWlEwUFu7tyIf3eD-W85wZkjI72Yy0VF6j3o4e4vnECf1DdcZSME_Z_lcB-3WR8_7H1Fj21oUe74eSWubPgRjPUecfH8ycymQTKklbe6F1cSvKLf5LsGmDM_1D0CvGifanBndIHJwQkFJ14SGjuJn9gAl1TyWAosldvGzEukw_CjOW9BfQj1g2if5I8fTPOoJpvYnDCc_EVrlsWc7kqb3DQ9UtmO91RmJu6YrPN7DiNO2rAuCqeET8JZ7TajWc7Pxbd3KWCQUC7Cvg_zW-5OgjoJAB3hqE8qoOtuJBEcor9CU7wxpnQABwcYH1AFD0UsvFP57-AQ9GoZH0Ve6c_aHnZ-33FR2D821-QCw_y_Ee50Psy5WOuKWvtExyFDflllHJERoFxXYSrT9VmGxenIPRl9kuW74yE2aJD4IbyTzkBaO47Z0tF1wLTtFNnR1-4PBmyD5Moz2wSzhPKplo9J9TGDAhU9QkIosroodP6oGIvvQH50yPHsuNS8uOquEiJkXBIMv4z0juZr9vgHF9_JSKQ1CBZZz4hW6EXnQdS6fXmBHvD2s-VV5Q0Y8vjQI-037npYqAd9U-7kkMY8XmGCp7X-aOmbMSOCMLjmfXokB0Vl2KDQkQvq8mEj5fZQtdHXoD3XiEboLLUC7bAw5V0bnvsE-dXQ2z5H6d6ohZMS7jOBOlj_uM8bQffsNius1MMessg0wHqpvi70hEkbKFPi-uKM5NmNcQri3QdAMuQKcXSF1VAEW1uYn4uyU8DGxWo-SZqx3-G8buCbetxmB1WbqFI0whv3XK2FZUreld6BSCAt66jyOfv1C1iViU1v8XJ2gxqUjHJWVfg4TzwWWGX17drBkuzPJFAC5b9BVcVXnBi_IdYdC5OPB9RYOSJxZBRhOgcgH1ap92hMS5k-Cusg_narzMP47y1YbkrmqtCvAlUpSCY8-pfiRH8ipchFU2n5so1JhikVjlrxE11pluoe85sBmzJ_p5fMhs5OzmHKBfYJvlpnhv-up4rC7d6b_V1yGCAR8PRYn_njwN43pmIHfnNGrNksUD0udZe--N83F6bHX78jx6pCGNqytoXR9wBgyn23opBFe-DengZm77Tqkex_1QSqEyQAvxkq1zHmmYahAWd8kDU4o33fs8n5TDtjWknAmig55qw4C0oRuiuzUPjkPlg5UyIe)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSNXnFMfRpAUd0QE7QEOBLSTxThYGYYAwt7VJ-UYbUazpPyZwAXynXzW7g_Hn5X3LBcYq8hGGpG4MATpDiz06ZKogsaxQ)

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
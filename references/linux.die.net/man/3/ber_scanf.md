---
title: ber_scanf(3) - Linux man page
source: "https://linux.die.net/man/3/ber_scanf"
---

# ber_scanf(3) - Linux man page

## Name

ber_get_next, ber_skip_tag, ber_peek_tag, ber_scanf, ber_get_int, ber_get_enum, ber_get_stringb, ber_get_stringa, ber_get_stringal, ber_get_stringbv, ber_get_null, ber_get_boolean, ber_get_bitstring, ber_first_element, ber_next_element - OpenLDAP LBER simplified Basic Encoding Rules library routines for decoding

## Library

OpenLDAP LBER (liblber, -llber)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DHXijsUs0P1o-hCKowFXUI5wJVtQ_whMvyO6tscOWyMIIVHhWhsvPXkqVv9IzFOwt29uh6JbiZGmkUZRsbNuEIflOUMBaNdOvMj425Gk8ohNkOQAM)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssLkNeg8IKVSOwbmce2gAdNyh1HK-rxh7Apd6RJtICBa43h4uKIG9yPOLhHAuj7oyqCY7M4emN_0nfpOnNQWckzLMxRSJK3dc4W-7Mqa8rDMRBdzs4boZIdSfJnAXTxuqicV1v31gjSwO4O_PAArOzvktDlGd5PpTF2yABRKF8HUbfTebwLxlJczREgJD8XfqgFY_6pNgjTOSJgqo7oBCEWRFp7LnZ0q4P9bOx4fE2whf_tYKPXceyN_QerrTovaoSRrIxVBvGPVgE9nKLhQO40_4nWYPt_Hia1mEj6nbTcW_opWM2sBInkrdBx2gEdRm7F2Tv5ma6T9rm6c-q2yW8kAcAMrVvI_aAGT75ypWd68xq7mqrR77K2tyH-Um5B99bPVTxMxxHRCvOKrBOwl-of_pm4Ye2GVKdA85arjYwZjUcxBng4RpGWbuzUAcFa33kjTm7Jhz8ut7V6w32T7hjNBOzaTpq7ShAsjRAfHxZZad1tN1dBU21-IfJy2ISlqjYCPW0EhDrKASGOCyQCe5MXBZWFD2I0WmoGj83k9n-U_0O7l3qIP_T8pB-AfUofEHGS2LHExclaQqbogE7-6kdXyW5qd0gwqBogxRudkFWM933gchVtMHxnlGM8xKi7sulZ2EwPR-fQBikPd1mRHeAVzIrpesMLuVdz1G1u2sB5vs_ptN0McF1GP06eeu_aJqH04uZ_7VrkN4X1-51yZptECIqru9g7T98Q_z5Ff-0PD3AJJmf_fbvCT2w05NZVF_YM1BEbbiKeGFK5DJFD2pCEH50qzaBjbHU1vAAt30nb2C1Ldg_zRTWWpalH1HuOelqnwGQJCJ-vihBAtMj-y3u0CP_x_ZGgHQu-JtLB529IWA6qMAYU4rW8Z-RQIsOlOu1LqBsYZwM5LJezaGENhgltOyZEPD3hbKLTa5D2asgEYOPNp5KNMU1HYDXnU1H_vJbih2NrGxDx5dfZYIEoAZb4e-jD_gmP5yZllNKw1OemeX1T9rz7yvpHtXgV-h0jvUlKzYQMmiwELYktEPM1kueGI6Nx2hWGmo3r3auxkbisPyFowwkAapEUPlECZnV1G0TSyaimqcSymS69IhYRWGe6eTy5YOjr_sO0aQLdUuzHVlQaXwKEIGEt3v8eKFzgBA69SUZeiC4YKdh_t6Obzy1nG1NF2USI8GFpKLuVcNran-0E_IF4NJ7EC68Go44dExyod7vzAxDXYAI95pCyF-x14smIIXc_IZElZJK-_YO7AR1pjPCJIvHTT-xtln9wHSXVp6NNAEN-GL4joc1nw-E9IO4JLq3yRC2u1MXzNtAfEO3RIvIqMbbOpm3c6BNuWZ632rtcqb1fnaRHrxnEXWkRQJCZ4lwApAFOm8uEoWCDIx1DPJWAmJSbVu4dxPU72nsRcjZMu66ycXNYrcBcp4OWaV0700OIde-FFOlXclk2i_08jeJxto4jmO9LWBrvfkxllzmLfsmW79cyMTn8pJh-ELMFRxRTlm_IudypwwSoa-Ui-YzzZzV-ANBa5pBUAD7PdQtw-djd7Wktn5ENh-PmEfu-2_plbpDlJd2joZi7vJplpPhev7sI5dCLiAfnfuE_PYXXcGjJY4R3hKS25ypoO7pGErqL4Csd58R29QK2KiSO1CmZ_dZ_txlFP3H25ZD11lkZ6aK99mr6BCcyq-9LcsVO9AhfN1sZITzmvaQjtIYSLdg&sai=AMfl-YSTdv-9ZMsU3AGu8k-54gC9U5KfgNZl_-vaxlARHXBCp8G0xB5Wu9JVcNwIz8rPGqkzTLkQjO84dUfTpN65IDUIQ0ER8FpzJce17-9T_rzpWrR5PDcqcvTvGwoApB3lSRpvRkJC7soIAm9SYzRtosonIJc08qeer3tYfxfQ_E6ZugZt0_twDfWVhj-pLYzyEA4B9FV9MsF3K75i7r-MHUwyuFGmUaTDqlReWoSgyvTdzEXjqLXYbvwmyV0o6v1lbsEqJzr_U9n2UgTvuLi_9ShAXk5lcqAQvjsxKdg5iiO2E0G9-jqeOmYNwb0T5RGoyMh1TzpNN9Xp8TEddonzF5QyK3lW-_GE5L6H8hx9FzZNBGYdqAq5lXY64A-e0LbA04iblTGdcIrkdeNfzBhUoZ9onFFE8G-Tt2D6ga24Q-t2wJIYDGpx00adK_HqCNKFclEWQQPy2mF2Ve0INsx7-lN4KyN1d_anf_ggHETTaPWPULQEG_W89qkELtuN3fVGc0R-ekt9JONOK4nSN-n47Y0xEnt2zLmqYGyj3absBl3xvLhwLMdxqCneT5kW4QoUjTc0ASRSnztAKzd7nTRJJNn-GqcwupWkoN8h1sKyCZbmdAvId9NtVuNzNmCr4l-49OYJu_87li8_Qej5wIq49Sugbk5TV0mUowHOXhUokqSfkBw5eh4NWFyryE466orNqekkWWFDMzdP2Vb2ZlimuWeWcvol3pFg3H9I5aX0csmC_yYgiykfCfUOGECczhM&sig=Cg0ArKJSzP7cna3BFUQe&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU4tEZeNzDzc2igp-6O9cx7zGGuLFJVGP6VtAD9_HhPyPS9kIeTGagOKTEe7LSA7So1paq0sKTzATahhLRbS1ucKZGI4BnTft_m3O_gyROvhbZMqvKf2tdUPZOzIwavqu5yvJjxgO1HkNlW1hG0I_jscDpCiP1LsDULVNK8TF9SgOjvymaOWZG_nrN_xaNtVuUKA55TqQcMz-DdGLjJuMPBKr6AEkfH_tQZUDdFt7qLCbBYVCAU8dv2g-5cE-vflYG1fl30z7nsral6dUsHohOKLQ5loGBYG2jFhfHsG0r2Xa6DPAQdievof4QvAkEXUS6XHPWQMwdb-Qc65OAV5-bRK2Fd2Q5fys59ELxJDPm-kcJTzTbhWX-BZEU-LQo317Tmo1JQN-Df6cE29XFc02va364zb0ryZpJNoELR4dIZ1TFYJAqsAuw42Od9qdlK9VMgeTk-oq5zXMyV5SCSjDWReRqGMyKDGXP_hUv10jIg0AcprnRTR1wkP3EL0IA3RMdNTAu7as4IpACJ771IeS1OTTtIQF2JTF_uijyhU6wFsZERwSOSG5CYargumkfueoKTF3koppjs6AQgbR4uO3tKLCFY_gNZalwQiuw4zNikpTVfsZUHSWN2O1fhDZXL-k_6QepxU2ZxIVe6v7lhFOZDpfHh3FutV_aeCsgQ6_kqTE9rTMeJM7XbvcwCE0XHx6QN7wC8Pr6-H6EmBIB9GSdQTA6jotatWOADurSNiRBEbtGn4_nxa0tl2yc4xXoiQVB7tR-jRxCrCaMQKEvpWWethiGCOJuEVAavI1ZbGQiOixMmDlCjXnQd2GZNPUYBPWNZl1XnC2bVmNMa3f8hT5A-t_JTCNE09eqdJBy30c9ejlFOZbrl6XW0j9O-WfoRTof73jrwHUnKoazIIyQUw1DXuNKaLmx543wcvfmlzI5NkM4zCsHBo35XaZx_fh73qdmZc-BJJDd752oITDyTEf0eeNSJnAqJZiZd7www0QgEd-hDRUiTSitv7kU0uGmcmpVcbp2Cs00cF9W8XAdjZh8UJ6tk95UlJpgNZLwcrU-Iv63m_lujoIBqN2hsP6PMyrAYGcggvYxLge4jmhEUVDgRmCejPty04GT7gj42Jed6oqcsdtt1Gg0mQyptDFqPOvxR-56svlvhpXZ7MfA7vl4SzcDZ4Canj1FHq2bjL0CmuCArf2sZYrnsDu0ZEfjMfhlOjp0uG03_3ihaL_KCu3t8Jj83nPCj-FRPXKlahM8AY0jTiArVyFlUQbj3s-ixOrQ3xCcpB13Axht_e_eiZmv1xKgEj44uCSuWPAl467xl65sbT4stkx5xaN-Q_bPwhaq8zL3v-og18RCMpO0K5n8riJwCSNxr06dTtclQtn6yWeTRXr9oNd0Gr2UNFknE3jRvlomy9smKVG9Ewf83L7tBlVXixGNb1BlSLXQibuO6fQSF3KBGfHQYjAUWBLjZP2mBf4ETByqaZIdWxj6y-nRPU5LpjqgbUE2DqyFykkxVrVXBkkg1rAh6OKyiVCe-97jbxAUJdLiYG66q4DWqI_nzogQ6FOCs5y-i_H7646SLOa8LikfK31H4TRWPTxqrQvhFLVjDy1qyKQpL_3pydILtGHy-kmYzkW4Tx0cEF9HB15sg52uyyCTUibSzdDfJD-tZuo4HMKEh2bjR9rQ1Qj9i8ZUd3LT6XoMZl1uXqWgUBE7elrA5hSTGVXcsYbLAw0ChjpRuc0rcAtDT2aHpF_6uk1Bvz-t2AmxqtgWtsoBsWnYKgZSUPeIVVNGOpjAKXUnUpyPg7uCH7ytY_OU032WPwphJV5aNp3KotFEW02M60gKVr4OIuDfJ_wA9x5EH7pHXGXw16jHud_hQd7KPn-CBa6ggzVceNSM7lLe3jmujN7-pgwHONQAGNEeL7e8TizIpqCTyKAmbo-Wa0Ll8WbAkTu72y2yJdldUABP_NxMA3S65qt2qm6ZPaBayuLTPkZHtOmWyxEBJnRw1UY5mkDjHgTDc_T83OPIJvJGeoY3MrCloz9I_3I63ccQjH_zsWhE5VPPnNqjSGUabWG7kJIdhetjYDbjGz0ElSDAbPDntsRVN3PP9thFgJLOmFeqc3JFgoNijFfBVMLERlO2K0XOfZe5Qv0Un-YL5JD_879n9wn0gOftKTLfXBuretFHAfQS7I_CNcVYbS4SlVjUVFMcxFUJbd1ImJvtoLef5oo1xCTZW7d5UDPmqr8awfGrlHOOXtgNdzNoZU2Qq1Xpn2teelzdy2r5wxL3EVc4XiYtwIfH_B9oLs85yqh-a6MEz6jm4d1qAeZeEcEA-lfQA6hEmnqi2SLEklhsyxqyWL0zso0PZ2e04MxuqOM-miYqMcBpjMK4939RwrnE)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRWso2XxxmV8oB5P2-pbtALld2fiVD4lviEGCA6itOgRFu2gUeNk8ExOkzGzDsTvvPo_k7NKnRZUngEFGbtY-auMzv7Qg)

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
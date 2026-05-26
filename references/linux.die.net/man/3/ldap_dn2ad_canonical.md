---
title: ldap_dn2ad_canonical(3) - Linux man page
source: "https://linux.die.net/man/3/ldap_dn2ad_canonical"
---

# ldap_dn2ad_canonical(3) - Linux man page

## Name

ldap_get_dn, ldap_explode_dn, ldap_explode_rdn, ldap_dn2ufn - LDAP DN handling routines

## Library

OpenLDAP LDAP (libldap, -lldap)

## Synopsis

```
#include <ldap.h>

char *ldap_get_dn( LDAP *ld, LDAPMessage *entry )

int ldap_str2dn( const char *str, LDAPDN *dn, unsigned flags )

int ldap_dn2str( LDAPDN *dn, char **str, unsigned flags )

char **ldap_explode_dn( const char *dn, int notypes )

char **ldap_explode_rdn( const char *rdn, int notypes )

char *ldap_dn2ufn( const char * dn )

char *ldap_dn2dcedn( const char * dn )

char *ldap_dcedn2dn( const char * dn )

char *ldap_dn2ad_canonical( const char * dn )
```

## Description

These routines allow LDAP entry names (Distinguished Names, or DNs) to be obtained, parsed, converted to a user-friendly form, and tested. A DN has the form described in RFC 4414 "Lightweight Directory Access Protocol (LDAP): String Representation of Distinguished Names".

The **ldap_get_dn()** routine takes an *entry* as returned by **[ldap_first_entry](https://linux.die.net/man/3/ldap_first_entry)** (3) or **[ldap_next_entry](https://linux.die.net/man/3/ldap_next_entry)** (3) and returns a copy of the entry's DN. Space for the DN will be obtained dynamically and should be freed by the caller using **[ldap_memfree](https://linux.die.net/man/3/ldap_memfree)** (3).

**ldap_str2dn()** parses a string representation of a distinguished name contained in **str** into its components, which are stored in **dn** as **ldap_ava** structures, arranged in **LDAPAVA, LDAPRDN,** and **LDAPDN** terms, defined as:

```
typedef struct ldap_ava {
    char *la_attr;
    struct berval *la_value;
    unsigned la_flags;
} LDAPAVA;

typedef LDAPAVA** LDAPRDN;
typedef LDAPRDN* LDAPDN;
```

The attribute types and the attribute values are not normalized. The **la_flags** can be either **LDAP_AVA_STRING** or **LDAP_AVA_BINARY,** the latter meaning that the value is BER/DER encoded and thus must be represented as, quoting from RFC 4514, " ... an octothorpe character ('#' ASCII 35) followed by the hexadecimal representation of each of the bytes of the BER encoding of the X.500 AttributeValue." The **flags** parameter to **ldap_str2dn()** can be

```
LDAP_DN_FORMAT_LDAPV3
```

: 
  LDAP_DN_FORMAT_LDAPV2
  
  LDAP_DN_FORMAT_DCE

which defines what DN syntax is expected (according to RFC 4514, RFC 1779 and DCE, respectively). The format can be *OR* ed to the flags

```
LDAP_DN_P_NO_SPACES
```
: 
  LDAP_DN_P_NO_SPACE_AFTER_RDN
  
  ...
  
  LDAP_DN_PEDANTIC

The latter is a shortcut for all the previous limitations.

**LDAP_DN_P_NO_SPACES** does not allow extra spaces in the dn; the default is to silently eliminate spaces around AVA separators ('='), RDN component separators ('+' for LDAPv3/LDAPv2 or ',' for DCE) and RDN separators (',' LDAPv3/LDAPv2 or '/' for DCE).

**LDAP_DN_P_NO_SPACE_AFTER_RDN** does not allow a single space after RDN separators.

**ldap_dn2str()** performs the inverse operation, yielding in **str** a string representation of **dn.** It allows the same values for **flags** as **ldap_str2dn(),** plus

```
LDAP_DN_FORMAT_UFN
```
: LDAP_DN_FORMAT_AD_CANONICAL

for user-friendly naming (RFC 1781) and AD canonical.

The following routines are viewed as deprecated in favor of **ldap_str2dn()** and **ldap_dn2str().** They are provided to support legacy applications.

The **ldap_explode_dn()** routine takes a DN as returned by **ldap_get_dn()** and breaks it up into its component parts. Each part is known as a Relative Distinguished Name, or RDN. **ldap_explode_dn()** returns a NULL-terminated array, each component of which contains an RDN from the DN. The *notypes* parameter is used to request that only the RDN values be returned, not their types. For example, the DN "cn=Bob, c=US" would return as either { "cn=Bob", "c=US", NULL } or { "Bob", "US", NULL }, depending on whether notypes was 0 or 1, respectively. Assertion values in RDN strings may included escaped characters. The result can be freed by calling **[ldap_value_free](https://linux.die.net/man/3/ldap_value_free)** (3).

Similarly, the **ldap_explode_rdn()** routine takes an RDN as returned by **ldap_explode_dn(dn,0)** and breaks it up into its "type=value" component parts (or just "value", if the *notypes* parameter is set). Note the value is not unescaped. The result can be freed by calling **[ldap_value_free](https://linux.die.net/man/3/ldap_value_free)** (3).

**ldap_dn2ufn()** is used to turn a DN as returned by **ldap_get_dn** (3) into a more user-friendly form, stripping off all type names. See "Using the Directory to Achieve User Friendly Naming" (RFC 1781) for more details on the UFN format. Due to the ambiguous nature of the format, it is generally only used for display purposes. The space for the UFN returned is obtained dynamically and the user is responsible for freeing it via a call to **[ldap_memfree](https://linux.die.net/man/3/ldap_memfree)** (3).

**ldap_dn2dcedn()** is used to turn a DN as returned by **ldap_get_dn** (3) into a DCE-style DN, e.g. a string with most-significant to least significant rdns separated by slashes ('/'); rdn components are separated by commas (','). Only printable chars (e.g. LDAPv2 printable string) are allowed, at least in this implementation. **ldap_dcedn2dn()** performs the opposite operation. **ldap_dn2ad_canonical()** turns a DN into a AD canonical name, which is basically a DCE dn with attribute types omitted. The trailing domain, if present, is turned in a DNS-like domain. The space for the returned value is obtained dynamically and the user is responsible for freeing it via a call to **[ldap_memfree](https://linux.die.net/man/3/ldap_memfree)** (3).

## Errors

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWuAeuVKBWMpOueH-5ICiSK-isGrtETMXG-dcgwe6ZDIHhS1Dm0_XYvVLMwLwlbBzJjR4i216Lu4wJR4jQZKKoi5feR32LczD7Mofwr0M8dSMfs83S8cjzDzaEeZ8rZq6qiLdcb4ZiGASPSUDmCTZrTqRY8Mmwv_hi9IqexK5cf3c6PiuyeoA2dRRzxDbEp7jgFXY5N7xPfDodA5vUB9AKhI-63_1pchFba7PB13pzSvGni4I-hIkJSbMwRz9-TiyHfIKi12shQJvZ8B_QdvaXWL-UxdV7p1ewQ0PXysYIN8gnifFrdpVQNzU7aeFmdkQvvyV6oFqF_1rmC5UcpfG1PT4xaVdMmLGpkY24vc_-REWXhqEoildbKIBoCAsabpRrxJcDgmZudKvyZIloyKJIT7nzVV3nFqsoP7dUUk1XbW18_FobSzJwMyWzcB7ow_kuk9prt22eCuznQlCn15XYrLD0FCRk3awSgb7O7R1SsuXPON54Bz9vpehpvVN-03wA1J60BPoXrJICdTwRnZKXNYCe9GV5rneEYuFislfcufmOcqmQqcs9k0iYIo3Q_5d6KL62W8NNkDQmcrqEKnwo13LBgUaitgi_77G4uGmDokuttTlLHs9-rbvvKgM0fq4S_du2KU2Pe4lF-5VLLeMHl1IkxDQS3MlkbQNZh5qZ49y0wnjNBTfWQXu5ocltOtESqqO7PS03-pDOceSrjHH2qrm-jGLeTjfTHacffZjDBEk7q6ztZ-l_BbMEkeSZR0ooF66nJnaCFSFghYQbRP26K7CTzF4k2u4dtzJBel5RDFJExOiubmxwippyvsfHPi1phjtUst9DNeShq2M-dEqggO82rO7j3g2DPKHF0_DXH4FNmgpubMI4nbT_Yod1hTOG8YK28fJqBkf-g-qKPGdTMhtBZiMYfKTxK9MVGc1L4V6wWKzN4ptkqRYHpbmivuxED_4e4dtlHVIEQ19XkJmRULbzE0jHPV1DHQ9UNidT-kLYomSS94nwN7a-eViUf34FMVmSX4mywo40wWVSiBtFBlllAgWp1UzhtudkwCgp-YQuW8jhYcc_eEDSDYDDSqrrR2menabVIgjWIfnTj8O_RaSbsWeTjJpc0aJ6wrwBsbvUJLMtIfORLi_yFqjWKd87E0L7EaQxW44Phvqs__FijFJuzzzDSb2epAx9DF3-kvawOz1imZqyjD3vdjss1J5iFbvL6HenfpO2b5qWbIbzO7A3tYWXvw_KjAh8yGy4tIhML-Y0ZiTt1KnDq_lzEH3zDSz946wqQYLqo_u-MrAHyGzOCxEzmeZujt61N1q9s1vYOr2OvPxmwqbbY_co2-F4qWho_0oNEOMPKE-IEoZrkyXrNM-xDFtrCcSUy3z2I8Q96BttLEhZKNdaHLKePhuTf91f62CeqdKS3DTmww-1mHjEsJbk90nFKpIf-AXz_lQAf693A6cwEjxDfnbv3aaW8WHQY0KSrlBp8ycGBxP0ZkoQqueqRuLsdOjVWJqRQQH-5S2aFvfaCGuZrPgruTMSVS0eKDX1_vq8UlnwOeL2X4xGnt5KUPkYSjk-cs_5Tjhzcx8wFec0T8li7R69_SVzh8M88akDyRFp1xPQ803LmUAnEqeHSdG1Au4O0vR67OFx_4N87yvZ48hmiN28cjsdcYBSAxOqY4mcEjn_DTVGWoIme2hhDBxMiUI3F5VM3I75NvHK0JuGdeiJD4fnfb4gi8OQXqSxT5dvZHTL0MhXbbGeN1x_N4wGJqziJJPXrwWgBWZjq9vVJH0Tj5i6zQhTWvpniCXZS0w66-_OLY2QaE4gqEjv2PadvyTo39GbQEmd9VO8T1znnBjc4WIthk3NcAKJJqS4LdDjdfljZbPZbwnI62g4RVlM9yTzVn_7BjlSQftLVPqMqD1GJHqKyvd6bGsOMuwjmo0QNruLhStHu3xxyrxirVLh0DbBUqX-SoaZS6gWs1d822TS41mKMx0HCkL7B1NrVPbzgmkARV9zhGYVq70qkPrGNSoGYIB3aYwwLp7M3wBafplNAsjrJnMtLbFEek6EmDlVQW7ltugO783VdBr_d9j5AaCTqq-y7SqLbSxAkihwMtOoie01ZCnLuKYhzrobpuJ-XVj8LWewrtL-SlHRr7D0Onh0hlAEbZKXh10tt3j0oKtMtCIfT95mXTZZ6p-a5aXtdBwZIjzYTJf-NcfvGScFliJTIxG1Q68SdEhMT9RUTuWuKDiRhOca-4Ap0-VQ6XHZci2FLo4hAmQE2lE0gxGIe0O4StDyorHPmao_P8aEuIl6QFCgs4ctf73QDRL4BDG0TkB3jyrZTQIoCVCqoS1SBB-awom_-Wmlh9AH11Hm8CJw1k6S2UpwuBPG9bfamLL01KWxROehbXFcq_qvQC0jQWejdRITCP8b1-2BdAsh2KlnAB_MThQjDqrBh4cPXOUzfKTdRPNG39esODD2zaOeegZp56rIbIMPOpbPhR5sYEePXwwfYskd_3PpuA4DP6bG1X2w&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSJxf77G7t9rjihDhQyUs1yhLRyZ50NMRkcEwntkLiv6Grs50yLwBRVsCeZysz9Ir9PzwFmNOKw5u6PM_K81icQLBk1CA)

If an error occurs in **ldap_get_dn()** , NULL is returned and the **ld_errno** field in the *ld* parameter is set to indicate the error. See **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3) for a description of possible error codes. **ldap_explode_dn()** , **ldap_explode_rdn()** , **ldap_dn2ufn(), ldap_dn2dcedn(), ldap_dcedn2dn(),** and **ldap_dn2ad_canonical()** will return NULL with **[errno](https://linux.die.net/man/3/errno)** (3) set appropriately in case of trouble.

## Notes

These routines dynamically allocate memory that the caller must free.

## See Also

**[ldap](https://linux.die.net/man/3/ldap)** (3), **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3), **[ldap_first_entry](https://linux.die.net/man/3/ldap_first_entry)** (3), **[ldap_memfree](https://linux.die.net/man/3/ldap_memfree)** (3), **[ldap_value_free](https://linux.die.net/man/3/ldap_value_free)** (3)

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.
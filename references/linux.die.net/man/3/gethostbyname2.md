---
title: "gethostbyname2(3): network host entry - Linux man page"
source: "https://linux.die.net/man/3/gethostbyname2"
---

# gethostbyname2(3) - Linux man page

## Name

gethostbyname, gethostbyaddr, sethostent, gethostent, endhostent, h_errno, herror, hstrerror, gethostbyaddr_r, gethostbyname2, gethostbyname2_r, gethostbyname_r, gethostent_r - get network host entry

## Synopsis

```
#include <netdb.h>
extern int h_errno;

struct hostent *gethostbyname(const char *  name  );

#include <sys/socket.h>        /* for AF_INET */
 struct hostent *gethostbyaddr(const void *  addr  ,
                              socklen_t   len  , int   type  );

void sethostent(int   stayopen  );

void endhostent(void);

void herror(const char *  s  );

const char *hstrerror(int   err  );

 /* System V/POSIX extension */
 struct hostent *gethostent(void);

 /* GNU extensions */
 struct hostent *gethostbyname2(const char *  name  , int   af  );

int gethostent_r(
        struct hostent *  ret  , char *  buf  , size_t   buflen  ,
        struct hostent **  result  , int *  h_errnop  );

int gethostbyaddr_r(const void *  addr  , socklen_t   len  , int   type  ,
        struct hostent *  ret  , char *  buf  , size_t   buflen  ,
        struct hostent **  result  , int *  h_errnop  );

int gethostbyname_r(const char *  name  ,
        struct hostent *  ret  , char *  buf  , size_t   buflen  ,
        struct hostent **  result  , int *  h_errnop  );

int gethostbyname2_r(const char *  name  , int   af,
          struct hostent *  ret  , char *  buf  , size_t   buflen  ,
        struct hostent **  result  , int *  h_errnop  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**gethostbyname2** (), **gethostent_r** (), **gethostbyaddr_r** (), **gethostbyname_r** (), **gethostbyname2_r** ():
: _BSD_SOURCE || _SVID_SOURCE

**herror** (), **hstrerror** ():
: Since glibc 2.8:
: _BSD_SOURCE || _SVID_SOURCE || _GNU_SOURCE
: Before glibc 2.8:
: none

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=880d493dada158e3c5d06b54853e4bd2&acid=30919&data=hQ5qAdizUmC-txPInCj3OFSEqahyi-zqXSU3pn1kr9jHqOeDtnshHHdbAzwP0mC3r6kXQwPRQuPr2oVWGrBXTmRK3k0OIIMjKX-Y6zB8Rj8B6ZbHm0GgCw79D33OjwKT7b4yht16yJe__VmdJce8Fl0SP9JigAn4RwXLUOrVywIWQDg83JK25oSmLZFuVvkjWzpCukGKpOBRBT0zxnRVzSYvfTEFG-LE8R_PD477lVUHXxgtnn-k3VAdFaJunjFUIStBh8jhNNb6c1HzCHooSXoRHeBtyPgfBV1YaX71TtVr7QZxH3Ych_ELtMHP2Dxg94BpLzevfWE0wAi5AwIsaLsAvtge3u80hBHce8jOBgqPqSF-ExtfO3Kc17ELk7Dgfr-rzih2l6_qQmWao2xKdeH0LmIc0rx1ZxPo9X4QuVzG31BKaxo9OA4TYpTWgqDQlS5rxw0p7JQIVMEcQEFrjaxpE32XYvBaQ0F69mgGtvmojOOyDvRCcZxDaAZwMl6krqHfsoyQOb6TxDr_yX_niN3u8vZm2BrEqf_iUmMEtAjm1J0KqvkESEfUtjn2f_yvV_CJaNVWHFOwEp83ApGxtn4gjt8FTTfuQcqsUFZIUPASATVpoihc5XmkN3K8cKx2WRPbCREPLsa0Uwc3r2b1j6Po53ArraRM5CX0ZozgkPo3G_N0flanTtibRgDoRSnce_ZflQXagAyvqbu2mNX3gxpU2wpavX33PPJ1D3Bj59mnv2rgXwOaKNhNDSOCLp4aBDRZWx0abgyhDhXYP2WLHe4NDAHIyUGDpbNq3Bkx2f_rb7I5ZFbv9NnSQFPymphl1ljnP40EULP5ChJr6Wf_0Z739O2kh5_DXpuycajv6LIlbQZBoYXtxjZ7Vws_z0qdRwsh80Yw0rCTnVFk_HlMTXwal04HO6o-8HcfWJWD_wZqiK96hZtsAbth3Xl2QuOvseMrvCtTEFRz6v4gUuSDRLbj54yiDaDW1L_Td4WtW88odCCQ5BkTr0-Z4yreL570IDH4X_4aJzvKjd9x10ezaxf57MGgrLr_jLwXafYyYAGLov-ByyKtQeZouJftCeO5596k_wi-alfPdc-QOzj1Y058NJgnrIBEnZ1W_dc-HY_5AbrI_5dGcfk0e4ZH6rMN-6C0wNjqNm3jbtQeheQOckZr2kxR23qePA9XhnBFs6GASlXXo3ChifdIr16RIgS8qGd3nRKhKOLU9OhDYX_aFfCoOKqsVOxXOtTMrqEzhzCs8yN5YTZVA7YJ2IpgujsB3a43i9Ho4n_OqY5GysWOKJovWI9viSMjcnq4uzi8eBFl2REkNp8bTRTK5Em-eorQmVYn3zCev-8LdM-soPm9cnWWRgGXuVhmEwpJFpYtz-lN1YJGtR0vAp95Ct_oif8-L7Z3WmSzBLJZB1Vgev5qR6DGdxXpxf6pTiLnZxkLbdq17syNx7GjwrBsWglnnAs8oqiPQ7EPuf6FDcjokKqcf6FQnSeroaxvjqK3TB8K2tGXAgK44ceJffV0Gx2zIm3-XloaOr-mGFUMu94ylN1AJUNnOO8mkTy9g8NT-7Rie7ny0lLjzNaVIkTbY8Yult7-Snb2R1L6jdeZyNX_U2-8tqbdQNGEPZtKgTyHeM_GSQ0JuD-1gPSZzoZsocC0G-dATLiuiDeTpJhPfa-l2_j0Dmy0y0-TC_NRscXQQubbs8mul6OLI-hkL6eWvlBJ4fDeUggBQMppbjWK2yt3FwbYissXppSaqpA2H0cYKwM4yZw5IhtpsIkdc0AajN59wO4xEXmZaRXoWUIanVK4RWzXZ0dLLHEyL3xCvOVxjDJoKOubHBZhrCAGWqBkxye_b1ioX4KZM_KK2SQ5h90mYkgDzvXP-VRfqIT7AJZlcOIT6VyUzo34Qd33CNpTz-VYFJk9yxz_Yn2AdKqbGjKy2awGKMaJQenIhW5hL5jTc_kJp_RYronBJWOUWaY6UHpEjy4R5X2QTVZZ7Ec7dShu_msZLucqWWBIrJy9f-awVm9lF0iOCyBPw9cYqwamVHs7JRM3R8teSGV_S1T92iHIqK8FoCd_Qaf31Egaangl1P4Z25lDM3Wgdj2NT26dLftMKL8YbAKmlnCzUImX0aqKOcHNomEzWo7pYFNkz_rCQgl819Nnh7HrtOmBUSFjyXA-kU5R1YbN5akXForY6KiHgWQQYFL5K2FrjHmYldueY_1ZbSvjdY41lkHZt0gnzG4Xv7RtO_t2PLXRC5Zg7ThFKmH5_w&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016924&tid=82&gprice=UoxnnvRYdwfZuzMYePbRZUkI4gRMwcu3RH2TVmrLplE&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCOZdPInwCauzlBsfekPIPmqua6AultoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSKAk_Qbwc0me39JMxxakTjT3H2451tcsdfTtwK_Vi8RqCXX1-WGuHcWg4w5aSPQg4wr2spxV6Cm1WCv8w3F1HLUh2ofuRBrnT6s_y-buSfuez46wOpxT5LJ5O4jkHfJpV4MYHUJJ5TTmiRUrEwk-7ih2JZWU2T3cdajNSocHL9IZjR-75ZGvWL04mvG_7CoX9v1f9NQ1VG8MX87M647jTmUzTGiJ7yu7gyT9YgMgQAJRjS88jVejnAceeHYWAi7f5L-AqYkHTKyv2sY7zOR1uQguvj0hsCxOI4cgpNo5g8BqwA_jvrZB9TlVLbHyDm0nsD8N1v_UXLC8m3EGbRpynDchtTgLJ4BnFPz61XgAac6Z_i3MeigzSgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOliE4f3UxrKUA_oLAggBgAwBqg0CVVPqDRMIuof-1MaylAMVRy9ECB2alQa9iA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwkcL90kBgDJQBIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_2_Hb9_pw3zFmLeRResd2oN3Lzv_A%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=880d493dada158e3c5d06b54853e4bd2&acid=30919&data=rnZrYs68GhbAA7w_nausslOshMqUHSAqRwUkxRqK33RrZ-rSq1M3c6IgS3lAZ_iauwOPCJdVyr-64G09EUD3gED9q8fud-rLoS5ctwz2gwqD3t2xFHxWQssCc4V9U9slzvsiFWTagd37iEOWTO2z4VHFz2ZqI9dtsDcM34qkECDQ3bd3LS4jxHuS4-olL7JZZjrFVNXK00u0q-YdXKOyWoo_C-Bzea6zAalkmPmv7QZdSmmEq17G0ZYWfbEHyBkoQ8jyYpl--ZWc2CW0DeMz6X4Z6bwdBQlzXW4ZSOjei4FCA9wkMAT13Z5Q9Y_Io9vbChiTfuksKPe9vCzn49YY1bcPIi0CbyzQb7Ia16sTz7M5q2tMNIg35La8zT927wnTdNvRHxgmkVxsB690tEfFzt8KAABzkqrWjdGSbeV1QthbRzMW7w5X2U3HETiRAcqBCfIZ4Vm4j1uHi0eGB3xJfmHWBCQCLiOv4WVhhmzZy_7jXz2Bp9cjjQiKEJ0aSAnUA7nb6P12W4abekVfSKWWFuK6-pKD6ADMiwiyo5rwJbyJZGuSQuhFLbz_Qft7kydIn7ED9pH55x7unlN7J83VlRzmKn3l34m4rp9tG8t3ljTajeiXh-9oQsLyos8OcmUe8WPLjx9v5Ld8D2uja9Z3mu8anezMZWF5rGeBLpPOeb2Qg0pT9cBsMCzRMDN1zSGZp7aUmr76OSbj3H3DZRUwABAdUn2WjvLF5dr6UerkQrYnQx5R_pPexPL7DCn3WOOCpvb628Sjcgfyuz-Lqhk96snDX0MEl-4f0ZraxY6OXJ-RWtJGxIlynVBx7fcmOHo5ywTh6eISmFfZ222U2gkNBErKDhTdY2N3BSpRaC6gpnw74Yqu-gcTzSJsWeGtG4aNRRi0Lwx2I40oCbg9B1skNcQI1gfJkqhbAXiUenbobrV6HKpufLY5jMhWFGvL1umVwUpIw23R-EmhO5PQuG7B2svrtuSYNTv7ZY1iu-akiMdsM1LyUfLBsCsVVbe7dPbubCnIpHrvCRS11YDWqBQx3TLTIDq0Fo4QtHiTF3ZjmetHPY6Ft7QtflCsUns4rBpJoP4BbA7lMT8z93ihoBDTy3lAG-VjkMcolB1vF5MIIr1XVv7FAO77Bpvs_g0DMwNOo7VuetPMHgNO_XxoBiuLiygjYL66N4IZQ4KgBLnDX38Frxh6OfoJj97Ket7l-p7fKnzUX5M6TBRoO9mp4bIm-Jpc_-iz5wScozj5GhVCK4S-K_OneewlzZ0npXQyWwVxvhD_epE22CeJluHlpMLtzWuieBIZZJxlU-_hXLKPLb6Vxku7zpk_DiCc6aRXh4iE7-p9ZSCV11B9oPQOg4U9Lbh_HEKprqE6ilugOt_vGwdMVqKeIYLQ2IqAZKrYwCqms1uRem7BDz3cRZ3X9P1WTakWyfixScKt6E-Jlt-42IAg594Tzfr1uGYTX0sCgz7Q4C1hPdGgI3hBAVd5PxuWl2RmIheOKWDDBMz55gGPbC_Ae4ylV07Vs4J_BwGmNjTpcJkyty0lwNu-jax605oPmAcGBEf6984Hl0nooy-Debn2JoBlO7TfmPw2pmUwmS9-mc7RSgznelbzlJzZ-Nnu1gQSazVXxXt2d0BKr2f6khpB32PROqme2ifheoqb-a34eabaHawZJL_JzrewyAY60LzFIfcBkcZ8HBvCUeARx2FkMxqnVSote5E9aeeiDttODGgpY6cP4P8M2y7uH_rJqw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016924&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaROb8m7Rt8lSk1T8P-fyfPplTJgPuQaH__4T38Zx5f_7D9yFv2BaeueQT445CzpUO5tvkEfILqaCSvVFfowFOrOY_Xy7w)

The **gethostbyname*** () and **gethostbyaddr*** () functions are obsolete. Applications should use **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) and **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3) instead.

The **gethostbyname** () function returns a structure of type *hostent* for the given host *name* . Here *name* is either a hostname, or an IPv4 address in standard dot notation (as for **[inet_addr](https://linux.die.net/man/3/inet_addr)** (3)), or an IPv6 address in colon (and possibly dot) notation. (See RFC 1884 for the description of IPv6 addresses.) If *name* is an IPv4 or IPv6 address, no lookup is performed and **gethostbyname** () simply copies *name* into the *h_name* field and its *struct in_addr* equivalent into the *h_addr_list[0]* field of the returned *hostent* structure. If *name* doesn't end in a dot and the environment variable **HOSTALIASES** is set, the alias file pointed to by **HOSTALIASES** will first be searched for *name* (see **[hostname](https://linux.die.net/man/7/hostname)** (7) for the file format). The current domain and its parents are searched unless *name* ends in a dot.

The **gethostbyaddr** () function returns a structure of type *hostent* for the given host address *addr* of length *len* and address type *type* . Valid address types are **AF_INET** and **AF_INET6** . The host address argument is a pointer to a struct of a type depending on the address type, for example a *struct in_addr ** (probably obtained via a call to **[inet_addr](https://linux.die.net/man/3/inet_addr)** (3)) for address type **AF_INET** .

The **sethostent** () function specifies, if *stayopen* is true (1), that a connected TCP socket should be used for the name server queries and that the connection should remain open during successive queries. Otherwise, name server queries will use UDP datagrams.

The **endhostent** () function ends the use of a TCP connection for name server queries.

The (obsolete) **herror** () function prints the error message associated with the current value of *h_errno* on *stderr* .

The (obsolete) **hstrerror** () function takes an error number (typically *h_errno* ) and returns the corresponding message string.

The domain name queries carried out by **gethostbyname** () and **gethostbyaddr** () use a combination of any or all of the name server **[named](https://linux.die.net/man/8/named)** (8), a broken out line from */etc/hosts* , and the Network Information Service (NIS or YP), depending upon the contents of the *order* line in */etc/host.conf* . The default action is to query **[named](https://linux.die.net/man/8/named)** (8), followed by */etc/hosts* .

The *hostent* structure is defined in *<[netdb.h](https://linux.die.net/include/netdb.h)>* as follows:

: 
  ```
  struct hostent {
      char  *h_name;            /* official name of host */
      char **h_aliases;         /* alias list */
      int    h_addrtype;        /* host address type */
      int    h_length;          /* length of address */
      char **h_addr_list;       /* list of addresses */
  }
  #define h_addr h_addr_list[0] /* for backward compatibility */
  ```

The members of the *hostent* structure are:
*h_name*

The official name of the host.
*h_aliases*
: An array of alternative names for the host, terminated by a NULL pointer.

*h_addrtype*
: The type of address; always **AF_INET** or **AF_INET6** at present.

*h_length*
: The length of the address in bytes.

*h_addr_list*
: An array of pointers to network addresses for the host (in network byte order), terminated by a NULL pointer.

*h_addr*

The first address in *h_addr_list* for backward
compatibility.

## Return Value

The **gethostbyname** () and **gethostbyaddr** () functions return the *hostent* structure or a NULL pointer if an error occurs. On error, the *h_errno* variable holds an error number. When non-NULL, the return value may point at static data, see the notes below.

## Errors

The variable *h_errno* can have the following values:

**HOST_NOT_FOUND**
: The specified host is unknown.

**NO_ADDRESS** or **NO_DATA**
: The requested name is valid but does not have an IP address.

**NO_RECOVERY**
: A nonrecoverable name server error occurred.

**TRY_AGAIN**
: A temporary error occurred on an authoritative name server. Try again later.

## Files

*/etc/host.conf*

: resolver configuration file

*/etc/hosts*
: host database file

*/etc/nsswitch.conf*
: name service switch configuration

## Conforming To

POSIX.1-2001 specifies **gethostbyname** (), **gethostbyaddr** (), **sethostent** (), **endhostent** (), **gethostent** (), and *h_errno* ; **gethostbyname** (), **gethostbyaddr** (), and *h_errno* are marked obsolescent in that standard. POSIX.1-2008 removes the specifications of **gethostbyname** (), **gethostbyaddr** (), and *h_errno* , recommending the use of **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3) and **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3) instead.

## Notes

The functions **gethostbyname** () and **gethostbyaddr** () may return pointers to static data, which may be overwritten by later calls. Copying the *struct hostent* does not suffice, since it contains pointers; a deep copy is required.

In the original BSD implementation the *len* argument of **gethostbyname** () was an *int* . The SUSv2 standard is buggy and declares the *len* argument of **gethostbyaddr** () to be of type *size_t* . (That is wrong, because it has to be *int* , and *size_t* is not. POSIX.1-2001 makes it *socklen_t* , which is OK.) See also **[accept](https://linux.die.net/man/2/accept)** (2).

The BSD prototype for **gethostbyaddr** () uses *const char ** for the first argument.

**System V/POSIX extension**

POSIX requires the **gethostent** () call, that should return the next entry in the host data base. When using DNS/BIND this does not make much sense, but it may be reasonable if the host data base is a file that can be read line by line. On many systems a routine of this name reads from the file */etc/hosts* . It may be available only when the library was built without DNS support. The glibc version will ignore ipv6 entries. This function is not reentrant, and glibc adds a reentrant version **gethostent_r** ().

**GNU extensions**

Glibc2 also has a **gethostbyname2** () that works like **gethostbyname** (), but permits to specify the address family to which the address must belong.

Glibc2 also has reentrant versions **gethostent_r** (), **gethostbyaddr_r** (), **gethostbyname_r** () and **gethostbyname2_r** (). The caller supplies a *hostent* structure *ret* which will be filled in on success, and a temporary work buffer *buf* of size *buflen* . After the call, *result* will point to the result on success. In case of an error or if no entry is found *result* will be NULL. The functions return 0 on success and a nonzero error number on failure. In addition to the errors returned by the nonreentrant versions of these functions, if *buf* is too small, the functions will return **ERANGE** , and the call should be retried with a larger buffer. The global variable *h_errno* is not modified, but the address of a variable in which to store error numbers is passed in *h_errnop* .

## Bugs

**gethostbyname** () does not recognize components of a dotted IPv4 address string that are expressed in hexadecimal.

## See Also

**[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3), **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3), **[inet](https://linux.die.net/man/3/inet)** (3), **[inet_ntop](https://linux.die.net/man/3/inet_ntop)** (3), **[inet_pton](https://linux.die.net/man/3/inet_pton)** (3), **[resolver](https://linux.die.net/man/3/resolver)** (3), **[hosts](https://linux.die.net/man/5/hosts)** (5), **[nsswitch.conf](https://linux.die.net/man/5/nsswitch.conf)** (5), **[hostname](https://linux.die.net/man/7/hostname)** (7), **[named](https://linux.die.net/man/8/named)** (8)

## Referenced By

**[getent](https://linux.die.net/man/1/getent)** (1), **[val_gethostbyname](https://linux.die.net/man/3/val_gethostbyname)** (3)
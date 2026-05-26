---
title: "gethostbyname(3): network host entry - Linux man page"
source: "https://linux.die.net/man/3/gethostbyname"
---

# gethostbyname(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Finally, the new Star Trek game of 2026 is FREE!](https://imagesnep.admaster.cc/ML/d6654b830c99504c19b33adc4ddbe025__scv1__622x368.webp)### Finally, the new Star Trek game of 2026 is FREE!Star Trek Fleet Command](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=a9c0dc5ff777a69d931dd01f16200d03&acid=30919&data=O-_PfO-epyPE_-3B3PVbEeezB5TKU9hTYZAfgCHvU0kayLZ9g5N-h9mC4yf8u9iAgASuBx36iWZTRz1IVdXisn3RTCy7ppsGLZHIihjPIBMQ9GaDGlJcpQ_s_Y0iXzPGk3RIpW563m0vW3XDAY2_Q5dpSHo3bjXCkBi-Hh4Px34l-kBUFL082KLjR4SQvrX1n8Jn42qse4mlwU5l26FgR4XPc_BNfvDAQusCfUANNC3kNimY393IBQpI1lw3DXIPsGR7g69pvepXZUuOAzqYV4eWf-tT11046pT69jUr_PNc2mYOcEPtg0zuvP0RFQq_Grk87qCAtb43itEyViCdViW7BKTtS9HxaCp9salDAK1lNhvgswsnBV8PXexp7KL_uxhgC5ZQ5Omy2G2WqVjQBsXdRQDfp0mqMmOl8YOt8k1aG2a2WQCQrt8_wWweSwLKjqGpcy99kq3Mmdln0uTs4EiGHVQP1dyesQPdbeBFpj9cIvmE2VhZukZmFD_tIfypokciyfOlZF0uLx555mW1nvklQb6PuChAq5fb7Pwbqp6Y5CSHCW4L0VtB-SlYgaovaYd8IyQDqk8d9D6QrC632BRhoq6Okyg1UqwbHZyNfY_p51CpKHpGJBNr7f1AK0wBUJsvnOE6jdAugRj6EflvmB5Zvrr4TbeXnRfH2ockRClOzWzK4lYG2T7z9dN0Em0i6vClVq6vMXKe6TbDXnNkNcBQurwKYLjHIDum4T5pJ4NENqz2fcr7OuYKxc0tyyrlYjyTpANkC3xpngsQaNpHoUUY2gaxZxVlVDre-04Nba8el1ADuHLgLe2YDWrfhTbQAbXG-S3F8h9mTK3lWBXjmx2BOpY6uqGiL-3kXPq-_imIiG24A_3XWeBLL0Y7byLtTbMmmTBfzJ8sZlPg4PjKe3ltmuYlPTDtWkOpuR1E81v3YRxihM975JYV2TUqrZ7eOVZGaSaUBOvElG1jhZN_1QBX9OmxpRUpFnGPNN7gUk_bC9GZwoYgikvELHnISuG20wrU1Ue5X4qXUnRAVs2FLR0VAQHtHIci0CNP6qTGcHdZa6RKpRxiGpnrWPLpVlanTkl_5-tkWZyWf_efsohZatkYIbJ_JkaztEtnZOTMcGVomrsNLgDkpQ3id5UIlCKFsRfdfcB_w9x9fQA_ILj7rDq4T_Yby9Lso0yI-G4L6bgHdxYXKh_JjP1MPBKAx3YwKLC111_R_8RqSRo2GoLvbtkiy44QebUBf-hTeqvFD-9o5oD76loAUbAp2WjE67SipyRwXa-NG_X_itG7l_DxeVnXKU_pwt0lMQV8oBnMZXluPKBYgAfelT0f36HF8VoJc2nj8-eTOV4JQOCkvsr4CzC2HybgetaB-9LdhlfRMoa4EIugWeIhMspYEmFa-0ZnN1XqeXbfmwEM21wMJEJCmMi-78aI6edHwtnBfBEgZ3H8U0DaI5yU1yJmcnzwoBC9nTTEl2vU39zRm2-I5gF0RXwILrmuqwccmYqZiQ0CaOP8-6PuYTRi51QkAJIFmVPe6D2BKUM0hZIxdiNjMTK2xlH28zUq7tJRMz3OGymcLC21vc0bQi2P2gOz28ZB1xI17LzMpB9MhDUMit_h1qsUhi0K2l-6iDUWv34BoyoIUTqROIePz7sEIUmFnRM-rB_wNNerU7tNCovdeGvs8qxw2WINJ-Pgh8J8QkOVVHsjWZDqkYlvAHSRWjfLAsXisNluntUwCN7VSjBlyW38tlEbhstBTfuy8HQNFArftBGRUJandkBr2CjnRLlmx7peTGK2rIiymAlPQL5kXebZNdDVSrlhTJKISzEuHmgwvXQwYZqw1vMr1Am720Gy7UTeiV_4RePmoDV1Dx1jzOignEoEesLxncUu6siEdnSkRMzcu4FAvSNEIm_G1_R6kd2v7_mhZ8lPxyh0I0ZOTs4c7KJVos6toZYHzoK-c8nLlzlslfqZ3Nk7ugGAxJsR7qByX0jnEkptTs_7xdYzycLeTm0nvrZ5YqQJqM2bD95Lz3WjfsNQNDfoAGJFU-cTcqNOZMGzzuOorNZL6DN6QZ1d2Hht2KYRnsjlt1W584FvnKUqx6AG12zSf4hivrN50uOpO88aJDc4kNh1rxU94SaTkz6N_Hbac5gkLaAT27VUjqc1-wesOA2lLu82eQeEY8FlTeYKCtA57dMMdlqk6ZD5pPamsQwB1ps9W9RuZT8EfyD5ehTFB-8rRG9EArM0Q-b44pxjtfP3Ym8J3uP6wAoQZKAspQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.020756&tid=82&gprice=114G2A4qry7utKDeHVVtGtE6qFl6hfuGw53rGXSpn1c&campaignid=5091151&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCO3EcH3wCas3KN7yEkPIPgfya4QqltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTZAU_Q2CR4qZq63qf7OZf17Y7fYd5NrOeqL40iiBo6Y-QPnCes99lOcCnSwEjjViJNDt8UlqOl65FJxnDXDhmx8xMkLRrL1tbpNoushFOx4-casgnPvWtVUATHhdQfSsL1k8mUC0VSkYMxcC7augDIlZ5nhbeOriDC_6Z7T2UBnOfHT1_0BciKgaHfCLADJMrOyrgtbczzwfkIjbMK4C73VVSsbXdT4epGqLZ5XomHPhU2Tyj-e8zpmRddFOPbXjMxFOnPqU7x1zKkKXYkvktkM9nv6hamBTO_Q7qABqK6xK7gy-_XKaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WM6799PGspQD-gsCCAGADAGqDQJVU-oNEwjN3PfTxrKUAxU8AkQIHQG-JqyIDgnQFQGAFwGyFxAYDCoKMTg2Mjc3OTY0MlABqhgXCeN6FK4HQM9AEgoxODYyNzc5NjQyGAE%26num%3D1%26sig%3DAOD64_0DxBbepdslz3NGS5BsLHywoxhe5w%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=a9c0dc5ff777a69d931dd01f16200d03&acid=30919&data=Wv0d-b2E5TjDpYvvRdaeytspjrYySCeSLs2qt_hu0RRpfPMFqBEpP3eCLqcf1-NrIn1CqOWHvl24U4BgNNf2FxMIUBOzv3I1YnphCO7bjW6Wn3NTvXbUSxwtbAdb43KV_GwoRhvViJS9m_OjsmqqeEMI0aaSoZ1CWKwJoPoW5dF9_TjBap9TjmsxZiYAaTveYnRRfQ8mF8Znglj5vh0Fql6671zNkqduOBHS0-YeFpJ70_JOyMUdfZddcHC6baZv13Ni0QoqMs0dk7eTru1_bM4DPWVpEDDwq8BnKZBsS5izyLhB8GrZdGUAg0AIlB-5YfzC8NVbGCtWasK_3GoKbAx7H34Ee6uO9S9IZNjW05Pt32hv_QyYM2vyPL3pTk5VFyOTBOpuZbsq6OmXqeEYd3rlcWyYoQpWrDg0uH37YbLed6Qx05GdsX3vyOR8k2iS5_Ab6G-wXDlj5BWb6bWIjiStgrg5ipWjtYiaE2bLLnd376fQWCh7r6tfQxJEEltsk5Hi9y2tFoLrIkOssjrYB4b5zaC7w82WcfSpNBfqJfGuD70L0ksDtnjyigYilTnUWTA9qzFz0DSOtbCKd6uCBhAb0YjdSFNTD3HTgsSSS4E4gcUEP4KZ5oLs5MEhwT2_6qEDuBG_31BLI9zvqs4YJo7l00HKtZSK4beMD1zr_JrEnFqEp9pIr-svj1ZouqJRNWIpJLBrB_CPGVVNTVxPrVPgBE7oZWggBRCrW78XVv_t2mTwmwUVTGdtb2I5pp7j2kA2b7ilAgKgbH9hNbtxQ1ex-dkf1JSBvuT9jZYKCNLyy3z479Dj8Umdh4-z2fIQbSYYw-EgHI67OxZqbYcyTHjN7CPdszytbpF5Bp4lyrWz5C_lqHlKmbRyknQLxeLxmhUHoSqfjC72a2jBFs3XN1JVqx0b_KtP-ddGClqrexjTUvBebRVzovKD8Lqac0459RqqFqU9qcCyKuPy2mYuaNuMRy_mylWEX3MkLycRYtiiBOZf_pmzk9zi6Y36OjFrki7vhlSUFxYsMtBIbru-dZTSw41OW_Xj70OzvKAlfSpPkjGYlfDExs4nA8efH3Cb48jyG7NP8rRXs3f_lg6L-zumoYOrG4wKXq1wqtOiD_lC0ZYrgCZn06J8U0xhKBOCmuQNF0i5e5wldH8HDBFmyIG2zT9pl2gJ9Yj5pZd1b0arFMxn_PfzbsLuTeODPYh8q3sJM_THTlV6nmTb54CMiolsnIm6QYu0m5yQENeZ6YaZgvR9aD3bPljANno7EImaQOrecsZac6NdAJdmF3m_p9thO-GkYEKH0okL_ONEhei7PHiSWo7JVEF6D8I9KPBfz2wcWnrwFzOh6kkkoKopcjdMVqAbqXG_iXMwLaZ6dVf--25lswcDD2d92vcBGuWR-5W1R5wJEqEJrweqoNZV-gPkYK5gUjrqLz_pUu-DmFETNya7Dma2eUtT5pLG6BiiRfw9c-lsmxDmbVu3SxUhYcH4Tz9p1Ck4ZrtYK0YOvZL9pngJNBQxyYRjUS0BMNyyztJ0GltbYN5R3Vyli8QsS_qi2RiDaVw-pg7fvdAlhcOIvE8e0A3Q7vUkvUMzvzNCIDls3FSL1QZBt0nOY7kQGMPyfNfnXn4nG_64VNX-a8XfYXTE2mOdv93vGrNgZ8T1ZUYluZWE8bksmwU37ZEd-zRtf-UIQ839e-axzanPO62ux9pfsd_Obo3ayzmVYrd6S_Bq3KTVCErq2w4uV0IW9W-l3_2cJbhhblUDv-NNL9E&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.020756&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS-5osy19HqL9luEdeZ3kIcJJctsIJFZzFxaJnhR4yR1fzHbKB3awZgSgdyGMvshgdIFPL0CepaiiGbox4yWuvt83qKqA)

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

**[byteorder](https://linux.die.net/man/3/byteorder)** (3), **[clufindhostname](https://linux.die.net/man/8/clufindhostname)** (8), **[cnetdb](https://linux.die.net/man/3/cnetdb)** (3), **[environ](https://linux.die.net/man/5/environ)** (5), **[environ](https://linux.die.net/man/7/environ)** (7), **[evdns](https://linux.die.net/man/3/evdns)** (3), **[freetds.conf](https://linux.die.net/man/5/freetds.conf)** (5), **[getipnodebyname](https://linux.die.net/man/3/getipnodebyname)** (3), **[host.conf](https://linux.die.net/man/5/host.conf)** (5), **[hostname](https://linux.die.net/man/1/hostname)** (1), **[inn.conf](https://linux.die.net/man/5/inn.conf)** (5), **[ip](https://linux.die.net/man/7/ip)** (7), **[leafnode](https://linux.die.net/man/8/leafnode)** (8), **[libbind-getaddrinfo](https://linux.die.net/man/3/libbind-getaddrinfo)** (3), **[libbind-getipnodebyname](https://linux.die.net/man/3/libbind-getipnodebyname)** (3), **[libbind-hostname](https://linux.die.net/man/7/libbind-hostname)** (7), **[libbind-resolver](https://linux.die.net/man/3/libbind-resolver)** (3), **[libbind-resolver](https://linux.die.net/man/5/libbind-resolver)** (5), **[libval_shim](https://linux.die.net/man/3/libval_shim)** (3), **[nscd](https://linux.die.net/man/8/nscd)** (8), **[pmgetarchivelabel](https://linux.die.net/man/3/pmgetarchivelabel)** (3), **[pmie](https://linux.die.net/man/1/pmie)** (1), **[pmreconnectcontext](https://linux.die.net/man/3/pmreconnectcontext)** (3), **[pth](https://linux.die.net/man/3/pth)** (3), **[rcmd](https://linux.die.net/man/3/rcmd)** (3), **[res_query](https://linux.die.net/man/3/res_query)** (3), **[resolver](https://linux.die.net/man/5/resolver)** (5), **[rexec](https://linux.die.net/man/3/rexec)** (3), **[sethostid](https://linux.die.net/man/2/sethostid)** (2), **[val_gethostbyname](https://linux.die.net/man/3/val_gethostbyname)** (3), **[winbindd](https://linux.die.net/man/8/winbindd)** (8), **[xserver](https://linux.die.net/man/1/xserver)** (1)
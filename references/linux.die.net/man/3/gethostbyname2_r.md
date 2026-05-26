---
title: "gethostbyname2_r(3): network host entry - Linux man page"
source: "https://linux.die.net/man/3/gethostbyname2_r"
---

# gethostbyname2_r(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=6ba1dd5c3861a84acde4563cae5d439b&acid=30919&data=o0RKilpuiNdsjxQ1G7AlXkfrUU1eFN1_LBELEv14pY6plKpb1qCU8ICG5I0REQExt53rDJWF-uD9eNcuXCGROcBfdGXkzeMFLeu5XvCAm-GjlhuapSgX6TNLeiFQJQgHXwMCDi8PA45yMGUH_kMEBwvCkLDnY39o6Rl_3uOBYVTEkmgm8cCs-WpPVWeRrdLBgGn_8-Koz1o6wYej4eEEeH-_aANfAkxrn7xviw8rJa571ufq3vS2dxGhmk2Pcv8RTWVizYwF-RC5SdHdqL5QxpEAan8IkAWSDzlkzBKHB5fl7EFbMgNTsiCz-RBZ79ptbqVEJv98GRutFYMs7yep_ks61qB72m5C4c0FY4xEM8CzBEwRujeW9HXqWtCM8dZK7OeF8xr_IBwTpZbS6YcdywkxsgWWpw_AW_xlY499-d2IPO-nzYtw6N7f_9cJBB34cGk7KTrfNrqm0J8Jb3HXBiCr7feBMtnjVURsHBO7ZsueyMIw2ehI2PIIbo77pyeZaXvgwU2rdiXj8N3s1UG9Pk1ETs_a7ko-VkaFwwwrycpyWR83IKtxlmr3PxU0E_u-4gkhU7BVP_2PtHA0W2Yy3F_1sF2KUTKv8jTNtNNsLVMCfZWjpU6Igs9G-ws1dRns1I13MSdzfmhsJOYcuoyVgjuH97Q4LYuie4IzIHBGv2d0RvI5vXGbRuys0fmpR2_AQDwvw6bsdqDqOqJ3OhoDHyD2ZmsvAYFSj9yQRkxV4pq9cjJFNNn4GyegcvqCqqad5sPh5yykm0fznsQnTKggnDJVlSW9DgZehllhNnJmCTxi7k7eDv6eDeIXBLEttlo8Tjo0ho5NukhlkJlnX4bYcDI3fsi6fmWJwI8rbZnrbfro0151o0hJTcvtg1oPuRXFP6WU1QnYS5BbxILa03WaH8O6CsLSFkpgqfQlsZEwDYa6wdty2OPu2o5ehLo3VRsMjmIu9numwkO3wp0o9hj1K667XT2yIg7emLS1PkxRC3EVsoCw1fHC6ir5KlgxCoIV64R4WIucu15CJnRvcgBVLf833ID43wGB01jjBDGPDFZObnYWtFf66amgUM4_1WHPp6CJVYoqQmPHgfYTPkgWSFzmOsS-ATBQ4oBuArQYxBfOyt0W6crouKCp3Y4FHGN1ZO7aHSOZRLDti1AnHmdJk7n6IbkUtbUMPXY4BqerAN7x99LbGKMHLOmT7H6o_JvkWqXR8yOTns6AOASAlI0-EIl50MfuUMBrhXF7QW7Mboly3pIiI9UcATDMh6K8X4-zEY-qPHZ1hg1Pb8cJ0B4GlZJiERhWtiwS_tQ8GRBQ9Cja8pelyyT3hLp3uIAVGErT9ZonNY1f7ZEDVKC7tAQZ_ls0FXOGf9BSAoMT8UaaD3h4Be5TjBORVlqk_hb-uRZdfS5ruKROJ49U9DV7L7jGgu1dEW78DqZCO-wXUgFg8CLLBRSgoqZsvh4mTRCL0Oc5KhplZqE6uPGIErVWxt3_R75KGL2uXgvOM1DWXb2hCCTpHr5wEXaW7kiu9lyKZrAedqW9TIfOEJOYAar6qk8uyWdzFDr2BSciVM9CyTkjkyVm9ZdIJxh94Lbq8nxIbt7s4GKMTAYw3280XqP8wUI2DHcPmIuDTvtitK8sjyVRgo6ql_UMy3-TD2y0kFbJ8IYiRLucsCcJ0mqEtTk1IjMZr9sp0lx-cIbI_l7NQrP1jWagqwGmQzwLMNj02vSSJz36s_0XpHJtKlZuQElje7myB4z-IObPxkjGxl6QlsIRqEdl37S6H09rIlkxYrBwRMFnnmIV9qu6OvnpfMJFoM6o7_udXqeB4yMwuKzjrQQ0y9XBYJxA1qg5vyv4MHLZ14qrVoktYbvpook-S_KqCylXu_-xXHj3ahupyDZ2RHtGMNWgAiPAVgQTdbLrQwp3YHs3B8V2wZ0I0u3gsb5I3fSF_08d8OT035PbAH3JKB3luplxs7gNOcPr9f1f7saxvjIn6AylGtWZVRjzDLbmW4ILX0HMP3_XS_uUjQD_o3bZomc96UpWu-FBWg-TTXviIewyHeJ41t2ORSwQs73Lwqv0QfJugHc6QEddAVcmWqymTVNYN76SERwE1qzbgEeWI27Fz6NVfzLV2hJxy3v-4HoGPFHIM-sZ3Jnllz1kAePfpEV9T_1e97ZePcDr2cULCscQX_Ou-HT_K3YcG3TpVgE1WuSXLM_mtX3KIbAU9oYifcgLa64dOBUiu5ZTbmoA6m-E9TjvwKOAF6lGKu9T2t9Whg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.022815&tid=82&gprice=alPVEMzOFxcoxrF4YCymUJyZpO2d8HV9li7GjovqDIc&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCXHiiJHwCaqC_EPbY6tkP7c_ZgAGltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSMAk_QIDG3aw8TfvH46-PZn_OqnuPHlTdw-ItXlb4htBJk44lL-ApgkGlOqmOO24aRQVgRKn3hKa7bTy-S3uVRfwaBRFQAr-g7zlJnFfY7SAOONbaYxJ20gx7QNXVukCQpSmfAr5uP8T3H4MF3ud26wo_1sgs0RCaFrelbsqpQg4QR8Q5WqaQKBq732l3zRKLImbnMFHqgOWnYO0PqJrsSqyAvA2wAWv4JTqUWY7IToBOrRSwhGm3z-b0Q08Y2XdNYBEKrW7JtGNIRSQ3nS1ydFG6MybMVG7Y_lIPbNa9RupkElv75B4Fkr-5fjLBvEFyG7C0l84DO8E4ynu-SqywvUP-UZqu8IVNPmgvtkrWABpzpn-Lcx6KDNKAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WOLJgdbGspQD-gsCCAGADAGqDQJVU-oNEwj85YHWxrKUAxV2rDoFHe1nFhCIDgnQFQGAFwGyFxAYDCoKMTg2Mjc3OTY0MlABqhgXCWMQWDkEMNFAEgoxODYyNzc5NjQyGAE%26num%3D1%26sig%3DAOD64_00JW0rIc08AGSAIdUPaR0yGneNDQ%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=6ba1dd5c3861a84acde4563cae5d439b&acid=30919&data=Iyd6mwWuzgbXlqd8WKPu72BlpWLx8R7_BqIpOwkB6diUNdKmvA7FQcWl5xs9K4KJsTtY9RFWJqiDI0gJBena7SV7bZ4kYFelx1F53wgBOudZVlh6V0lXYF1K9rKFwpHM_tbojNPP1NHozKrlRILIwrgsvlh7GifB_IuTFX1OrNxJlbCagqyQ2UVWE0AS6tqIe4XxBeGNZ5w1dB3skfaxiWj5p9rUhGlc78zc6zzqqTo0ZDl-tYWzGpb9imUVaWudXgtucERqcFhx1WImWN1hgnHY6eppAahSd6F3LYP9pCBPDPT8Rrq7pOzHfrjhfIe01-4KxPnL3xpeLI3k7rMtuLtcmJV4Ou14kWA6UX7V3BBUOXRwvKSXNfC59CNQOuet7nuIrudbsCQ_9GTqlMF5UlflpmiDnRD2A7N7vTHe6HJKDzlrZLR_6GqXpAvigS3RRofkwoXRK24AfkkHD5Lhk3sfR3tilo3I0tMnnfgpRawxymfU7eHZR_tsRPxFoWrCEySesUa0JPRABtdHig8zegN9YhM9LB3q9m-mw79U9L-gfYiccF_tNCbq8uLfoo6JX7OWDX5XYGtrO3GNQ7PPj5IKjd5YPearJMqb4n9hAapGs_YrB6w127UMNiRUQtnlqGT98J95WDrwuyJVlPLZ5FNNcJ6rh1Mn9PrAO98LRVlhVAuNWLDPFjVyX1hrsNCKjFXs3tayM_IOSrW32F3d_KMmN7GSi6APryTF7uC02hEhJCa2uwzF39e8Nz5d7Q5Knf6A_wXc6t-Vs5MyHtUK42uBWVPUkQ2-CusuBiVUC781bc7HgCNshklIy7JXiS_5C7GaR2Gp6Kl7EGPASqAvkUkmUiwGTPvQLGQROk2TRTLwJjWKiUc7hyVfIGX8fzCWmN4gkngMMK1I0Sa1tJga1I02kx1Ct7tyUkyjbWZlNsHeBoJHEEd2b2IGBZch-LjGhB7KbzKeKxuBja0oYLkULSL1z5KId80revWJMcOvs5A36NU9CmRjEdQ7yBSr_290D0_QIyJ-IpoqXs0WPMdg0PgeQIuUsWnA_RtedgpnAOfZ71c9zXBKwUB8n84aBKrOpXLwR_T7Dy--d2HyC1bDUSFXMr7jIqawl0Vm8RTbq-Hs2zYUqaSYphOyGW6XUuhl2LHonEOtCkKsAYO6-dn7NNpGOio5si2dloHg8Uuf0q9hJz8wlhtEdSRJ6Q6gKp898ZlmiCL62t4FT-sH_RuB_vzP5kUvHtMzIlyQCAlWapnk3mpkP9aXC0QISFAbAiFxBA5t5iLYkIVXkyiDA13sWcf9VrUIrHYPeEAIpgC99q21eDcK-0wczw0ZDJWjmRgLZuuXD-doJoZqamGZLpWF1voQDxHRIctrETtVl06wS7DlnUucABoV2--hP0GZq1gdofGhrXAkDbk4ffmQXjGkjvDCZkz-OoCUVJxg-doH387QNk6DZMp6-CxAHmOxdbMxv-rweAS9DXmXNPaFDPFo2D4uyXMYgv8PQVbHE4QqZPJJqlFSmXVd1bZowuEo8rzo39nl_wkgi7h7lA1T9-Jbwf4rxbZFK6GD04tpcAiMUIk-5PYZ6zXLNUEdxiNUMBdYBecEg4CU_jTRydsANdJSU4uDYwdi-cGpCYd5z_mx1ww0lRKPAUqitGVE8Q1KXD_tg4ERc-5yBAXQKbkeGxaNaAlw1VIY_DO70H_LCeXu59Y8_CRv-V-vfOWoomCf4o87lrRq_bIhbE6wp_CaMczK7Q&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.022815&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTXYxvRDEGEmRv6OhvbQZvT-Vr6pB2sQSGnlT0laNBExT5Fb-RuawfZvXuoLZnOByYXkEc4twyL-P5ImcKwsftiVKbHjw)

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

**[val_gethostbyname](https://linux.die.net/man/3/val_gethostbyname)** (3)
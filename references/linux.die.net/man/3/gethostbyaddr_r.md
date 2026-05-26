---
title: "gethostbyaddr_r(3): network host entry - Linux man page"
source: "https://linux.die.net/man/3/gethostbyaddr_r"
---

# gethostbyaddr_r(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=d06a8ab137936eb963f951b947fd7f44&acid=30919&data=dytoPHo20j6PijX2uO3vOm0aIhB2rPmTCqH7VwK4GDLLE-38fM0VSb46R2RwT6Yaotmh2Do5YEY8KRikewc9NIAtgOpxvCuMabgFQvwGb5Xry9NZVQ3ZmWKWUULEiKvgbHLY9PkWz0e_-a16_F15YbaJiIWnZZBXX_AWOp_o6xxmaGoBKHyoL3GeHdbJ6V2R6QVXWEb46snNC5171mJb8BmtW5Jwru2ozPiU1c1S8j46ZrB8qmt8zk3iNcKqNYwnFLyIrl306VlKSd9iCx2lfvFh5lcM2_HFV12fgSr2zbf33npC2pBEhJuvmFvAY3bhXev_4ERtiEd2rY5jEl2T7ik5i9_GIhsHcdKe3d-BkNVI5B96a2z_7F9yGSPEMgyj7J-BpQvq96Q0nxOYJ9-d4oFuo_EMfogjQimohx68S4e1lS0VnOfYsQmVWJYFuTSIpIUYko8Mlb7W_ZyIcVPikqkcy6z5bGiXC7202hp02gJHr5BjarWDPKdECmcnewC9_LoNE1GyZrHRfqcz3u2d_keV9yrNEOcI748ppFlTk9XcmI5mQ8pEtK_OgFgRoUBYGTZxp9wtCszU3hEoeUKvRPlFNonqaPaBycBCMK5pzgPUreR_WnvLhd4WoMEQFgtfcyoyYiwFVIF33sm86azLYv_RK5CpxqECr7P3UJvzEOf6FiNDa6QnqS_uiHOpnu5KZ_7_i4wFUwrFITs6QAWG3ogvZgbA-z8ksEBUgZ9BUyD1cWUHRRBB4I-49TxtnVwwpU_7dD8bSoKJ30QesW2_jMstINiI_7Q8YtuU5fByxV_o_K59312uXaEL3oyXHzfdSfNIr0Q23JEjWwpqIt9fir66wkcXe1-hY1Dx4SXnCeXA20yG_dws1Ur5AhltCvEj7LLHZIXYndrWcV6M5ph53QwkNQZNPSTPLeokyQQ7XQc3-NV6g9RH2a7qW4UZjJQCsKTVCAa_AGAJNk6ndwcym8EgUHxCfJz5l5nQ9t_xFjD7ttF3q6fc1U8p3hy2rg6c6ulKPvB7DytOP48im7WFuOhdJyQyhiWHohrq79SS-o1LTQmm54hyyIZaL5CFZp88okOxBhMjECTNrW3VpursFTzoGnw4FoVmk5gpEo7SvfdTFpCLSBGB2rwS8YMMcLseXksyqhFHPpPcEVkTd1X1RYxnvTwBzW2XlVNv9rnjseUkTSaXDpK6s_TeuT2ZXsnEsDx_BtYjGL5gl1tteO-9PQHHdUmSWoiYSO_3MwESOqsh6i8iVhgjygCyd5hpU8HmtRTqqcbf1y2PBjpvdn6rbzIXe47Xzmj8Ta2LDBucG2EDljkVj3Kl4TWR5qDxBFgK8cV0-lUDSsPvv2QkeJ7_ElHFZT3_x77cVGwpRRiqixorB21kAYyeePKKtoI0Jwz6JU710W8LJGXfQrkhnSPcU-_57Y0erSdHb0Agn7tYYbg5b4aXJWyUpc4bIuI-VKDaX9kOjJsN0vOa7-4pCxBdAIvxb5bSQ3flML9_sBuZNFlIm5P2LnRhX9o8c0PkvcotCZpyDYiQi5HCjd8Gm8rxZDXVMr6UZE9hC5scWS1ERBIWBRMPSwFqghqRd0s5_z0v_Iv38748SkoZWPqkHgdEYEFye1YRvATheS_k7rP84gN-B7Mv4_xf5c2KKnHG0EjaU-prsf-ZAtz9hEf4Y52a3rCC78qNttvcMg_TRtHiUqnbbyZ19hPMn9xCyh85Z6uddXQhkKeSJqezykDg5NRA-MJeGTJQ_iTlRFBNvk07pB4WfaJzKJ-3jJcl1XZ7_QzJ5eoMTVhtRQiW4zLMgvSaiA7IIbq90OneB15R2Lb019QPO44W2yWdyiVM_0887pLlIZKqQNJ4_V4xL-XZGtPfBWkVAQ4E7h99oqBbkwK9K5sBpz9YBtIYjvL4NnjnM6lZUx97Oo7lZ7zBx35e8w1I5tc6LLuhZdvpo0iKB05eWmY4tQLWJIn0DzLG1xsiBpn9YzPbN5Fj7X0nuB6RUhU4FKLnK6IxZsO26wiJKXYtHlz1uBz-3Czt7xMDYO7M9eBr1V-XOQKrmwmzdEOynoPcM6ZYdXXZ0TGwyA63-PP9J5DegpCgF2eRr7yCkj6w4rLD8EXbCb9qyBHiK3yw6S-Yiwhg5Lt4f2lDKdIiIg109tvUUiO1FIaLwnuzlTps4v8tEioElrajt6LysQeA7PdvFEf2VUF2YloY7UIZBkbUV28c0IUQNUh0aOQ1Q_uabx5heSiXWc8ue4x100GvcqNFTQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.02837&tid=82&gprice=OQ6fhZouhqToDmp1dn4i5B8DtZ4LRiklml8IRw9sirA&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC65PaHXwCau6yGIuPkPIP9JKN6QultoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTbAU_Qbq808DREzCTNZioQSv55qXRsSd_CYiaxCgIxVhbvgv_gSXNch9LXRsMPO78lq22zM7p6JWwTX2D2GW0353kvNFpEWlCmx01J3QzDcmGDd-srpxi_s9bHM5od5eotDL9Q8rb2TUJYLF_zZWh-raOUtR8zRxvd4sbuBglCKbv70LGwS5S19r-_FELlQ7qF4EI4uyOjbq1ocGvWnwc5xREb2eGSV6q_ineTVlhJJefhUAgXF9i2vK2XEJEDTjzk_6tzys0uZvTZPX37ZGMwU8CNFJImkyVDHqJrJoAGnOmf4tzHooM0oAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpY1Z3e0saylAP6CwIIAYAMAaoNAlVT6g0TCJO73tLGspQDFYsHRAgddEkjvYgOCdAVAYAXAbIXEBgMKgoxODYyNzc5NjQyUAGqGBcJOIlBYAXg1UASCjE4NjI3Nzk2NDIYAQ%26num%3D1%26sig%3DAOD64_3CBz4eBaWh6SZ4kAAB9x7odAA62Q%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=d06a8ab137936eb963f951b947fd7f44&acid=30919&data=7eCxdKh9ophwC-cMAqxZSq7wJaajn-hhUEI1_RKqNUgjOlASlG3yGsI6fOF_J7O7H8jwdLdlCyqr5nzjzTIgHqx4eA_qsrsaKWCo-OrODSq41XWaU_qGx4FPto-p0v4L5hweAw6lUCgdF0gyqP23Lpb2lJ5OEZaTGNbz7JDYzsUtMIKWSpDWlHsK-Ho6OiUcrTq-4UsMpMG2rnO1s1uSN-QheTSh2z06ElKXKBdqynrZyGkCPhG0_j3AwTOfjPEDuzBiR27bCQv5lPhgFqjGp0RB27BxpJWHL_ERqJ6mtba9QTS1_5jqkHbRQbgmJ9ZPz2nktxeEEAyiPqrmmW6ONvGYO6r0pVB5K1L4_xVczsbua_C_wX7Zubbs8msu-fxVHUhs6oKDh-z6jHVpO7ToJNIj95fBo41UtUTMD9sdLbafqGJPVMA0IRRSASAqOF7Q0nwa_L3t6dDUcSv_9ggf4-lHyDEr48nilYfrlwtVrXjOC8I6ZmKdeWqtSLNzmMC8kzPg8wn6OXel9ZtDv54ykC1xvdSjwQkRA9Pz-q5kevRWDFwgNhF2uZ0Cqx_I7Wgfq3i-XqWl3916hIFbkhNNT27bpFGP5nYhGxC-KOBjBTZeyKQh9YwxfBc5vwWdLq0wX_Vhgtlpbx_4z4dqGf-8xQr9XwclZ2yIsWB7oiSLXWUJp99-k7IyxyWp5z0Coo8sDcqCxRMOjSoKa9Xn6_GxYsUE1YRlX_NyjBh4OBRxfGJkVQirmYH_YmfVHTda60hePInm2bR8fv0Kf6Zggl94sKiXT2An5r520l8fzd7gC_W0qR9kkHbamQtoyJ8UioETFpRSYYwtWryC5PX-IwFMJ2yjGNA7rrsjTeQ8vaJtOyedEDiC4e5z3lJfKEUnq4Dd5VQirzXkrlxs8vl8tG2J4Y5tWMI4_JDc3dOWQBarLHn2sQf2ueMcuPdQ7flKtJTOgAlAsUKz70hWOXqKS40pZCmfuJeJNEL2uJ0BYtx8B_gmL1uKr6vWmjzYUxlrxrkDR5NIWcieDfQXWsEUW5tV2GyLTSOrLgZRbFFNBzYk2mMjdzxY5zDW58wFHaxIBQqNTeT08TNeZCyz8Jf9woIdJ1F7EMHGww7C7DzsxCygs9b0qzTSRaXC_xWlaDRHN3EnTfEbmiMMI27ufRpGmIwKFB7_VbX1xg4IgLLLOkDoh0-RDoI2gz_TFkKQgpM7HluFJgGgGLeLMiWSPIgewkbyqQQxpyIi-rn0Mr7vm6aqcSdeJIN6qMsVOK202AYfgSDpJq-_AYjskFYOYB00m3P22yoiXR8ohaSTxH1hobcET56_X95S6iuFCUAVtzrtLcCtDSVQJAxZMKRFuaYIL0ZItLbAL5jnF7aE6B7LFSMdmGcWdhdt_zaf53JZQvU1OAYlpWhz0Q4iNYOX57PzyNF87sIXn3ZR_Ns33KzeRwW10T052Ql5nHc5MXCH9y-V9ffn23irG6uU7L2T9cS4o4zhbalbzj4pHHLH6JwoBYYr1R-PWrWGSZwC7vSV66ibIzeGLucWFeYmw66LsWg2C0iDaPUAN-izp7dj0aBFzd7xzVGQE8j2LbZq0-vUARVCJ66fgDiW280SzomqCnfzb02icSVI_cZEkoA-nEHGGXnhtuDwDGmjDxFR3SbYNGhMM7-5yeA_IFth-GMIJlEvfe8Db4xKiZshLR3oB8YimUFEpU4Woe_jiQGKhuIsqPqHSJsnXcOpAK8lbYQblopD7Yjq5g&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.02837&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSDPZ6rnBn4PzFpJBADrvdvo7joCp-twKpWzgvb9mrbI2C-aEayukcOFO9EsvWQPBpfSsHR6i16tQGvo6MPX1ERtfix3Q)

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
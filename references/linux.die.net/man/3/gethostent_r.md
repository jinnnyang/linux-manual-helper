---
title: "gethostent_r(3): network host entry - Linux man page"
source: "https://linux.die.net/man/3/gethostent_r"
---

# gethostent_r(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=7a962a103678bdfce9f2ffa4bde04cb5&acid=30919&data=7WrA1dTAEmQ3i3f2Ml3StAPoNflGUui-4PGSg3gPkKMDrVRZIT7r4bo3yxHQDyyn3qVSAesAuoWNRSPlrnalm46jpbgrusIjXU8NL1E2kOsu4JRy-OqEZvpea-ibm4OjrWJBdQL-8E9DNJe5dsEsA_iqO211isvlb2EezphQByE_YtN4Vp0fqowrFAhv5l_GjtvXKFkZXtJ8BNmasj-3BIVxZZLbKSbvBjRbEbG-nzHqbs_MRGTAzVRo2Vf2Qd3mId8i_x47tkBNc1LDsvMqjFlEmoolub4luVTi932jJr1ePpL4-cPmi6X7-wcudZbyCTu0K4Y6QArXlzKb19WeYI5UsiQGzOS7POLO_Ncac31RU2b6F0TFuEnCGubfmCKAtWpqgXKbajwFb9S9_JtjisK3pLuhMLe7800lR7TMXlS6YgxPBA5EolMXoBadKj66-2-qZdVoKwyuG3tRO1lKwQ4jGBSD82DbrcLkOW20ylNs6528-VO6AlNCjsf9GsXLKCXTl64bZyqZMrQuiMwLwYZFliKzvrGQhALaeCRebJWzIMSD7GlSWZxt8wtmlysJVhNFTgJOOgY-5BGQ1hVipQ4QOyy6nFTybl7-ECGJ2GZGprtmFgQz-pUozqvV6bke_lXRML68F4FY3GLk_yvcivP4-6dQJZXpNIDZ29dFE6uM2RI5d-pOYHS4AFi6MZdJtXBYx9OVduz7a2lk4zn-8nXLExr_NaZGgzW7JzMomXkrBQhUMGFPQI2urX17erKVw6GCXKSxfUP3AR11Q0c0soqfjmb05cdZ3piYGUSXNJUDvMQme7c8LmO3sz1xZrCuqm6U3-Z9inpcFd_2QEAbxvC_UX0TYFqYyK0SpDrl8tsqyI6AS9qCctwtbnSSDr2xNzmbd7o0vJyUJs62TKTsTYoFHquz538ZpUR-xy5LweTmbm6j82Rx97H7m47PAM-Lo9LCp3n4JRwGD6oaQZV-NaJdIW2-mnHRvhPC0CD1VjYUY0VyZDoG63iddRjKC1LcMbnIGMuHTlZmTdmcie7Ku4_rXYnJmfZ92OxH8ha69ldy7U74fhQeTlrKJV4AdpS7oEdC6XW6ABbuHCQRixxu8-DmJIrQe27P3N9W7kKFOHgvhqh-ezRMm0PSubUte2ORi6rLkcyIgUyvUGLdZMkGaUhhx5fRKCCy7WovH3U-jLhdytA__W9VNdzz7L_8o-HskHu_EEd9_v9hGDfaXrYx3uThhy-E7hw13NYyf3I75bSJE59v5TufHfmcsGw5gr7jIUuZ_eSXUdp9Xw5gJwBCNGeVQVVK5mrvPFNw9ADJM6ommHq2XNBRQQ0qlhFjfcvV21iB2abs2sjYzzhR_KJdvVP8fgryk7m4dh4anYHcYo1egFc_Y72yT17v2Cwk_jNE49cxLM5skVu66x6IJUItmqJbyL5Z2kL9rDvFSesRXGFk52M4XUO54-XGbaEdJ7KtZ07-cd5ZCGQ5uBeL4chRWkPfJe1U9nQXrwN66kLtKQwWt3WiHoNHA3KoCxl1y6uIv_edYdZbczwV38TgMlpkNNmc1cxkGseaGl09hVWsw5oR9DDLT3ZYJqHlIsLkNOJxhRtaohDl7BzpyptKNQCYQmt54tAwsvOrDiZ1SpvioDWisF4qEqT8AClAUDUJE4JQe7A-N2jTsdokLth3iGJQl6QNxXUnZUfSBy5zMr4Ww71qJ22xtas7jGvKMsf6ZkK66NfitA9hlulcFnZmIr9IBHumyFP5_pqo2sgAnWEHlKF69BBjQofGkYqMQi3SCelD0bMC9TcCYpRxPp2TiMam-YcwAhxOzMRxQyMPS7q3-CRpPr8dYL3Mvf4XmDRN3W2GZJMMyFbjFdwzA0Dufy9dlgIDAZW1WnVdnB7YQcx5tYeLofsDiM7_vcznNPlB6QuI71yg9ALwQmEVzXRk2hci9N23adG0NtKnVLHPERTNBmPXKRFVlurqGPypK-WQgd4XfXlxRa281bYZxOAagyWx7Y76b4omDzLkVkFfCiJ2Z_Wd5jggjJDZh8IrEU9UlKvqHu1OgQtAPl9zA0X_14M_NgRIonXmVNKFKp7PEWtCE1qUZmHhXLJq8-jAk5jPrq2my5Nmx-8Q3T8O87008SZTKw7h83cUeWX_E9bZ70_et6CVGgZ0pbTD86zS75jUdNkOi8F3ixvSOOFpLpIaZCIrqwohkO_eoU33uQ0oC5zCbLZKifBxAjIQTyAXTmtkJM6GRZ-TtYeF2zC8QABEUUzFLw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.018284&tid=82&gprice=ukysb9041oPdQ239Shzmqt4mubCoICqnts8LOiLxEEs&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCnE7RQHwCavfzBMjikPIP1vDO6AaltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTYAU_QoIfjhYHBURfRfyaVZUU6Dc5QgjByXL8UBvGcjkxbEN7pIg6AxMhAXUDML_E5L88fai3Ipz2Crbt_OtHWXWetZlWISCEVvCxVkLePIxL6DhHkKb7QVPiThuLZuUsiEE75uwPNWnc-vvYEVwKo2SqC8JaLclbn4Bb2SLlbl7OlXCOzE5Q_q57Gt1YaCs1Dh_djleiFPtQb_jlCTZx7OCNOERjikpMVpjgXpx2Mfw7yD7suKO9vAWJcBPO6LsOvsDdHXcqVNjszP18XrS7GAqpQLKa4eSPrJoAGnOmf4tzHooM0oAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpY2Pii48aylAP6CwIIAYAMAaoNAlVT6g0TCMSYo-PGspQDFUgxRAgdVrgTbYgOCdAVAYAXAbIXEBgMKgoxODYyNzc5NjQyUAGqGBcJ_9R46QYgzEASCjE4NjI3Nzk2NDIYAQ%26num%3D1%26sig%3DAOD64_38IFxxm4SRc935Xzgj_AScdU0U4g%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=7a962a103678bdfce9f2ffa4bde04cb5&acid=30919&data=Kk6G903zhwzbyam-qgNev6H9LYl_LVB1ndB6TynR-Xc71Zaw9XDO7cFMXtJM5SeH4_N2IguVk044w84OTGLNzg8p_e0Vo9qNtuEqW7DJcwVWJR8PPSXTZ-SBg84AXsmfy7QSpTcHblbU-xyN_v7pRUFh_jM4e0TQ0D7TU9cN_Mp6G4k4eQa0yq8ysDIlWQPf-JR2lU25nrALfIFWaZEXDJhT3BLtl51_napYnnrqZ8-FZQ3IvxVbz1g_huCQVBstMQ419xDcvKBxsAjeYq5yd8a5zvuzA5vfMUgQphdMtZNiGDlQpIIpRA_Si98UgKt3eq_m_Lhtk7aviKaEKCdcMFLp9E_r10FIZBtdg2DSp_nCAPWH7N7r_U831j9Ptl2Jy2i48uHiC1VHwr2Wzph8N1J1VvlYHGTD1GuWJ5cxiPoVIII6ciG74s4IQ76nfZuQdQOMufO8CCSBiSg9_dM2sci0ZNzHjFjz8bHWzBhVIISHzO0aWJLwE-gjei1oBze0JgEgU2cVxMozQ-_JitWwrF1SHYTS_SLtvX0o4IF2riF0CgXObYjcv8VbaGRDbCdZjbzCa1f2KuwTufM5faKuxjeYAsKlcUFsRdmqhtG8tO5tMBUgnNwKo0C79TKgez3Xk2mq8G9E6oWxO9giSmjqsaFk1_PucsSWPnHoyoT29ICizo0zGHr3CyBTVHRo5pAqw6-d2TkcrX_UujmP0Dz79HK8EHulDhhi1hEMd5MBkQDRC1Rq7m8FU75_d4o7EYFvJyHGb8FQzSPIC0RkgM5oqCvTA_Kpelo5f_19vuYCeyqpsrRTdSHVTMiygaxMCVQUmSXgk6Ab8SSIr391nBETo73elWi9or3fNYY86WwvGNvkcGuze6gSM6gSH6uzzv9uh2-0QTqGmArNeAT_EuSv2DtsinqFpRuprx-m0mVEEo9ITPGt5G6yuHGXI6ar1lb63AFp4sYTmJx_Yo34hJgQ0ItEHMeGi7zO1cUbXl6Ab2xJwOwD9rNytJWM5HfV8eBk72tjf5EJWR1eXrJCqaBr3WC4T8Xfe63GIrLNZimx_btmeoPglitGfvKZN3X3qLcchxkbxDIhEzh4nTanGF640pGhBPTdRIRI-7JIhxy9TFa1ig7WL9DLpPGu6EdcVnMdzDjD4qI_Gn9h0ILmGxDVzPMRY88zW_YulbW0s94EIezir7KZ7f8t3jVvfV8ThyN_uwmcNvHQNyZvZOoz4cFo-_ij8zAG8YnNyymLy1tw9SqTTDhQKwLx6wadTxmnywMhmBaGy85KdQohajSjBGEzZyBWjJLaEaofagszLKa803pZbSpOxKkNQVcuIEN6CZOrSSY4yHMsfDuTFQzVoR_X_BzhgmqUa947moBIK7J0a1t72_P9ACBpWtlVX0HFEXBcq_A2N8LY4CAfjuU5gl9cH-Etc1qomR1cfcl3nczmEF3H7csIqZ2m_DBKau76enSug3YtWU4V4yQS7uqUheQSXFKx3lfE_DPqinJDdssIygEwSqLaajZMo8u6WgSoJjlGtiEAp-b0ULSYC8I5Av_aEW86CY33Dz6-6lr1srPoeYJN0Zq7WULlptlo38KwW1KFVtkEXXvRfxT3k-elioSs0kgLNskwKsY_wZuXS61exKm_JW8cm67vjsbAJ0fRH1wXeCQTBag14hB70orS0s_Ki_3OkJDR9vALGAYaC_Hy6frBmNLwIOsYbF6zKx86BoK5XAjYgmQQAVhq5TeTDet2Jg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.018284&tid=82&c_sync=1)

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
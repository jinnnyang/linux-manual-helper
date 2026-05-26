---
title: lwres_endhostent_r(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/lwres_endhostent_r"
---

# lwres_endhostent_r(3) - Linux man page

## Name

lwres_gethostbyname, lwres_gethostbyname2, lwres_gethostbyaddr, lwres_gethostent, lwres_sethostent, lwres_endhostent, lwres_gethostbyname_r, lwres_gethostbyaddr_r, lwres_gethostent_r, lwres_sethostent_r, lwres_endhostent_r - lightweight resolver get network host entry

## Synopsis

```
#include <lwres/netdb.h>
```

**struct hostent * lwres_gethostbyname(const char *** *name* **);**
**struct hostent * lwres_gethostbyname2(const char *** *name* **, int** *af* **);**
**struct hostent * lwres_gethostbyaddr(const char *** *addr* **, int** *len* **, int** *type* **);**
**struct hostent * lwres_gethostent(void);**
**void lwres_sethostent(int** *stayopen* **);**
**void lwres_endhostent(void);**
**struct hostent * lwres_gethostbyname_r(const char *** *name* **, struct hostent *** *resbuf* **, char *** *buf* **, int** *buflen* **, int *** *error* **);**
**struct hostent * lwres_gethostbyaddr_r(const char *** *addr* **, int** *len* **, int** *type* **, struct hostent *** *resbuf* **, char *** *buf* **, int** *buflen* **, int *** *error* **);**
**struct hostent * lwres_gethostent_r(struct hostent *** *resbuf* **, char *** *buf* **, int** *buflen* **, int *** *error* **);**
**void lwres_sethostent_r(int** *stayopen* **);**
**void lwres_endhostent_r(void);**

## Description

These functions provide hostname-to-address and address-to-hostname lookups by means of the lightweight resolver. They are similar to the standard **[gethostent](https://linux.die.net/man/3/gethostent)** (3) functions provided by most operating systems. They use a **struct hostent** which is usually defined in *<namedb.h>* .

: 
  ```
  struct  hostent {
          char    *h_name;        /* official name of host */
          char    **h_aliases;    /* alias list */
          int     h_addrtype;     /* host address type */
          int     h_length;       /* length of address */
          char    **h_addr_list;  /* list of addresses from name server */
  };
  #define h_addr  h_addr_list[0]  /* address, for backward compatibility */
  ```

The members of this structure are:

**h_name**
: The official (canonical) name of the host.

**h_aliases**
: A NULL-terminated array of alternate names (nicknames) for the host.

**h_addrtype**
: The type of address being returned - **PF_INET** or **PF_INET6** .

**h_length**
: The length of the address in bytes.

**h_addr_list**
: A **NULL** terminated array of network addresses for the host. Host addresses are returned in network byte order.

For backward compatibility with very old software, **h_addr** is the first address in **h_addr_list.**

**lwres_gethostent()** , **lwres_sethostent()** , **lwres_endhostent()** , **lwres_gethostent_r()** , **lwres_sethostent_r()** and **lwres_endhostent_r()** provide iteration over the known host entries on systems that provide such functionality through facilities like */etc/hosts* or NIS. The lightweight resolver does not currently implement these functions; it only provides them as stub functions that always return failure.

**lwres_gethostbyname()** and **lwres_gethostbyname2()** look up the hostname *name* . **lwres_gethostbyname()** always looks for an IPv4 address while **lwres_gethostbyname2()** looks for an address of protocol family *af* : either **PF_INET** or **PF_INET6** - IPv4 or IPV6 addresses respectively. Successful calls of the functions return a **struct hostent** for the name that was looked up. **NULL** is returned if the lookups by **lwres_gethostbyname()** or **lwres_gethostbyname2()** fail.

Reverse lookups of addresses are performed by **lwres_gethostbyaddr()** . *addr* is an address of length *len* bytes and protocol family *type* - **PF_INET** or **PF_INET6** . **lwres_gethostbyname_r()** is a thread-safe function for forward lookups. If an error occurs, an error code is returned in **error* . *resbuf* is a pointer to a **struct hostent** which is initialised by a successful call to **lwres_gethostbyname_r()** . *buf* is a buffer of length *len* bytes which is used to store the **h_name** , **h_aliases** , and **h_addr_list** elements of the **struct hostent** returned in *resbuf* . Successful calls to **lwres_gethostbyname_r()** return *resbuf* , which is a pointer to the **struct hostent** it created.

**lwres_gethostbyaddr_r()** is a thread-safe function that performs a reverse lookup of address *addr* which is *len* bytes long and is of protocol family *type* - **PF_INET** or **PF_INET6** . If an error occurs, the error code is returned in **error* . The other function parameters are identical to those in **lwres_gethostbyname_r()** . *resbuf* is a pointer to a **struct hostent** which is initialised by a successful call to **lwres_gethostbyaddr_r()** . *buf* is a buffer of length *len* bytes which is used to store the **h_name** , **h_aliases** , and **h_addr_list** elements of the **struct hostent** returned in *resbuf* . Successful calls to **lwres_gethostbyaddr_r()** return *resbuf* , which is a pointer to the **struct hostent()** it created.

## Return Values

The functions **lwres_gethostbyname()** , **lwres_gethostbyname2()** , **lwres_gethostbyaddr()** , and **lwres_gethostent()** return NULL to indicate an error. In this case the global variable **lwres_h_errno** will contain one of the following error codes defined in *<lwres/netdb.h>* :

**HOST_NOT_FOUND**

: The host or address was not found.

**TRY_AGAIN**
: A recoverable error occurred, e.g., a timeout. Retrying the lookup may succeed.

**NO_RECOVERY**
: A non-recoverable error occurred.

**NO_DATA**
: The name exists, but has no address information associated with it (or vice versa in the case of a reverse lookup). The code NO_ADDRESS is accepted as a synonym for NO_DATA for backwards compatibility.

**[lwres_hstrerror](https://linux.die.net/man/3/lwres_hstrerror)** (3) translates these error codes to suitable error messages.

**lwres_gethostent()** and **lwres_gethostent_r()** always return **NULL** .

Successful calls to **lwres_gethostbyname_r()** and **lwres_gethostbyaddr_r()** return *resbuf* , a pointer to the **struct hostent** that was initialised by these functions. They return **NULL** if the lookups fail or if *buf* was too small to hold the list of addresses and names referenced by the **h_name** , **h_aliases** , and **h_addr_list** elements of the **struct hostent** . If *buf* was too small, both **lwres_gethostbyname_r()** and **lwres_gethostbyaddr_r()** set the global variable **errno** to **ERANGE** .

## See Also

**[gethostent](https://linux.die.net/man/3/gethostent)** (3), **[lwres_getipnode](https://linux.die.net/man/3/lwres_getipnode)** (3), **[lwres_hstrerror](https://linux.die.net/man/3/lwres_hstrerror)** (3)

## Bugs

**lwres_gethostbyname()** , **lwres_gethostbyname2()** , **lwres_gethostbyaddr()** and **lwres_endhostent()** are not thread safe; they return pointers to static data and provide error codes through a global variable. Thread-safe versions for name and address lookup are provided by **lwres_gethostbyname_r()** , and **lwres_gethostbyaddr_r()** respectively.

The resolver daemon does not currently support any non-DNS name services such as */etc/hosts* or **NIS** , consequently the above functions don't, either.

## Copyright

Copyright © 2004, 2005, 2007 Internet Systems Consortium, Inc. ("ISC")  
Copyright © 2001 Internet Software Consortium.

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDmISBR23wvbg9NJeSaJbK8&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)
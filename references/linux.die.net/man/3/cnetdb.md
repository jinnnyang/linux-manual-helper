---
title: "cnetdb(3): LCG netdb utilities - Linux man pagetemu"
source: "https://linux.die.net/man/3/cnetdb"
---

# cnetdb(3) - Linux man page

## Name

**Cnetdb** - LCG netdb utilities

## Synopsis

**#include <Cnetdb.h>**

**char *Cgetnetaddress(int** *sock* **, const void *** *sa* **, size_t** *salen* **, int *** *skey* **, const char **** *numeric_out* **, const char **** *name_out* **, int** *flags* **, int** *cflags* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH1tgS_s9Ax0v2zHl3yNxvc&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ99oTXFZ2RVO2eYh-breJAV6uGcfXYH22Wp623RbarHLxZVxyzr6a0qrRKBnmUrRWb1pYpOq3gnHq23ylYylBFLxS8oA)

**Cnetdb** provides several netdb like functions including Cgethostbyname, Cgethostbyaddr, Cgetservbyname, Cgetnameinfo, Cgetaddrinfo, Cgai_strerror which behave in a somewhat similar way to their system netdb counterparts. In addition Cnetdb provides a function called Cgetnetaddress which is currently the only one documented here.

Cgetnetaddress returns a DNS domain name (often called a hostname) given either a network socket, in which case the hostname corresponds to the peer address of the socket, or a sockaddr structure. The name will be returned as a numeric IP address and/or optionaly a DNS domain name.

Exactly one of either **sock** or **sa** must be specified, the other should be set to -1 or NULL respectively. If both are set the behaviour should be considered undefined and may change in the future. If **skey** is NULL the memory for pointers returned by Cgetnetaddress will be dynamically allocated and it is the responsibility of the caller to free them when done. If not NULL **skey** should point to an int which is initially set to a value of -1. The memory used to store the results returned by Cgetnetaddress will be allocated internally and will be reused during subsequent calls to Cgetnetaddress from the same thread and that share the same value of **skey** .

If **numeric_out** or **name_out** are not NULL the char pointer which they reference will be reset to a pointer to a character array containig the numeric or domain name address to be returned by the function. The output will be NULL if the function is unable to find an IP or domain name. **flags** accepts the same bitmaped flags that can be set for getnameinfo(). **cflags** accepts bitmaped flags which are unique to Cgetnetaddress.

If **NI_NUMERICHOST** is specified in **flags** no attempt is made to obtain a domain name. If **NI_NAMEREQD** is specified nothing is returned unless a domain name address can be determined. **NI_NUMERICHOST** and **NI_NAMEREQD** are mutually exclusive. Other **flags** options may be set and will have the effect described for getnameinfo().

**cflags** may take the bitmaped flags **CNA_WANTLOOPBACK** , **CNA_NOFWDLOOKUP** and **CNA_FWDLOOKUP** .

By default if the address to be returned is determined to be the loopback address any domain name returned will be that of the local machine. If **CNA_WANTLOOPBACK** is specified any domain name returned will be that associated with the loopback address, usually localhost.localdomain.

A forward lookup verification of the domain name may be optionally specified with the **CNA_FWDLOOKUP** flag. The forward lookup means that one of the address to which a domain name resolves must match the address passed to Cgetnetaddress. If the match failes the domain name will be considered to not be available. By default, or if the option **CNA_NOFWDLOOKUP** is passed in **cflags** , the forward lookup check is not performed or required. The behavior if both **CNA_FWDLOOKUP** and **CNA_NOFWDLOOKUP** are specified is undefined.

## Return Value

Cgetnetaddress() returns a pointer to the domain name, if available, or otherwise to the numeric IP address, if available. If neither is available NULL is returned.

## See Also

***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* , ***[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3)* , ***[getservbyname](https://linux.die.net/man/3/getservbyname)** (3)* , ***[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3)* , ***[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3)* , ***[gai_strerror](https://linux.die.net/man/3/gai_strerror)** (3)*

## Author

**LCG Grid Deployment** Team and **DPM** Team <[hep-service-dpm@cern.ch](mailto:hep-service-dpm@cern.ch)>
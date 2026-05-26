---
title: getent(1) - Linux man page
source: "https://linux.die.net/man/1/getent"
---

# getent(1) - Linux man page

## Name

getent - get entries from Name Service Switch libraries

## Synopsis

**getent** *database* [ *key* ...]

## Description

The **getent** command displays entries from databases supported by the Name Service Switch libraries, which are configured in */etc/nsswitch.conf* . If one or more *key* arguments are provided, then only the entries that match the supplied keys will be displayed. Otherwise, if no *key* is provided, all entries will be displayed (unless the database does not support enumeration).

The *database* may be any of those supported by the GNU C Library, listed below:

> **ahosts**
> : When no *key* is provided, use ***[sethostent](https://linux.die.net/man/3/sethostent)** (3)* , ***[gethostent](https://linux.die.net/man/3/gethostent)** (3)* , and ***[endhostent](https://linux.die.net/man/3/endhostent)** (3)* to enumerate the hosts database. This is identical to using **hosts** . When one or more *key* arguments are provided, pass each *key* in succession to ***[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3)* with the address family **AF_UNSPEC** , enumerating each socket address structure returned.
> 
> **ahostsv4**
> : Same as **ahosts** , but use the address family **AF_INET** .
> 
> **ahostsv6**
> : Same as **ahosts** , but use the address family **AF_INET6** . The call to ***[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3)* in this case includes the **AI_V4MAPPED** flag.
> 
> **aliases**
> : When no *key* is provided, use ***[setaliasent](https://linux.die.net/man/3/setaliasent)** (3)* , ***[getaliasent](https://linux.die.net/man/3/getaliasent)** (3)* , and ***[endaliasent](https://linux.die.net/man/3/endaliasent)** (3)* to enumerate the aliases database. When one or more *key* arguments are provided, pass each *key* in succession to ***[getaliasbyname](https://linux.die.net/man/3/getaliasbyname)** (3)* and display the result.
> 
> **ethers**
> : When one or more *key* arguments are provided, pass each *key* in succession to ***[ether_aton](https://linux.die.net/man/3/ether_aton)** (3)* and ***[ether_hostton](https://linux.die.net/man/3/ether_hostton)** (3)* until a result is obtained, and display the result. Enumeration is not supported on **ethers** , so a *key* must be provided.
> 
> **group**
> : When no *key* is provided, use ***[setgrent](https://linux.die.net/man/3/setgrent)** (3)* , ***[getgrent](https://linux.die.net/man/3/getgrent)** (3)* , and ***[endgrent](https://linux.die.net/man/3/endgrent)** (3)* to enumerate the group database. When one or more *key* arguments are provided, pass each numeric *key* to ***[getgrgid](https://linux.die.net/man/3/getgrgid)** (3)* and each nonnumeric *key* to ***[getgrnam](https://linux.die.net/man/3/getgrnam)** (3)* and display the result.
> 
> **gshadow**
> : When no *key* is provided, use ***setsgent** (3)* , ***getsgent** (3)* , and ***endsgent** (3)* to enumerate the gshadow database. When one or more *key* arguments are provided, pass each *key* in succession to ***getsgnam** (3)* and display the result.
> 
> **hosts**
> : When no *key* is provided, use ***[sethostent](https://linux.die.net/man/3/sethostent)** (3)* , ***[gethostent](https://linux.die.net/man/3/gethostent)** (3)* , and ***[endhostent](https://linux.die.net/man/3/endhostent)** (3)* to enumerate the hosts database. When one or more *key* arguments are provided, pass each *key* to ***[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3)* or ***[gethostbyname2](https://linux.die.net/man/3/gethostbyname2)** (3)* , depending on whether a call to ***[inet_pton](https://linux.die.net/man/3/inet_pton)** (3)* indicates that the *key* is an IPv6 or IPv4 address or not, and display the result.
> 
> **initgroups**
> : When one or more *key* arguments are provided, pass each *key* in succession to ***[getgrouplist](https://linux.die.net/man/3/getgrouplist)** (3)* and display the result. Enumeration is not supported on **initgroups** , so a *key* must be provided.
> 
> **netgroup**
> : When one *key* is provided, pass the *key* to ***[setnetgrent](https://linux.die.net/man/3/setnetgrent)** (3)* and, using ***[getnetgrent](https://linux.die.net/man/3/getnetgrent)** (3)* display the resulting string triple ( *hostname* , *username* , *domainname* ). Alternatively, three *keys* may be provided, which are interpreted as the *hostname* , *username* and *domainname* to match to a netgroup name via ***[innetgr](https://linux.die.net/man/3/innetgr)** (3)* . Enumeration is not supported on **netgroup** , so either one or three *keys* must be provided.
> 
> **networks**
> : When no *key* is provided, use ***[setnetent](https://linux.die.net/man/3/setnetent)** (3)* , ***[getnetent](https://linux.die.net/man/3/getnetent)** (3)* , and ***[endnetent](https://linux.die.net/man/3/endnetent)** (3)* to enumerate the networks database. When one or more *key* arguments are provided, pass each numeric *key* to ***[getnetbyaddr](https://linux.die.net/man/3/getnetbyaddr)** (3)* and each nonnumeric *key* to ***[getnetbyname](https://linux.die.net/man/3/getnetbyname)** (3)* and display the result.
> 
> **passwd**
> : When no *key* is provided, use ***[setpwent](https://linux.die.net/man/3/setpwent)** (3)* , ***[getpwent](https://linux.die.net/man/3/getpwent)** (3)* , and ***[endpwent](https://linux.die.net/man/3/endpwent)** (3)* to enumerate the passwd database. When one or more *key* arguments are provided, pass each numeric *key* to ***[getpwuid](https://linux.die.net/man/3/getpwuid)** (3)* and each nonnumeric *key* to ***[getpwnam](https://linux.die.net/man/3/getpwnam)** (3)* and display the result.
> 
> **protocols**
> : When no *key* is provided, use ***[setprotoent](https://linux.die.net/man/3/setprotoent)** (3)* , ***[getprotoent](https://linux.die.net/man/3/getprotoent)** (3)* , and ***[endprotoent](https://linux.die.net/man/3/endprotoent)** (3)* to enumerate the protocols database. When one or more *key* arguments are provided, pass each numeric *key* to ***[getprotobynumber](https://linux.die.net/man/3/getprotobynumber)** (3)* and each nonnumeric *key* to ***[getprotobyname](https://linux.die.net/man/3/getprotobyname)** (3)* and display the result.
> 
> **rpc**
> : When no *key* is provided, use ***[setrpcent](https://linux.die.net/man/3/setrpcent)** (3)* , ***[getrpcent](https://linux.die.net/man/3/getrpcent)** (3)* , and ***[endrpcent](https://linux.die.net/man/3/endrpcent)** (3)* to enumerate the rpc database. When one or more *key* arguments are provided, pass each numeric *key* to ***[getrpcbynumber](https://linux.die.net/man/3/getrpcbynumber)** (3)* and each nonnumeric *key* to ***[getrpcbyname](https://linux.die.net/man/3/getrpcbyname)** (3)* and display the result.
> 
> **services**
> : When no *key* is provided, use ***[setservent](https://linux.die.net/man/3/setservent)** (3)* , ***[getservent](https://linux.die.net/man/3/getservent)** (3)* , and ***[endservent](https://linux.die.net/man/3/endservent)** (3)* to enumerate the services database. When one or more *key* arguments are provided, pass each numeric *key* to ***getservbynumber** (3)* and each nonnumeric *key* to ***[getservbyname](https://linux.die.net/man/3/getservbyname)** (3)* and display the result.
> 
> **shadow**
> : When no *key* is provided, use ***[setspent](https://linux.die.net/man/3/setspent)** (3)* , ***[getspent](https://linux.die.net/man/3/getspent)** (3)* , and ***[endspent](https://linux.die.net/man/3/endspent)** (3)* to enumerate the shadow database. When one or more *key* arguments are provided, pass each *key* in succession to ***[getspnam](https://linux.die.net/man/3/getspnam)** (3)* and display the result.

## Exit Status

One of the following exit values can be returned by **getent** :

> 1. Command completed successfully.
> 2. Missing arguments, or *database* unknown.
> 3. One or more supplied *key* could not be found in the *database* .
> 4. Enumeration not supported on this *database* .

## See Also

***[nsswitch.conf](https://linux.die.net/man/5/nsswitch.conf)** (5)*

## Referenced By

**[lbdbq](https://linux.die.net/man/1/lbdbq)** (1), **[schroot-script-config](https://linux.die.net/man/5/schroot-script-config)** (5)
---
title: libbind-getnameinfo(3) - Linux man page
source: "https://linux.die.net/man/3/libbind-getnameinfo"
---

# libbind-getnameinfo(3) - Linux man page

## Name

**getnameinfo** - address-to-name translation in protocol-independent manner

## Synopsis

**#include <[sys/socket.h](https://linux.die.net/include/sys/socket.h)>  
#include <[netdb.h](https://linux.die.net/include/netdb.h)>**

*int*

**getnameinfo** ( *const struct sockaddr *sa* , *socklen_t salen* , *char *host* , *size_t hostlen* , *char *serv* , *size_t servlen* , *int flags* );

: 
  ## Description

The **getnameinfo** () function is defined for protocol-independent address-to-nodename translation. It performs functionality of **[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3) and **[getservbyport](https://linux.die.net/man/3/getservbyport)** (3) in more sophisticated manner.

The *sa* arguement is a pointer to a generic socket address structure of size *salen* . The arguements *host* and *serv* are pointers to buffers to hold the return values. Their sizes are specified by *hostlen* and *servlen* repectively. Either *host* or *serv* may be NULL if the hostname or service name is not required.

The *flags* arguement modifies the behaviour of **getnameinfo** () as follows:

If NI_NOFQDN is set only the unqualified hostname is returned for local fully qualified names.

If NI_NUMERICHOST is set then the numeric form of the hostname is returned.

If NI_NAMEREQD is set, then a error is returned if the hostname cannot be looked up.

If NI_NUMERICSERV is set then the service is returned in numeric form.

If NI_DGRAM is set then the service is UDP based rather than TCP based.

## See Also

**[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3), **[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3), **[getservbyport](https://linux.die.net/man/3/getservbyport)** (3), **[hosts](https://linux.die.net/man/5/hosts)** (5), **[services](https://linux.die.net/man/5/services)** (5), **[hostname](https://linux.die.net/man/7/hostname)** (7), **[named](https://linux.die.net/man/8/named)** (8)

R. Gilligan, S. Thomson, J. Bound, and W. Stevens, ''Basic Socket Interface Extensions for IPv6,'' RFC2133, April 1997.

## Standards

The **getaddrinfo** () function is defined IEEE POSIX 1003.1g draft specification, and documented in ''Basic Socket Interface Extensions for IPv6'' (RFC2133).

BSD January 11, 1999 BSD
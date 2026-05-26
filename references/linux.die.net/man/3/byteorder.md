---
title: byteorder(3) - Linux man page
source: "https://linux.die.net/man/3/byteorder"
---

# byteorder(3) - Linux man page

## Name

htonl, htons, ntohl, ntohs - convert values between host and network byte order

## Synopsis

```
#include <arpa/inet.h>
uint32_t htonl(uint32_t hostlong);
uint16_t htons(uint16_t hostshort);
uint32_t ntohl(uint32_t netlong);
uint16_t ntohs(uint16_t netshort);
```

## Description

The **htonl** () function converts the unsigned integer *hostlong* from host byte order to network byte order.

The **htons** () function converts the unsigned short integer *hostshort* from host byte order to network byte order.

The **ntohl** () function converts the unsigned integer *netlong* from network byte order to host byte order.

The **ntohs** () function converts the unsigned short integer *netshort* from network byte order to host byte order.

On the i386 the host byte order is Least Significant Byte first, whereas the network byte order, as used on the Internet, is Most Significant Byte first.

## Conforming to

POSIX.1-2001.

Some systems require the inclusion of *<[netinet/in.h](https://linux.die.net/include/netinet/in.h)>* instead of *<[arpa/inet.h](https://linux.die.net/include/arpa/inet.h)>* .

## See Also

***[endian](https://linux.die.net/man/3/endian)** (3)* , ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* , ***[getservent](https://linux.die.net/man/3/getservent)** (3)*

## Referenced By

**[inet_addr](https://linux.die.net/man/3/inet_addr)** (3), **[ip](https://linux.die.net/man/7/ip)** (7), **[pmdacachestorekey](https://linux.die.net/man/3/pmdacachestorekey)** (3), **[unstr](https://linux.die.net/man/1/unstr)** (1)
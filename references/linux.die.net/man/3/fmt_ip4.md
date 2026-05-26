---
title: fmt_ip4(3) - Linux man page
source: "https://linux.die.net/man/3/fmt_ip4"
---

# fmt_ip4(3) - Linux man page

## Name

fmt_ip4 - write a formatted ASCII representation of an IPv4 number

## Syntax

**#include <ip4.h>**

unsigned int **fmt_ip4** (char * *dest* ,const char *ip* [4]);

## Description

fmt_ip4 formats an IPv4 number in dotted-decimal ASCII representation from *ip* and writes the result into *dest* . It returns the number of bytes written.

If *dest* equals FMT_LEN (i.e. is zero), fmt_ip4 returns the number of bytes it would have written.

fmt_ip4 does not append \0.

For convenience, ip4.h defines the integer IP4_FMT to be big enough to contain every possible fmt_ip4 output plus \0.

## Example

#include <ip4.h>

char buf[IP4_FMT];  
char ip[4];  
buf[fmt_ip4(buf,ip)]=0;

## See Also

***[scan_ip4](https://linux.die.net/man/3/scan_ip4)** (3)* , ***[fmt_ip6](https://linux.die.net/man/3/fmt_ip6)** (3)* , ***[inet_ntop](https://linux.die.net/man/3/inet_ntop)** (3)*

## Referenced By

**[fmt_ip6c](https://linux.die.net/man/3/fmt_ip6c)** (3), **[fmt_ip6if](https://linux.die.net/man/3/fmt_ip6if)** (3), **[fmt_ip6ifc](https://linux.die.net/man/3/fmt_ip6ifc)** (3)
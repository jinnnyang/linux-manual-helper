---
title: dns_ip6_packet(3) - Linux man page
source: "https://linux.die.net/man/3/dns_ip6_packet"
---

# dns_ip6_packet(3) - Linux man page

## Name

dns_ip6_packet - extract IPv6 address from DNS answer packet

## Syntax

**#include <dns.h>**

int **dns_ip6_packet** (stralloc* *out* ,const char* *buf* , unsigned int *len* );

## Description

dns_ip6_packet is a low-level component of dns_ip6, designed to support asynchronous DNS lookups. It reads a DNS packet of length *len* from *buf* , extracts IPv4 and IPv6 addresses from the answer section of the packet, puts the addresses into *out* , and returns 0 or -1 the same way as dns_ip6.

## See Also

***[dns_ip6](https://linux.die.net/man/3/dns_ip6)** (3)* , ***[dns_ip4_packet](https://linux.die.net/man/3/dns_ip4_packet)** (3)*

## Referenced By

**[dns_ip6_qualify](https://linux.die.net/man/3/dns_ip6_qualify)** (3)
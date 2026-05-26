---
title: dns_txt_packet(3) - Linux man page
source: "https://linux.die.net/man/3/dns_txt_packet"
---

# dns_txt_packet(3) - Linux man page

## Name

dns_txt_packet - extract TXT records from DNS answer packet

## Syntax

**#include <dns.h>**

int **dns_txt_packet** (stralloc* *out* ,const char* *buf* , unsigned int *len* );

## Description

dns_txt_packet is a low-level component of dns_txt, designed to support asynchronous DNS lookups. It reads a DNS packet of length *len* from *buf* , extracts the TXT records from the answer section of the packet, puts the result into *out* , and returns 0 or -1 the same way as dns_txt.

## See Also

***[dns_txt](https://linux.die.net/man/3/dns_txt)** (3)*
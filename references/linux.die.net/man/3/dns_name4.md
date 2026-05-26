---
title: "dns_name4(3): look up host name - Linux man page"
source: "https://linux.die.net/man/3/dns_name4"
---

# dns_name4(3) - Linux man page

## Name

dns_name4 - look up host name

## Syntax

**#include <dns.h>**

int **dns_name4** (stralloc* *out* ,const char* *ip* [4]);

## Description

dns_name4 looks up the domain name for the 4-byte IP address in *ip* . It puts the (first) domain name into *out* and returns 0. If the relevant in-addr.arpa domain does not exist in DNS, or has no PTR records, *out* will be empty.

If dns_name4 has trouble with the DNS lookup or runs out of memory, it returns -1, setting errno appropriately. It may or may not change *out* .

## See Also

***[dns_name_packet](https://linux.die.net/man/3/dns_name_packet)** (3)* , ***[dns_name4_domain](https://linux.die.net/man/3/dns_name4_domain)** (3)* , ***[dns_name6](https://linux.die.net/man/3/dns_name6)** (3)* , ***[dns_ip4](https://linux.die.net/man/3/dns_ip4)** (3)*
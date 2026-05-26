---
title: "ip6tables-restore-1.4.7(8): Restore IPv6 Tables - Linux man page"
source: "https://linux.die.net/man/8/ip6tables-restore-1.4.7"
---

# ip6tables-restore-1.4.7(8) - Linux man page

## Name

ip6tables-restore -- Restore IPv6 Tables

## Synopsis

**ip6tables-restore** [ **-c** ] [ **-n** ]

## Description

**ip6tables-restore** is used to restore IPv6 Tables from data specified on STDIN. Use I/O redirection provided by your shell to read from a file

**-c** , **--counters**
: restore the values of all packet and byte counters

**-n** , **--noflush**
don't flush the previous contents of the table. If not specified,
: **ip6tables-restore** flushes (deletes) all previous contents of the respective IPv6 Table.

## Bugs

None known as of iptables-1.2.1 release

## Authors

Harald Welte <[laforge@gnumonks.org](mailto:laforge@gnumonks.org)>  
Andras Kis-Szabo <[kisza@sch.bme.hu](mailto:kisza@sch.bme.hu)>

## See Also

***ip6tables-save** (8)* , ***[ip6tables](https://linux.die.net/man/8/ip6tables)** (8)*

The iptables-HOWTO, which details more iptables usage, the NAT-HOWTO, which details NAT, and the netfilter-hacking-HOWTO which details the internals.
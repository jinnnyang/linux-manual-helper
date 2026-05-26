---
title: "iptables-save(8): Save IP Tables - Linux man page"
source: "https://linux.die.net/man/8/iptables-save"
---

# iptables-save(8) - Linux man page

## Name

iptables-save - Save IP Tables

## Synopsis

**iptables-save** [-c] [-t table]

## Description

**iptables-save** is used to dump the contents of an IP Table in easily parseable format to STDOUT. Use I/O-redirection provided by your shell to write to a file.

**-c** , **--counters**
: include the current values of all packet and byte counters in the output

**-t** , **--table tablename**
restrict output to only one table. If not specified, output includes all
: available tables.

## Bugs

None known as of iptables-1.2.1 release

## Author

Harald Welte <[laforge@gnumonks.org](mailto:laforge@gnumonks.org)>

## See Also

***[iptables-restore](https://linux.die.net/man/8/iptables-restore)** (8)* , ***[iptables](https://linux.die.net/man/8/iptables)** (8)*

The iptables-HOWTO, which details more iptables usage, the NAT-HOWTO, which details NAT, and the netfilter-hacking-HOWTO which details the internals.

## Referenced By

**[arptables](https://linux.die.net/man/8/arptables)** (8), **[ferm](https://linux.die.net/man/1/ferm)** (1), **[ip6tables](https://linux.die.net/man/8/ip6tables)** (8), **[ip6tables-1.4.7](https://linux.die.net/man/8/ip6tables-1.4.7)** (8), **[iptables-1.4.7](https://linux.die.net/man/8/iptables-1.4.7)** (8), **[iptables-restore-1.4.7](https://linux.die.net/man/8/iptables-restore-1.4.7)** (8), **[iptables-xml-1.4.7](https://linux.die.net/man/8/iptables-xml-1.4.7)** (8)
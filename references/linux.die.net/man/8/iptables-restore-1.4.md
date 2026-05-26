---
title: "iptables-restore-1.4.7(8): Restore IP Tables - Linux man page"
source: "https://linux.die.net/man/8/iptables-restore-1.4.7"
---

# iptables-restore-1.4.7(8) - Linux man page

## Name

iptables-restore -- Restore IP Tables

## Synopsis

**iptables-restore** [ **-c** ] [ **-n** ]

## Description

**iptables-restore** is used to restore IP Tables from data specified on STDIN. Use I/O redirection provided by your shell to read from a file

**-c** , **--counters**
: restore the values of all packet and byte counters

**-n** , **--noflush**
: don't flush the previous contents of the table. If not specified, **iptables-restore** flushes (deletes) all previous contents of the respective IP Table.

## Bugs

None known as of iptables-1.2.1 release

## Author

Harald Welte <[laforge@gnumonks.org](mailto:laforge@gnumonks.org)>

## See Also

***[iptables-save](https://linux.die.net/man/8/iptables-save)** (8)* , ***[iptables](https://linux.die.net/man/8/iptables)** (8)*

The iptables-HOWTO, which details more iptables usage, the NAT-HOWTO, which details NAT, and the netfilter-hacking-HOWTO which details the internals.
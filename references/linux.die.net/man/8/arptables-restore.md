---
title: "arptables-restore(8): Restore ARP Tables - Linux man page"
source: "https://linux.die.net/man/8/arptables-restore"
---

# arptables-restore(8) - Linux man page

## Name

arptables-restore - Restore ARP Tables

## Synopsis

**arptables-restore** [-c] [-n]

## Description

**arptables-restore** is used to restore ARP Tables from data specified on STDIN. Use I/O redirection provided by your shell to read from a file

**-c** , **--counters**
: restore the values of all packet and byte counters

**-n** , **--noflush**
don't flush the previous contents of the table. If not specified,
: **arptables-restore** flushes (deletes) all previous contents of the respective IP Table.

## Bugs

None known as of arptables-jf-0.0.0 release

## Author

Harald Welte <[laforge@gnumonks.org](mailto:laforge@gnumonks.org)>

## See Also

***[arptables-save](https://linux.die.net/man/8/arptables-save)** (8)* , ***[arptables](https://linux.die.net/man/8/arptables)** (8)*
---
title: "arptables-save(8): Save ARP Tables - Linux man page"
source: "https://linux.die.net/man/8/arptables-save"
---

# arptables-save(8) - Linux man page

## Name

arptables-save - Save ARP Tables

## Synopsis

**arptables-save** [-c] [-t table]

## Description

**arptables-save** is used to dump the contents of an ARP Table in easily parseable format to STDOUT. Use I/O-redirection provided by your shell to write to a file.

**-c** , **--counters**
: include the current values of all packet and byte counters in the output

**-t** , **--table tablename**
restrict output to only one table. If not specified, output includes all
: available tables.

## Bugs

None known as of arptables-jf-0.0.0 release

## Author

Harald Welte <[laforge@gnumonks.org](mailto:laforge@gnumonks.org)>

## See Also

***[arptables-restore](https://linux.die.net/man/8/arptables-restore)** (8)* , ***[arptables](https://linux.die.net/man/8/arptables)** (8)*
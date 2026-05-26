---
title: ip6tables-save-1.4.7(8) - Linux man page
source: "https://linux.die.net/man/8/ip6tables-save-1.4.7"
---

# ip6tables-save-1.4.7(8) - Linux man page

## Name

ip6tables-save -- dump iptables rules to stdout

## Synopsis

**ip6tables-save** [ **-M** *modprobe* ] [ **-c** ] [ **-t** *table*

## Description

**ip6tables-save** is used to dump the contents of an IPv6 Table in easily parseable format to STDOUT. Use I/O-redirection provided by your shell to write to a file.

**-M** *modprobe_program*
: Specify the path to the modprobe program. By default, iptables-save will inspect /proc/sys/kernel/modprobe to determine the executable's path.

**-c** , **--counters**
: include the current values of all packet and byte counters in the output

**-t** , **--table** *tablename*
: restrict output to only one table. If not specified, output includes all available tables.

## Bugs

None known as of iptables-1.2.1 release

## Authors

Harald Welte <[laforge@gnumonks.org](mailto:laforge@gnumonks.org)>  
Andras Kis-Szabo <[kisza@sch.bme.hu](mailto:kisza@sch.bme.hu)>

## See Also

***ip6tables-restore** (8)* , ***[ip6tables](https://linux.die.net/man/8/ip6tables)** (8)*

The iptables-HOWTO, which details more iptables usage, the NAT-HOWTO, which details NAT, and the netfilter-hacking-HOWTO which details the internals.
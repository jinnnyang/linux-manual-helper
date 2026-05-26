---
title: "ipsec_look(8): quick summary of Openswan status - Linux man page"
source: "https://linux.die.net/man/8/ipsec_look"
---

# ipsec_look(8) - Linux man page

## Name

ipsec_look - get a quick summary of Openswan status

## Synopsis

**ipsec** *look*

## Description

*Look* is used to get a quick overview of what the status of Openswan is. It is the equivalent to running the commands *ipsec eroute* , *ipsec spigrp* , *ipsec tncfg* , *ipsec spi* and *netstat -rn* . However a bit of processing is done to combine the outputs.

Some of the above commands, and there for *ipsec look* , are only supported with the KLIPS or MAST stack, and will give errors when used on BSD, Windows or Linux with NETKEY.

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_tncfg](https://linux.die.net/man/8/ipsec_tncfg)** (8), **[ipsec_spi](https://linux.die.net/man/8/ipsec_spi)** (8), **[ipsec_spigrp](https://linux.die.net/man/8/ipsec_spigrp)** (8), **[ipsec_eroute](https://linux.die.net/man/5/ipsec_eroute)** (5), **[netstat](https://linux.die.net/man/8/netstat)** (8).

## History

Man page written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael Richardson. Original program written by Henry Spencer.
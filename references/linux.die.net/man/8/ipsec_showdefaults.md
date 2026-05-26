---
title: "ipsec_showdefaults(8): %defaultroute defaults - Linux man page"
source: "https://linux.die.net/man/8/ipsec_showdefaults"
---

# ipsec_showdefaults(8) - Linux man page

## Name

ipsec_showdefaults - show %defaultroute defaults

## Synopsis

**ipsec** *showdefaults*

## Description

*Showdefaults* outputs (on standard output) a terse description of the defaults used by the **%defaultroute** facilities in **[ipsec_auto](https://linux.die.net/man/8/ipsec_auto)** (8) and **[ipsec_manual](https://linux.die.net/man/8/ipsec_manual)** (8).

Beware that the exact output format is subject to change.

## Diagnostics

Normal exit status is 0. If no defaults are available, i.e. the **interfaces** parameter in **config setup** is not **%defaultroute** , produces a message on standard error and exits with status 1.

## Files

/var/run/pluto/ipsec.info

## History

Written for the Linux FreeS/WAN project < **[http://www.freeswan.org](http://www.freeswan.org/)** > by Henry Spencer.

## Referenced By

**[ipsec](https://linux.die.net/man/8/ipsec)** (8)
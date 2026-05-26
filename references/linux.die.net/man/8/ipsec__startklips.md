---
title: ipsec__startklips(8) - Linux man page
source: "https://linux.die.net/man/8/ipsec__startklips"
---

# ipsec__startklips(8) - Linux man page

## Name

ipsec__startklips - internal script to bring up kernel components

## Description

*_startklips* brings up the Openswan kernel component. This involves loading any required modules, and in the case of KLIPS or MAST, attaching and configuring the ipsecX pseudo-devices in and attaching the pseudo-devices to the physical devices.

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_tncfg](https://linux.die.net/man/8/ipsec_tncfg)** (8).

## History

Man page written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael Richardson. Original program by Henry Spencer.
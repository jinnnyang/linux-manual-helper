---
title: "ipsec__plutorun(8): start pluto - Linux man page"
source: "https://linux.die.net/man/8/ipsec__plutorun"
---

# ipsec__plutorun(8) - Linux man page

## Name

ipsec__plutorun - internal script to start pluto

## Description

*_plutorun* is called by **_realsetup** to configure and bring up ****[ipsec_pluto](https://linux.die.net/man/8/ipsec_pluto)** (8).** It calls **_plutoload** to invoke pluto, and watches to makes sure that pluto is restarted if it fails.

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_setup](https://linux.die.net/man/8/ipsec_setup)** (8), **[ipsec__realsetup](https://linux.die.net/man/8/ipsec__realsetup)** (8), **[ipsec__plutoload](https://linux.die.net/man/8/ipsec__plutoload)** (8), **[ipsec_pluto](https://linux.die.net/man/8/ipsec_pluto)** (8).

## History

Man page written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael Richardson. Original program written by Henry Spencer.
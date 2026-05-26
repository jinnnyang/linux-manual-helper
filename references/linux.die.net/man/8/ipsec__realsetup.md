---
title: ipsec__realsetup(8) - Linux man page
source: "https://linux.die.net/man/8/ipsec__realsetup"
---

# ipsec__realsetup(8) - Linux man page

## Name

ipsec__realsetup - internal routine to start Openswan.

## Description

*_realsetup* is called by the system init scripts to start the Openswan system. It starts the appropriate kernel stack, such as **KLIPS** or **NETKEY** and **pluto** (the userspace keying component).

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **ipsec__klipsstart** (8), **[ipsec__plutorun](https://linux.die.net/man/8/ipsec__plutorun)** (8).

## History

Man page written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael Richardson. Original program by Henry Spencer.

## Referenced By

**[ipsec__plutoload](https://linux.die.net/man/8/ipsec__plutoload)** (8)
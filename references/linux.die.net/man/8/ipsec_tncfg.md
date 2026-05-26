---
title: "ipsec_tncfg(8): change KLIPS virtual interfaces - Linux man page"
source: "https://linux.die.net/man/8/ipsec_tncfg"
---

# ipsec_tncfg(8) - Linux man page

## Name

ipsec_tncfg - manipulate KLIPS virtual interfaces

## Synopsis

**ipsec** tncfg

: ipsec tncfg --create *virtual*  
  ipsec tncfg --delete *virtual*  
  ipsec tncfg --attach --virtual *virtual* --physical *physical*  
  ipsec tncfg --detach --virtual *virtual*  
  ipsec tncfg --clear  
  ipsec tncfg --version  
  ipsec tncfg --help

## Obsolete

Note that tncfg is only supported on the classic KLIPS stack. It is not supported on any other stack and will be completely removed in future versions. A replacement command still needs to be designed

## Description

The historical use of *tncfg* is to attach/detach IPsec virtual interfaces (e.g. ipsec0) to/from physical interfaces (e.g. eth0) through which packets will be forwarded once processed by KLIPS.

The modern use of tncfg is to create and delete virtual interfaces known as mastXXX. mast stands for Mooring and XXX.

The form with no additional arguments lists the contents of /proc/net/ipsec_tncfg. The format of /proc/net/ipsec_tncfg is discussed in **[ipsec_tncfg](https://linux.die.net/man/5/ipsec_tncfg)** (5).

The **--attach** form attaches the *virtual* interface to the *physical* one.

The **--detach** form detaches the *virtual* interface from whichever physical interface it is attached to.

The **--clear** form clears all the *virtual* interfaces from whichever physical interfaces they were attached to.

Virtual interfaces typically have names like **ipsec0** or **mast0** while physical interfaces typically have names like **eth0** or **ppp0** .

## Examples

**ipsec tncfg --create mast12**

: creates the mast12 device.

**ipsec tncfg --create ipsec4**
: creates an ipsec4 device, but does not attach it.

**ipsec tncfg --attach --virtual ipsec0 --physical eth0**
: attaches the **ipsec0** virtual device to the **eth0** physical device.

## Files

/proc/net/ipsec_tncfg, /usr/local/bin/ipsec

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_manual](https://linux.die.net/man/8/ipsec_manual)** (8), **[ipsec_eroute](https://linux.die.net/man/8/ipsec_eroute)** (8), **[ipsec_spi](https://linux.die.net/man/8/ipsec_spi)** (8), **[ipsec_spigrp](https://linux.die.net/man/8/ipsec_spigrp)** (8), **[ipsec_klipsdebug](https://linux.die.net/man/8/ipsec_klipsdebug)** (8), **[ipsec_tncfg](https://linux.die.net/man/5/ipsec_tncfg)** (5)

## History

Written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Richard Guy Briggs.

## Referenced By

**[ipsec__startklips](https://linux.die.net/man/8/ipsec__startklips)** (8), **[ipsec__startnetkey](https://linux.die.net/man/8/ipsec__startnetkey)** (8), **[ipsec_ipsec_pluto](https://linux.die.net/man/8/ipsec_ipsec_pluto)** (8), **[ipsec_ipsec_spi](https://linux.die.net/man/8/ipsec_ipsec_spi)** (8), **[ipsec_klipsdebug](https://linux.die.net/man/5/ipsec_klipsdebug)** (5), **[ipsec_look](https://linux.die.net/man/8/ipsec_look)** (8), **[ipsec_pf_key](https://linux.die.net/man/5/ipsec_pf_key)** (5), **[ipsec_pf_key](https://linux.die.net/man/8/ipsec_pf_key)** (8), **[ipsec_pluto](https://linux.die.net/man/8/ipsec_pluto)** (8), **[ipsec_version](https://linux.die.net/man/5/ipsec_version)** (5)
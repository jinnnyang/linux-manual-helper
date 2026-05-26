---
title: "ipsec_version(5): lists KLIPS version info - Linux man page"
source: "https://linux.die.net/man/5/ipsec_version"
---

# ipsec_version(5) - Linux man page

## Name

ipsec_version - lists KLIPS version information

## Synopsis

**cat** */proc/net/ipsec_version*

## Obsolete

Note that ipsec_version is only supported on the classic KLIPS stack. It is not supported on any other stack.

## Description

/proc/net/ipsec_version is a read-only file which lists the currently running KLIPS version information.

## Examples

**FreeS/WAN version: 1.4**

shows that the currently loaded **KLIPS** is from **FreeS/WAN 1.4.**

## Files

/proc/net/ipsec_version

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_manual](https://linux.die.net/man/8/ipsec_manual)** (8), **[ipsec_eroute](https://linux.die.net/man/5/ipsec_eroute)** (5), **[ipsec_spi](https://linux.die.net/man/5/ipsec_spi)** (5), **[ipsec_spigrp](https://linux.die.net/man/5/ipsec_spigrp)** (5), **[ipsec_klipsdebug](https://linux.die.net/man/5/ipsec_klipsdebug)** (5), **[ipsec_tncfg](https://linux.die.net/man/8/ipsec_tncfg)** (8), **[ipsec_pf_key](https://linux.die.net/man/5/ipsec_pf_key)** (5)

## History

Written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Richard Guy Briggs.

## Referenced By

**[ipsec_ipsec_spi](https://linux.die.net/man/5/ipsec_ipsec_spi)** (5), **[ipsec_pf_key](https://linux.die.net/man/8/ipsec_pf_key)** (8), **[ipsec_tncfg](https://linux.die.net/man/5/ipsec_tncfg)** (5)
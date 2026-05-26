---
title: ipsec_trap_sendcount(5) - Linux man page
source: "https://linux.die.net/man/5/ipsec_trap_sendcount"
---

# ipsec_trap_sendcount(5) - Linux man page

## Name

trap_sendcount - KLIPS statistic on number of successful ACQUIREs

## Synopsis

**cat** */proc/net/ipsec/stats/trap_sendcount*

## Obsolete

Note that trap_sendcount is only supported on the classic KLIPS stack. It is not supported on any other stack and will be completely removed in future versions. A replacement command still needs to be designed

## Description

/proc/net/ipsec/stats/trap_sendcount is a read-only file. It contains a hexadecimal number which records the number of successful PF_ACQUIRE messages that were sent.

## Files

/proc/net/ipsec/stats/trap_sendcount

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_pf_key](https://linux.die.net/man/5/ipsec_pf_key)** (5), **trap_count** (5), **pluto** (8)

## History

Written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael C. Richardson <[mcr@freeswan.org](mailto:mcr@freeswan.org)>
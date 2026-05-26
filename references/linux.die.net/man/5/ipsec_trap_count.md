---
title: ipsec_trap_count(5) - Linux man page
source: "https://linux.die.net/man/5/ipsec_trap_count"
---

# ipsec_trap_count(5) - Linux man page

## Name

trap_count - KLIPS statistic on number of ACQUIREs

## Synopsis

**cat** */proc/net/ipsec/stats/trap_count*

## Obsolete

Note that trap_count is only supported on the classic KLIPS stack. It is not supported on any other stack and will be completely removed in future versions. A replacement command still needs to be designed

## Description

/proc/net/ipsec/stats/trap_count is a read-only file. It contains a hexadecimal number which records the number of attempts to send PF_ACQUIRE messages. Only those recorded by trap_sendcount were actually successfully passed to userland. Note that the userland may still have lost them on its own.

## Files

/proc/net/ipsec/stats/trap_sendcount

## See Also

**[ipsec](https://linux.die.net/man/8/ipsec)** (8), **[ipsec_pf_key](https://linux.die.net/man/5/ipsec_pf_key)** (5), **trap_sendcount** (5), **pluto** (8)

## History

Written for the Linux FreeS/WAN project < **[http://www.freeswan.org/](http://www.freeswan.org/)** > by Michael C. Richardson <[mcr@freeswan.org](mailto:mcr@freeswan.org)>
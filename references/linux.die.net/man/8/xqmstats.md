---
title: xqmstats(8) - Linux man page
source: "https://linux.die.net/man/8/xqmstats"
---

# xqmstats(8) - Linux man page

## Name

**xqmstats** - Display XFS quota manager statistics from /proc

## Synopsis

*/usr/sbin/xqmstats*

## Description

**xqmstat** queries the kernel for the XFS Quota Manager dquot statistics. It displays:

: 
  • Reclaims
  
  • Missed reclaims
  
  • Dquot dups
  
  • Cache misses
  
  • Cache hits
  
  • Dquot wants
  
  • Shake reclaims
  
  • Inact reclaims

## Options

None.

## See Also

**quotastats** (1), **[quota](https://linux.die.net/man/1/quota)** (1).
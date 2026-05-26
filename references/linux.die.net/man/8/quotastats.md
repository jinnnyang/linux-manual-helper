---
title: "quotastats(8): query quota statistics - Linux man page"
source: "https://linux.die.net/man/8/quotastats"
---

# quotastats(8) - Linux man page

## Name

**quotastats** - Program to query quota statistics

## Synopsis

*/usr/sbin/quotastats*

## Description

**quotastats** queries the kernel for quota statistics. It displays:

: 
  • Supported kernel quota version
  
  • Number of dquot lookups
  
  • Number of dquot drops
  
  • Number of dquot reads
  
  • Number of dquot writes
  
  • Number of quotafile syncs
  
  • Number of dquot cache hits
  
  • Number of allocated dquots
  
  • Number of free dquots
  
  • Number of in use dquot entries (user/group)

## Options

None.

## See Also

**[quota](https://linux.die.net/man/1/quota)** (1).
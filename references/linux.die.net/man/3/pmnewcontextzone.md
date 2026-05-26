---
title: pmnewcontextzone(3) - Linux man page
source: "https://linux.die.net/man/3/pmnewcontextzone"
---

# pmnewcontextzone(3) - Linux man page

## Name

**pmNewContextZone** - establish a reporting timezone based on a PMAPI context

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmNewContextZone(void);**

**cc ... -lpcp**

## Description

The current reporting timezone affects the timezone used by **[pmctime](https://linux.die.net/man/3/pmctime)** (3) and **[pmlocaltime](https://linux.die.net/man/3/pmlocaltime)** (3).

If the current PMAPI context is an archive, **pmNewContextZone** uses the timezone from the archive label record to set the current reporting timezone.

If the current PMAPI context corresponds to a host source of metrics, **pmNewContextZone** executes a **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3) to retrieve the value for the metric *pmcd.timezone* and uses that to set the current reporting timezone.

In both cases, **pmNewContextZone** returns a value to identify the current reporting timezone that may be used in a subsequent call to **[pmusezone](https://linux.die.net/man/3/pmusezone)** (3) to restore this reporting timezone.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmctime](https://linux.die.net/man/3/pmctime)** (3), **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmlocaltime](https://linux.die.net/man/3/pmlocaltime)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3), **[pmusezone](https://linux.die.net/man/3/pmusezone)** (3), **[pmwhichzone](https://linux.die.net/man/3/pmwhichzone)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[environ](https://linux.die.net/man/5/environ)** (5).

## Diagnostics

**PM_ERR_NOCONTEXT**

: the current PMAPI context is not valid

other

a return value less than zero indicates a fatal error from a system call, most likely **malloc** (3C)

## Referenced By

**[__pmconverttime](https://linux.die.net/man/3/__pmconverttime)** (3), **[__pmparsetime](https://linux.die.net/man/3/__pmparsetime)** (3), **[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmmktime](https://linux.die.net/man/3/pmmktime)** (3), **[pmparsetimewindow](https://linux.die.net/man/3/pmparsetimewindow)** (3)
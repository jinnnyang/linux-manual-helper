---
title: pmtrimnamespace(3) - Linux man page
source: "https://linux.die.net/man/3/pmtrimnamespace"
---

# pmtrimnamespace(3) - Linux man page

## Name

**pmTrimNameSpace** - prune a performance metrics name space

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmTrimNameSpace(void);**

**cc ... -lpcp**

## Description

If the current Performance Metrics Application Programming Interface (PMAPI) context corresponds to a version 1 archive log of Performance Co-Pilot (PCP) performance metrics (as collected by **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) **-V1** ), then the currently loaded Performance Metrics Name Space (PMNS), is trimmed to exclude metrics for which no description can be found in the archive. The PMNS is further trimmed to remove empty subtrees that do not contain any performance metric.

Since PCP archives usually contain some subset of all metrics named in the default PMNS, **pmTrimNameSpace** effectively trims the application's PMNS to contain only the names of the metrics in the archive.

Since PCP 2.0, **pmTrimNameSpace** is only needed for dealing with version 1 archives. Version 2 archives actually store the "trimmed" PMNS.

Prior to any trimming, the PMNS is restored to the state as of the completion of the last **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3) or **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), so the effects of consecutive calls to **pmTrimNameSpace** with archive contexts are **not** additive.

If the current PMAPI context corresponds to a host and a **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3) or **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) call was made, then the PMNS reverts to all names loaded into the PMNS at the completion of the last **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3) or **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), i.e. any trimming is undone.

On success, **pmTrimNameSpace** returns zero.

## See Also

**[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) and **[pmns](https://linux.die.net/man/4/pmns)** (4).

## Diagnostics

**PM_ERR_NOPMNS**

: you must have loaded a PMNS using **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3) or **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) before calling **pmTrimNameSpace**

**PM_ERR_NOCONTEXT**
: the current PMAPI context is invalid

## Referenced By

**[pmfetcharchive](https://linux.die.net/man/3/pmfetcharchive)** (3), **[pmgetpmnslocation](https://linux.die.net/man/3/pmgetpmnslocation)** (3)
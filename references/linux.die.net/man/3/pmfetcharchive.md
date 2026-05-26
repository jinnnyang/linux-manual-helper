---
title: pmfetcharchive(3) - Linux man page
source: "https://linux.die.net/man/3/pmfetcharchive"
---

# pmfetcharchive(3) - Linux man page

## Name

**pmFetchArchive** - get performance metrics directly from an archive log

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmFetchArchive(pmResult **** *result* **);**

**cc ... -lpcp**

## Description

**pmFetchArchive** is a variant of **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3) that may only be used when the current Performance Metrics Application Programming Interface (PMAPI) context is associated with an archive log.

The *result* is instantiated with all of the metrics (and instances) from the next archive record, consequently there is no notion of a list of desired metrics, and the instance profile of the PMAPI context is ignored.

It is expected that **pmFetchArchive** would be used to create utilities that scan archive logs, while the more common access to the archives would be via the **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3) interface.

To skip records within the archive log, use **[pmsetmode](https://linux.die.net/man/3/pmsetmode)** (3) to change the collection time within the current PMAPI context, then call **pmFetchArchive.**

Note that the *result* returned by **pmFetchArchive** is dynamically allocated, and must be released using **[pmfreeresult](https://linux.die.net/man/3/pmfreeresult)** (3), not **free** (3C). See **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3) and **[pmfreeresult](https://linux.die.net/man/3/pmfreeresult)** (3) for further details.

**pmFetchArchive** returns zero on success.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), **[pmfreeresult](https://linux.die.net/man/3/pmfreeresult)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pmsetmode](https://linux.die.net/man/3/pmsetmode)** (3) and **[pmtrimnamespace](https://linux.die.net/man/3/pmtrimnamespace)** (3).

## Diagnostics

**PM_ERR_NOTARCHIVE**

: the current PMAPI context is not associated with an archive log

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmgetarchiveend](https://linux.die.net/man/3/pmgetarchiveend)** (3), **[pmregisterderived](https://linux.die.net/man/3/pmregisterderived)** (3)
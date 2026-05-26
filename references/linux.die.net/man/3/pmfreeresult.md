---
title: pmfreeresult(3) - Linux man page
source: "https://linux.die.net/man/3/pmfreeresult"
---

# pmfreeresult(3) - Linux man page

## Name

**pmFreeResult** - release storage allocated for performance metrics values

## C Synopsis

**#include <pcp/pmapi.h>**

**void pmFreeResult(pmResult *** *result* **);**

**cc ... -lpcp**

## Description

The variable sized results returned by **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3) are allocated below the Performance Metrics Application Programming Interface (PMAPI) using a combination of dynamic (i.e. **[malloc](https://linux.die.net/man/3/malloc)** (3)) and specialized allocation strategies.

Applications should call **pmFreeResult** to release the storage previously allocated for *result* by **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), when the application no longer requires access to the *pmResult* structure.

Under **no** circumstances should an application use *free(result)* to release storage previously allocated for a *pmResult* by **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3).

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3) and **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3).

## Referenced By

**[pmfetcharchive](https://linux.die.net/man/3/pmfetcharchive)** (3)
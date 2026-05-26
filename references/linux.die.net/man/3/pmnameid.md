---
title: pmnameid(3) - Linux man page
source: "https://linux.die.net/man/3/pmnameid"
---

# pmnameid(3) - Linux man page

## Name

**pmNameID** - translate a PMID to a performance metric name

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmNameID(pmID   pmid  , char **  name  );
```

**cc ... -lpcp**

## Description

Given a Performance Metric ID (PMID) via *pmid* , **pmNameID** will determine the corresponding metric name, if any, in the Performance Metrics Name Space (PMNS), and return this via *name* .

If the PMNS contains multiple names associated with the requested PMID, one of these will be returned via *name* , but there is no way to determine which of the duplicate names this will be. See **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3) if all of the corresponding names are required.

*name* is a null-byte terminated string, allocated by **pmNameID** using **malloc** (3C) and it is the caller's responsibility to call **free** (3C) to release the storage when the value is no longer required.

In the absence of errors, **pmNameID** returns zero.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3), **[pmgetchildrenstatus](https://linux.die.net/man/3/pmgetchildrenstatus)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[pmns](https://linux.die.net/man/4/pmns)** (4).

## Diagnostics

**PM_ERR_NOPMNS**

: Failed to access a PMNS for operation. Note that if the application hasn't a priori called **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) and wants to use the distributed PMNS, then a call to **pmNameId** must be made after the creation of a context (see **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3)).

**PM_ERR_PMID**
: *pmid* does not correspond to a defined PMID in the PMNS.

**PM_ERR_***
: Other diagnostics are for protocol failures when accessing the distributed PMNS.

## Referenced By

**[pmdaname](https://linux.die.net/man/3/pmdaname)** (3)
---
title: pmnameall(3) - Linux man page
source: "https://linux.die.net/man/3/pmnameall"
---

# pmnameall(3) - Linux man page

## Name

**pmNameAll** - translate a PMID to a set of performance metric names

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmNameAll(pmID   pmid  , char ***  nameset  );
```

**cc ... -lpcp**

## Description

Given a Performance Metric ID (PMID) via *pmid* , **pmNameAll** will determine all the corresponding metric names, if any, in the Performance Metrics Name Space (PMNS), and return these via *nameset* .

The resulting list of pointers *nameset* **and** the values (the relative names) that the pointers reference will have been allocated by **pmNameAll** with a single call to **malloc** (3C), and it is the responsibility of the **pmNameAll** caller to *free(nameset)* to release the space when it is no longer required.

In the absence of errors, **pmNameAll** returns the number of names in *nameset* .

For many examples of a PMNS, there will be a 1:1 mapping between a name and a PMID, and under these circumstances, **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3) provides a slightly simpler interface in the absence of duplicate names for a particular PMID.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3), **[pmgetchildrenstatus](https://linux.die.net/man/3/pmgetchildrenstatus)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[pmns](https://linux.die.net/man/4/pmns)** (4).

## Diagnostics

**PM_ERR_NOPMNS**

: Failed to access a PMNS for operation. Note that if the application hasn't a priori called **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) and wants to use the distributed PMNS, then a call to **pmNameAll** must be made after the creation of a context (see **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3)).

**PM_ERR_PMID**
: *pmid* does not correspond to a defined PMID in the PMNS.

**PM_ERR_***
: Other diagnostics are for protocol failures when accessing the distributed PMNS.

## Referenced By

**[pmdaname](https://linux.die.net/man/3/pmdaname)** (3)
---
title: pmlookupname(3) - Linux man page
source: "https://linux.die.net/man/3/pmlookupname"
---

# pmlookupname(3) - Linux man page

## Name

**pmLookupName** - translate performance metric names into PMIDs

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmLookupName(int   numpmid  , char **  namelist  , pmID *  pmidlist  );
```

**cc ... -lpcp**

## Description

Given a list in *namelist* containing *numpmid* full pathnames for performance metrics from a Performance Metrics Name Space (PMNS), **pmLookupName** returns the list of associated Performance Metric Identifiers (PMIDs) via *pmidlist* .

The result from **pmLookupName** will be the number of names translated in the absence of errors, else an error code less than zero. When errors are encountered, the corresponding value in *pmidlist* will be PM_ID_NULL.

Note that the error protocol guarantees there is a 1:1 relationship between the elements of *namelist* and *pmidlist* , hence both lists contain exactly *numpmid* elements. For this reason, the caller is expected to have pre-allocated a suitably sized array for *pmidlist* .

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3), **[pmgetchildrenstatus](https://linux.die.net/man/3/pmgetchildrenstatus)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

**PM_ERR_TOOSMALL**

: *numpmid* must be at least 1

**PM_ERR_NOPMNS**
: Failed to access a PMNS for operation. Note that if the application hasn't a priori called **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) and wants to use the distributed PMNS, then a call to **pmLookupName** must be made after the creation of a context (see **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3)).

**PM_ERR_NAME**
: One or more of the elements of *namelist* does not correspond to a valid metric name in the PMNS.

**PM_ERR_NONLEAF**
: A name referred to a node in the PMNS but it was not a leaf node.

**PM_ERR_***
: Other diagnostics are for protocol failures when accessing the distributed PMNS.

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmdapmid](https://linux.die.net/man/3/pmdapmid)** (3), **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), **[pmgenmap](https://linux.die.net/man/1/pmgenmap)** (1), **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3), **[pmparsemetricspec](https://linux.die.net/man/3/pmparsemetricspec)** (3), **[pmregisterderived](https://linux.die.net/man/3/pmregisterderived)** (3)
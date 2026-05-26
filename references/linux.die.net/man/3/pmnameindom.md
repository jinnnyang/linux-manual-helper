---
title: pmnameindom(3) - Linux man page
source: "https://linux.die.net/man/3/pmnameindom"
---

# pmnameindom(3) - Linux man page

## Name

**pmNameInDom** - translate an instance identifier into an instance name

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmNameInDom(pmInDom   indom  , int   inst  , char **  name  );
```

**cc ... -lpcp**

## Description

For the instance domain *indom* , in the current Performance Metrics Application Programming Interface (PMAPI) context, locate the instance with the internal instance identifier given by *inst* , and return the full external instance identification via *name* .

The value for the instance domain *indom* is typically extracted from a *pmDesc* structure, following a call to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a particular performance metric.

The space for the value of *name* will have been allocated in **pmNameInDom** with **malloc** (3C), and it is the responsibility of the caller to **free** (3C) the space when it is no longer required.

**pmNameInDom** returns zero on success.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmgetindom](https://linux.die.net/man/3/pmgetindom)** (3), **[pmlookupindom](https://linux.die.net/man/3/pmlookupindom)** (3), **[pmnameindomarchive](https://linux.die.net/man/3/pmnameindomarchive)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

**PM_ERR_INDOM**

: *indom* is not a valid instance domain identifier

**PM_ERR_INST**
: The instance identifier *inst* is not known for the instance domain *indom* in the current PMAPI context

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmsetmode](https://linux.die.net/man/3/pmsetmode)** (3)
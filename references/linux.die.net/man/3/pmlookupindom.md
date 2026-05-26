---
title: pmlookupindom(3) - Linux man page
source: "https://linux.die.net/man/3/pmlookupindom"
---

# pmlookupindom(3) - Linux man page

## Name

**pmLookupInDom** - translate an instance name into an instance identifier

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmLookupInDom(pmInDom   indom  , const char *  name  );
```

**cc ... -lpcp**

## Description

For the instance domain *indom* , in the current Performance Metrics Application Programming Interface (PMAPI) context, locate the instance with the external identification given by *name* , and return the internal instance identifier.

Only the leading non-space characters of *name* will be used to identify the instance.

The value for the instance domain *indom* is typically extracted from a *pmDesc* structure, following a call to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a particular performance metric.

**pmLookupInDom** will return a positive instance identifier on success.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmgetindom](https://linux.die.net/man/3/pmgetindom)** (3), **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3), **[pmlookupindomarchive](https://linux.die.net/man/3/pmlookupindomarchive)** (3), **[pmnameindom](https://linux.die.net/man/3/pmnameindom)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

**PM_ERR_INDOM**

: *indom* is not a valid instance domain identifier

**PM_ERR_INST**
: The external instance *name* is not known for the instance domain *indom* in the current PMAPI context

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmaddprofile](https://linux.die.net/man/3/pmaddprofile)** (3), **[pmdelprofile](https://linux.die.net/man/3/pmdelprofile)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmsetmode](https://linux.die.net/man/3/pmsetmode)** (3)
---
title: pmnameindomarchive(3) - Linux man page
source: "https://linux.die.net/man/3/pmnameindomarchive"
---

# pmnameindomarchive(3) - Linux man page

## Name

**pmNameInDomArchive** - translate an instance identifier into an instance name

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmNameInDomArchive(pmInDom** *indom* **, int** *inst* **, char **** *name* **);**

**cc ... -lpcp**

## Description

Provided that the current Performance Metrics Application Programming Interface (PMAPI) context is associated with an archive log, **pmNameInDomArchive** will scan the union of all the instance domain metadata for the instance domain *indom* , locate the first instance with the internal instance identifier given by *inst* , and return the full external instance identification via *name* .

This routine is a specialized version of the more general PMAPI routine **pmNameInDom** .

The value for the instance domain *indom* is typically extracted from a *pmDesc* structure, following a call to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a particular performance metric.

The space for the value of *name* will have been allocated in **pmNameInDomArchive** with **malloc** (3C), and it is the responsibility of the caller to **free** (3C) the space when it is no longer required.

**pmNameInDomArchive** returns zero on success.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmgetindomarchive](https://linux.die.net/man/3/pmgetindomarchive)** (3), **[pmlookupindomarchive](https://linux.die.net/man/3/pmlookupindomarchive)** (3), **[pmnameindom](https://linux.die.net/man/3/pmnameindom)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

**PM_ERR_NOTARCHIVE**

: the current PMAPI context is not associated with an archive log

**PM_ERR_INDOM_LOG**
: *indom* is not a defined instance domain identifier for the archive log

**PM_ERR_INST_LOG**
: the instance identifier *inst* is not known for the instance domain *indom* in the archive log

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3)
---
title: pmgetindom(3) - Linux man page
source: "https://linux.die.net/man/3/pmgetindom"
---

# pmgetindom(3) - Linux man page

## Name

**pmGetInDom** - get instance identifiers for a performance metrics instance domain

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmGetInDom(pmInDom   indom  , int **  instlist  , char ***  namelist  );
```

**cc ... -lpcp**

## Description

In the current Performance Metrics Application Programming Interface (PMAPI) context, locate the description of the instance domain *indom* , and return via *instlist* the internal instance identifiers for all instances, and via *namelist* the full external identifiers for all instances. The number of instances found is returned as the function value (else less than zero to indicate an error).

The value for the instance domain *indom* is typically extracted from a *pmDesc* structure, following a call to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a particular performance metric.

The resulting lists of instance identifiers ( *instlist* and *namelist* ), and the names that the elements of *namelist* point to, will have been allocated by **pmGetInDom** with two calls to **malloc** (3C), and it is the responsibility of the caller to *free(instlist)* and *free(namelist)* to release the space when it is no longer required.

When the result of **pmGetInDom** is less than one, both *instlist* and *namelist* are undefined (no space will have been allocated, and so calling **free** (3C) is a singularly bad idea).

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4). Values for these variables may be obtained programatically using the **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3) function.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmgetindomarchive](https://linux.die.net/man/3/pmgetindomarchive)** (3), **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3), **[pmlookupindom](https://linux.die.net/man/3/pmlookupindom)** (3), **[pmnameindom](https://linux.die.net/man/3/pmnameindom)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

**PM_ERR_INDOM**

: *indom* is not a valid instance domain identifier

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmaddprofile](https://linux.die.net/man/3/pmaddprofile)** (3), **[pmdacachestorekey](https://linux.die.net/man/3/pmdacachestorekey)** (3), **[pmdainstance](https://linux.die.net/man/3/pmdainstance)** (3), **[pmdelprofile](https://linux.die.net/man/3/pmdelprofile)** (3), **[pmdumplog](https://linux.die.net/man/1/pmdumplog)** (1), **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), **[pmlogextract](https://linux.die.net/man/1/pmlogextract)** (1), **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), **[pmsetmode](https://linux.die.net/man/3/pmsetmode)** (3)
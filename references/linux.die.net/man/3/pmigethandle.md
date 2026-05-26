---
title: pmigethandle(3) - Linux man page
source: "https://linux.die.net/man/3/pmigethandle"
---

# pmigethandle(3) - Linux man page

## Name

**pmiGetHandle** - define a handle for a metric-instance pair

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiGetHandle(const char *** *name* **, const char *** *instance* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**$** *handle* **= pmiGetHandle($** *name* **, $** *instance* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiGetHandle** creates a handle for a given metric and instance. The handle is returned as the value from the **pmiGetHandle** call and can be used in subsequent calls to **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3).

The metric's *name* should match one defined earlier in a call to **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3).

For singular metrics (those defined with an instance domain of **PM_INDOM_NULL** ), the *instance* should be NULL or an empty string, otherwise *instance* should match the name of an instance defined earlier in a call to **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3) for the metric's instance domain.

When combined with **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3), the use of handles provide a performance improvement over the alternative lookup for a metric name and an instance name for each data value that is required for **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3).

## Diagnostics

On failure **pmiGetHandle** returns a negative value that can be turned into an error message by calling **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3).

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3) and **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3).

## Referenced By

**[pmistart](https://linux.die.net/man/3/pmistart)** (3)
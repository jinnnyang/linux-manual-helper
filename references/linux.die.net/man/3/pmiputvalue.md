---
title: pmiputvalue(3) - Linux man page
source: "https://linux.die.net/man/3/pmiputvalue"
---

# pmiputvalue(3) - Linux man page

## Name

**pmiPutValue** - add a value for a metric-instance pair

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiPutValue(const char *** *name* **, const char *** *instance* **, const char *** *value* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**pmiPutValue($** *name* **, $** *instance* **, $** *value* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiPutValue** adds a single value to the current output record for a given metric and instance.

The metric's *name* should match one defined earlier in a call to **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3).

For singular metrics (those defined with an instance domain of **PM_INDOM_NULL** ), the *instance* should be NULL or an empty string, otherwise *instance* should match the name of an instance defined earlier in a call to **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3) for the metric's instance domain.

The *value* should be in a format consistent with the metric's type as defined in the call to **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3).

No data will be written until **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3) is called, so multiple calls to **pmiPutValue** or **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3) are typically used to accumulate data values for several metric-instance pairs before calling **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3).

## Diagnostics

**pmiPutValue** returns zero on success else a negative value that can be turned into an error message by calling **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3).

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3), **[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3), **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3) and **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3).

## Referenced By

**[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3), **[pmistart](https://linux.die.net/man/3/pmistart)** (3)
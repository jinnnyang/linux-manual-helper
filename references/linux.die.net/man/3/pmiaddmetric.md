---
title: pmiaddmetric(3) - Linux man page
source: "https://linux.die.net/man/3/pmiaddmetric"
---

# pmiaddmetric(3) - Linux man page

## Name

**pmiAddMetric** - add a new metric definition to a LOGIMPORT context

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiAddMetric(const char *** *name* **, pmID** *pmid* **, int** *type* **, pmInDom** *indom* **, int** *sem* **, pmUnits** *units* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**pmiAddMetric($** *name* **, $** *pmid* **, $** *type* **, $** *indom* **, $** *sem* **, $** *units* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiAddMetric** is used to define a new metric. The metric's *name* must follow the naming conventions described in **[pcpintro](https://linux.die.net/man/1/pcpintro)** (1) and should be unique for each LOGIMPORT context.

The other arguments are in effect the fields of a **pmDesc** structure. Refer to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a complete description of the values and semantics of the components of this structure, and hence the valid argument values for **pmiAddMetrics** .

The internal identifier for the metric may be given using the *pmid* argument and must be unique for each LOGIMPORT context. The value for *pmid* which would typically be constructed using the **pmid_build** macro, e.g. pmid_build(PMI_DOMAIN, 0, 3) for the fourth metric in first ''cluster'' of metrics in the Performance Metrics Domain PMI_DOMAIN (which is the default for all meta data created by the LOGIMPORT library). Alternatively, *pmid* may be **PM_IN_NULL** and **pmiAddMetric** will assign a unique *pmid* (although this means the *pmid* remains opaque and the application must use **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3) or **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3) and cannot use **[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3) to add data values to the PCP archive).

*type* defines the data type of the metric and must be one of the **PM_TYPE_...** values defined in **<pcp/import.h>** .

The instance domain for the metric is defined by *indom* and may be **PM_INDOM_NULL** for a metric with a singular value, else the value for *indom* would normally be constructed using the **pmInDom_build** macro, e.g. pmInDom_build(LOGIMPORT,0) for the first instance domain in the Performance Metrics Domain LOGIMPORT (which is the default for all meta data created by the LOGIMPORT library). Multiple metrics can share the same instance domain if they have values for a similar (or more usually, identical) set of instances.

The semantics of the metric (counter, instantaneous value, etc.) is specified by the *sem* argument which would normally be the result of a call to the convenience constructor method **[pmiunits](https://linux.die.net/man/3/pmiunits)** (3).

## Diagnostics

**pmiAddMetric** returns zero on success else a negative value that can be turned into an error message by calling **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3).

## See Also

**[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), **[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3), **[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3), **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3), **[pmiunits](https://linux.die.net/man/3/pmiunits)** (3) and **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3).

## Referenced By

**[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3), **[pmistart](https://linux.die.net/man/3/pmistart)** (3), **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3)
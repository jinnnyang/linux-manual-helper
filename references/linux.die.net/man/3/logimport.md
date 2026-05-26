---
title: logimport(3) - Linux man page
source: "https://linux.die.net/man/3/logimport"
---

# logimport(3) - Linux man page

## Name

**LOGIMPORT** - introduction to the library for importing data and creating a PCP archive

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

## Description

The Performance Co-Pilot Log Import (LOGIMPORT) API is a library (and Perl wrapper) that supports the creation of PCP archives from external sources of performance data, either in the form of historical logs and spreadsheets or from real-time sources that are **not** integrated as a Performance Metrics Domain Agent (PMDA) under the control of **[pmcd](https://linux.die.net/man/1/pmcd)** (1).

The typical usage for LOGIMPORT would involve:

• An initial call to **[pmistart](https://linux.die.net/man/3/pmistart)** (3).

• Optional calls to **[pmisethostname](https://linux.die.net/man/3/pmisethostname)** (3) and/or **[pmisettimezone](https://linux.die.net/man/3/pmisettimezone)** (3) to set the hostname and timezone for the source of the performance data.

• One or more calls to **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3) to define performance metrics.

• One or more calls to **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3) to define instances associated with the metrics.

• Optional calls to **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3) to defined convenience handles for metric-instance pairs.

• A main loop in which performance data is injested and for each sample time interval, the PCP archive record is constructed by calls to **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3) and/or **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3), followed by a call to **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3) to flush all data and any associated new metadata to the PCP archive. Alternatively, **[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3) could be used to package and process all the data for one sample time interval.

• Once the input source of data has been consumed, calling **[pmiend](https://linux.die.net/man/3/pmiend)** (3) to complete the PCP archive creation and close all open files.
If new metrics and/or instances are discovered during the data injestion, these can be added by subsequent calls to **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3) and/or **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), provided all the metrics and instances have been defined before a call to **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3) **or pmiPutResult** (3) that references those metrics and instances.

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmiend](https://linux.die.net/man/3/pmiend)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3), **[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3), **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3), **[pmisethostname](https://linux.die.net/man/3/pmisethostname)** (3), **[pmisettimezone](https://linux.die.net/man/3/pmisettimezone)** (3), **[pmistart](https://linux.die.net/man/3/pmistart)** (3) and **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3).

## Referenced By

**[mrtg2pcp](https://linux.die.net/man/1/mrtg2pcp)** (1), **[pmiunits](https://linux.die.net/man/3/pmiunits)** (3), **[pmiusecontext](https://linux.die.net/man/3/pmiusecontext)** (3)
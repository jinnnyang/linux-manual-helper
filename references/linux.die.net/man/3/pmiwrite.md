---
title: "pmiwrite(3): flush data to LOGIMPORT archive - Linux man page"
source: "https://linux.die.net/man/3/pmiwrite"
---

# pmiwrite(3) - Linux man page

## Name

**pmiWrite** - flush data to a LOGIMPORT archive

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiWrite(int** *sec* **, int** *usec* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**pmiWrite($** *sec* **, $** *usec* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiWrite** forces accumulated data values out to the PCP archive.

The data values and associated metadata have previously been built up using calls to **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3) and **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3).

The current set of data values and any new metadata is written to the archive with a timestamp of *sec* and *usec* in the source timezone of the archive, see **[pmisettimezone](https://linux.die.net/man/3/pmisettimezone)** (3).

## Diagnostics

**pmiWrite** returns zero on success else a negative value that can be turned into an error message by calling **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3).

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3), **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3) and **[pmisettimezone](https://linux.die.net/man/3/pmisettimezone)** (3).

## Referenced By

**[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3), **[pmistart](https://linux.die.net/man/3/pmistart)** (3)
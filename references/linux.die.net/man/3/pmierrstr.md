---
title: pmierrstr(3) - Linux man page
source: "https://linux.die.net/man/3/pmierrstr"
---

# pmierrstr(3) - Linux man page

## Name

**pmiErrStr** - convert a LOGIMPORT error code into a string

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/import.h>**

**const char *pmiErrStr(int** *code* **);  
char *pmiErrStr_r(int** *code* **, char** *buf* **, int** *buflen* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**pmiErrStr($** *code* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiErrStr** translates error codes returned from the other routines in the Log Import library into printable error messages.

*code* would normally have a negative value. As a special case, if *code* is -1 then the error code returned from the last routine called in the LOGIMPORT library for this context will be used.

The **pmiErrStr_r** function does the same, but stores the result in a user-supplied buffer *buf* of length *buflen* , which should have room for at least **PMI_MAXERRMSGLEN** bytes.

The set of possible error codes and messages is all those defined by **[pmerrstr](https://linux.die.net/man/3/pmerrstr)** (3) and **[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), plus the additonal ones defined in **<pcp/import.h>** with error code names of the form **PMI_ERR_....**

## Diagnostics

None.

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pcpintro](https://linux.die.net/man/3/pcpintro)** (3) and **[pmerrstr](https://linux.die.net/man/3/pmerrstr)** (3).

## Referenced By

**[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmiend](https://linux.die.net/man/3/pmiend)** (3), **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3), **[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3), **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3), **[pmisethostname](https://linux.die.net/man/3/pmisethostname)** (3), **[pmisettimezone](https://linux.die.net/man/3/pmisettimezone)** (3), **[pmistart](https://linux.die.net/man/3/pmistart)** (3), **[pmiusecontext](https://linux.die.net/man/3/pmiusecontext)** (3), **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3)
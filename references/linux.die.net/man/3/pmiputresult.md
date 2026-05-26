---
title: pmiputresult(3) - Linux man page
source: "https://linux.die.net/man/3/pmiputresult"
---

# pmiputresult(3) - Linux man page

## Name

**pmiPutResult** - add a data record to a LOGIMPORT archive

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiPutResult(const pmResult *** *result* **);**

**cc ... -lpcp_import -lpcp**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiPutResult** provides an interface for developers familiar with the internal PCP data structures to create output archives directly.

By building the **pmResult** data structure directly, then calling **pmiPutResult** the developer avoids calls to **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3) and/or **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3) followed by a call to **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3) for each record written to the archive.

Any metrics and instances appearing in the *result* must have been defined by prior calls to **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3) and **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3).

**pmiPutResult** will arrange for any new metadata (metrics and/or instance domain changes) covered by *result* to be also written to the PCP archive.

Because of the complexity of the **pmResult** data structure, this routine is not available in the Perl interface to the LOGIMPORT services.

## Diagnostics

**pmiPutResult** returns zero on success else a negative value that can be turned into an error message by calling **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3).

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3), **[pmiputvaluehandle](https://linux.die.net/man/3/pmiputvaluehandle)** (3), **[pmisettimezone](https://linux.die.net/man/3/pmisettimezone)** (3) and **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3).

## Referenced By

**[pmistart](https://linux.die.net/man/3/pmistart)** (3)
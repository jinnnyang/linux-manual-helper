---
title: pmtypestr(3) - Linux man page
source: "https://linux.die.net/man/3/pmtypestr"
---

# pmtypestr(3) - Linux man page

## Name

**pmTypeStr** , **pmTypeStr_r** - convert a performance metric type into a string

## C Synopsis

**#include <pcp/pmapi.h>**

**const char *pmTypeStr(int** *type* **);  
char *pmTypeStr_r(int** *type* **, char *** *buf* **, int** *buflen* **);**

**cc ... -lpcp**

## Description

Given a performance metric *type* , **pmTypeStr** produces a terse ASCII equivalent, appropriate for use in error and diagnostic messages. The **pmTypeStr_r** function does the same, but stores the result in a user-supplied buffer *buf* of length *buflen* , which should have room for at least 20 bytes.

The value for *type* is typically extracted from a *pmDesc* structure, following a call to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a particular performance metric.

Examples are **32** (for *type* equals **PM_TYPE_32** ), **U64** (for *type* equals **PM_TYPE_U64** ), **AGGREGATE** (for *type* equals **PM_TYPE_AGGREGATE** ), etc.

The string value result for **pmTypeStr** is held in a single static buffer, so the returned value is only valid until the next call to **pmTypeStr** .

## Notes

**pmTypeStr** returns a pointer to a static buffer and hence is not thread-safe. Multi-threaded applications should use **pmTypeStr_r** instead.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmatomstr](https://linux.die.net/man/3/pmatomstr)** (3), **[pmconvscale](https://linux.die.net/man/3/pmconvscale)** (3), **[pmextractvalue](https://linux.die.net/man/3/pmextractvalue)** (3), **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3), **[pmprintvalue](https://linux.die.net/man/3/pmprintvalue)** (3) and **[pmunitsstr](https://linux.die.net/man/3/pmunitsstr)** (3).
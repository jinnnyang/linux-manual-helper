---
title: pmunitsstr(3) - Linux man page
source: "https://linux.die.net/man/3/pmunitsstr"
---

# pmunitsstr(3) - Linux man page

## Name

**pmUnitsStr** , **pmUnitsStr_r - convert a performance metric's units into a string**

## C Synopsis

**#include <pcp/pmapi.h>**

**const char *pmUnitsStr(const pmUnits *** *pu* **);  
char *pmUnitsStr_r(const pmUnits *** *pu* **, char *** *buf* **, int** *buflen* **);**

**cc ... -lpcp**

## Description

The encoding of a performance metric's dimensionality and scale uses a *pmUnits* structure; see **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3).

As an aid to labeling graphs and tables, or for error messages, **pmUnitsStr** will take a dimension and scale specification as per *pu* , and return the corresponding text string. The **pmUnitsStr_r** function does the same, but stores the result in a user-supplied buffer *buf* of length *buflen* , which should have room for at least 60 bytes.

For example *{1, -2, 0, PM_SPACE_MBYTE, PM_TIME_SEC, 0}* , as the value of **pu* gives the result string *Mbyte / sec^2* .

The string value result from **pmUnitsStr** is held in a single static buffer, so the returned value is only valid until the next call to **pmUnitsStr** .

If the ''count'' dimension is non-zero, and the ''count'' scale is not zero, then the text string will include a decimal scaling factor, eg. *count x 10^6* .

As a special case, if all components of the dimension are zero, then the ''count'' scale is used to produce the text. If this scale is zero the result is an empty string, otherwise the result is of the form *x1 0^2* .

## Notes

**pmUnitsStr** returns a pointer to a static buffer and hence is not thread-safe. Multi-threaded applications should use **pmUnitsStr_r** instead.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmatomstr](https://linux.die.net/man/3/pmatomstr)** (3), **[pmconvscale](https://linux.die.net/man/3/pmconvscale)** (3), **[pmextractvalue](https://linux.die.net/man/3/pmextractvalue)** (3), **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3), **[pmprintvalue](https://linux.die.net/man/3/pmprintvalue)** (3) and **[pmtypestr](https://linux.die.net/man/3/pmtypestr)** (3).

## Referenced By

**[pmlogsummary](https://linux.die.net/man/1/pmlogsummary)** (1)
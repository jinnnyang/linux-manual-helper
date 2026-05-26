---
title: pmfreeeventresult(3) - Linux man page
source: "https://linux.die.net/man/3/pmfreeeventresult"
---

# pmfreeeventresult(3) - Linux man page

## Name

**pmFreeEventResult** - release storage allocated for unpacked event records

## C Synopsis

**#include <pcp/pmapi.h>**

**void pmFreeEventResult(pmResult **** *rset* **);**

**cc ... -lpcp**

## Description

When processing event records, if **[pmunpackeventrecords](https://linux.die.net/man/3/pmunpackeventrecords)** (3) is used to unpack event records from a metric within a *pmResult* structure with a value of type **PM_TYPE_EVENT** then the structure returned from **[pmunpackeventrecords](https://linux.die.net/man/3/pmunpackeventrecords)** (3) is a NULL pointer terminated array of pointers to *pmResult* structures, one for each event record.

**pmFreeEventResult** is a convenience method that frees all of the *pmResult* structures and the array of pointers ( *rset* ).

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3) and **[pmunpackeventrecords](https://linux.die.net/man/3/pmunpackeventrecords)** (3).
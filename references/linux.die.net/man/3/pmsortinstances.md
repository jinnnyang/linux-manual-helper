---
title: pmsortinstances(3) - Linux man page
source: "https://linux.die.net/man/3/pmsortinstances"
---

# pmsortinstances(3) - Linux man page

## Name

**pmSortInstances** - sort performance metric values on instance identifier

## C Synopsis

**#include <pcp/pmapi.h>**

**void pmSortInstances(pmResult *** *result* **);**

**cc ... -lpcp**

## Description

The routine **pmSortInstances** may be used to guarantee that for each performance metric in the *result* from **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), the instances are in ascending instance identifier sequence.

This is most useful when trying to compute rates from two consecutive **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3) results.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3) and **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3).

## Diagnostics

None.
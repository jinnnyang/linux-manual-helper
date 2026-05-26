---
title: __pmmktime(3) - Linux man page
source: "https://linux.die.net/man/3/__pmmktime"
---

# __pmmktime(3) - Linux man page

## Name

**__pmMktime** - convert a **tm** structure to a calendar time

## C Synopsis

**#include <[time.h](https://linux.die.net/include/time.h)>  
#include <pcp/pmapi.h>  
#include <pcp/impl.h>**

**time_t *__pmMktime(struct tm *** *timeptr* **);**

**cc ... -lpcp**

## Description

**__pmMktime** is very similar to **[mktime](https://linux.die.net/man/3/mktime)** (3), except the timezone used is the current ''reporting timezone'' (rather than the default **TZ** environment variable scheme).

Like **[mktime](https://linux.die.net/man/3/mktime)** (3) the time to be converted is passed via *timeptr* , and the function result contains the calendar time (the number of seconds since 00:00:00 UTC, January 1, 1970).

The default current reporting timezone is as defined by the **TZ** environment variable, so **__pmMktime** and **[mktime](https://linux.die.net/man/3/mktime)** (3) will initially produce similar conversions.

Use **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3) or **[pmusezone](https://linux.die.net/man/3/pmusezone)** (3) to establish a new current reporting timezone that will effect **__pmMktime** but not **[mktime](https://linux.die.net/man/3/mktime)** (3).

## See Also

**[mktime](https://linux.die.net/man/3/mktime)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmctime](https://linux.die.net/man/3/pmctime)** (3), **[pmlocaltime](https://linux.die.net/man/3/pmlocaltime)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3), **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3) and **[pmusezone](https://linux.die.net/man/3/pmusezone)** (3).
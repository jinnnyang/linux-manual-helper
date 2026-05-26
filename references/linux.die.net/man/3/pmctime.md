---
title: pmctime(3) - Linux man page
source: "https://linux.die.net/man/3/pmctime"
---

# pmctime(3) - Linux man page

## Name

**pmCtime** - format the date and time for a reporting timezone

## C Synopsis

**#include <[time.h](https://linux.die.net/include/time.h)>  
#include <pcp/pmapi.h>**

**char *pmCtime(const time_t *** *clock* **, char *** *buf* **);**

**cc ... -lpcp**

## Description

**pmCtime** is very similar to **[ctime](https://linux.die.net/man/3/ctime)** (3), except the timezone used is the current ''reporting timezone'' (rather than the default **TZ** environment variable scheme), and the result is returned into a caller-declared buffer (rather than a private buffer).

Like **[ctime](https://linux.die.net/man/3/ctime)** (3) the time to be converted is passed via *clock* , and the result in *buf* is fixed width fields in the format:

: Fri Sep 13 00:00:00 1986\n\0

The result buffer *buf* must be at least 26 bytes long, and no attempt is made to check this. **pmCtime** returns *buf* as the value of the function.

The default current reporting timezone is as defined by the **TZ** environment variable, so **pmCtime** and **[ctime](https://linux.die.net/man/3/ctime)** (3) will initially produce similar encoding of the date and time.

Use **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3) or **[pmusezone](https://linux.die.net/man/3/pmusezone)** (3) to establish a new current reporting timezone that will effect **pmCtime** but not **[ctime](https://linux.die.net/man/3/ctime)** (3).

## See Also

**[ctime](https://linux.die.net/man/3/ctime)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmlocaltime](https://linux.die.net/man/3/pmlocaltime)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3), **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3) and **[pmusezone](https://linux.die.net/man/3/pmusezone)** (3).

## Referenced By

**[pmmktime](https://linux.die.net/man/3/pmmktime)** (3), **[pmwhichzone](https://linux.die.net/man/3/pmwhichzone)** (3)
---
title: pmlocaltime(3) - Linux man page
source: "https://linux.die.net/man/3/pmlocaltime"
---

# pmlocaltime(3) - Linux man page

## Name

**pmLocaltime** - convert the date and time for a reporting timezone

## C Synopsis

**#include <[time.h](https://linux.die.net/include/time.h)>  
#include <pcp/pmapi.h>**

**struct tm *pmLocaltime(const time_t *** *clock* **, struct tm *** *result* **);**

**cc ... -lpcp**

## Description

**pmLocaltime** is very similar to **[localtime](https://linux.die.net/man/3/localtime)** (3), except the timezone used is the current ''reporting timezone'' (rather than the default **TZ** environment variable scheme), and the result is returned into a caller-declared buffer (rather than a private buffer).

Like **[localtime](https://linux.die.net/man/3/localtime)** (3) the time to be converted is passed via *clock* , and the *result* contains the components broken out in the elements of the *tm* struct.

**pmLocaltime** returns *result* as the value of the function.

The default current reporting timezone is as defined by the **TZ** environment variable, so **pmLocaltime** and **[localtime](https://linux.die.net/man/3/localtime)** (3) will initially produce a similar encoding of the date and time.

Use **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3) or **[pmusezone](https://linux.die.net/man/3/pmusezone)** (3) to establish a new current reporting timezone that will affect **pmLocaltime** but not **[localtime](https://linux.die.net/man/3/localtime)** (3).

## See Also

**[localtime](https://linux.die.net/man/3/localtime)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmctime](https://linux.die.net/man/3/pmctime)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3), **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3), **[pmusezone](https://linux.die.net/man/3/pmusezone)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Referenced By

**[pmmktime](https://linux.die.net/man/3/pmmktime)** (3), **[pmwhichzone](https://linux.die.net/man/3/pmwhichzone)** (3)
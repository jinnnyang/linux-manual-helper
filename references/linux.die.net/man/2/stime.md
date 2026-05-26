---
title: "stime(2): set time - Linux man page"
source: "https://linux.die.net/man/2/stime"
---

# stime(2) - Linux man page

## Name

stime - set time

## Synopsis

**#include <[time.h](https://linux.die.net/include/time.h)>**

**int stime(time_t *** *t* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**stime** (): _SVID_SOURCE

## Description

**stime** () sets the system's idea of the time and date. The time, pointed to by *t* , is measured in seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC). **stime** () may only be executed by the superuser.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EFAULT**

Error in getting information from user space.

**EPERM**

The calling process has insufficient privilege. Under Linux the **CAP_SYS_TIME** privilege is required.

## Conforming To

SVr4.

## See Also

**[date](https://linux.die.net/man/1/date)** (1), **[settimeofday](https://linux.die.net/man/2/settimeofday)** (2), **[capabilities](https://linux.die.net/man/7/capabilities)** (7)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_stime](https://linux.die.net/man/3/explain_stime)** (3), **[explain_stime_or_die](https://linux.die.net/man/3/explain_stime_or_die)** (3), **[rtc](https://linux.die.net/man/4/rtc)** (4)
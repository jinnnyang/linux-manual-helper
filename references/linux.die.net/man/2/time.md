---
title: "time(2): time in seconds - Linux man page"
source: "https://linux.die.net/man/2/time"
---

# time(2) - Linux man page

## Name

time - get time in seconds

## Synopsis

**#include <[time.h](https://linux.die.net/include/time.h)>**

**time_t time(time_t *** *t* **);**

## Description

**time** () returns the time as the number of seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).

If *t* is non-NULL, the return value is also stored in the memory pointed to by *t* .

## Return Value

On success, the value of time in seconds since the Epoch is returned. On error, *((time_t) -1)* is returned, and *errno* is set appropriately.

## Errors

**EFAULT**
: *t* points outside your accessible address space.

## Conforming to

SVr4, 4.3BSD, C89, C99, POSIX.1-2001. POSIX does not specify any error conditions.

## Notes

POSIX.1 defines *seconds* since the Epoch using a formula that approximates the number of seconds between a specified time and the Epoch. This formula takes account of the facts that all years that are evenly divisible by 4 are leap years, but years that are evenly divisible by 100 are not leap years unless they are also evenly divisible by 400, in which case they are leap years. This value is not the same as the actual number of seconds between the time and the Epoch, because of leap seconds and because system clocks are not required to be synchronized to a standard reference. The intention is that the interpretation of seconds since the Epoch values be consistent; see POSIX.1-2008 Rationale A.4.15 for further rationale.

## See Also

***[date](https://linux.die.net/man/1/date)** (1)* , ***[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2)* , ***[ctime](https://linux.die.net/man/3/ctime)** (3)* , ***[ftime](https://linux.die.net/man/3/ftime)** (3)* , ***[time](https://linux.die.net/man/7/time)** (7)*

## Referenced By

**[benchmark](https://linux.die.net/man/3/benchmark)** (3), **[clock_gettime](https://linux.die.net/man/2/clock_gettime)** (2), **[clock_gettime](https://linux.die.net/man/3/clock_gettime)** (3), **[difftime](https://linux.die.net/man/3/difftime)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_time](https://linux.die.net/man/3/explain_time)** (3), **[explain_time_or_die](https://linux.die.net/man/3/explain_time_or_die)** (3), **[getdate](https://linux.die.net/man/3/getdate)** (3), **[libinn](https://linux.die.net/man/3/libinn)** (3), **[localtime](https://linux.die.net/man/3/localtime)** (3), **[lockfile_create](https://linux.die.net/man/3/lockfile_create)** (3), **[lsof](https://linux.die.net/man/8/lsof)** (8), **[metapage](https://linux.die.net/man/1/metapage)** (1), **[misc_conv](https://linux.die.net/man/3/misc_conv)** (3), **[mon](https://linux.die.net/man/8/mon)** (8), **[moncmd](https://linux.die.net/man/1/moncmd)** (1), **[parsedate](https://linux.die.net/man/3/parsedate)** (3), **[pthread_tryjoin_np](https://linux.die.net/man/3/pthread_tryjoin_np)** (3), **[rtc](https://linux.die.net/man/4/rtc)** (4), **[sec](https://linux.die.net/man/1/sec)** (1), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[snmptrapd](https://linux.die.net/man/8/snmptrapd)** (8), **[strace](https://linux.die.net/man/1/strace)** (1), **[strftime](https://linux.die.net/man/3/strftime)** (3), **[strptime](https://linux.die.net/man/3/strptime)** (3), **[tzfile](https://linux.die.net/man/5/tzfile)** (5), **[tzset](https://linux.die.net/man/3/tzset)** (3), **[utmp](https://linux.die.net/man/5/utmp)** (5), **[uuid_time](https://linux.die.net/man/3/uuid_time)** (3), **[zic](https://linux.die.net/man/8/zic)** (8), **[zpool](https://linux.die.net/man/8/zpool)** (8)
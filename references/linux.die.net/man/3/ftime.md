---
title: "ftime(3): return date/time - Linux man page"
source: "https://linux.die.net/man/3/ftime"
---

# ftime(3) - Linux man page

## Name

ftime - return date and time

## Synopsis

**#include <[sys/timeb.h](https://linux.die.net/include/sys/timeb.h)>**

**int ftime(struct timeb *** *tp* **);**

## Description

This function returns the current time as seconds and milliseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC). The time is returned in *tp* , which is declared as follows:

: 
  ```
  struct timeb {
      time_t         time;
      unsigned short millitm;
      short          timezone;
      short          dstflag;
  };
  ```

Here *time* is the number of seconds since the Epoch, and *millitm* is the number of milliseconds since *time* seconds since the Epoch. The *timezone* field is the local timezone measured in minutes of time west of Greenwich (with a negative value indicating minutes east of Greenwich). The *dstflag* field is a flag that, if nonzero, indicates that Daylight Saving time applies locally during the appropriate part of the year.

POSIX.1-2001 says that the contents of the *timezone* and *dstflag* fields are unspecified; avoid relying on them.

## Return Value

This function always returns 0. (POSIX.1-2001 specifies, and some systems document, a -1 error return.)

## Conforming To

4.2BSD, POSIX.1-2001. POSIX.1-2008 removes the specification of **ftime** ().

This function is obsolete. Don't use it. If the time in seconds suffices, **[time](https://linux.die.net/man/2/time)** (2) can be used; **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2) gives microseconds; **[clock_gettime](https://linux.die.net/man/2/clock_gettime)** (2) gives nanoseconds but is not as widely available.

## Bugs

Under libc4 and libc5 the *millitm* field is meaningful. But early glibc2 is buggy and returns 0 there; glibc 2.1.1 is correct again.

## See Also

**[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2), **[time](https://linux.die.net/man/2/time)** (2)

## Referenced By

**[clock_gettime](https://linux.die.net/man/3/clock_gettime)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_ftime](https://linux.die.net/man/3/explain_ftime)** (3), **[explain_ftime_or_die](https://linux.die.net/man/3/explain_ftime_or_die)** (3), **[syscalls](https://linux.die.net/man/2/syscalls)** (2), **[unimplemented](https://linux.die.net/man/2/unimplemented)** (2)
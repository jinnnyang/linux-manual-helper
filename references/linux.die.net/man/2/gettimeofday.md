---
title: "gettimeofday(2): get/set time - Linux man page"
source: "https://linux.die.net/man/2/gettimeofday"
---

# gettimeofday(2) - Linux man page

## Name

gettimeofday, settimeofday - get / set time

## Synopsis

```
#include <sys/time.h>

int gettimeofday(struct timeval *  tv  , struct timezone *  tz  );

int settimeofday(const struct timeval *  tv  , const struct timezone *  tz  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**settimeofday** (): _BSD_SOURCE

## Description

The functions **gettimeofday** () and **settimeofday** () can get and set the time as well as a timezone. The *tv* argument is a *struct timeval* (as specified in *<[sys/time.h](https://linux.die.net/include/sys/time.h)>* ):

: 
  ```
  struct timeval {
      time_t      tv_sec;     /* seconds */
      suseconds_t tv_usec;    /* microseconds */
  };
  ```

and gives the number of seconds and microseconds since the Epoch (see **[time](https://linux.die.net/man/2/time)** (2)). The *tz* argument is a *struct timezone* :
: 
  ```
  struct timezone {
      int tz_minuteswest;     /* minutes west of Greenwich */
      int tz_dsttime;         /* type of DST correction */
  };
  ```

If either *tv* or *tz* is NULL, the corresponding structure is not set or returned. (However, compilation warnings will result if *tv* is NULL.)

The use of the *timezone* structure is obsolete; the *tz* argument should normally be specified as NULL. (See NOTES below.)

Under Linux there are some peculiar "warp clock" semantics associated with the **settimeofday** () system call if on the very first call (after booting) that has a non-NULL *tz* argument, the *tv* argument is NULL and the *tz_minuteswest* field is nonzero. (The *tz_dsttime* field should be zero for this case.) In such a case it is assumed that the CMOS clock is on local time, and that it has to be incremented by this amount to get UTC system time. No doubt it is a bad idea to use this feature.

## Return Value

**gettimeofday** () and **settimeofday** () return 0 for success, or -1 for failure (in which case *errno* is set appropriately).

## Errors

**EFAULT**

One of *tv* or *tz* pointed outside the accessible address space.

**EINVAL**

Timezone (or something else) is invalid.

**EPERM**

The calling process has insufficient privilege to call **settimeofday** (); under Linux the **CAP_SYS_TIME** capability is required.

## Conforming To

SVr4, 4.3BSD. POSIX.1-2001 describes **gettimeofday** () but not **settimeofday** (). POSIX.1-2008 marks **gettimeofday** () as obsolete, recommending the use of **[clock_gettime](https://linux.die.net/man/2/clock_gettime)** (2) instead.

## Notes

The time returned by **gettimeofday** () *is* affected by discontinuous jumps in the system time (e.g., if the system administrator manually changes the system time). If you need a monotonically increasing clock, see **[clock_gettime](https://linux.die.net/man/2/clock_gettime)** (2).

Macros for operating on *timeval* structures are described in **[timeradd](https://linux.die.net/man/3/timeradd)** (3).

Traditionally, the fields of *struct timeval* were of type *long* .

The *tz_dsttime* field has never been used under Linux. Thus, the following is purely of historic interest.

On old systems, the field *tz_dsttime* contains a symbolic constant (values are given below) that indicates in which part of the year Daylight Saving Time is in force. (Note: this value is constant throughout the year: it does not indicate that DST is in force, it just selects an algorithm.) The daylight saving time algorithms defined are as follows:

: 
  ```
  DST_NONE      /* not on DST */
   DST_USA       /* USA style DST */
   DST_AUST      /* Australian style DST */
   DST_WET       /* Western European DST */
   DST_MET       /* Middle European DST */
   DST_EET       /* Eastern European DST */
   DST_CAN       /* Canada */
   DST_GB        /* Great Britain and Eire */
   DST_RUM       /* Romania */
   DST_TUR       /* Turkey */
   DST_AUSTALT   /* Australian style with shift in 1986 */
  ```

Of course it turned out that the period in which Daylight Saving Time is in force cannot be given by a simple algorithm, one per country; indeed, this period is determined by unpredictable political decisions. So this method of representing timezones has been abandoned.

## See Also

**[date](https://linux.die.net/man/1/date)** (1), **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2), **[clock_gettime](https://linux.die.net/man/2/clock_gettime)** (2), **[time](https://linux.die.net/man/2/time)** (2), **[ctime](https://linux.die.net/man/3/ctime)** (3), **[ftime](https://linux.die.net/man/3/ftime)** (3), **[timeradd](https://linux.die.net/man/3/timeradd)** (3), **[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[time](https://linux.die.net/man/7/time)** (7)

## Referenced By

**[adjtime](https://linux.die.net/man/3/adjtime)** (3), **[adjtimex](https://linux.die.net/man/8/adjtimex)** (8), **[alarm](https://linux.die.net/man/2/alarm)** (2), **[apg](https://linux.die.net/man/1/apg)** (1), **[apgd](https://linux.die.net/man/8/apgd)** (8), **[clock_gettime](https://linux.die.net/man/3/clock_gettime)** (3), **[dahdi_test](https://linux.die.net/man/8/dahdi_test)** (8), **[dc_server_new](https://linux.die.net/man/2/dc_server_new)** (2), **[difftime](https://linux.die.net/man/3/difftime)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_gettimeofday](https://linux.die.net/man/3/explain_gettimeofday)** (3), **[explain_gettimeofday_or_die](https://linux.die.net/man/3/explain_gettimeofday_or_die)** (3), **[fio](https://linux.die.net/man/1/fio)** (1), **[getitimer](https://linux.die.net/man/2/getitimer)** (2), **[history](https://linux.die.net/man/5/history)** (5), **[hwclock](https://linux.die.net/man/8/hwclock)** (8), **[libinn](https://linux.die.net/man/3/libinn)** (3), **[localtime](https://linux.die.net/man/3/localtime)** (3), **[nttcp](https://linux.die.net/man/1/nttcp)** (1), **[perlfaq8](https://linux.die.net/man/1/perlfaq8)** (1), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[pth](https://linux.die.net/man/3/pth)** (3), **[qdisk](https://linux.die.net/man/5/qdisk)** (5), **[rtc](https://linux.die.net/man/4/rtc)** (4), **[tzset](https://linux.die.net/man/3/tzset)** (3), **[uuid_time](https://linux.die.net/man/3/uuid_time)** (3)
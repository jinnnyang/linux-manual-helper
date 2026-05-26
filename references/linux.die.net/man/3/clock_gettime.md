---
title: "clock_gettime(3): clock/time functions - Linux man pagetemu"
source: "https://linux.die.net/man/3/clock_gettime"
---

# clock_gettime(3) - Linux man page

## Name

clock_getres, clock_gettime, clock_settime - clock and time functions

## Synopsis

**#include <[time.h](https://linux.die.net/include/time.h)>**

**int clock_getres(clockid_t** *clk_id* **, struct timespec *** *res* **);  
int clock_gettime(clockid_t** *clk_id* **, struct timespec *** *tp* **);  
int clock_settime(clockid_t** *clk_id* **, const struct timespec *** *tp* **);**

## Description

The function **clock_getres** () finds the resolution (precision) of the specified clock *clk_id* , and, if *res* is non-NULL, stores it in the struct timespec pointed to by *res* . The resolution of clocks depends on the implementation and cannot be configured by a particular process. If the time value pointed to by the argument *tp* of **clock_settime** () is not a multiple of *res* , then it is truncated to a multiple of *res* .

The functions **clock_gettime** () and **clock_settime** () retrieve and set the time of the specified clock *clk_id* .

The *res* and *tp* arguments are **timespec** structs, as specified in *<[time.h](https://linux.die.net/include/time.h)>* :

```
struct timespec {
        time_t   tv_sec;        /* seconds */
        long     tv_nsec;       /* nanoseconds */
};
```

The *clk_id* argument is the identifier of the particular clock on which to act. A clock may be system-wide and hence visible for all processes, or per-process if it measures time only within a single process.

All implementations support the system-wide realtime clock, which is identified by **CLOCK_REALTIME** . Its time represents seconds and nanoseconds since the Epoch. When its time is changed, timers for a relative interval are unaffected, but timers for an absolute point in time are affected.

More clocks may be implemented. The interpretation of the corresponding time values and the effect on timers is unspecified.

Sufficiently recent versions of GNU libc and the Linux kernel support the following clocks:

**CLOCK_REALTIME**
: System-wide realtime clock. Setting this clock requires appropriate privileges.

**CLOCK_MONOTONIC**
: Clock that cannot be set and represents monotonic time since some unspecified starting point.

**CLOCK_PROCESS_CPUTIME_ID**
: High-resolution per-process timer from the CPU.

**CLOCK_THREAD_CPUTIME_ID**
: Thread-specific CPU-time clock.

## Return Value

**clock_gettime** (), **clock_settime** () and **clock_getres** () return 0 for success, or -1 for failure (in which case *errno* is set appropriately).

## Errors

**EFAULT**

*tp* points outside the accessible address space.

**EINVAL**

The *clk_id* specified is not supported on this system.

**EPERM**

**clock_settime** () does not have permission to set the clock indicated.

## Note

Most systems require the program be linked with the librt library to use these functions.

## NOTE for SMP systems

The **CLOCK_PROCESS_CPUTIME_ID** and **CLOCK_THREAD_CPUTIME_ID** clocks are realized on many platforms using timers from the CPUs (TSC on i386, AR.ITC on Itanium). These registers may differ between CPUs and as a consequence these clocks may return **bogus results** if a process is migrated to another CPU.

If the CPUs in an SMP system have different clock sources then there is no way to maintain a correlation between the timer registers since each CPU will run at a slightly different frequency. If that is the case then ***clock_getcpuclockid** (0)* will return **ENOENT** to signify this condition. The two clocks will then only be useful if it can be ensured that a process stays on a certain CPU.

The processors in an SMP system do not start all at exactly the same time and therefore the timer registers are typically running at an offset. Some architectures include code that attempts to limit these offsets on bootup. However, the code cannot guarantee to accurately tune the offsets. Glibc contains no provisions to deal with these offsets (unlike the Linux Kernel). Typically these offsets are small and therefore the effects may be negligible in most cases.

## Availability

On POSIX systems on which these functions are available, the symbol **_POSIX_TIMERS** is defined in <[unistd.h](https://linux.die.net/include/unistd.h)> to a value greater than 0. The symbols **_POSIX_MONOTONIC_CLOCK** , **_POSIX_CPUTIME** , **_POSIX_THREAD_CPUTIME** indicate that **CLOCK_MONOTONIC** , **CLOCK_PROCESS_CPUTIME_ID** , **CLOCK_THREAD_CPUTIME_ID** are available. (See also **[sysconf](https://linux.die.net/man/3/sysconf)** (3).)

## Conforming To

SUSv2, POSIX.1-2001.

## See Also

**[date](https://linux.die.net/man/1/date)** (1), **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2), **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2), **[settimeofday](https://linux.die.net/man/2/settimeofday)** (2), **[time](https://linux.die.net/man/2/time)** (2), **[ctime](https://linux.die.net/man/3/ctime)** (3), **[ftime](https://linux.die.net/man/3/ftime)** (3), **[sysconf](https://linux.die.net/man/3/sysconf)** (3)

## Referenced By

**[aio_suspend](https://linux.die.net/man/3/aio_suspend)** (3) rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%92&7&ptpf/%72bgipf+!3=215106%9aihwc)!725201`dopb/%temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFSfNsGrsi1IpN9SM03v1GQ&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)
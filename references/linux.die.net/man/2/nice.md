---
title: "nice(2): change process priority - Linux man page"
source: "https://linux.die.net/man/2/nice"
---

# nice(2) - Linux man page

## Name

nice - change process priority

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int nice(int** *inc* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**nice** (): _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE

## Description

**nice** () adds *inc* to the nice value for the calling process. (A higher nice value means a low priority.) Only the superuser may specify a negative increment, or priority increase. The range for nice values is described in **[getpriority](https://linux.die.net/man/2/getpriority)** (2).

## Return Value

On success, the new nice value is returned (but see NOTES below). On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EPERM**

The calling process attempted to increase its priority by supplying a negative *inc* but has insufficient privileges. Under Linux the **CAP_SYS_NICE** capability is required. (But see the discussion of the **RLIMIT_NICE** resource limit in **[setrlimit](https://linux.die.net/man/2/setrlimit)** (2).)

## Conforming To

SVr4, 4.3BSD, POSIX.1-2001. However, the Linux and (g)libc (earlier than glibc 2.2.4) return value is nonstandard, see below. SVr4 documents an additional **EINVAL** error code.

## Notes

SUSv2 and POSIX.1-2001 specify that **nice** () should return the new nice value. However, the Linux syscall and the **nice** () library function provided in older versions of (g)libc (earlier than glibc 2.2.4) return 0 on success. The new nice value can be found using **[getpriority](https://linux.die.net/man/2/getpriority)** (2).

Since glibc 2.2.4, **nice** () is implemented as a library function that calls **[getpriority](https://linux.die.net/man/2/getpriority)** (2) to obtain the new nice value to be returned to the caller. With this implementation, a successful call can legitimately return -1. To reliably detect an error, set *errno* to 0 before the call, and check its value when **nice** () returns -1.

## See Also

**[nice](https://linux.die.net/man/1/nice)** (1), **[renice](https://linux.die.net/man/1/renice)** (1), **[fork](https://linux.die.net/man/2/fork)** (2), **[getpriority](https://linux.die.net/man/2/getpriority)** (2), **[setpriority](https://linux.die.net/man/2/setpriority)** (2), **[capabilities](https://linux.die.net/man/7/capabilities)** (7)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_nice](https://linux.die.net/man/3/explain_nice)** (3), **[explain_nice_or_die](https://linux.die.net/man/3/explain_nice_or_die)** (3), **[fio](https://linux.die.net/man/1/fio)** (1), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[inn.conf](https://linux.die.net/man/5/inn.conf)** (5), **[mkvmerge](https://linux.die.net/man/1/mkvmerge)** (1), **[openvassd](https://linux.die.net/man/8/openvassd)** (8), **[sched_getaffinity](https://linux.die.net/man/2/sched_getaffinity)** (2), **[sched_getparam](https://linux.die.net/man/2/sched_getparam)** (2), **[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2), **[sge_conf](https://linux.die.net/man/5/sge_conf)** (5), **[sge_queue_conf](https://linux.die.net/man/5/sge_queue_conf)** (5)
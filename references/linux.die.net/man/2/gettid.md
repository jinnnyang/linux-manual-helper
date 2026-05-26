---
title: "gettid(2): thread identification - Linux man page"
source: "https://linux.die.net/man/2/gettid"
---

# gettid(2) - Linux man page

## Name

gettid - get thread identification

## Synopsis

```
#include <sys/types.h>
pid_t gettid(void);
```

*Note* : There is no glibc wrapper for this system call; see NOTES.

## Description

**gettid** () returns the caller's thread ID (TID). In a single-threaded process, the thread ID is equal to the process ID (PID, as returned by ***[getpid](https://linux.die.net/man/2/getpid)** (2)* ). In a multithreaded process, all threads have the same PID, but each one has a unique TID. For further details, see the discussion of **CLONE_THREAD** in ***[clone](https://linux.die.net/man/2/clone)** (2)* .

## Return Value

On success, returns the thread ID of the calling process.

## Errors

This call is always successful.

## Versions

The **gettid** () system call first appeared on Linux in kernel 2.4.11.

## Conforming to

**gettid** () is Linux-specific and should not be used in programs that are intended to be portable.

## Notes

Glibc does not provide a wrapper for this system call; call it using ***[syscall](https://linux.die.net/man/2/syscall)** (2)* .

The thread ID returned by this call is not the same thing as a POSIX thread ID (i.e., the opaque value returned by ***[pthread_self](https://linux.die.net/man/3/pthread_self)** (3)* ).

## See Also

***[capget](https://linux.die.net/man/2/capget)** (2)* , ***[clone](https://linux.die.net/man/2/clone)** (2)* , ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* , ***[fork](https://linux.die.net/man/2/fork)** (2)* , ***[get_robust_list](https://linux.die.net/man/2/get_robust_list)** (2)* , ***[getpid](https://linux.die.net/man/2/getpid)** (2)* , ***[ioprio_set](https://linux.die.net/man/2/ioprio_set)** (2)* , ***[perf_event_open](https://linux.die.net/man/2/perf_event_open)** (2)* , ***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* , ***[sched_setparam](https://linux.die.net/man/2/sched_setparam)** (2)* , ***[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2)* , ***[timer_create](https://linux.die.net/man/2/timer_create)** (2)* , ***[tgkill](https://linux.die.net/man/2/tgkill)** (2)*

## Referenced By

**[capset](https://linux.die.net/man/2/capset)** (2), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[proc](https://linux.die.net/man/5/proc)** (5), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[sched_getaffinity](https://linux.die.net/man/2/sched_getaffinity)** (2)
---
title: "getpid(2): process identification - Linux man page"
source: "https://linux.die.net/man/2/getpid"
---

# getpid(2) - Linux man page

## Name

getpid, getppid - get process identification

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**pid_t getpid(void);  
pid_t getppid(void);**

## Description

**getpid** () returns the process ID of the calling process. (This is often used by routines that generate unique temporary filenames.)

**getppid** () returns the process ID of the parent of the calling process.

## Errors

These functions are always successful.

## Conforming To

POSIX.1-2001, 4.3BSD, SVr4.

## Notes

Since glibc version 2.3.4, the glibc wrapper function for **getpid** () caches PIDs, so as to avoid additional system calls when a process calls **getpid** () repeatedly. Normally this caching is invisible, but its correct operation relies on support in the wrapper functions for **[fork](https://linux.die.net/man/2/fork)** (2), **[vfork](https://linux.die.net/man/2/vfork)** (2), and **[clone](https://linux.die.net/man/2/clone)** (2): if an application bypasses the glibc wrappers for these system calls by using **[syscall](https://linux.die.net/man/2/syscall)** (2), then a call to **getpid** () in the child will return the wrong value (to be precise: it will return the PID of the parent process). See also **[clone](https://linux.die.net/man/2/clone)** (2) for discussion of a case where **getpid** () may return the wrong value even when invoking **[clone](https://linux.die.net/man/2/clone)** (2) via the glibc wrapper function.

## See Also

**[clone](https://linux.die.net/man/2/clone)** (2), **[fork](https://linux.die.net/man/2/fork)** (2), **[kill](https://linux.die.net/man/2/kill)** (2), **[exec](https://linux.die.net/man/3/exec)** (3), **[mkstemp](https://linux.die.net/man/3/mkstemp)** (3), **[tempnam](https://linux.die.net/man/3/tempnam)** (3), **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3), **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3), **[credentials](https://linux.die.net/man/7/credentials)** (7)

## Referenced By

**[awk](https://linux.die.net/man/1/awk)** (1), **[capset](https://linux.die.net/man/2/capset)** (2), **[fcntl](https://linux.die.net/man/2/fcntl)** (2), **[gettid](https://linux.die.net/man/2/gettid)** (2), **[lamtrace](https://linux.die.net/man/1/lamtrace)** (1), **[libcap](https://linux.die.net/man/3/libcap)** (3), **[nttcp](https://linux.die.net/man/1/nttcp)** (1), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[raise](https://linux.die.net/man/3/raise)** (3), **[sched_getaffinity](https://linux.die.net/man/2/sched_getaffinity)** (2), **[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2), **[slapd](https://linux.die.net/man/8/slapd)** (8), **[slapd-config](https://linux.die.net/man/5/slapd-config)** (5), **[slapd.conf](https://linux.die.net/man/5/slapd.conf)** (5)
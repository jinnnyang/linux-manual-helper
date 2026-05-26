---
title: "sched_yield(2): yield processor - Linux man page"
source: "https://linux.die.net/man/2/sched_yield"
---

# sched_yield(2) - Linux man page

## Name

sched_yield - yield the processor

## Synopsis

**#include <[sched.h](https://linux.die.net/include/sched.h)>**

**int sched_yield(void);**

## Description

**sched_yield** () causes the calling thread to relinquish the CPU. The thread is moved to the end of the queue for its static priority and a new thread gets to run.

## Return Value

On success, **sched_yield** () returns 0. On error, -1 is returned, and *errno* is set appropriately.

## Errors

In the Linux implementation, **sched_yield** () always succeeds.

## Conforming to

POSIX.1-2001.

## Notes

If the calling thread is the only thread in the highest priority list at that time, it will continue to run after a call to **sched_yield** ().

POSIX systems on which **sched_yield** () is available define **_POSIX_PRIORITY_SCHEDULING** in *<[unistd.h](https://linux.die.net/include/unistd.h)>* .

Strategic calls to **sched_yield** () can improve performance by giving other threads or processes a chance to run when (heavily) contended resources (e.g., mutexes) have been released by the caller. Avoid calling **sched_yield** () unnecessarily or inappropriately (e.g., when resources needed by other schedulable threads are still held by the caller), since doing so will result in unnecessary context switches, which will degrade system performance.

## See Also

***[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2)* for a description of Linux scheduling

*Programming* for the real world - POSIX.4 by Bill O. Gallmeister, O'Reilly & Associates, Inc., ISBN 1-56592-074-0.

## Referenced By

**[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[pthread_yield](https://linux.die.net/man/3/pthread_yield)** (3)
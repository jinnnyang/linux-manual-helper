---
title: "pthread_yield(3): yield processor - Linux man page"
source: "https://linux.die.net/man/3/pthread_yield"
---

# pthread_yield(3) - Linux man page

## Name

pthread_yield - yield the processor

## Synopsis

```
#define _GNU_SOURCE             /* See  feature_test_macros (7) */#include
<pthread.h>int pthread_yield(void);
```

Compile and link with *-pthread* .

## Description

**pthread_yield** () causes the calling thread to relinquish the CPU. The thread is placed at the end of the run queue for its static priority and another thread is scheduled to run. For further details, see ***[sched_yield](https://linux.die.net/man/2/sched_yield)** (2)*

## Return Value

On success, **pthread_yield** () returns 0; on error, it returns an error number.

## Errors

On Linux, this call always succeeds (but portable and future-proof applications should nevertheless handle a possible error return).

## Conforming to

This call is nonstandard, but present on several other systems. Use the standardized ***[sched_yield](https://linux.die.net/man/2/sched_yield)** (2)* instead.

## Notes

On Linux, this function is implemented as a call to ***[sched_yield](https://linux.die.net/man/2/sched_yield)** (2)* .

## See Also

***[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2)* , ***[sched_yield](https://linux.die.net/man/2/sched_yield)** (2)* , ***[pthreads](https://linux.die.net/man/7/pthreads)** (7)*
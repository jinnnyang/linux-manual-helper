---
title: sched_setparam(2) - Linux man page
source: "https://linux.die.net/man/2/sched_setparam"
---

# sched_setparam(2) - Linux man page

## Name

sched_setparam, sched_getparam - set and get scheduling parameters

## Synopsis

```
#include <sched.h>

int sched_setparam(pid_t   pid  , const struct sched_param *  param  );

int sched_getparam(pid_t   pid  , struct sched_param *  param  );

struct sched_param {
    ...
    int   sched_priority  ;
    ...
};
```

## Description

**sched_setparam** () sets the scheduling parameters associated with the scheduling policy for the process identified by *pid* . If *pid* is zero, then the parameters of the calling process are set. The interpretation of the argument *param* depends on the scheduling policy of the process identified by *pid* . See **[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2) for a description of the scheduling policies supported under Linux.

**sched_getparam** () retrieves the scheduling parameters for the process identified by *pid* . If *pid* is zero, then the parameters of the calling process are retrieved.

**sched_setparam** () checks the validity of *param* for the scheduling policy of the process. The value *param->sched_priority* must lie within the range given by **[sched_get_priority_min](https://linux.die.net/man/2/sched_get_priority_min)** (2) and **[sched_get_priority_max](https://linux.die.net/man/2/sched_get_priority_max)** (2).

For a discussion of the privileges and resource limits related to scheduling priority and policy, see **[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2).

POSIX systems on which **sched_setparam** () and **sched_getparam** () are available define **_POSIX_PRIORITY_SCHEDULING** in *<[unistd.h](https://linux.die.net/include/unistd.h)>* .

## Return Value

On success, **sched_setparam** () and **sched_getparam** () return 0. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EINVAL**

The argument *param* does not make sense for the current scheduling policy.

**EPERM**

The calling process does not have appropriate privileges (Linux: does not have the **CAP_SYS_NICE** capability).

**ESRCH**

The process whose ID is *pid* could not be found.

## Conforming To

POSIX.1-2001.

## Notes

Scheduling parameters are in fact per-thread attributes on Linux; see **[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2).

## See Also

**[getpriority](https://linux.die.net/man/2/getpriority)** (2), **[nice](https://linux.die.net/man/2/nice)** (2), **[sched_get_priority_max](https://linux.die.net/man/2/sched_get_priority_max)** (2), **[sched_get_priority_min](https://linux.die.net/man/2/sched_get_priority_min)** (2), **[sched_getaffinity](https://linux.die.net/man/2/sched_getaffinity)** (2), **[sched_getscheduler](https://linux.die.net/man/2/sched_getscheduler)** (2), **[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2), **[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2), **[setpriority](https://linux.die.net/man/2/setpriority)** (2), **[capabilities](https://linux.die.net/man/7/capabilities)** (7)

*Programming for the real world - POSIX.4* by Bill O. Gallmeister, O'Reilly & Associates, Inc., ISBN 1-56592-074-0.

## Referenced By

**[credentials](https://linux.die.net/man/7/credentials)** (7), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[gettid](https://linux.die.net/man/2/gettid)** (2), **[pthreads](https://linux.die.net/man/7/pthreads)** (7)
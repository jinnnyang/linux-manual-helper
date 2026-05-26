---
title: pthread_attr_setschedpolicy(3) - Linux man page
source: "https://linux.die.net/man/3/pthread_attr_setschedpolicy"
---

# pthread_attr_setschedpolicy(3) - Linux man page

## Name

pthread_attr_setschedpolicy, pthread_attr_getschedpolicy - set/get scheduling policy attribute in thread attributes object

## Synopsis

```
#include <pthread.h>

int pthread_attr_setschedpolicy(pthread_attr_t *  attr  , int   policy  );
int pthread_attr_getschedpolicy(pthread_attr_t *  attr  , int   *policy  );

 Compile and link with  -pthread .
```

## Description

The **pthread_attr_setschedpolicy** () function sets the scheduling policy attribute of the thread attributes object referred to by *attr* to the value specified in *policy* . This attribute determines the scheduling policy of a thread created using the thread attributes object *attr* .

The supported values for *policy* are **SCHED_FIFO** , **SCHED_RR** , and **SCHED_OTHER** , with the semantics described in **[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2).

The **pthread_attr_getschedpolicy** () returns the scheduling policy attribute of the thread attributes object *attr* in the buffer pointed to by *policy* .

## Return Value

On success, these functions return 0; on error, they return a nonzero error number.

## Errors

**pthread_attr_setschedpolicy** () can fail with the following error:

**EINVAL**

Invalid value in *policy* .
POSIX.1-2001 also documents an optional **ENOTSUP** error ("attempt was made to set the attribute to an unsupported value") for **pthread_attr_setschedpolicy** ().

## Conforming To

POSIX.1-2001.

## Example

See **[pthread_setschedparam](https://linux.die.net/man/3/pthread_setschedparam)** (3).

## See Also

**[sched_setscheduler](https://linux.die.net/man/2/sched_setscheduler)** (2), **[pthread_attr_init](https://linux.die.net/man/3/pthread_attr_init)** (3), **[pthread_attr_setinheritsched](https://linux.die.net/man/3/pthread_attr_setinheritsched)** (3), **[pthread_attr_setschedparam](https://linux.die.net/man/3/pthread_attr_setschedparam)** (3), **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3), **[pthread_setschedparam](https://linux.die.net/man/3/pthread_setschedparam)** (3), **[pthread_setschedprio](https://linux.die.net/man/3/pthread_setschedprio)** (3), **[pthreads](https://linux.die.net/man/7/pthreads)** (7)

## Referenced By

**[pthread_attr_getscope](https://linux.die.net/man/3/pthread_attr_getscope)** (3)
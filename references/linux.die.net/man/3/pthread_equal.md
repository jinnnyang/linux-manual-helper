---
title: "pthread_equal(3): compare thread IDs - Linux man page"
source: "https://linux.die.net/man/3/pthread_equal"
---

# pthread_equal(3) - Linux man page

## Name

pthread_equal - compare thread IDs

## Synopsis

```
#include <pthread.h>int pthread_equal(pthread_t t1, pthread_t t2);
Compile and link with -pthread.
```

## Description

The **pthread_equal** () function compares two thread identifiers.

## Return Value

If the two thread IDs are equal, **pthread_equal** () returns a nonzero value; otherwise, it returns 0.

## Errors

This function always succeeds.

## Conforming to

POSIX.1-2001.

## Notes

The **pthread_equal** () function is necessary because thread IDs should be considered opaque: there is no portable way for applications to directly compare two *pthread_t* values.

## See Also

***[pthread_create](https://linux.die.net/man/3/pthread_create)** (3)* , ***[pthread_self](https://linux.die.net/man/3/pthread_self)** (3)* , ***[pthreads](https://linux.die.net/man/7/pthreads)** (7)*
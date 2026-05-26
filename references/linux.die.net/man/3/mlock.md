---
title: "mlock(3): lock mutex - Linux man page"
source: "https://linux.die.net/man/3/mlock"
---

# mlock(3) - Linux man page

## Name

mLock - lock a mutex.

## Synopsis

```
#include <util/ulocks.h>

NEOERR *mLock(pthread_mutex_t *mutex);
```

## Arguments

mutex - mutex to lock.

## Description

Locks the mutex <mutex>. This call blocks until the mutex is acquired.

MT-Level: Safe.

## Return Value

None.

## See Also

***[mcreate](https://linux.die.net/man/3/mcreate)** (3)* , ***[fcreate](https://linux.die.net/man/3/fcreate)** (3)* , ***[munlock](https://linux.die.net/man/3/munlock)** (3)* , ***[funlock](https://linux.die.net/man/3/funlock)** (3)* , ***[cbroadcast](https://linux.die.net/man/3/cbroadcast)** (3)* , ***[csignal](https://linux.die.net/man/3/csignal)** (3)* , ***[ffind](https://linux.die.net/man/3/ffind)** (3)* , ***[cdestroy](https://linux.die.net/man/3/cdestroy)** (3)* , ***[ccreate](https://linux.die.net/man/3/ccreate)** (3)* , ***[mdestroy](https://linux.die.net/man/3/mdestroy)** (3)* , ***[cwait](https://linux.die.net/man/3/cwait)** (3)* , ***[flock](https://linux.die.net/man/3/flock)** (3)* , ***[fdestroy](https://linux.die.net/man/3/fdestroy)** (3)* , **mLock**

## Referenced By

**[memtester](https://linux.die.net/man/8/memtester)** (8), **[proc](https://linux.die.net/man/5/proc)** (5)
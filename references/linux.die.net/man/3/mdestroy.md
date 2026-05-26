---
title: "mdestroy(3): destroy mutex - Linux man page"
source: "https://linux.die.net/man/3/mdestroy"
---

# mdestroy(3) - Linux man page

## Name

mDestroy - destroy a mutex.

## Synopsis

```
#include <util/ulocks.h>

void mDestroy(pthread_mutex_t *mutex);
```

## Arguments

mutex - mutex to destroy.

## Description

Destroys the mutex <mutex> that was initialized by mCreate().

MT-Level: Safe for unique <mutex>.

## Return Value

None.

## See Also

***[mcreate](https://linux.die.net/man/3/mcreate)** (3)* , ***[fcreate](https://linux.die.net/man/3/fcreate)** (3)* , ***[munlock](https://linux.die.net/man/3/munlock)** (3)* , ***[funlock](https://linux.die.net/man/3/funlock)** (3)* , ***[cbroadcast](https://linux.die.net/man/3/cbroadcast)** (3)* , ***[csignal](https://linux.die.net/man/3/csignal)** (3)* , ***[ffind](https://linux.die.net/man/3/ffind)** (3)* , ***[cdestroy](https://linux.die.net/man/3/cdestroy)** (3)* , ***[ccreate](https://linux.die.net/man/3/ccreate)** (3)* , ***mDestroy** (3)* , ***[cwait](https://linux.die.net/man/3/cwait)** (3)* , ***[flock](https://linux.die.net/man/3/flock)** (3)* , ***[fdestroy](https://linux.die.net/man/3/fdestroy)** (3)* , **mLock**

## Referenced By

**[mlock](https://linux.die.net/man/3/mlock)** (3)
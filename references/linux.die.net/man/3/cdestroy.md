---
title: "cdestroy(3): destroy condition variable - Linux man page"
source: "https://linux.die.net/man/3/cdestroy"
---

# cdestroy(3) - Linux man page

## Name

cDestroy - destroy a condition variable.

## Synopsis

```
#include <util/ulocks.h>

void cDestroy(pthread_cond_t *cond);
```

## Arguments

cond - condition variable to destroy.

## Description

Destroys the condition variable <cond> that was initialized by cCreate().

MT-Level: Safe for unique <cond>.

## Return Value

None.

## See Also

***[mcreate](https://linux.die.net/man/3/mcreate)** (3)* , ***[fcreate](https://linux.die.net/man/3/fcreate)** (3)* , ***[munlock](https://linux.die.net/man/3/munlock)** (3)* , ***[funlock](https://linux.die.net/man/3/funlock)** (3)* , ***[cbroadcast](https://linux.die.net/man/3/cbroadcast)** (3)* , ***[csignal](https://linux.die.net/man/3/csignal)** (3)* , ***[ffind](https://linux.die.net/man/3/ffind)** (3)* , ***cDestroy** (3)* , ***[ccreate](https://linux.die.net/man/3/ccreate)** (3)* , ***[mdestroy](https://linux.die.net/man/3/mdestroy)** (3)* , ***[cwait](https://linux.die.net/man/3/cwait)** (3)* , ***[flock](https://linux.die.net/man/3/flock)** (3)* , ***[fdestroy](https://linux.die.net/man/3/fdestroy)** (3)* , **mLock**

## Referenced By

**[mlock](https://linux.die.net/man/3/mlock)** (3)
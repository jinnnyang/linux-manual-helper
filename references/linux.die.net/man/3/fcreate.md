---
title: "fcreate(3): create file lock - Linux man page"
source: "https://linux.die.net/man/3/fcreate"
---

# fcreate(3) - Linux man page

## Name

fCreate - create a file lock.

## Synopsis

```
#include <util/ulocks.h>

NEOERR *fCreate(int *plock, const char *file);
```

## Arguments

plock - place for lock.  
file - path of file to use as lock.

## Description

Creates a file lock on named file <file>. The lock is returned in <plock>.

MT-Level: Safe.

## Return Value

plock - set to lock identifier.

## See Also

***[mcreate](https://linux.die.net/man/3/mcreate)** (3)* , ***fCreate** (3)* , ***[munlock](https://linux.die.net/man/3/munlock)** (3)* , ***[funlock](https://linux.die.net/man/3/funlock)** (3)* , ***[cbroadcast](https://linux.die.net/man/3/cbroadcast)** (3)* , ***[csignal](https://linux.die.net/man/3/csignal)** (3)* , ***[ffind](https://linux.die.net/man/3/ffind)** (3)* , ***[cdestroy](https://linux.die.net/man/3/cdestroy)** (3)* , ***[ccreate](https://linux.die.net/man/3/ccreate)** (3)* , ***[mdestroy](https://linux.die.net/man/3/mdestroy)** (3)* , ***[cwait](https://linux.die.net/man/3/cwait)** (3)* , ***[flock](https://linux.die.net/man/3/flock)** (3)* , ***[fdestroy](https://linux.die.net/man/3/fdestroy)** (3)* , **mLock**

## Referenced By

**[mlock](https://linux.die.net/man/3/mlock)** (3)
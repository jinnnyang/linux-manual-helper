---
title: "dictreleaselock(3): release lock on value - Linux man page"
source: "https://linux.die.net/man/3/dictreleaselock"
---

# dictreleaselock(3) - Linux man page

## Name

dictReleaseLock - release lock on value.

## Synopsis

```
#include <util/dict.h>

void dictReleaseLock(dictCtx dict, void *lock);
```

## Arguments

dict - dictionary containing value to release.  
lock - lock to release.

## Description

Releases the lock on the value associated with <lock>. Once the lock is released, the dictCleanupFunc callback can be called for the value (see dictCleanup()).

MT-Level: Safe if <dict> thread-safe.

## Return Value

None.

## See Also

***[dictdestroy](https://linux.die.net/man/3/dictdestroy)** (3)* , ***[dictcleanup](https://linux.die.net/man/3/dictcleanup)** (3)* , ***dictReleaseLock** (3)* , ***[dictremove](https://linux.die.net/man/3/dictremove)** (3)* , ***[dictnext](https://linux.die.net/man/3/dictnext)** (3)* , ***[dictcreate](https://linux.die.net/man/3/dictcreate)** (3)* , ***[dictsetvalue](https://linux.die.net/man/3/dictsetvalue)** (3)* , ***[dictmodifyvalue](https://linux.die.net/man/3/dictmodifyvalue)** (3)* , **dictSearch**

## Referenced By

**[dictsearch](https://linux.die.net/man/3/dictsearch)** (3)
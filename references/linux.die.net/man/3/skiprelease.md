---
title: "skiprelease(3): release lock on value - Linux man page"
source: "https://linux.die.net/man/3/skiprelease"
---

# skiprelease(3) - Linux man page

## Name

skipRelease - release lock on value.

## Synopsis

```
#include <util/skiplist.h>

void skipRelease(skipList list, void *lock);
```

## Arguments

list - list containing value to release.  
lock - lock to release.

## Description

Releases the lock on the value associated with <lock>. Once the lock is released, the freeValue callback can be called and the item freed (see skipNewList()).

MT-Level: Safe if <list> thread-safe.

## Return Value

None.

## See Also

***[skipdelete](https://linux.die.net/man/3/skipdelete)** (3)* , ***[skipfreelist](https://linux.die.net/man/3/skipfreelist)** (3)* , ***skipRelease** (3)* , ***[skipinsert](https://linux.die.net/man/3/skipinsert)** (3)* , ***[skipsearch](https://linux.die.net/man/3/skipsearch)** (3)* , ***[skipnext](https://linux.die.net/man/3/skipnext)** (3)* , **skipNewList**

## Referenced By

**[skipnewlist](https://linux.die.net/man/3/skipnewlist)** (3)
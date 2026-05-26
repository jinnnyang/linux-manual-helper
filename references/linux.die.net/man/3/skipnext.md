---
title: "skipnext(3): find next item - Linux man page"
source: "https://linux.die.net/man/3/skipnext"
---

# skipnext(3) - Linux man page

## Name

skipNext - find next item.

## Synopsis

```
#include <util/skiplist.h>

void *skipNext(skipList list, UINT32 *pkey, void **plock);
```

## Arguments

list - list to search in.  
pkey - pointer to previous key (0 to start).  
plock - place for value lock (or NULL).

## Description

Searches in list <list> for item with key next larger that the one in <pkey>, and returns its value if found, or NULL if not. If <plock> is non-NULL, then the lock returned in <plock> will be associated with the returned value. Until this lock is passed to skipRelease(), the value will not be freed with the freeValue callback (see skipNewList()).

MT-Level: Safe if <list> thread-safe.

## Return Value

pkey - set to new key.  
plock - set to value lock.

## See Also

***[skipdelete](https://linux.die.net/man/3/skipdelete)** (3)* , ***[skipfreelist](https://linux.die.net/man/3/skipfreelist)** (3)* , ***[skiprelease](https://linux.die.net/man/3/skiprelease)** (3)* , ***[skipinsert](https://linux.die.net/man/3/skipinsert)** (3)* , ***[skipsearch](https://linux.die.net/man/3/skipsearch)** (3)* , ***skipNext** (3)* , **skipNewList**

## Referenced By

**[skipnewlist](https://linux.die.net/man/3/skipnewlist)** (3)
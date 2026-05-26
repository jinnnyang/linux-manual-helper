---
title: "skipnewlist(3): create skip list - Linux man page"
source: "https://linux.die.net/man/3/skipnewlist"
---

# skipnewlist(3) - Linux man page

## Name

skipNewList - create a skip list.

## Synopsis

```
#include <util/skiplist.h>

NEOERR *skipNewList(skipList *skip, int threaded, int root, int maxLevel,
                     int flushLimit, skipFreeValue freeValue, void *ctx);
```

## Arguments

threaded - true if list should be thread-safe.  
root - performance parameter (see above).  
maxLevel - performance parameter (see above).  
flushLimit - max deleted items to keep cached before  
forcing a flush.  
freeValue - callback made whenever a value is flushed.  
ctx - context to pass to <freeValue>.

## Description

Returns a new skip list. If <threaded> is true, list is multi-thread safe. <root> and <maxLevel> determine performance and expected size (see discussion above). <flushLimit> is for threaded lists and determines the maximum number of deleted items to keep cached during concurrent searches. Once the limit is reached, new concurrent reads are blocked until all deleted items are flushed.

MT-Level: Safe.

## Return Value

None.

## See Also

***[skipdelete](https://linux.die.net/man/3/skipdelete)** (3)* , ***[skipfreelist](https://linux.die.net/man/3/skipfreelist)** (3)* , ***[skiprelease](https://linux.die.net/man/3/skiprelease)** (3)* , ***[skipinsert](https://linux.die.net/man/3/skipinsert)** (3)* , ***[skipsearch](https://linux.die.net/man/3/skipsearch)** (3)* , ***[skipnext](https://linux.die.net/man/3/skipnext)** (3)* , **skipNewList**
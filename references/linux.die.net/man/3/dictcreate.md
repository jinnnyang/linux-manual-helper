---
title: "dictcreate(3): create new dictionary - Linux man page"
source: "https://linux.die.net/man/3/dictcreate"
---

# dictcreate(3) - Linux man page

## Name

dictCreate - create new dictionary.

## Synopsis

```
#include <util/dict.h>

NEOERR *dictCreate(dictCtx *dict, BOOL threaded, UINT32 root, UINT32 maxLevel,

    UINT32 flushLimit, BOOL useCase,
    dictFreeValueFunc freeValue, void *freeRock);
```

## Arguments

threaded - true if list should be thread-safe.  
root - performance parameter (see above).  
maxLevel - performance parameter (see above).  
flushLimit - max deleted items to keep cached before  
forcing a flush.  
useCase - true to be case sensitive in identifiers  
freeValue - callback when freeing a value  
freeRock - context for freeValue callback

## Description

Returns a dictionary. If <threaded> is true, list is multi-thread safe. <root>, <maxLevel>, and <flushLimit> act as for skipNewList() (see skiplist.h)

MT-Level: Safe.

## Return Value

None.

## See Also

***[dictdestroy](https://linux.die.net/man/3/dictdestroy)** (3)* , ***[dictcleanup](https://linux.die.net/man/3/dictcleanup)** (3)* , ***[dictreleaselock](https://linux.die.net/man/3/dictreleaselock)** (3)* , ***[dictremove](https://linux.die.net/man/3/dictremove)** (3)* , ***[dictnext](https://linux.die.net/man/3/dictnext)** (3)* , ***dictCreate** (3)* , ***[dictsetvalue](https://linux.die.net/man/3/dictsetvalue)** (3)* , ***[dictmodifyvalue](https://linux.die.net/man/3/dictmodifyvalue)** (3)* , **dictSearch**

## Referenced By

**[dictsearch](https://linux.die.net/man/3/dictsearch)** (3)
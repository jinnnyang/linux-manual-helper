---
title: "skipfreelist(3): free skip list - Linux man page"
source: "https://linux.die.net/man/3/skipfreelist"
---

# skipfreelist(3) - Linux man page

## Name

skipFreeList - free a skip list.

## Synopsis

```
#include <util/skiplist.h>

void skipFreeList(skipList list);
```

## Arguments

list - list to free.

## Description

Release all resources used by <list> including all key/value pairs.

MT-Level: Safe for unique <list>.

## Return Value

None.

## See Also

***[skipdelete](https://linux.die.net/man/3/skipdelete)** (3)* , ***skipFreeList** (3)* , ***[skiprelease](https://linux.die.net/man/3/skiprelease)** (3)* , ***[skipinsert](https://linux.die.net/man/3/skipinsert)** (3)* , ***[skipsearch](https://linux.die.net/man/3/skipsearch)** (3)* , ***[skipnext](https://linux.die.net/man/3/skipnext)** (3)* , **skipNewList**

## Referenced By

**[skipnewlist](https://linux.die.net/man/3/skipnewlist)** (3)
---
title: xmtablistfree(3) - Linux man page
source: "https://linux.die.net/man/3/xmtablistfree"
---

# xmtablistfree(3) - Linux man page

## Name

**XmTabListFree** - A convenience function that frees the memory of a new tab list

## Synopsis

```
#include <Xm/Xm.h>
 void XmTabListFree (
 XmTabList tablist );
```

## Description

**XmTabListFree** recovers memory used by a tab list. In addition, this function frees all contained tabs. If the *tablist* is NULL, the function returns immediately.

*tablist*

Specifies the tab list to be freed.

## Related

**[xmtablist](https://linux.die.net/man/3/xmtablist)** (3).

## Referenced By

**[xmstringtableproposetablist](https://linux.die.net/man/3/xmstringtableproposetablist)** (3), **[xmtablistcopy](https://linux.die.net/man/3/xmtablistcopy)** (3), **[xmtablistinserttabs](https://linux.die.net/man/3/xmtablistinserttabs)** (3), **[xmtablistremovetabs](https://linux.die.net/man/3/xmtablistremovetabs)** (3)
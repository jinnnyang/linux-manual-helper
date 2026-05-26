---
title: xmtabfree(3) - Linux man page
source: "https://linux.die.net/man/3/xmtabfree"
---

# xmtabfree(3) - Linux man page

## Name

**XmTabFree** - A convenience function that frees a tab

## Synopsis

```
#include <Xm/Xm.h>
 void XmTabFree (
 XmTab tab );
```

## Description

**XmTabFree** frees the memory associated with the specified tab.

*tab*

Specifies the tab to be freed.

## Related

**[xmtab](https://linux.die.net/man/3/xmtab)** (3).

## Referenced By

**[xmtabcreate](https://linux.die.net/man/3/xmtabcreate)** (3), **[xmtablistgettab](https://linux.die.net/man/3/xmtablistgettab)** (3)
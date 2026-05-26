---
title: xmmultilistselectallitems(3) - Linux man page
source: "https://linux.die.net/man/3/xmmultilistselectallitems"
---

# xmmultilistselectallitems(3) - Linux man page

## Name

**XmMultiListSelectAllItems** - an MultiList function that selects all rows of the list

## Synopsis

```
#include <Xm/MultiList.h>
 void XmMultiListSelectAllItems (
 Widget widget );
```

## Description

Selects all rows of the passed MultiList widget and returns nothing.

*widget*

Specifies the ID of the MultiList widget from whose list items is deselected.
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).
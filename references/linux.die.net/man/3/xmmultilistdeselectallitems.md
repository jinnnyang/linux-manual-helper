---
title: xmmultilistdeselectallitems(3) - Linux man page
source: "https://linux.die.net/man/3/xmmultilistdeselectallitems"
---

# xmmultilistdeselectallitems(3) - Linux man page

## Name

**XmMultiListDeselectAllItems** - an MultiList function that deselects all rows of the list

## Synopsis

```
#include <Xm/MultiList.h>
 void XmMultiListDeselectAllItems (
 Widget widget );
```

## Description

Unselects all rows of the passed MultiList widget and returns nothing.

*widget*

Specifies the ID of the MultiList widget from whose list items is deselected.
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).
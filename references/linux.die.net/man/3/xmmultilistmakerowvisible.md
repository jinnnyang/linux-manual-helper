---
title: xmmultilistmakerowvisible(3) - Linux man page
source: "https://linux.die.net/man/3/xmmultilistmakerowvisible"
---

# xmmultilistmakerowvisible(3) - Linux man page

## Name

**XmMultiListMakeRowVisible** - A MultiList function that shifts the visible list rows as desired

## Synopsis

```
#include <Xm/MultiList.h>
 void XmMultiListMakeRowVisible (
 Widget widget ,
 int row );
```

## Description

**XmMultiListMakeRowVisible** makes specified row visible.

*widget*

Specifies the ID of the MultiList widget from whose list an item is selected.

*row*

Specifies the row number (starting from 0) to be visible in the MultiList widget.
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).
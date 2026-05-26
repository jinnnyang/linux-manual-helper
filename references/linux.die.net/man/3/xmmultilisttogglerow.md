---
title: xmmultilisttogglerow(3) - Linux man page
source: "https://linux.die.net/man/3/xmmultilisttogglerow"
---

# xmmultilisttogglerow(3) - Linux man page

## Name

**XmMultiListToggleRow** - An MultiList function that toggles the selection state of a specified row

## Synopsis

```
#include <Xm/MultiList.h>
 void XmMultiListToggleRow (
 Widget widget ,
 short row );
```

## Description

**XmMultiListToggleRow** toggles the selection state of a row designated by row argument of the passed MultiList widget.

*widget*

Specifies the ID of the MultiList from whose list an item is unselected.

*row*

Specified the number of row to toggle.
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).
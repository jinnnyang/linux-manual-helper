---
title: xmmultilistdeselectitems(3) - Linux man page
source: "https://linux.die.net/man/3/xmmultilistdeselectitems"
---

# xmmultilistdeselectitems(3) - Linux man page

## Name

**XmMultiListDeselectItems** - A MultiList function that deselects items in the list by matching column entries

## Synopsis

```
#include <Xm/MultiList.h>
 void XmMultiListDeselectItems (
 Widget widget ,
 XmString item ,
 int column );
```

## Description

**XmMultiListDeselectItems** unhighlights rows in the list where column number *column* matches *item* .

*widget*

Specifies the ID of the MultiList widget from whose list an item is selected.

*item*

Specifies XmString to use as selection key.

*column*

Specifies a column number (starting from 0) to match, or XmANY_COLUMN for looking for any column.
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).
---
title: xmmultilistgetselectedrows(3) - Linux man page
source: "https://linux.die.net/man/3/xmmultilistgetselectedrows"
---

# xmmultilistgetselectedrows(3) - Linux man page

## Name

**XmMultiListGetSelectedRows** - an MultiList function that returns the rows that currently are selected.

## Synopsis

```
#include <Xm/MultiList.h>
 XmMultiListRowInfo ** XmMultiListGetSelectedRows (
 Widget widget );
```

## Description

Use this routine to find the rows that currently are selected in an MultiList widget.

*widget*

Specifies the ID of the MultiList widget.
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Return

The XmMultiListRowInfo ** returned by this function contains a NULL terminated array of XmMultiListRowInfo pointers. The calling routine is responsible for freeing the returned pointer with XtFree(). The function will return NULL if no elements are selected.

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).
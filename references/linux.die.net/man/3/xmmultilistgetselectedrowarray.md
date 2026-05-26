---
title: xmmultilistgetselectedrowarray(3) - Linux man page
source: "https://linux.die.net/man/3/xmmultilistgetselectedrowarray"
---

# xmmultilistgetselectedrowarray(3) - Linux man page

## Name

**XmMultiListGetSelectedRowArray** - an MultiList function that returns an array of integers which are selected row numbers.

## Synopsis

```
#include <Xm/MultiList.h>
 int * XmMultiListGetSelectedRowArray (
 Widget widget ,
 int * num_rows );
```

## Description

This routine creates an array of integers which are selected row numbers in the MultiList widget.

*widget*

Specifies the ID of the MultiList widget.

*num_rows*

Specifies pointer to the integer indicates number of returned row numbers.
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Return

The **int *** returned by this function contains a selected rows numbers array. The calling routine is responsible for freeing the returned pointer with XtFree(). The function will return NULL if no elements are selected.

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).
---
title: xmrendertablecvttoprop(3) - Linux man page
source: "https://linux.die.net/man/3/xmrendertablecvttoprop"
---

# xmrendertablecvttoprop(3) - Linux man page

## Name

**XmRenderTableCvtToProp** - A render table function that converts a render table to a string representation

## Synopsis

```
#include <Xm/Xm.h>
 unsigned int XmRenderTableCvtToProp (
 Widget widget ,
 XmRenderTable table ,
 char **prop_return );
```

## Description

**XmRenderTableCvtToProp** converts a render table to a string of characters representing the render table. This routine is typically used by the source of a data transfer operation to produce a representation for transferring a render table to a destination.

*widget*

Specifies the widget that is the source of the render table

*table*

Specifies a render table to be converted
*prop_return*
: Specifies a pointer to a string that is created and returned by this function. The function allocates space to hold the returned string. The application is responsible for managing this allocated space. The application can recover this allocated space by calling **XtFree** .

## Return

Returns the number of bytes in the string representation.

## Related

**[xmrendertable](https://linux.die.net/man/3/xmrendertable)** (3) and **[xmrendertablecvtfromprop](https://linux.die.net/man/3/xmrendertablecvtfromprop)** (3).
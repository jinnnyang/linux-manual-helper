---
title: xmrendertablecvtfromprop(3) - Linux man page
source: "https://linux.die.net/man/3/xmrendertablecvtfromprop"
---

# xmrendertablecvtfromprop(3) - Linux man page

## Name

**XmRenderTableCvtFromProp** - A render table function that converts from a string representation to a render table

## Synopsis

```
#include <Xm/Xm.h>
 XmRenderTable XmRenderTableCvtFromProp (
 Widget widget ,
 char *property ,
 unsigned int length );
```

## Description

**XmRenderTableCvtFromProp** converts a string of characters representing a render table to a render table. This routine is typically used by the destination of a data transfer operation to produce a render table from a transferred representation.

*widget*

Specifies the widget that is the destination for the render table

*property*

Specifies a string of characters representing a render table

*length*

Specifies the number of bytes in *property*

## Return

Returns a render table. The function allocates space to hold the returned render table. The application is responsible for managing this allocated space. The application can recover this allocated space by calling **XmRenderTableFree** .

## Related

**[xmrendertable](https://linux.die.net/man/3/xmrendertable)** (3), **[xmrendertablecvttoprop](https://linux.die.net/man/3/xmrendertablecvttoprop)** (3), and **[xmrendertablefree](https://linux.die.net/man/3/xmrendertablefree)** (3).
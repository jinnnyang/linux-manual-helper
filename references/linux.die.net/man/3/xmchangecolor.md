---
title: xmchangecolor(3) - Linux man page
source: "https://linux.die.net/man/3/xmchangecolor"
---

# xmchangecolor(3) - Linux man page

## Name

**XmChangeColor** - Recalculates all associated colors of a widget

## Synopsis

```
#include <Xm/Xm.h>
 void XmChangeColor (
 Widget widget ,
 Pixel background );
```

## Description

**XmChangeColor** handles all color modifications for the specified widget when a new background pixel value is specified. This function recalculates the foreground, select, and shadow colors based on the new background color and sets the corresponding resources for the widget. If a color calculation procedure has been set by a call to **XmSetColorCalculation** , **XmChangeColor** uses that procedure to calculate the new colors. Otherwise, the routine uses a default procedure.

*widget*

Specifies the widget ID whose colors will be updated
*background*
: Specifies the background color pixel value

## Related

**[xmgetcolorcalculation](https://linux.die.net/man/3/xmgetcolorcalculation)** (3), **[xmgetcolors](https://linux.die.net/man/3/xmgetcolors)** (3), and **[xmsetcolorcalculation](https://linux.die.net/man/3/xmsetcolorcalculation)** (3).

## Referenced By

**[xmmanager](https://linux.die.net/man/3/xmmanager)** (3), **[xmprimitive](https://linux.die.net/man/3/xmprimitive)** (3)
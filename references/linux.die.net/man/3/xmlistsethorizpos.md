---
title: xmlistsethorizpos(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistsethorizpos"
---

# xmlistsethorizpos(3) - Linux man page

## Name

**XmListSetHorizPos** - A List function that scrolls to the specified position in the list

## Synopsis

```
#include <Xm/List.h>
 void XmListSetHorizPos (
 Widget widget ,
 int position );
```

## Description

**XmListSetHorizPos** sets the **XmNvalue** resource of the horizontal ScrollBar to the specified position and updates the visible portion of the list with the new value if the List widget's **XmNlistSizePolicy** is set to **XmCONSTANT** or **XmRESIZE_IF_POSSIBLE** and the horizontal ScrollBar is currently visible. This is equivalent to moving the horizontal ScrollBar to the specified position.

*widget*

Specifies the ID of the List widget

*position*

Specifies the horizontal position
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
---
title: xmlistgetkbditempos(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistgetkbditempos"
---

# xmlistgetkbditempos(3) - Linux man page

## Name

**XmListGetKbdItemPos** - A List function that returns the position of the item at the location cursor

## Synopsis

```
#include <Xm/List.h>
 int XmListGetKbdItemPos (
 Widget widget );
```

## Description

**XmListGetKbdItemPos** returns the position of the list item at the location cursor.

*widget*

Specifies the ID of the List widget
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Return

Returns the position of the current keyboard item. A value of 1 indicates that the location cursor is at the first item of the list; a value of 2 indicates that it is at the second item; and so on. A value of 0 (zero) indicates the List widget is empty.

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
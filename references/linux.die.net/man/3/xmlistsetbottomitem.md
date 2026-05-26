---
title: xmlistsetbottomitem(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistsetbottomitem"
---

# xmlistsetbottomitem(3) - Linux man page

## Name

**XmListSetBottomItem** - A List function that makes an existing item the last visible item in the list

## Synopsis

```
#include <Xm/List.h>
 void XmListSetBottomItem (
 Widget widget ,
 XmString item );
```

## Description

**XmListSetBottomItem** makes the first item in the list that matches *item* the last visible item in the list.

*widget*

Specifies the ID of the List widget from whose list an item is made the last visible

*item*

Specifies the item
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
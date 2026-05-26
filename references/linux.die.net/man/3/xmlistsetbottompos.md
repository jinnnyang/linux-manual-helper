---
title: xmlistsetbottompos(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistsetbottompos"
---

# xmlistsetbottompos(3) - Linux man page

## Name

**XmListSetBottomPos** - A List function that makes a specified item the last visible item in the list

## Synopsis

```
#include <Xm/List.h>
 void XmListSetBottomPos (
 Widget widget ,
 int position );
```

## Description

**XmListSetBottomPos** makes the item at the specified position the last visible item in the List.

*widget*

Specifies the ID of the List widget.

*position*

Specifies the position of the item to be made the last visible item in the list. A value of 1 indicates that the first item in the list is the last visible item; a value of 2 indicates that the second item is the last visible item; and so on. A value of 0 (zero) indicates that the last item in the list is the last visible item.
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
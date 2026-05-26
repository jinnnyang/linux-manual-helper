---
title: xmlistsetitem(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistsetitem"
---

# xmlistsetitem(3) - Linux man page

## Name

**XmListSetItem** - A List function that makes an existing item the first visible item in the list

## Synopsis

```
#include <Xm/List.h>
 void XmListSetItem (
 Widget widget ,
 XmString item );
```

## Description

**XmListSetItem** makes the first item in the list that matches *item* the first visible item in the list.

*widget*

Specifies the ID of the List widget from whose list an item is made the first visible

*item*

Specifies the item
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
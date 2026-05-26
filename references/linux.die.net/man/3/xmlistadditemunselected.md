---
title: xmlistadditemunselected(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistadditemunselected"
---

# xmlistadditemunselected(3) - Linux man page

## Name

**XmListAddItemUnselected** - A List function that adds an item to the list

## Synopsis

```
#include <Xm/List.h>
 void XmListAddItemUnselected (
 Widget widget ,
 XmString item ,
 int position );
```

## Description

**XmListAddItemUnselected** adds an item to the list at the given position. The item does not appear selected, even if it matches an item in the current **XmNselectedItems** list.

*widget*

Specifies the ID of the List from whose list an item is added.

*item*

Specifies the item to be added to the list.

*position*

Specifies the position of the new item in the list. A value of 1 makes the new item the first item in the list; a value of 2 makes it the second item; and so on. A value of 0 (zero) makes the new item the last item in the list.
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
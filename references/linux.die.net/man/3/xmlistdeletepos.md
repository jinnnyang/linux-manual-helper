---
title: xmlistdeletepos(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistdeletepos"
---

# xmlistdeletepos(3) - Linux man page

## Name

**XmListDeletePos** - A List function that deletes an item from a list at a specified position

## Synopsis

```
#include <Xm/List.h>
 void XmListDeletePos (
 Widget widget ,
 int position );
```

## Description

**XmListDeletePos** deletes an item at a specified position. A warning message appears if the position does not exist.

*widget*

Specifies the ID of the List from which an item is to be deleted.

*position*

Specifies the position of the item to be deleted. A value of 1 indicates that the first item in the list is deleted; a value of 2 indicates that the second item is deleted; and so on. A value of 0 (zero) indicates that the last item in the list is deleted.
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
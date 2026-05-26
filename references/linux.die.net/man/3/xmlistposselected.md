---
title: xmlistposselected(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistposselected"
---

# xmlistposselected(3) - Linux man page

## Name

**XmListPosSelected** - A List function that determines if the list item at a specified position is selected

## Synopsis

```
#include <Xm/List.h>
 Boolean XmListPosSelected (
 Widget widget ,
 int position );
```

## Description

**XmPosSelected** determines if the list item at the specified position is selected or not.

*widget*

Specifies the ID of the List widget

*position*

Specifies the position of the list item. A value of 1 indicates the first item in the list; a value of 2 indicates the second item; and so on. A value of 0 (zero) specifies the last item in the list.
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Return

Returns True if the list item is selected; otherwise, returns False if the item is not selected or the specified position is invalid.

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
---
title: xmlistdeselectitem(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistdeselectitem"
---

# xmlistdeselectitem(3) - Linux man page

## Name

**XmListDeselectItem** - A List function that deselects the specified item from the selected list

## Synopsis

```
#include <Xm/List.h>
 void XmListDeselectItem (
 Widget widget ,
 XmString item );
```

## Description

**XmListDeselectItem** unhighlights and removes from the selected list the first item in the list that matches *item* .

*widget*

Specifies the ID of the List from whose list an item is deselected.

*item*

Specifies the item to be deselected from the list. If *item* appears more than once in the List, only the first occurrence is matched.
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
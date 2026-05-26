---
title: xmlistitemexists(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistitemexists"
---

# xmlistitemexists(3) - Linux man page

## Name

**XmListItemExists** - A List function that checks if a specified item is in the list

## Synopsis

```
#include <Xm/List.h>
 Boolean XmListItemExists (
 Widget widget ,
 XmString item );
```

## Description

**XmListItemExists** is a Boolean function that checks if a specified item is present in the list.

*widget*

Specifies the ID of the List widget

*item*

Specifies the item whose presence is checked
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Return

Returns True if the specified item is present in the list.

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
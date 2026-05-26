---
title: xmlistupdateselectedlist(3) - Linux man page
source: "https://linux.die.net/man/3/xmlistupdateselectedlist"
---

# xmlistupdateselectedlist(3) - Linux man page

## Name

**XmListUpdateSelectedList** - A List function that updates the XmNselectedItems resource

## Synopsis

```
#include <Xm/List.h>
 void XmListUpdateSelectedList (
 Widget widget );
```

## Description

**XmListUpdateSelectedList** frees the contents of the current **XmNselectedItems** list. The routine traverses the **XmNitems** list and adds each currently selected item to the **XmNselectedItems** list. For each selected item, there is a corresponding entry in the updated **XmNselectedItems** list.

*widget*

Specifies the ID of the List widget to update
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3).
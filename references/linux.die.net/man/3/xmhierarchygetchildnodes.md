---
title: xmhierarchygetchildnodes(3) - Linux man page
source: "https://linux.die.net/man/3/xmhierarchygetchildnodes"
---

# xmhierarchygetchildnodes(3) - Linux man page

## Name

**XmHierarchyGetChildNodes** - A List function that returns all instances of an item in the list

## Synopsis

```
#include <Xm/Hierarchy.h>
 WidgetList XmHierarchyGetChildNodes (
 Widget widget );
```

## Description

**XmHierarchyGetChildNodes** is a function that returns a list of child nodes of a Hierarchy.

*widget*

Specifies the ID of the Hierarchy widget.
For a complete definition of List and its associated resources, see **[xmhierarchy](https://linux.die.net/man/3/xmhierarchy)** (3).

## Return

Returns WidgetList with child nodes of the hierachy, or NULL if the hierachy contains no children.

## Related

**[xmhierarchy](https://linux.die.net/man/3/xmhierarchy)** (3).
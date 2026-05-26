---
title: xmdropsiteendupdate(3) - Linux man page
source: "https://linux.die.net/man/3/xmdropsiteendupdate"
---

# xmdropsiteendupdate(3) - Linux man page

## Name

**XmDropSiteEndUpdate** - A Drag and Drop function that facilitates processing updates to multiple drop sites

## Synopsis

```
#include <Xm/DragDrop.h>
 void XmDropSiteEndUpdate (
 Widget widget );
```

## Description

**XmDropSiteEndUpdate** is used in conjunction with **XmDropSiteStartUpdate** to process updates to multiple drop sites within the same hierarchy. **XmDropSiteStartUpdate** and **XmDropSiteEndUpdate** signal the beginning and the end respectively of a series of calls to **XmDropSiteUpdate** . Calls to **XmDropSiteStartUpdate** and **XmDropSiteEndUpdate** can be recursively stacked. Using these routines optimizes the processing of update information.

*widget*

Specifies the ID of any widget within a given hierarchy. The function uses this widget to identify the shell that contains the drop sites.
For a complete definition of DropSite and its associated resources, see **[xmdropsite](https://linux.die.net/man/3/xmdropsite)** (3).

## Related

**[xmdropsitestartupdate](https://linux.die.net/man/3/xmdropsitestartupdate)** (3) and **[xmdropsiteupdate](https://linux.die.net/man/3/xmdropsiteupdate)** (3).

## Referenced By

**[xmdropsiteregister](https://linux.die.net/man/3/xmdropsiteregister)** (3), **[xmdropsiteregistered](https://linux.die.net/man/3/xmdropsiteregistered)** (3)
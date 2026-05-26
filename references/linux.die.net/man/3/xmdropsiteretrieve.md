---
title: xmdropsiteretrieve(3) - Linux man page
source: "https://linux.die.net/man/3/xmdropsiteretrieve"
---

# xmdropsiteretrieve(3) - Linux man page

## Name

**XmDropSiteRetrieve** - A Drag and Drop function that retrieves resource values set on a drop site

## Synopsis

```
#include <Xm/DragDrop.h>
 void XmDropSiteRetrieve (
 Widget widget ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmDropSiteRetrieve** extracts values for the given resources from the drop site specified by *widget* . An initiator can also obtain information about the current drop site by passing the associated DragContext widget as the *widget* parameter to this routine. The initiator can retrieve all of the drop site resources except **XmNdragProc** and **XmNdropProc** using this method.

*widget*

Specifies the ID of the widget that encloses the drop site.

*arglist*

Specifies the argument list.

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* ).
For a complete definition of DropSite and its associated resources, see **[xmdropsite](https://linux.die.net/man/3/xmdropsite)** (3).

## Related

**[xmdropsite](https://linux.die.net/man/3/xmdropsite)** (3) and **[xmdropsiteupdate](https://linux.die.net/man/3/xmdropsiteupdate)** (3).

## Referenced By

**[xmdropsiteconfigurestackingorder](https://linux.die.net/man/3/xmdropsiteconfigurestackingorder)** (3)
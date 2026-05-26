---
title: xmcreatedrawnbutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatedrawnbutton"
---

# xmcreatedrawnbutton(3) - Linux man page

## Name

**XmCreateDrawnButton** - The DrawnButton widget creation function

## Synopsis

```
#include <Xm/DrawnB.h>
 Widget XmCreateDrawnButton (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateDrawnButton** creates an instance of a DrawnButton widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of DrawnButton and its associated resources, see **[xmdrawnbutton](https://linux.die.net/man/3/xmdrawnbutton)** (3).

## Return

Returns the DrawnButton widget ID.

## Related

**[xmdrawnbutton](https://linux.die.net/man/3/xmdrawnbutton)** (3).

## Referenced By

**[xmvacreatemanageddrawnbutton](https://linux.die.net/man/3/xmvacreatemanageddrawnbutton)** (3)
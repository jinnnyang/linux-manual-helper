---
title: xmcreatelabel(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatelabel"
---

# xmcreatelabel(3) - Linux man page

## Name

**XmCreateLabel** - The Label widget creation function

## Synopsis

```
#include <Xm/Label.h>
 Widget XmCreateLabel (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateLabel** creates an instance of a Label widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Label and its associated resources, see **[xmlabel](https://linux.die.net/man/3/xmlabel)** (3).

## Return

Returns the Label widget ID.

## Related

**[xmlabel](https://linux.die.net/man/3/xmlabel)** (3).

## Referenced By

**[xmvacreatemanagedlabel](https://linux.die.net/man/3/xmvacreatemanagedlabel)** (3)
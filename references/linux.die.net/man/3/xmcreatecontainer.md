---
title: xmcreatecontainer(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatecontainer"
---

# xmcreatecontainer(3) - Linux man page

## Name

**XmCreateContainer** - The Container widget creation function

## Synopsis

```
#include <Xm/Container.h>
 Widget XmCreateContainer (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateContainer** creates an instance of a Container widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*arglist*

Specifies the argument list.

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* ).
For a complete definition of Container and its associated resources, see **[xmcontainer](https://linux.die.net/man/3/xmcontainer)** (3).

## Return

This function returns the Container widget ID.

## Related

**[xmcontainer](https://linux.die.net/man/3/xmcontainer)** (3).

## Referenced By

**[xmvacreatemanagedcontainer](https://linux.die.net/man/3/xmvacreatemanagedcontainer)** (3)
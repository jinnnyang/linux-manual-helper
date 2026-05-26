---
title: xmcreatepanedwindow(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatepanedwindow"
---

# xmcreatepanedwindow(3) - Linux man page

## Name

**XmCreatePanedWindow** - The PanedWindow widget creation function

## Synopsis

```
#include <Xm/PanedW.h>
 Widget XmCreatePanedWindow (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreatePanedWindow** creates an instance of a PanedWindow widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of PanedWindow and its associated resources, see **[xmpanedwindow](https://linux.die.net/man/3/xmpanedwindow)** (3).

## Return

Returns the PanedWindow widget ID.

## Related

**[xmpanedwindow](https://linux.die.net/man/3/xmpanedwindow)** (3).

## Referenced By

**[xmvacreatemanagedpanedwindow](https://linux.die.net/man/3/xmvacreatemanagedpanedwindow)** (3)
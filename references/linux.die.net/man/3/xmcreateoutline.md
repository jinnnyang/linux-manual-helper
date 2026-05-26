---
title: xmcreateoutline(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreateoutline"
---

# xmcreateoutline(3) - Linux man page

## Name

**XmCreateOutline** - The Outline widget creation function

## Synopsis

```
#include <Xm/Outline.h>
 Widget XmCreateOutline (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateOutline** creates an instance of a Outline widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Outline and its associated resources, see **[xmoutline](https://linux.die.net/man/3/xmoutline)** (3).

## Return

Returns the Outline widget ID.

## Related

**[xmoutline](https://linux.die.net/man/3/xmoutline)** (3).

## Referenced By

**[xmvacreateoutline](https://linux.die.net/man/3/xmvacreateoutline)** (3)
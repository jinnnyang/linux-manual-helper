---
title: xmcreatetogglebutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatetogglebutton"
---

# xmcreatetogglebutton(3) - Linux man page

## Name

**XmCreateToggleButton** - The ToggleButton widget creation function

## Synopsis

```
#include <Xm/ToggleB.h>
 Widget XmCreateToggleButton (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateToggleButton** creates an instance of a ToggleButton widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of ToggleButton and its associated resources, see **[xmtogglebutton](https://linux.die.net/man/3/xmtogglebutton)** (3).

## Return

Returns the ToggleButton widget ID.

## Related

**[xmtogglebutton](https://linux.die.net/man/3/xmtogglebutton)** (3).

## Referenced By

**[xmvacreatemanagedtogglebutton](https://linux.die.net/man/3/xmvacreatemanagedtogglebutton)** (3)
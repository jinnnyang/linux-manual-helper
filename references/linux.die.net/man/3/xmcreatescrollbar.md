---
title: xmcreatescrollbar(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatescrollbar"
---

# xmcreatescrollbar(3) - Linux man page

## Name

**XmCreateScrollBar** - The ScrollBar widget creation function

## Synopsis

```
#include <Xm/ScrollBar.h>
 Widget XmCreateScrollBar (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateScrollBar** creates an instance of a ScrollBar widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of ScrollBar and its associated resources, see **[xmscrollbar](https://linux.die.net/man/3/xmscrollbar)** (3).

## Return

Returns the ScrollBar widget ID.

## Related

**[xmscrollbar](https://linux.die.net/man/3/xmscrollbar)** (3).

## Referenced By

**[xmvacreatemanagedscrollbar](https://linux.die.net/man/3/xmvacreatemanagedscrollbar)** (3)
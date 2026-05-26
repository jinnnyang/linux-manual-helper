---
title: xmcreatearrowbuttongadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatearrowbuttongadget"
---

# xmcreatearrowbuttongadget(3) - Linux man page

## Name

**XmCreateArrowButtonGadget** - The ArrowButtonGadget creation function

## Synopsis

```
#include <Xm/ArrowBG.h>
 Widget XmCreateArrowButtonGadget (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateArrowButtonGadget** creates an instance of an ArrowButtonGadget widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of ArrowButtonGadget and its associated resources, see **[xmarrowbuttongadget](https://linux.die.net/man/3/xmarrowbuttongadget)** (3).

## Return

Returns the ArrowButtonGadget widget ID.

## Related

**[xmarrowbuttongadget](https://linux.die.net/man/3/xmarrowbuttongadget)** (3).

## Referenced By

**[xmvacreatemanagedarrowbuttongadget](https://linux.die.net/man/3/xmvacreatemanagedarrowbuttongadget)** (3)
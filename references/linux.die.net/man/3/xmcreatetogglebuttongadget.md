---
title: xmcreatetogglebuttongadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatetogglebuttongadget"
---

# xmcreatetogglebuttongadget(3) - Linux man page

## Name

**XmCreateToggleButtonGadget** - The ToggleButtonGadget creation function

## Synopsis

```
#include <Xm/ToggleBG.h>
 Widget XmCreateToggleButtonGadget (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateToggleButtonGadget** creates an instance of a ToggleButtonGadget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of ToggleButtonGadget and its associated resources, see **[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3).

## Return

Returns the ToggleButtonGadget widget ID.

## Related

**[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3).

## Referenced By

**[xmvacreatemanagedtogglebuttongadget](https://linux.die.net/man/3/xmvacreatemanagedtogglebuttongadget)** (3)
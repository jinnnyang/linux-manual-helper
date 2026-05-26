---
title: xmcreatecascadebuttongadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatecascadebuttongadget"
---

# xmcreatecascadebuttongadget(3) - Linux man page

## Name

**XmCreateCascadeButtonGadget** - The CascadeButtonGadget creation function

## Synopsis

```
#include <Xm/CascadeBG.h>
 Widget XmCreateCascadeButtonGadget (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateCascadeButtonGadget** creates an instance of a CascadeButtonGadget and returns the associated widget ID.

*parent*

Specifies the parent widget ID. The parent must be a RowColumn widget.

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of CascadeButtonGadget and its associated resources, see **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3).

## Return

Returns the CascadeButtonGadget widget ID.

## Related

**[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3).

## Referenced By

**[xmvacreatemanagedcascadebuttongadget](https://linux.die.net/man/3/xmvacreatemanagedcascadebuttongadget)** (3)
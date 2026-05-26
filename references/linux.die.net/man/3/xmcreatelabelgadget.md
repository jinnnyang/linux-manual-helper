---
title: xmcreatelabelgadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatelabelgadget"
---

# xmcreatelabelgadget(3) - Linux man page

## Name

**XmCreateLabelGadget** - The LabelGadget creation function

## Synopsis

```
#include <Xm/LabelG.h>
 Widget XmCreateLabelGadget (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateLabelGadget** creates an instance of a LabelGadget widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of LabelGadget and its associated resources, see **[xmlabelgadget](https://linux.die.net/man/3/xmlabelgadget)** (3).

## Return

Returns the LabelGadget widget ID.

## Related

**[xmlabelgadget](https://linux.die.net/man/3/xmlabelgadget)** (3).

## Referenced By

**[xmvacreatemanagedlabelgadget](https://linux.die.net/man/3/xmvacreatemanagedlabelgadget)** (3)
---
title: xmcreateseparatorgadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreateseparatorgadget"
---

# xmcreateseparatorgadget(3) - Linux man page

## Name

**XmCreateSeparatorGadget** - The SeparatorGadget creation function

## Synopsis

```
#include <Xm/SeparatoG.h>
 Widget XmCreateSeparatorGadget (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateSeparatorGadget** creates an instance of a SeparatorGadget widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of SeparatorGadget and its associated resources, see **[xmseparatorgadget](https://linux.die.net/man/3/xmseparatorgadget)** (3).

## Return

Returns the SeparatorGadget widget ID.

## Related

**[xmseparatorgadget](https://linux.die.net/man/3/xmseparatorgadget)** (3).

## Referenced By

**[xmvacreatemanagedseparatorgadget](https://linux.die.net/man/3/xmvacreatemanagedseparatorgadget)** (3)
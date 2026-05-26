---
title: xmcreatecommand(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatecommand"
---

# xmcreatecommand(3) - Linux man page

## Name

**XmCreateCommand** - The Command widget creation function

## Synopsis

```
#include <Xm/Command.h>
 Widget XmCreateCommand (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateCommand** creates an instance of a Command widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Command and its associated resources, see **[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).

## Return

Returns the Command widget ID.

## Related

**[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).

## Referenced By

**[xmvacreatemanagedcommand](https://linux.die.net/man/3/xmvacreatemanagedcommand)** (3)
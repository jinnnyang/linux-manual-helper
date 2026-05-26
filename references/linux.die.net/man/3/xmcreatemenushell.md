---
title: xmcreatemenushell(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatemenushell"
---

# xmcreatemenushell(3) - Linux man page

## Name

**XmCreateMenuShell** - The MenuShell widget creation function

## Synopsis

```
#include <Xm/MenuShell.h>
 Widget XmCreateMenuShell (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateMenuShell** creates an instance of a MenuShell widget and returns the associated widget ID.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of MenuShell and its associated resources, see **[xmmenushell](https://linux.die.net/man/3/xmmenushell)** (3).

## Return

Returns the MenuShell widget ID.

## Related

**[xmmenushell](https://linux.die.net/man/3/xmmenushell)** (3).

## Referenced By

**[xmcreaterowcolumn](https://linux.die.net/man/3/xmcreaterowcolumn)** (3)
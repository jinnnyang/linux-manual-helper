---
title: xmcreateworkarea(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreateworkarea"
---

# xmcreateworkarea(3) - Linux man page

## Name

**XmCreateWorkArea** - A function that creates a RowColumn WorkArea

## Synopsis

```
#include <Xm/RowColumn.h>
 Widget XmCreateWorkArea (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateWorkArea** creates an instance of a RowColumn widget and returns the associated widget ID. The widget is created with **XmNrowColumnType** set to **XmWORK_AREA** .

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of RowColumn and its associated resources, see **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Return

Returns the RowColumn widget ID.

## Related

**[xmcreateradiobox](https://linux.die.net/man/3/xmcreateradiobox)** (3), **[xmcreatesimplecheckbox](https://linux.die.net/man/3/xmcreatesimplecheckbox)** (3), **[xmcreatesimpleradiobox](https://linux.die.net/man/3/xmcreatesimpleradiobox)** (3), **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3), **[xmvacreatesimplecheckbox](https://linux.die.net/man/3/xmvacreatesimplecheckbox)** (3), and **[xmvacreatesimpleradiobox](https://linux.die.net/man/3/xmvacreatesimpleradiobox)** (3).

## Referenced By

**[xmcreaterowcolumn](https://linux.die.net/man/3/xmcreaterowcolumn)** (3)
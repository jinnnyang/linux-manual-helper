---
title: xmvacreatemanagedcommand(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedcommand"
---

# xmvacreatemanagedcommand(3) - Linux man page

## Name

**XmVaCreateCommand** , **XmVaCreateManagedCommand** - A Command widget convenience creation functions.

## Synopsis

```
#include <Xm/Command.h>

 Widget XmVaCreateCommand (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedCommand (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Command widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateCommand** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedCommand** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Command and its associated resources, see **[xmcommand](https://linux.die.net/man/3/xmcommand)** (3).

## Return

Returns the Command widget ID.

## Related

**[xmcommand](https://linux.die.net/man/3/xmcommand)** (3), **[xmcreatecommand](https://linux.die.net/man/3/xmcreatecommand)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
---
title: xmvacreatemanagedtextfield(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedtextfield"
---

# xmvacreatemanagedtextfield(3) - Linux man page

## Name

**XmVaCreateTextField** , **XmVaCreateManagedTextField** - A TextField widget convenience creation functions.

## Synopsis

```
#include <Xm/TextF.h>

 Widget XmVaCreateTextField (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedTextField (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateTextField** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateTextField** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

Returns the TextField widget ID.

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3), **[xmcreatetextfield](https://linux.die.net/man/3/xmcreatetextfield)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
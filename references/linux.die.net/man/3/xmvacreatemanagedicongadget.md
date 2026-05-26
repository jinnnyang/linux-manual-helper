---
title: xmvacreatemanagedicongadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedicongadget"
---

# xmvacreatemanagedicongadget(3) - Linux man page

## Name

**XmVaCreateIconGadget** , **XmVaCreateManagedIconGadget** - A IconGadget widget convenience creation functions.

## Synopsis

```
#include <Xm/IconG.h>

 Widget XmVaCreateIconGadget (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedIconGadget (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a IconGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateIconGadget** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedIconGadget** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of IconGadget and its associated resources, see **[xmicongadget](https://linux.die.net/man/3/xmicongadget)** (3).

## Return

Returns the IconGadget widget ID.

## Related

**[xmicongadget](https://linux.die.net/man/3/xmicongadget)** (3), **[xmcreateicongadget](https://linux.die.net/man/3/xmcreateicongadget)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
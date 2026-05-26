---
title: xmvacreatemanageddrawingarea(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanageddrawingarea"
---

# xmvacreatemanageddrawingarea(3) - Linux man page

## Name

**XmVaCreateDrawingArea** , **XmVaCreateManagedDrawingArea** - A DrawingArea widget convenience creation functions.

## Synopsis

```
#include <Xm/DrawingA.h>

 Widget XmVaCreateDrawingArea (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedDrawingArea (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a DrawingArea widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateDrawingArea** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedDrawingArea** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of DrawingArea and its associated resources, see **[xmdrawingarea](https://linux.die.net/man/3/xmdrawingarea)** (3).

## Return

Returns the DrawingArea widget ID.

## Related

**[xmdrawingarea](https://linux.die.net/man/3/xmdrawingarea)** (3), **[xmcreatedrawingarea](https://linux.die.net/man/3/xmcreatedrawingarea)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
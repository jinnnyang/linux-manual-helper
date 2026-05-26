---
title: xmvacreatemanageddrawnbutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanageddrawnbutton"
---

# xmvacreatemanageddrawnbutton(3) - Linux man page

## Name

**XmVaCreateDrawnButton** , **XmVaCreateManagedDrawnButton** - A DrawnButton widget convenience creation functions.

## Synopsis

```
#include <Xm/DrawnB.h>

 Widget XmVaCreateDrawnButton (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedDrawnButton (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a DrawnButton widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateDrawnButton** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedDrawnButton** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of DrawnButton and its associated resources, see **[xmdrawnbutton](https://linux.die.net/man/3/xmdrawnbutton)** (3).

## Return

Returns the DrawnButton widget ID.

## Related

**[xmdrawnbutton](https://linux.die.net/man/3/xmdrawnbutton)** (3), **[xmcreatedrawnbutton](https://linux.die.net/man/3/xmcreatedrawnbutton)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
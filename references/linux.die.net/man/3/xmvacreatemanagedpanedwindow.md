---
title: xmvacreatemanagedpanedwindow(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedpanedwindow"
---

# xmvacreatemanagedpanedwindow(3) - Linux man page

## Name

**XmVaCreatePanedWindow** , **XmVaCreateManagedPanedWindow** - A PanedWindow widget convenience creation functions.

## Synopsis

```
#include <Xm/PanedW.h>

 Widget XmVaCreatePanedWindow (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedPanedWindow (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreatePanedWindow** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreatePanedWindow** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of PanedWindow and its associated resources, see **[xmpanedwindow](https://linux.die.net/man/3/xmpanedwindow)** (3).

## Return

Returns the PanedWindow widget ID.

## Related

**[xmpanedwindow](https://linux.die.net/man/3/xmpanedwindow)** (3), **[xmcreatepanedwindow](https://linux.die.net/man/3/xmcreatepanedwindow)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
---
title: xmvacreatemanagedscrollbar(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedscrollbar"
---

# xmvacreatemanagedscrollbar(3) - Linux man page

## Name

**XmVaCreateScrollBar** , **XmVaCreateManagedScrollBar** - A ScrollBar widget convenience creation functions.

## Synopsis

```
#include <Xm/ScrollBar.h>

 Widget XmVaCreateScrollBar (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedScrollBar (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateScrollBar** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateScrollBar** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ScrollBar and its associated resources, see **[xmscrollbar](https://linux.die.net/man/3/xmscrollbar)** (3).

## Return

Returns the ScrollBar widget ID.

## Related

**[xmscrollbar](https://linux.die.net/man/3/xmscrollbar)** (3), **[xmcreatescrollbar](https://linux.die.net/man/3/xmcreatescrollbar)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
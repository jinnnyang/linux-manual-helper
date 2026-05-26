---
title: xmvacreatemanagedscrolledwindow(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedscrolledwindow"
---

# xmvacreatemanagedscrolledwindow(3) - Linux man page

## Name

**XmVaCreateScrolledWindow** , **XmVaCreateManagedScrolledWindow** - A ScrolledWindow widget convenience creation functions.

## Synopsis

```
#include <Xm/ScrolledW.h>

 Widget XmVaCreateScrolledWindow (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedScrolledWindow (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateScrolledWindow** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateScrolledWindow** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ScrolledWindow and its associated resources, see **[xmscrolledwindow](https://linux.die.net/man/3/xmscrolledwindow)** (3).

## Return

Returns the ScrolledWindow widget ID.

## Related

**[xmscrolledwindow](https://linux.die.net/man/3/xmscrolledwindow)** (3), **[xmcreatescrolledwindow](https://linux.die.net/man/3/xmcreatescrolledwindow)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
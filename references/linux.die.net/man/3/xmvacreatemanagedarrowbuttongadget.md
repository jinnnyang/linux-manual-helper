---
title: xmvacreatemanagedarrowbuttongadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedarrowbuttongadget"
---

# xmvacreatemanagedarrowbuttongadget(3) - Linux man page

## Name

**XmVaCreateArrowButtonGadget** , **XmVaCreateManagedArrowButtonGadget** - A ArrowButtonGadget widget convenience creation functions.

## Synopsis

```
#include <Xm/ArrowBG.h>

 Widget XmVaCreateArrowButtonGadget (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedArrowButtonGadget (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ArrowButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateArrowButtonGadget** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedArrowButtonGadget** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ArrowButtonGadget and its associated resources, see **[xmarrowbuttongadget](https://linux.die.net/man/3/xmarrowbuttongadget)** (3).

## Return

Returns the ArrowButtonGadget widget ID.

## Related

**[xmarrowbuttongadget](https://linux.die.net/man/3/xmarrowbuttongadget)** (3), **[xmcreatearrowbuttongadget](https://linux.die.net/man/3/xmcreatearrowbuttongadget)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
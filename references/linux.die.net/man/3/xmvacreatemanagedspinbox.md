---
title: xmvacreatemanagedspinbox(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedspinbox"
---

# xmvacreatemanagedspinbox(3) - Linux man page

## Name

**XmVaCreateSpinBox** , **XmVaCreateManagedSpinBox** - A SpinBox widget convenience creation functions.

## Synopsis

```
#include <Xm/SpinB.h>

 Widget XmVaCreateSpinBox (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedSpinBox (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateSpinBox** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateSpinBox** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of SpinBox and its associated resources, see **[xmspinbox](https://linux.die.net/man/3/xmspinbox)** (3).

## Return

Returns the SpinBox widget ID.

## Related

**[xmspinbox](https://linux.die.net/man/3/xmspinbox)** (3), **[xmcreatespinbox](https://linux.die.net/man/3/xmcreatespinbox)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
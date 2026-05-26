---
title: xmvacreatemanagedsimplespinbox(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedsimplespinbox"
---

# xmvacreatemanagedsimplespinbox(3) - Linux man page

## Name

**XmVaCreateSimpleSpinBox** , **XmVaCreateManagedSimpleSpinBox** - A SimpleSpinBox widget convenience creation functions.

## Synopsis

```
#include <Xm/SSpinB.h>

 Widget XmVaCreateSimpleSpinBox (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedSimpleSpinBox (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateSimpleSpinBox** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateSimpleSpinBox** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of SimpleSpinBox and its associated resources, see **[xmsimplespinbox](https://linux.die.net/man/3/xmsimplespinbox)** (3).

## Return

Returns the SimpleSpinBox widget ID.

## Related

**[xmsimplespinbox](https://linux.die.net/man/3/xmsimplespinbox)** (3), **[xmcreatesimplespinbox](https://linux.die.net/man/3/xmcreatesimplespinbox)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
---
title: xmvacreatelabelgadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatelabelgadget"
---

# xmvacreatelabelgadget(3) - Linux man page

## Name

**XmVaCreateLabelGadget** , **XmVaCreateManagedLabelGadget** - A LabelGadget widget convenience creation functions.

## Synopsis

```
#include <Xm/LabelG.h>

 Widget XmVaCreateLabelGadget (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedLabelGadget (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a LabelGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateLabelGadget** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedLabelGadget** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of LabelGadget and its associated resources, see **[xmlabelgadget](https://linux.die.net/man/3/xmlabelgadget)** (3).

## Return

Returns the LabelGadget widget ID.

## Related

**[xmlabelgadget](https://linux.die.net/man/3/xmlabelgadget)** (3), **[xmcreatelabelgadget](https://linux.die.net/man/3/xmcreatelabelgadget)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
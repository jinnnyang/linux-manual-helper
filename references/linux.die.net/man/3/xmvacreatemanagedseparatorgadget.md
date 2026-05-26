---
title: xmvacreatemanagedseparatorgadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedseparatorgadget"
---

# xmvacreatemanagedseparatorgadget(3) - Linux man page

## Name

**XmVaCreateSeparatorGadget** , **XmVaCreateManagedSeparatorGadget** - A SeparatorGadget widget convenience creation functions.

## Synopsis

```
#include <Xm/SeparatorG.h>

 Widget XmVaCreateSeparatorGadget (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedSeparatorGadget (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateSeparatorGadget** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateSeparatorGadget** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of SeparatorGadget and its associated resources, see **[xmseparatorgadget](https://linux.die.net/man/3/xmseparatorgadget)** (3).

## Return

Returns the SeparatorGadget widget ID.

## Related

**[xmseparatorgadget](https://linux.die.net/man/3/xmseparatorgadget)** (3), **[xmcreateseparatorgadget](https://linux.die.net/man/3/xmcreateseparatorgadget)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
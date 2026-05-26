---
title: xmvacreatetogglebuttongadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatetogglebuttongadget"
---

# xmvacreatetogglebuttongadget(3) - Linux man page

## Name

**XmVaCreateToggleButtonGadget** , **XmVaCreateManagedToggleButtonGadget** - A ToggleButtonGadget widget convenience creation functions.

## Synopsis

```
#include <Xm/ToggleBG.h>

 Widget XmVaCreateToggleButtonGadget (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedToggleButtonGadget (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateToggleButtonGadget** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateToggleButtonGadget** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ToggleButtonGadget and its associated resources, see **[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3).

## Return

Returns the ToggleButtonGadget widget ID.

## Related

**[xmtogglebuttongadget](https://linux.die.net/man/3/xmtogglebuttongadget)** (3), **[xmcreatetogglebuttongadget](https://linux.die.net/man/3/xmcreatetogglebuttongadget)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
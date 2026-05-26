---
title: xmvacreatemanagedtogglebutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedtogglebutton"
---

# xmvacreatemanagedtogglebutton(3) - Linux man page

## Name

**XmVaCreateToggleButton** , **XmVaCreateManagedToggleButton** - A ToggleButton widget convenience creation functions.

## Synopsis

```
#include <Xm/ToggleB.h>

 Widget XmVaCreateToggleButton (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedToggleButton (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateToggleButton** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateToggleButton** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ToggleButton and its associated resources, see **[xmtogglebutton](https://linux.die.net/man/3/xmtogglebutton)** (3).

## Return

Returns the ToggleButton widget ID.

## Related

**[xmtogglebutton](https://linux.die.net/man/3/xmtogglebutton)** (3), **[xmcreatetogglebutton](https://linux.die.net/man/3/xmcreatetogglebutton)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
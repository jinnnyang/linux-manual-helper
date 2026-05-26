---
title: xmvacreatemanagedpushbutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedpushbutton"
---

# xmvacreatemanagedpushbutton(3) - Linux man page

## Name

**XmVaCreatePushButton** , **XmVaCreateManagedPushButton** - A PushButton widget convenience creation functions.

## Synopsis

```
#include <Xm/PushB.h>

 Widget XmVaCreatePushButton (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedPushButton (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreatePushButton** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreatePushButton** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of PushButton and its associated resources, see **[xmpushbutton](https://linux.die.net/man/3/xmpushbutton)** (3).

## Return

Returns the PushButton widget ID.

## Related

**[xmpushbutton](https://linux.die.net/man/3/xmpushbutton)** (3), **[xmcreatepushbutton](https://linux.die.net/man/3/xmcreatepushbutton)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
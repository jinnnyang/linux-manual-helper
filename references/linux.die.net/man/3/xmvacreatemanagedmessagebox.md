---
title: xmvacreatemanagedmessagebox(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedmessagebox"
---

# xmvacreatemanagedmessagebox(3) - Linux man page

## Name

**XmVaCreateMessageBox** , **XmVaCreateManagedMessageBox** - A MessageBox widget convenience creation functions.

## Synopsis

```
#include <Xm/MessageB.h>

 Widget XmVaCreateMessageBox (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedMessageBox (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateMessageBox** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateMessageBox** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of MessageBox and its associated resources, see **[xmmessagebox](https://linux.die.net/man/3/xmmessagebox)** (3).

## Return

Returns the MessageBox widget ID.

## Related

**[xmmessagebox](https://linux.die.net/man/3/xmmessagebox)** (3), **[xmcreatemessagebox](https://linux.die.net/man/3/xmcreatemessagebox)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
---
title: xmvacreatemanagedselectionbox(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedselectionbox"
---

# xmvacreatemanagedselectionbox(3) - Linux man page

## Name

**XmVaCreateSelectionBox** , **XmVaCreateManagedSelectionBox** - A SelectionBox widget convenience creation functions.

## Synopsis

```
#include <Xm/SelectioB.h>

 Widget XmVaCreateSelectionBox (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedSelectionBox (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateSelectionBox** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateSelectionBox** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of SelectionBox and its associated resources, see **[xmselectionbox](https://linux.die.net/man/3/xmselectionbox)** (3).

## Return

Returns the SelectionBox widget ID.

## Related

**[xmselectionbox](https://linux.die.net/man/3/xmselectionbox)** (3), **[xmcreateselectionbox](https://linux.die.net/man/3/xmcreateselectionbox)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
---
title: xmvacreatemanagedtabstack(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedtabstack"
---

# xmvacreatemanagedtabstack(3) - Linux man page

## Name

**XmVaCreateTabStack** , **XmVaCreateManagedTabStack** - A TabStack widget convenience creation functions.

## Synopsis

```
#include <Xm/TabStack.h>

 Widget XmVaCreateTabStack (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedTabStack (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateTabStack** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateTabStack** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of TabStack and its associated resources, see **[xmtabstack](https://linux.die.net/man/3/xmtabstack)** (3).

## Return

Returns the TabStack widget ID.

## Related

**[xmtabstack](https://linux.die.net/man/3/xmtabstack)** (3), **XmCreateTabStack** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
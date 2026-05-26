---
title: xmvacreatemanagedmultilist(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedmultilist"
---

# xmvacreatemanagedmultilist(3) - Linux man page

## Name

**XmVaCreateMultiList** , **XmVaCreateManagedMultiList** - A MultiList widget convenience creation functions.

## Synopsis

```
#include <Xm/MultiList.h>

 Widget XmVaCreateMultiList (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedMultiList (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateMultiList** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateMultiList** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of MultiList and its associated resources, see **[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3).

## Return

Returns the MultiList widget ID.

## Related

**[xmmultilist](https://linux.die.net/man/3/xmmultilist)** (3), **[xmcreatemultilist](https://linux.die.net/man/3/xmcreatemultilist)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
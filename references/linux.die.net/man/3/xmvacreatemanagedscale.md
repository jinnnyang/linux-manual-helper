---
title: xmvacreatemanagedscale(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedscale"
---

# xmvacreatemanagedscale(3) - Linux man page

## Name

**XmVaCreateScale** , **XmVaCreateManagedScale** - A Scale widget convenience creation functions.

## Synopsis

```
#include <Xm/Scale.h>

 Widget XmVaCreateScale (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedScale (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateScale** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateScale** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Scale and its associated resources, see **[xmscale](https://linux.die.net/man/3/xmscale)** (3).

## Return

Returns the Scale widget ID.

## Related

**[xmscale](https://linux.die.net/man/3/xmscale)** (3), **[xmcreatescale](https://linux.die.net/man/3/xmcreatescale)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
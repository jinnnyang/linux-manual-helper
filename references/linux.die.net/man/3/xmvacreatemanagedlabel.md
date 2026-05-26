---
title: xmvacreatemanagedlabel(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedlabel"
---

# xmvacreatemanagedlabel(3) - Linux man page

## Name

**XmVaCreateLabel** , **XmVaCreateManagedLabel** - A Label widget convenience creation functions.

## Synopsis

```
#include <Xm/Label.h>

 Widget XmVaCreateLabel (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedLabel (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Label widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateLabel** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedLabel** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Label and its associated resources, see **[xmlabel](https://linux.die.net/man/3/xmlabel)** (3).

## Return

Returns the Label widget ID.

## Related

**[xmlabel](https://linux.die.net/man/3/xmlabel)** (3), **[xmcreatelabel](https://linux.die.net/man/3/xmcreatelabel)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
---
title: xmvacreatemanagedext18list(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedext18list"
---

# xmvacreatemanagedext18list(3) - Linux man page

## Name

**XmVaCreateExt18List** , **XmVaCreateManagedExt18List** - A Form widget convenience creation functions.

## Synopsis

```
#include <Xm/Ext18List.h>

 Widget XmVaCreateExt18List (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedExt18List (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Ext18List widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateExt18List** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedExt18List** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Form and its associated resources, see **[xmext18list](https://linux.die.net/man/3/xmext18list)** (3).

## Return

Returns the Ext18List widget ID.

## Related

**XmCreateExt18List** (3), **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xmext18list](https://linux.die.net/man/3/xmext18list)** (3).
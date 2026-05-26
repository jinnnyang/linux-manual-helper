---
title: xmvacreatemanagedcolorselector(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedcolorselector"
---

# xmvacreatemanagedcolorselector(3) - Linux man page

## Name

**XmVaCreateColorSelector** , **XmVaCreateManagedColorSelector** - A ColorSelector widget convenience creation functions.

## Synopsis

```
#include <Xm/ColorS.h>

 Widget XmVaCreateColorSelector (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedColorSelector (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ColorSelector widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateColorSelector** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreatemanagedColorSelector** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ColorSelector and its associated resources, see **[xmcolorselector](https://linux.die.net/man/3/xmcolorselector)** (3).

## Return

Returns the ColorSelector widget ID.

## Related

**[xmcolorselector](https://linux.die.net/man/3/xmcolorselector)** (3), **XmCreateColorSelector** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
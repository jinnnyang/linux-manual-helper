---
title: xmvacreateoutline(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreateoutline"
---

# xmvacreateoutline(3) - Linux man page

## Name

**XmVaCreateOutline** , **XmVaCreateManagedOutline** - A Outline widget convenience creation functions.

## Synopsis

```
#include <Xm/Outline.h>

 Widget XmVaCreateOutline (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedOutline (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Outline widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateOutline** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedOutline** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Outline and its associated resources, see **[xmoutline](https://linux.die.net/man/3/xmoutline)** (3).

## Return

Returns the Outline widget ID.

## Related

**[xmcreateoutline](https://linux.die.net/man/3/xmcreateoutline)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3), and **[xmoutline](https://linux.die.net/man/3/xmoutline)** (3).
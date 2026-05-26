---
title: xmvacreatemanagedform(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedform"
---

# xmvacreatemanagedform(3) - Linux man page

## Name

**XmVaCreateForm** , **XmVaCreateManagedForm** - A Form widget convenience creation functions.

## Synopsis

```
#include <Xm/Form.h>

 Widget XmVaCreateForm (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedForm (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Form widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateForm** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedForm** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Form and its associated resources, see **[xmform](https://linux.die.net/man/3/xmform)** (3).

## Return

Returns the Form widget ID.

## Related

**[xmform](https://linux.die.net/man/3/xmform)** (3), **[xmcreateform](https://linux.die.net/man/3/xmcreateform)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
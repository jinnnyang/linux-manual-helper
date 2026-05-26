---
title: xmvacreatemanagedcolumn(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedcolumn"
---

# xmvacreatemanagedcolumn(3) - Linux man page

## Name

**XmVaCreateColumn** , **XmVaCreateManagedColumn** - A Column widget convenience creation functions.

## Synopsis

```
#include <Xm/Column.h>

 Widget XmVaCreateColumn (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedColumn (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Column widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateColumn** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedColumn** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Column and its associated resources, see **[xmcolumn](https://linux.die.net/man/3/xmcolumn)** (3).

## Return

Returns the Column widget ID.

## Related

**[xmcolumn](https://linux.die.net/man/3/xmcolumn)** (3), **XmCreateColumn** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
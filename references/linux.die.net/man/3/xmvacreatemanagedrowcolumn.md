---
title: xmvacreatemanagedrowcolumn(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedrowcolumn"
---

# xmvacreatemanagedrowcolumn(3) - Linux man page

## Name

**XmVaCreateRowColumn** , **XmVaCreateManagedRowColumn** - A RowColumn widget convenience creation functions.

## Synopsis

```
#include <Xm/RowColumn.h>

 Widget XmVaCreateRowColumn (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedRowColumn (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateRowColumn** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateRowColumn** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of RowColumn and its associated resources, see **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Return

Returns the RowColumn widget ID.

## Related

**[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3), **[xmcreaterowcolumn](https://linux.die.net/man/3/xmcreaterowcolumn)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
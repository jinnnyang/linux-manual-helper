---
title: xmvacreatedropdown(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatedropdown"
---

# xmvacreatedropdown(3) - Linux man page

## Name

**XmVaCreateDropDown** , **XmVaCreateManagedDropDown** - A DropDown widget convenience creation functions.

## Synopsis

```
#include <Xm/DropDown.h>

 Widget XmVaCreateDropDown (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedDropDown (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a DropDown widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateDropDown** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedDropDown** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of DropDown and its associated resources, see **[xmdropdown](https://linux.die.net/man/3/xmdropdown)** (3).

## Return

Returns the DropDown widget ID.

## Related

**[xmdropdown](https://linux.die.net/man/3/xmdropdown)** (3), **[xmcreatedropdown](https://linux.die.net/man/3/xmcreatedropdown)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
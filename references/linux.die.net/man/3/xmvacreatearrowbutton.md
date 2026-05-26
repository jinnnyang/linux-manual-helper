---
title: xmvacreatearrowbutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatearrowbutton"
---

# xmvacreatearrowbutton(3) - Linux man page

## Name

**XmVaCreateArrowButton** , **XmVaCreateManagedArrowButton** - A ArrowButton widget convenience creation functions.

## Synopsis

```
#include <Xm/ArrowB.h>

 Widget XmVaCreateArrowButton (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedArrowButton (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ArrowButton widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateArrowButton** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedArrowButton** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ArrowButton and its associated resources, see **[xmarrowbutton](https://linux.die.net/man/3/xmarrowbutton)** (3).

## Return

Returns the ArrowButton widget ID.

## Related

**[xmarrowbutton](https://linux.die.net/man/3/xmarrowbutton)** (3), **[xmcreatearrowbutton](https://linux.die.net/man/3/xmcreatearrowbutton)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
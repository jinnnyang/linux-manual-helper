---
title: xmvacreatecascadebutton(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatecascadebutton"
---

# xmvacreatecascadebutton(3) - Linux man page

## Name

**XmVaCreateCascadeButton** , **XmVaCreateManagedCascadeButton** - A CascadeButton widget convenience creation functions.

## Synopsis

```
#include <Xm/CascadeB.h>

 Widget XmVaCreateCascadeButton (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedCascadeButton (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a CascadeButton widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateCascadeButton** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedCascadeButton** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of CascadeButton and its associated resources, see **[xmcascadebutton](https://linux.die.net/man/3/xmcascadebutton)** (3).

## Return

Returns the CascadeButton widget ID.

## Related

**[xmcascadebutton](https://linux.die.net/man/3/xmcascadebutton)** (3), **[xmcreatecascadebutton](https://linux.die.net/man/3/xmcreatecascadebutton)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
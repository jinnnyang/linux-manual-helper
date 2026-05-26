---
title: xmvacreatemanagedcontainer(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedcontainer"
---

# xmvacreatemanagedcontainer(3) - Linux man page

## Name

**XmVaCreateContainer** , **XmVaCreateManagedContainer** - A Container widget convenience creation functions.

## Synopsis

```
#include <Xm/Container.h>

 Widget XmVaCreateContainer (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedContainer (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Container widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateContainer** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreatemanagedContainer** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Container and its associated resources, see **[xmcontainer](https://linux.die.net/man/3/xmcontainer)** (3).

## Return

Returns the Container widget ID.

## Related

**[xmcontainer](https://linux.die.net/man/3/xmcontainer)** (3), **[xmcreatecontainer](https://linux.die.net/man/3/xmcreatecontainer)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
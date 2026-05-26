---
title: xmvacreatemanagedframe(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedframe"
---

# xmvacreatemanagedframe(3) - Linux man page

## Name

**XmVaCreateFrame** , **XmVaCreateManagedFrame** - A Frame widget convenience creation functions.

## Synopsis

```
#include <Xm/Frame.h>

 Widget XmVaCreateFrame (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedFrame (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Frame widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateFrame** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedFrame** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Frame and its associated resources, see **[xmframe](https://linux.die.net/man/3/xmframe)** (3).

## Return

Returns the Frame widget ID.

## Related

**[xmframe](https://linux.die.net/man/3/xmframe)** (3), **[xmcreateframe](https://linux.die.net/man/3/xmcreateframe)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
---
title: xmvacreatemanagedlist(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedlist"
---

# xmvacreatemanagedlist(3) - Linux man page

## Name

**XmVaCreateList** , **XmVaCreateManagedList** - A List widget convenience creation functions.

## Synopsis

```
#include <Xm/List.h>

 Widget XmVaCreateList (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedList (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a List widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateList** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedList** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of List and its associated resources, see **[xmlist](https://linux.die.net/man/3/xmlist)** (3).

## Return

Returns the List widget ID.

## Related

**[xmlist](https://linux.die.net/man/3/xmlist)** (3), **[xmcreatelist](https://linux.die.net/man/3/xmcreatelist)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
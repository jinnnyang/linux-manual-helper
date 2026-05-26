---
title: xmvacreatemanagedhierarchy(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedhierarchy"
---

# xmvacreatemanagedhierarchy(3) - Linux man page

## Name

**XmVaCreateHierarchy** , **XmVaCreateManagedHierarchy** - A Hierarchy widget convenience creation functions.

## Synopsis

```
#include <Xm/Hierarchy.h>

 Widget XmVaCreateHierarchy (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedHierarchy (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a Hierarchy widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateHierarchy** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedHierarchy** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Hierarchy and its associated resources, see **[xmhierarchy](https://linux.die.net/man/3/xmhierarchy)** (3).

## Return

Returns the Hierarchy widget ID.

## Related

**[xmcreatehierarchy](https://linux.die.net/man/3/xmcreatehierarchy)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3), and **[xmhierarchy](https://linux.die.net/man/3/xmhierarchy)** (3).
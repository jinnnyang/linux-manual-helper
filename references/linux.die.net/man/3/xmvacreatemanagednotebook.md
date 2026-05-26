---
title: xmvacreatemanagednotebook(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagednotebook"
---

# xmvacreatemanagednotebook(3) - Linux man page

## Name

**XmVaCreateNotebook** , **XmVaCreateManagedNotebook** - A Notebook widget convenience creation functions.

## Synopsis

```
#include <Xm/Notebook.h>

 Widget XmVaCreateNotebook (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedNotebook (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateNotebook** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateNotebook** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Notebook and its associated resources, see **[xmnotebook](https://linux.die.net/man/3/xmnotebook)** (3).

## Return

Returns the Notebook widget ID.

## Related

**[xmnotebook](https://linux.die.net/man/3/xmnotebook)** (3), **[xmcreatenotebook](https://linux.die.net/man/3/xmcreatenotebook)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
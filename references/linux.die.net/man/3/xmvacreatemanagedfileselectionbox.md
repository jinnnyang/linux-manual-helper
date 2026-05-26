---
title: xmvacreatemanagedfileselectionbox(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedfileselectionbox"
---

# xmvacreatemanagedfileselectionbox(3) - Linux man page

## Name

**XmVaCreateFileSelectionBox** , **XmVaCreateManagedFileSelectionBox** - A FileSelectionBox widget convenience creation functions.

## Synopsis

```
#include <Xm/FileSB.h>

 Widget XmVaCreateFileSelectionBox (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedFileSelectionBox (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a FileSelectionBox widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateFileSelectionBox** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedFileSelectionBox** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of FileSelectionBox and its associated resources, see **[xmfileselectionbox](https://linux.die.net/man/3/xmfileselectionbox)** (3).

## Return

Returns the FileSelectionBox widget ID.

## Related

**[xmcreatefileselectionbox](https://linux.die.net/man/3/xmcreatefileselectionbox)** (3), **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xmfileselectionbox](https://linux.die.net/man/3/xmfileselectionbox)** (3).
---
title: xmvacreatemanagedmainwindow(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedmainwindow"
---

# xmvacreatemanagedmainwindow(3) - Linux man page

## Name

**XmVaCreateMainWindow** , **XmVaCreateManagedMainWindow** - A MainWindow widget convenience creation functions.

## Synopsis

```
#include <Xm/MainW.h>

 Widget XmVaCreateMainWindow (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedMainWindow (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a MainWindow widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateMainWindow** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedMainWindow** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of MainWindow and its associated resources, see **[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3).

## Return

Returns the MainWindow widget ID.

## Related

**[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3), **[xmcreatemainwindow](https://linux.die.net/man/3/xmcreatemainwindow)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
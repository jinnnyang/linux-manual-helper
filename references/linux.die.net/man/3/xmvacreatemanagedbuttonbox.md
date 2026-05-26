---
title: xmvacreatemanagedbuttonbox(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedbuttonbox"
---

# xmvacreatemanagedbuttonbox(3) - Linux man page

## Name

**XmVaCreateButtonBox** , **XmVaCreateManagedButtonBox** - A ButtonBox widget convenience creation functions.

## Synopsis

```
#include <Xm/ButtonBox.h>

 Widget XmVaCreateButtonBox (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedButtonBox (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ButtonBox widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateButtonBox** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedButtonBox** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ButtonBox and its associated resources, see **[xmbuttonbox](https://linux.die.net/man/3/xmbuttonbox)** (3).

## Return

Returns the ButtonBox widget ID.

## Related

**[xmbuttonbox](https://linux.die.net/man/3/xmbuttonbox)** (3), **[xmcreatebuttonbox](https://linux.die.net/man/3/xmcreatebuttonbox)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
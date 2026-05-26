---
title: xmvacreatemanagedcombobox(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedcombobox"
---

# xmvacreatemanagedcombobox(3) - Linux man page

## Name

**XmVaCreateComboBox** , **XmVaCreateManagedComboBox** - A ComboBox widget convenience creation functions.

## Synopsis

```
#include <Xm/ComboBox.h>

 Widget XmVaCreateComboBox (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedComboBox (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ComboBox widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateComboBox** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedComboBox** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of ComboBox and its associated resources, see **[xmcombobox](https://linux.die.net/man/3/xmcombobox)** (3).

## Return

Returns the ComboBox widget ID.

## Related

**[xmcombobox](https://linux.die.net/man/3/xmcombobox)** (3), **[xmcreatecombobox](https://linux.die.net/man/3/xmcreatecombobox)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
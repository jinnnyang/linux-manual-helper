---
title: xmvacreatemanageddatafield(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanageddatafield"
---

# xmvacreatemanageddatafield(3) - Linux man page

## Name

**XmVaCreateDataField** , **XmVaCreateManagedDataField** - A DataField widget convenience creation functions.

## Synopsis

```
#include <Xm/DataF.h>

 Widget XmVaCreateDataField (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedDataField (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a DataField widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateDataField** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedDataField** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of DataField and its associated resources, see **[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3).

## Return

Returns the DataField widget ID.

## Related

**[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3), **XmCreateDataField** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
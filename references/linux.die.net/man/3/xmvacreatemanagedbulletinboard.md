---
title: xmvacreatemanagedbulletinboard(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedbulletinboard"
---

# xmvacreatemanagedbulletinboard(3) - Linux man page

## Name

**XmVaCreateBulletinBoard** , **XmVaCreateManagedBulletinBoard** - A BulletinBoard widget convenience creation functions.

## Synopsis

```
#include <Xm/BulletinB.h>

 Widget XmVaCreateBulletinBoard (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedBulletinBoard (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a BulletinBoard widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateBulletinBoard** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedBulletinBoard** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of BulletinBoard and its associated resources, see **[xmbulletinboard](https://linux.die.net/man/3/xmbulletinboard)** (3).

## Return

Returns the BulletinBoard widget ID.

## Related

**[xmbulletinboard](https://linux.die.net/man/3/xmbulletinboard)** (3), **[xmcreatebulletinboard](https://linux.die.net/man/3/xmcreatebulletinboard)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
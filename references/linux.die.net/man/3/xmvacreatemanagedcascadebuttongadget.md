---
title: xmvacreatemanagedcascadebuttongadget(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedcascadebuttongadget"
---

# xmvacreatemanagedcascadebuttongadget(3) - Linux man page

## Name

**XmVaCreateCascadeButtonGadget** , **XmVaCreateManagedCascadeButtonGadget** - A CascadeButtonGadget widget convenience creation functions.

## Synopsis

```
#include <Xm/CascadeBG.h>

 Widget XmVaCreateCascadeButtonGadget (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedCascadeButtonGadget (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a CascadeButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateCascadeButtonGadget** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateManagedCascadeButtonGadget** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of CascadeButtonGadget and its associated resources, see **[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3).

## Return

Returns the CascadeButtonGadget widget ID.

## Related

**[xmcascadebuttongadget](https://linux.die.net/man/3/xmcascadebuttongadget)** (3), **[xmcreatecascadebuttongadget](https://linux.die.net/man/3/xmcreatecascadebuttongadget)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
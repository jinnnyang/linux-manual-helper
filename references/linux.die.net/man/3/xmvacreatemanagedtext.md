---
title: xmvacreatemanagedtext(3) - Linux man page
source: "https://linux.die.net/man/3/xmvacreatemanagedtext"
---

# xmvacreatemanagedtext(3) - Linux man page

## Name

**XmVaCreateText** , **XmVaCreateManagedText** - A Text widget convenience creation functions.

## Synopsis

```
#include <Xm/Text.h>

 Widget XmVaCreateText (
 Widget parent ,
 String name ,
...);

 Widget XmVaCreateManagedText (
 Widget parent ,
 String name ,
...);
```

## Description

These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list ( *varargs* ) calling convention.

The **XmVaCreateText** function is a convenience routine that calls **XtCreateWidget** .

The **XmVaCreateText** function is a convenience routine that calls **XtCreateManagedWidget** .

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*...*

Specifies the variable argument list to override the resource defaults.
For a complete definition of Text and its associated resources, see **[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Return

Returns the Text widget ID.

## Related

**[xmtext](https://linux.die.net/man/3/xmtext)** (3), **[xmcreatetext](https://linux.die.net/man/3/xmcreatetext)** (3), **[xtcreatewidget](https://linux.die.net/man/3/xtcreatewidget)** (3), and **[xtcreatemanagedwidget](https://linux.die.net/man/3/xtcreatemanagedwidget)** (3).
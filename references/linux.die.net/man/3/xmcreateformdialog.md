---
title: xmcreateformdialog(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreateformdialog"
---

# xmcreateformdialog(3) - Linux man page

## Name

**XmCreateFormDialog** - A Form FormDialog convenience creation function

## Synopsis

```
#include <Xm/Form.h>
 Widget XmCreateFormDialog (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateFormDialog** is a convenience creation function that creates a DialogShell and an unmanaged Form child of the DialogShell. A FormDialog is used for interactions not supported by the standard dialog set. This function does not automatically create any labels, buttons, or other dialog components. Such components should be added by the application after the FormDialog is created.

Use **XtManageChild** to pop up the FormDialog (passing the Form as the widget parameter); use **XtUnmanageChild** to pop it down.

**XmCreateFormDialog** forces the value of the Shell resource **XmNallowShellResize** to True.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of Form and its associated resources, see **[xmform](https://linux.die.net/man/3/xmform)** (3).

## Return

Returns the Form widget ID.

## Related

**[xmform](https://linux.die.net/man/3/xmform)** (3).
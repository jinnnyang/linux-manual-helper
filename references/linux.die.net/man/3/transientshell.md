---
title: "transientshell(3): TransientShell widget class - Linux man page"
source: "https://linux.die.net/man/3/transientshell"
---

# transientshell(3) - Linux man page

## Name

**TransientShell** - The TransientShell widget class

## Synopsis

```
#include <Xm/Xm.h>
#include <X11/Shell.h>
```

## Description

TransientShell is used for shell windows that can be manipulated by the window manager, but are not allowed to be iconified separately. For example, DialogBoxes make no sense without their associated application. They are iconified by the window manager only if the main application shell is iconified.

**Classes**

TransientShell inherits behavior and resources from **Core** , **Composite** , **Shell** , **WMShell** , and **VendorShell** .

The class pointer is **transientShellWidgetClass** .

The class name is **TransientShell** .

**New Resources**

The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a **.Xdefaults** file, remove the **XmN** or **XmC** prefix and use the remaining letters. To specify one of the defined values for a resource in a **.Xdefaults** file, remove the **Xm** prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using **XtSetValues** (S), retrieved by using **XtGetValues** (G), or is not applicable (N/A).

In addition to these new resources, **TransientShell** overrides the **XmNsaveUnder** resource in **Shell** and the **XmNtransient** resource in **WMShell** .
**XmNtransientFor**
: Specifies a widget that the shell acts as a pop-up for. If this resource is NULL or is a widget that has not been realized, the **XmNwindowGroup** is used instead.

**Inherited Resources**

TransientShell inherits behavior and resources from the superclasses described in the following tables, which define sets of widget resources used by the programmer to specify data. For a complete description of each resource, refer to the reference page for that superclass.

The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a **.Xdefaults** file, remove the **XmN** or **XmC** prefix and use the remaining letters. To specify one of the defined values for a resource in a **.Xdefaults** file, remove the **Xm** prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using **XtSetValues** (S), retrieved by using **XtGetValues** (G), or is not applicable (N/A).

**Translations**

There are no translations for TransientShell.

## Related

**[composite](https://linux.die.net/man/3/composite)** (3), **[core](https://linux.die.net/man/3/core)** (3), **[shell](https://linux.die.net/man/3/shell)** (3), **[vendorshell](https://linux.die.net/man/3/vendorshell)** (3), and **[wmshell](https://linux.die.net/man/3/wmshell)** (3).

## Referenced By

**[lesstif](https://linux.die.net/man/1/lesstif)** (1), **[xmdialogshell](https://linux.die.net/man/3/xmdialogshell)** (3)
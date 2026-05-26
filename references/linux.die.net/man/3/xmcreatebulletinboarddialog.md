---
title: xmcreatebulletinboarddialog(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatebulletinboarddialog"
---

# xmcreatebulletinboarddialog(3) - Linux man page

## Name

**XmCreateBulletinBoardDialog** - The BulletinBoard BulletinBoardDialog convenience creation function

## Synopsis

```
#include <Xm/BulletinB.h>
 Widget XmCreateBulletinBoardDialog (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateBulletinBoardDialog** is a convenience creation function that creates a DialogShell and an unmanaged BulletinBoard child of the DialogShell. A BulletinBoardDialog is used for interactions not supported by the standard dialog set. This function does not automatically create any labels, buttons, or other dialog components. Such components should be added by the application after the BulletinBoardDialog is created.

Use **XtManageChild** to pop up the BulletinBoardDialog (passing the BulletinBoard as the widget parameter); use **XtUnmanageChild** to pop it down.

**XmCreateBulletinBoardDialog** forces the value of the Shell resource **XmNallowShellResize** to True.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of BulletinBoard and its associated resources, see **[xmbulletinboard](https://linux.die.net/man/3/xmbulletinboard)** (3).

## Return

Returns the BulletinBoard widget ID.

## Related

**[xmbulletinboard](https://linux.die.net/man/3/xmbulletinboard)** (3).
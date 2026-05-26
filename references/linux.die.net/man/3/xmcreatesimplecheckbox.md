---
title: xmcreatesimplecheckbox(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatesimplecheckbox"
---

# xmcreatesimplecheckbox(3) - Linux man page

## Name

**XmCreateSimpleCheckBox** - A RowColumn widget convenience creation function

## Synopsis

```
#include <Xm/RowColumn.h>
 Widget XmCreateSimpleCheckBox (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateSimpleCheckBox** creates an instance of a RowColumn widget of type **XmWORK_AREA** and returns the associated widget ID.

This routine creates a CheckBox and its ToggleButtonGadget children. A CheckBox is similar to a RadioBox, except that more than one button can be selected at a time. The name of each button is **button_** *n* , where *n* is an integer from 0 (zero) to the number of buttons in the menu minus 1. Buttons are named and created in the order they are specified in the RowColumn simple menu creation resources supplied in the argument list.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
A number of resources exist specifically for use with this and other simple menu creation routines. The only button type allowed in the **XmNbuttonType** resource is **XmCHECKBUTTON** . For a complete definition of RowColumn and its associated resources, see **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Return

Returns the RowColumn widget ID.

## Related

**[xmcreateradiobox](https://linux.die.net/man/3/xmcreateradiobox)** (3), **[xmcreaterowcolumn](https://linux.die.net/man/3/xmcreaterowcolumn)** (3), **[xmcreatesimpleradiobox](https://linux.die.net/man/3/xmcreatesimpleradiobox)** (3), **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3), **[xmvacreatesimplecheckbox](https://linux.die.net/man/3/xmvacreatesimplecheckbox)** (3), and **[xmvacreatesimpleradiobox](https://linux.die.net/man/3/xmvacreatesimpleradiobox)** (3).

## Referenced By

**[xmcreateworkarea](https://linux.die.net/man/3/xmcreateworkarea)** (3)
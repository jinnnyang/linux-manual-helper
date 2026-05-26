---
title: xmcreaterowcolumn(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreaterowcolumn"
---

# xmcreaterowcolumn(3) - Linux man page

## Name

**XmCreateRowColumn** - The RowColumn widget creation function

## Synopsis

```
#include <Xm/RowColumn.h>
 Widget XmCreateRowColumn (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal argcount );
```

## Description

**XmCreateRowColumn** creates an instance of a RowColumn widget and returns the associated widget ID. If **XmNrowColumnType** is not specified, then it is created with **XmWORK_AREA** , which is the default.

If this function is used to create a Popup Menu of type **XmMENU_POPUP** or a Pulldown Menu of type **XmMENU_PULLDOWN** , a MenuShell widget is not automatically created as the parent of the menu pane. The application must first create the MenuShell by using either **XmCreateMenuShell** or the standard toolkit create function.

*parent*

Specifies the parent widget ID

*name*

Specifies the name of the created widget

*arglist*

Specifies the argument list

*argcount*

Specifies the number of attribute/value pairs in the argument list ( *arglist* )
For a complete definition of RowColumn and its associated resources, see **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Return

Returns the RowColumn widget ID.

## Related

**[xmcreatemenubar](https://linux.die.net/man/3/xmcreatemenubar)** (3), **[xmcreatemenushell](https://linux.die.net/man/3/xmcreatemenushell)** (3), **[xmcreateoptionmenu](https://linux.die.net/man/3/xmcreateoptionmenu)** (3), **[xmcreatepopupmenu](https://linux.die.net/man/3/xmcreatepopupmenu)** (3), **[xmcreatepulldownmenu](https://linux.die.net/man/3/xmcreatepulldownmenu)** (3), **[xmcreateradiobox](https://linux.die.net/man/3/xmcreateradiobox)** (3), **[xmcreatesimplecheckbox](https://linux.die.net/man/3/xmcreatesimplecheckbox)** (3), **[xmcreatesimplemenubar](https://linux.die.net/man/3/xmcreatesimplemenubar)** (3), **[xmcreatesimpleoptionmenu](https://linux.die.net/man/3/xmcreatesimpleoptionmenu)** (3), **[xmcreatesimplepopupmenu](https://linux.die.net/man/3/xmcreatesimplepopupmenu)** (3), **[xmcreatesimplepulldownmenu](https://linux.die.net/man/3/xmcreatesimplepulldownmenu)** (3), **[xmcreatesimpleradiobox](https://linux.die.net/man/3/xmcreatesimpleradiobox)** (3), **[xmcreateworkarea](https://linux.die.net/man/3/xmcreateworkarea)** (3), **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3), **[xmvacreatesimplecheckbox](https://linux.die.net/man/3/xmvacreatesimplecheckbox)** (3), **[xmvacreatesimplemenubar](https://linux.die.net/man/3/xmvacreatesimplemenubar)** (3), **[xmvacreatesimpleoptionmenu](https://linux.die.net/man/3/xmvacreatesimpleoptionmenu)** (3), **[xmvacreatesimplepopupmenu](https://linux.die.net/man/3/xmvacreatesimplepopupmenu)** (3), **[xmvacreatesimplepulldownmenu](https://linux.die.net/man/3/xmvacreatesimplepulldownmenu)** (3), and **[xmvacreatesimpleradiobox](https://linux.die.net/man/3/xmvacreatesimpleradiobox)** (3).

## Referenced By

**[xmvacreaterowcolumn](https://linux.die.net/man/3/xmvacreaterowcolumn)** (3)
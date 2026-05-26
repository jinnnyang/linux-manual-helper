---
title: xmgetpostedfromwidget(3) - Linux man page
source: "https://linux.die.net/man/3/xmgetpostedfromwidget"
---

# xmgetpostedfromwidget(3) - Linux man page

## Name

**XmGetPostedFromWidget** - A RowColumn function that returns the widget from which a menu was posted

## Synopsis

```
#include <Xm/RowColumn.h>
 Widget XmGetPostedFromWidget (
 Widget menu );
```

## Description

**XmGetPostedFromWidget** returns the widget from which a menu was posted. For torn-off menus, this function returns the widget from which the menu was originally torn. An application can use this routine during the activate callback to determine the context in which the menu callback should be interpreted.

*menu*

Specifies the widget ID of the menu
For a complete definition of RowColumn and its associated resources, see **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Return

Returns the widget ID of the widget from which the menu was posted. If the menu is a Popup Menu, the returned widget is the widget from which the menu was popped up. If the menu is a Pulldown Menu, the returned widget is the MenuBar or OptionMenu from which the widget was pulled down.

## Related

**[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Referenced By

**[xmaddtopostfromlist](https://linux.die.net/man/3/xmaddtopostfromlist)** (3), **[xmremovefrompostfromlist](https://linux.die.net/man/3/xmremovefrompostfromlist)** (3)
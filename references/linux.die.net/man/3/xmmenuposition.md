---
title: xmmenuposition(3) - Linux man page
source: "https://linux.die.net/man/3/xmmenuposition"
---

# xmmenuposition(3) - Linux man page

## Name

**XmMenuPosition** - A RowColumn function that positions a Popup menu pane

## Synopsis

```
#include <Xm/RowColumn.h>
 void XmMenuPosition (
 Widget menu ,
 XButtonPressedEvent * event );
```

## Description

**XmMenuPosition** positions a Popup menu pane using the information in the specified event. Unless an application is positioning the menu pane itself, it must first invoke this function before managing the PopupMenu. The *x_root* and *y_root* fields in the specified X event are used to determine the menu position.

*menu*

Specifies the PopupMenu to be positioned

*event*

Specifies the event passed to the action procedure which manages the PopupMenu
Which corner of the PopupMenu is positioned at the *x_root* and *y_root* depends on the **XmNlayoutDirection** resource of the widget from which popup occurs.

For a complete definition of RowColumn and its associated resources, see **[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Related

**[xmrowcolumn](https://linux.die.net/man/3/xmrowcolumn)** (3).

## Referenced By

**[xmcreatepopupmenu](https://linux.die.net/man/3/xmcreatepopupmenu)** (3)
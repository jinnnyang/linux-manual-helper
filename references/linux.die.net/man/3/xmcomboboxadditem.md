---
title: xmcomboboxadditem(3) - Linux man page
source: "https://linux.die.net/man/3/xmcomboboxadditem"
---

# xmcomboboxadditem(3) - Linux man page

## Name

**XmComboBoxAddItem** - add an item to the ComboBox widget

## Synopsis

```
#include <Xm/ComboBox.h>
 void XmComboBoxAddItem (
 Widget w ,
 XmString item ,
 int pos ,
 Boolean unique );
```

## Description

The **XmComboBoxAddItem** function adds the given item to the XmComboBox at the given position.

The *w* argument specifies the XmComboBox widget ID.

The *item* argument specifies the **XmString** for the new item.

The *pos* argument specifies the position of the new item.

The *unique* argument specifies if this item should duplicate an identical item or not.

## Return Value

The **XmComboBoxAddItem** function returns no value.

## Application Usage

The functions **XmComboBoxAddItem** and **XmComboBoxDeletePos** have different naming conventions (Item versus Pos) because of the objects they are manipulating. The Item is a string to be added, the Pos is a numeric position number.

## See Also

**[xmcomboboxdeletepos](https://linux.die.net/man/3/xmcomboboxdeletepos)** (3), **[xmcomboboxsetitem](https://linux.die.net/man/3/xmcomboboxsetitem)** (3), **[xmcomboboxselectitem](https://linux.die.net/man/3/xmcomboboxselectitem)** (3).
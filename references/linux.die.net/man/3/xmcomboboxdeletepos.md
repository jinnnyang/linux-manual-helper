---
title: "xmcomboboxdeletepos(3): Delete XmComboBox item - Linux man page"
source: "https://linux.die.net/man/3/xmcomboboxdeletepos"
---

# xmcomboboxdeletepos(3) - Linux man page

## Name

**XmComboBoxDeletePos** - Delete a XmComboBox item

## Synopsis

```
#include <Xm/ComboBox.h>
 void XmComboBoxDeletePos (
 Widget w ,
 int pos );
```

## Description

The **XmComboBoxDeletePos** function deletes a specified item from a XmComboBox widget.

The *w* argument specifies the XmComboBox widget ID.

The *pos* argument specifies the position of the item to be deleted.

## Return Value

The **XmComboBoxDeletePos** function returns no value.

## Application Usage

The functions **XmComboBoxAddItem** and **XmComboBoxDeletePos** have different naming conventions (Item versus Pos) because of the objects they are manipulating. The Item is a string to be added, the Pos is a numeric position number.

## See Also

**[xmcomboboxadditem](https://linux.die.net/man/3/xmcomboboxadditem)** (3), **[xmcomboboxsetitem](https://linux.die.net/man/3/xmcomboboxsetitem)** (3), **[xmcomboboxselectitem](https://linux.die.net/man/3/xmcomboboxselectitem)** (3).
---
title: "xmcomboboxselectitem(3): select XmComboBox item - Linux man page"
source: "https://linux.die.net/man/3/xmcomboboxselectitem"
---

# xmcomboboxselectitem(3) - Linux man page

## Name

**XmComboBoxSelectItem** - select a XmComboBox item

## Synopsis

```
#include <Xm/ComboBox.h>
 void XmComboBoxSelectItem (
 Widget w ,
 XmString item );
```

## Description

The **XmComboBoxSelectItem** function selects an item in the XmList of the XmComboBox widget.

The *w* argument specifies the XmComboBox widget ID.

The *item* argument specifies the **XmString** of the item to be selected. If the *item* is not found on the list, **XmComboBoxSelectItem** notifies the user via the **XtWarning** function.

## Return Value

The **XmComboBoxSelectItem** function returns no value.

## See Also

**[xmcomboboxadditem](https://linux.die.net/man/3/xmcomboboxadditem)** (3), **[xmcomboboxdeletepos](https://linux.die.net/man/3/xmcomboboxdeletepos)** (3), **[xmcomboboxsetitem](https://linux.die.net/man/3/xmcomboboxsetitem)** (3); **[xtwarning](https://linux.die.net/man/3/xtwarning)** (3). in the CAE Specification, Window Management: X Toolkit Intrinsics.
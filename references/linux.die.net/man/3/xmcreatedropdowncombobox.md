---
title: xmcreatedropdowncombobox(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatedropdowncombobox"
---

# xmcreatedropdowncombobox(3) - Linux man page

## Name

**XmCreateDropDownComboBox** - The Drop-down ComboBox widget creation function

## Synopsis

```
#include <Xm/ComboBox.h>
 Widget XmCreateDropDownComboBox (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal arg_count );
```

## Description

**XmCreateDropDownComboBox** creates an instance of a ComboBox widget of **XmNcomboBoxType XmDROP_DOWN_COMBO_BOX** and returns the associated widget ID.

*parent*

Specifies the parent widget ID.

*name*

Specifies the name of the created widget.

*arglist*

Specifies the argument list.

**arg_count**

Specifies the number of attribute/value pairs in the argument list ( *arglist* ).
For a complete definition of ComboBox and its associated resources, see **[xmcombobox](https://linux.die.net/man/3/xmcombobox)** (3).

## Return

Returns the ComboBox widget ID.

## Related

**[xmcombobox](https://linux.die.net/man/3/xmcombobox)** (3).
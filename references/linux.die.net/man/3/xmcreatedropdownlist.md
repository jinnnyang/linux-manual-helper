---
title: xmcreatedropdownlist(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatedropdownlist"
---

# xmcreatedropdownlist(3) - Linux man page

## Name

**XmCreateDropDownList** - The Drop-down list ComboBox widget creation function

## Synopsis

```
#include <Xm/ComboBox.h>
 Widget XmCreateDropDownList (
 Widget parent ,
 String name ,
 ArgList arglist ,
 Cardinal arg_count );
```

## Description

**XmCreateDropDownList** creates an instance of a ComboBox widget of **XmNcomboBoxType XmDROP_DOWN_LIST** and returns the associated widget ID.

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
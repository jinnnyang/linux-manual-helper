---
title: xmcomboboxupdate(3) - Linux man page
source: "https://linux.die.net/man/3/xmcomboboxupdate"
---

# xmcomboboxupdate(3) - Linux man page

## Name

**XmComboBoxUpdate** - A ComboBox function that resynchronizes data

## Synopsis

```
#include <Xm/ComboBox.h>
 void XmComboBoxUpdate (
 Widget widget );
```

## Description

**XmComboBoxUpdate** resynchronizes the internal data structures of a specified ComboBox widget. This function is useful when an application manipulates ComboBox's child widgets, possibly changing data structures. For example, you might want to use the **XmComboBoxUpdate** function after a ComboBox List child selection has been changed without notification.

*widget*

Specifies the ComboBox widget ID.

## Related Information

**[xmcombobox](https://linux.die.net/man/3/xmcombobox)** (3).
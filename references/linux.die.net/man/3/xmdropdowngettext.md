---
title: xmdropdowngettext(3) - Linux man page
source: "https://linux.die.net/man/3/xmdropdowngettext"
---

# xmdropdowngettext(3) - Linux man page

## Name

**XmDropDownGetText** - A DropDown function that returns the "text" child of the XmDropDown

## Synopsis

```
#include <Xm/DropDown.h>
 Widget XmDropDownGetText (
 Widget widget );
```

## Description

**XmDropDownGetText** is used to access the "text" child within the DropDown widget.

*widget*

Specifies the DropDown widget ID.
For a complete definition of DropDown and its associated resources, see **[xmdropdown](https://linux.die.net/man/3/xmdropdown)** (3).

## Return

Returns the widget ID of the "text" child of the DropDown widget.

## Related

**[xmdropdown](https://linux.die.net/man/3/xmdropdown)** (3).
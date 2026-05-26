---
title: xmdropdowngetarrow(3) - Linux man page
source: "https://linux.die.net/man/3/xmdropdowngetarrow"
---

# xmdropdowngetarrow(3) - Linux man page

## Name

**XmDropDownGetArrow** - A DropDown function that returns the "arrow" child of the XmDropDown

## Synopsis

```
#include <Xm/DropDown.h>
 Widget XmDropDownGetArrow (
 Widget widget );
```

## Description

**XmDropDownGetArrow** is used to access the "arrow" child within the DropDown widget.

*widget*

Specifies the DropDown widget ID.
For a complete definition of DropDown and its associated resources, see **[xmdropdown](https://linux.die.net/man/3/xmdropdown)** (3).

## Return

Returns the widget ID of the "arrow" child of the DropDown widget.

## Related

**[xmdropdown](https://linux.die.net/man/3/xmdropdown)** (3).
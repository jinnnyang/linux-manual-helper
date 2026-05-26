---
title: xmcreatedropdown(3) - Linux man page
source: "https://linux.die.net/man/3/xmcreatedropdown"
---

# xmcreatedropdown(3) - Linux man page

##

Name **XmCreateDropDown** -- The default DropDown widget creation function

## Synopsis

```
#include <Xm/DropDown.h>
Widget XmCreateDropDown(
Widget parent,
String name,
ArgList arglist,
Cardinal arg_count);
```

## Description

**XmCreateDropDown** creates an instance of a DropDown widget and returns the associated widget ID.

*parent*
: Specifies the parent widget ID.

*name*
: Specifies the name of the created widget.

*arglist*
: Specifies the argument list.

**arg_count**
: Specifies the number of attribute/value pairs in the argument list ( *arglist* ).

For a complete definition of DropDown and its associated resources, see ***[xmdropdown](https://linux.die.net/man/3/xmdropdown)** (3)* .

## Return

Returns the DropDown widget ID.

## Related

***[xmdropdown](https://linux.die.net/man/3/xmdropdown)** (3)* .

## Referenced By

**[xmvacreatemanageddropdown](https://linux.die.net/man/3/xmvacreatemanageddropdown)** (3)
---
title: xmstringdirection(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringdirection"
---

# xmstringdirection(3) - Linux man page

## Name

**XmStringDirection** - Data type for the direction of display in a string

## Synopsis

```
#include <Xm/Xm.h>
```

## Description

**XmStringDirection** is the data type for specifying the direction in which the system displays characters of a string, or characters of a segment of a compound string. This is an enumeration with three possible values:

**XmSTRING_DIRECTION_L_TO_R**
: Specifies left to right display

**XmSTRING_DIRECTION_R_TO_L**
: Specifies right to left display

**XmSTRING_DIRECTION_DEFAULT**
: Specifies that the display direction will be set by the widget in which the compound string is to be displayed.

## Related

**[xmstring](https://linux.die.net/man/3/xmstring)** (3).

## Referenced By

**[xmdirection](https://linux.die.net/man/3/xmdirection)** (3), **[xmdirectionmatch](https://linux.die.net/man/3/xmdirectionmatch)** (3), **[xmdirectionmatchpartial](https://linux.die.net/man/3/xmdirectionmatchpartial)** (3), **[xmdirectiontostringdirection](https://linux.die.net/man/3/xmdirectiontostringdirection)** (3), **[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3), **[xmstringdirectiontodirection](https://linux.die.net/man/3/xmstringdirectiontodirection)** (3)
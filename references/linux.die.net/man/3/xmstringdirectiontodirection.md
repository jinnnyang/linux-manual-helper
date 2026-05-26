---
title: xmstringdirectiontodirection(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringdirectiontodirection"
---

# xmstringdirectiontodirection(3) - Linux man page

## Name

**XmStringDirectionToDirection** - A function that converts from XmStringDirection to XmDirection

## Synopsis

```
#include <Xm/Xm.h>
 XmDirection XmStringDirectionToDirection (
 XmStringDirection direction );
```

## Description

**XmStringDirectionToDirection** converts the specified **XmStringDirection** direction value to its equivalent **XmDirection** value. This function provides backward compatibility with the **XmStringDirection** data type.

*direction*

Specifies the **XmStringDirection** value to be converted.

## Return

Returns the following **XmDirection** values:

**XmLEFT_TO_RIGHT**
: If the *direction* argument is **XmSTRING_DIRECTION_L_TO_R** .

**XmRIGHT_TO_LEFT**
: If the *direction* argument is **XmSTRING_DIRECTION_R_TO_L** .

**XmDEFAULT_DIRECTION**
: If the *direction* argument was not either of the above.

## Related Information

**[xmstringdirection](https://linux.die.net/man/3/xmstringdirection)** (3) and **[xmdirection](https://linux.die.net/man/3/xmdirection)** (3).

## Referenced By

**[xmdirectionmatch](https://linux.die.net/man/3/xmdirectionmatch)** (3), **[xmdirectionmatchpartial](https://linux.die.net/man/3/xmdirectionmatchpartial)** (3), **[xmdirectiontostringdirection](https://linux.die.net/man/3/xmdirectiontostringdirection)** (3), **[xmstring](https://linux.die.net/man/3/xmstring)** (3)
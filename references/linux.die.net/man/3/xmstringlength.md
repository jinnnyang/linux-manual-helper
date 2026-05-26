---
title: xmstringlength(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringlength"
---

# xmstringlength(3) - Linux man page

## Name

**XmStringLength** - A compound string function that obtains the length of a compound string

## Synopsis

```
#include <Xm/Xm.h>
 int XmStringLength (
 XmString s1 );
```

## Description

This function is obsolete and exists for compatibility with previous releases. It is replaced by **XmStringByteStreamLength** . **XmStringLength** obtains the length of a compound string. It returns the number of bytes in *s1* including all tags, direction indicators, and separators. If the compound string has an invalid structure, 0 (zero) is returned.

*s1*

Specifies the compound string

## Return

Returns the length of the compound string.

## Related

**[xmstringbytestreamlength](https://linux.die.net/man/3/xmstringbytestreamlength)** (3) and **[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3)
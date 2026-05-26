---
title: xmstringconcat(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringconcat"
---

# xmstringconcat(3) - Linux man page

## Name

**XmStringConcat** - A compound string function that appends one string to another

## Synopsis

```
#include <Xm/Xm.h>
 XmString XmStringConcat (
 XmString s1 ,
 XmString s2 );
```

## Description

**XmStringConcat** copies *s2* to the end of *s1* and returns a copy of the resulting compound string. The original strings are preserved. The function will allocate space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling **XmStringFree** .

*s1*

Specifies the compound string to which a copy of *s2* is appended

*s2*

Specifies the compound string that is appended to the end of *s1*

## Return

Returns a new compound string.

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3) and **[xmstringfree](https://linux.die.net/man/3/xmstringfree)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3), **[xmstringconcatandfree](https://linux.die.net/man/3/xmstringconcatandfree)** (3)
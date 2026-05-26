---
title: xmstringcopy(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringcopy"
---

# xmstringcopy(3) - Linux man page

## Name

**XmStringCopy** - A compound string function that makes a copy of a string

## Synopsis

```
#include <Xm/Xm.h>
 XmString XmStringCopy (
 XmString s1 );
```

## Description

**XmStringCopy** makes a copy of an existing compound string. When the application no longer needs the returned compound string, the application should call **XmStringFree** .

*s1*

Specifies the compound string to be copied

## Return

Returns a compound string.

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3) and **[xmstringfree](https://linux.die.net/man/3/xmstringfree)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3)
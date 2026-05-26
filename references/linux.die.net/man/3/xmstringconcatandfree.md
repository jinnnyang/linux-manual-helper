---
title: xmstringconcatandfree(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringconcatandfree"
---

# xmstringconcatandfree(3) - Linux man page

## Name

**XmStringConcatAndFree** - A compound string function that appends one string to another and frees the original strings

## Synopsis

```
#include <Xm/Xm.h>
 XmString XmStringConcatAndFree (
 XmString s1 ,
 XmString s2 );
```

## Description

**XmStringConcatAndFree** copies *s2* to the end of *s1* and returns a copy of the resulting compound string. The original strings are freed. The function will allocate space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling **XmStringFree** .

*s1*

Specifies the compound string to which a copy of *s2* is appended

*s2*

Specifies the compound string that is appended to the end of *s1*
The **XmStringConcatAndFree** function works like the **XmStringConcat** function, except that it frees the *s1* and *s2* strings, and is therefore more efficient. You should use **XmStringConcatAndFree** instead of **XmStringConcat** if you want *s1* and *s2* to be freed afterwards.

## Return

Returns a new compound string.

## Related

**[xmstringconcat](https://linux.die.net/man/3/xmstringconcat)** (3), **[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3), and **[xmstringfree](https://linux.die.net/man/3/xmstringfree)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3)
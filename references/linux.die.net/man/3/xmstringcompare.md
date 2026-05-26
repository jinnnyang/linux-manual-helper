---
title: xmstringcompare(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringcompare"
---

# xmstringcompare(3) - Linux man page

## Name

**XmStringCompare** - A compound string function that compares two strings

## Synopsis

```
#include <Xm/Xm.h>
 Boolean XmStringCompare (
 XmString s1 ,
 XmString s2 );
```

## Description

**XmStringCompare** returns a Boolean value indicating the results of a semantically equivalent comparison of two compound strings.

Semantically equivalent means that the strings have the same text components, font list element tags, directions, and separators. In general, if two compound strings are created with the same ( **char *** ) string using **XmStringCreateLocalized** in the same language environment, the compound strings compare as equal. If two compound strings are created with the same text and tag argument using **XmStringCreate** , the strings compare as equal.

*s1*

Specifies a compound string to be compared with *s2*

*s2*

Specifies a compound string to be compared with *s1*

## Return

Returns True if two compound strings are equivalent.

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3) and **[xmstringcreatelocalized](https://linux.die.net/man/3/xmstringcreatelocalized)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3)
---
title: xmstringcreatelocalized(3) - Linux man page
source: "https://linux.die.net/man/3/xmstringcreatelocalized"
---

# xmstringcreatelocalized(3) - Linux man page

## Name

**XmStringCreateLocalized** - A compound string function that creates a compound string in the current locale

## Synopsis

```
#include <Xm/Xm.h>
 XmString XmStringCreateLocalized (
 char *text );
```

## Description

**XmStringCreateLocalized** creates a compound string containing the specified text in the current language environment. An identical compound string would result from the function **XmStringCreate** called with **XmFONTLIST_DEFAULT_TAG** explicitly as the tag component.

The function will allocate space to hold the returned compound string. The application is responsible for managing the allocated space. The application can recover the allocated space by calling **XmStringFree** .

*text*

Specifies a NULL-terminated string of text encoded in the current language environment to be used as the text component of the compound string

## Return

Returns a new compound string.

## Related

**[xmstringcreate](https://linux.die.net/man/3/xmstringcreate)** (3).

## Referenced By

**[xmstring](https://linux.die.net/man/3/xmstring)** (3), **[xmstringbytecompare](https://linux.die.net/man/3/xmstringbytecompare)** (3), **[xmstringcompare](https://linux.die.net/man/3/xmstringcompare)** (3), **[xmstringcreatesimple](https://linux.die.net/man/3/xmstringcreatesimple)** (3), **[xmstringhassubstring](https://linux.die.net/man/3/xmstringhassubstring)** (3)
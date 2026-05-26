---
title: xmtextgetstringwcs(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextgetstringwcs"
---

# xmtextgetstringwcs(3) - Linux man page

## Name

**XmTextGetStringWcs** - A Text function that retrieves a copy of the wide character string value of a Text widget

## Synopsis

```
#include <Xm/Text.h>
 wchar_t * XmTextGetStringWcs (
 Widget widget );
```

## Description

**XmTextGetStringWcs** retrieves a copy of the wide character string value of the Text widget. The application is responsible for freeing the storage associated with the string by calling **XtFree** .

*widget*

Specifies the Text widget ID
For a complete definition of Text and its associated resources, see **[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Return

Returns the wide character string value of the Text widget. The function returns an empty string if the length of the Text widget's string is 0 (zero).

## Related

**[xmtext](https://linux.die.net/man/3/xmtext)** (3) and **[xmtextgetstring](https://linux.die.net/man/3/xmtextgetstring)** (3).
---
title: xmtextgetstring(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextgetstring"
---

# xmtextgetstring(3) - Linux man page

## Name

**XmTextGetString** - A Text function that accesses the string value

## Synopsis

```
#include <Xm/Text.h>
 char * XmTextGetString (
 Widget widget );
```

## Description

**XmTextGetString** accesses the string value of the Text widget. The application is responsible for freeing the storage associated with the string by calling **XtFree** .

*widget*

Specifies the Text widget ID
For a complete definition of Text and its associated resources, see **[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Return

Returns a character pointer to the string value of the text widget. This returned value is a copy of the value of the **XmNvalue** resource. Returns an empty string if the length of the Text widget's string is 0 (zero).

## Related

**[xmtext](https://linux.die.net/man/3/xmtext)** (3) and **[xmtextgetstringwcs](https://linux.die.net/man/3/xmtextgetstringwcs)** (3).

## Referenced By

**[xmcvttextpropertytoxmstringtable](https://linux.die.net/man/3/xmcvttextpropertytoxmstringtable)** (3)
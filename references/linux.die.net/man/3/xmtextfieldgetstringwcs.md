---
title: xmtextfieldgetstringwcs(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldgetstringwcs"
---

# xmtextfieldgetstringwcs(3) - Linux man page

## Name

**XmTextFieldGetStringWcs** - A TextField function that retrieves a copy of the wide character string value of a TextField widget

## Synopsis

```
#include <Xm/TextF.h>
 wchar_t * XmTextFieldGetStringWcs (
 Widget widget );
```

## Description

**XmTextFieldGetStringWcs** retrieves a copy of the wide character string value of the TextField widget. The application is responsible for freeing the storage associated with the string by calling **XtFree** .

*widget*

Specifies the TextField widget ID
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

Returns the wide character string value of the TextField widget. The function returns an empty string if the length of the TextField widget's string is 0 (zero).

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3) and **[xmtextfieldgetstring](https://linux.die.net/man/3/xmtextfieldgetstring)** (3).
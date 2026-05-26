---
title: xmtextfieldgetstring(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldgetstring"
---

# xmtextfieldgetstring(3) - Linux man page

## Name

**XmTextFieldGetString** - A TextField function that accesses the string value

## Synopsis

```
#include <Xm/TextF.h>
 char * XmTextFieldGetString (
 Widget widget );
```

## Description

**XmTextFieldGetString** accesses the string value of the TextField widget. The application is responsible for freeing the storage associated with the string by calling **XtFree** .

*widget*

Specifies the TextField widget ID
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

Returns a character pointer to the string value of the TextField widget. This returned value is a copy of the value of the **XmNvalue** resource. Returns an empty string if the length of the TextField widget's string is 0 (zero).

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3) and **[xmtextfieldgetstringwcs](https://linux.die.net/man/3/xmtextfieldgetstringwcs)** (3).
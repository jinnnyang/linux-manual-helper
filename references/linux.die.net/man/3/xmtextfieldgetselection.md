---
title: xmtextfieldgetselection(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldgetselection"
---

# xmtextfieldgetselection(3) - Linux man page

## Name

**XmTextFieldGetSelection** - A TextField function that retrieves the value of the primary selection

## Synopsis

```
#include <Xm/TextF.h>
 char * XmTextFieldGetSelection (
 Widget widget );
```

## Description

**XmTextFieldGetSelection** retrieves the value of the primary selection. It returns a NULL pointer if no text is selected in the widget. The application is responsible for freeing the storage associated with the string by calling **XtFree** .

*widget*

Specifies the TextField widget ID
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

Returns a character pointer to the string that is associated with the primary selection.

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3) and **[xmtextfieldgetselectionwcs](https://linux.die.net/man/3/xmtextfieldgetselectionwcs)** (3).
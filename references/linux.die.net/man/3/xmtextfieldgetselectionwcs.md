---
title: xmtextfieldgetselectionwcs(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldgetselectionwcs"
---

# xmtextfieldgetselectionwcs(3) - Linux man page

## Name

**XmTextFieldGetSelectionWcs** - A TextField function that retrieves the value of a wide character encoded primary selection

## Synopsis

```
#include <Xm/TextF.h>
 wchar_t * XmTextFieldGetSelectionWcs (
 Widget widget );
```

## Description

**XmTextFieldGetSelectionWcs** retrieves the value of the primary selection, encoded in a wide character format. It returns a NULL pointer if no text is selected in the widget. The application is responsible for freeing the storage associated with the wide character buffer by calling **XtFree** .

*widget*

Specifies the TextField widget ID
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

Returns the wide character string that is associated with the primary selection in the TextField widget.

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3) and **[xmtextfieldgetselection](https://linux.die.net/man/3/xmtextfieldgetselection)** (3).
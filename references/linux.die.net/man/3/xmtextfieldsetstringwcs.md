---
title: xmtextfieldsetstringwcs(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldsetstringwcs"
---

# xmtextfieldsetstringwcs(3) - Linux man page

## Name

**XmTextFieldSetStringWcs** - A TextField function that sets a wide character string value

## Synopsis

```
#include <Xm/TextF.h>
 void XmTextFieldSetStringWcs (
 Widget widget ,
 wchar_t *wcstring );
```

## Description

**XmTextFieldSetStringWcs** sets the wide character string value of the TextField widget. This routine calls the widget's **XmNvalueChangedCallback** and verification callbacks, either **XmNmodifyVerifyCallback** or **XmNmodifyVerifyCallbackWcs** , or both. If both verification callback lists are registered, the procedures of the **XmNmodifyVerifyCallback** list are executed first and the resulting data is passed to the **XmNmodifyVerifyCallbackWcs** callbacks. It also sets the insertion cursor position to the beginning of the string and calls the widget's **XmNmotionVerifyCallback** callbacks.

*widget*

Specifies the TextField widget ID

*wcstring*

Specifies the wide character string value
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3) and **[xmtextfieldsetstring](https://linux.die.net/man/3/xmtextfieldsetstring)** (3).

## Referenced By

**[xmdatafield](https://linux.die.net/man/3/xmdatafield)** (3), **[xmtextfieldsetmaxlength](https://linux.die.net/man/3/xmtextfieldsetmaxlength)** (3)
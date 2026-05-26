---
title: xmtextsetstringwcs(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextsetstringwcs"
---

# xmtextsetstringwcs(3) - Linux man page

## Name

**XmTextSetStringWcs** - A Text function that sets a wide character string value

## Synopsis

```
#include <Xm/Text.h>
 void XmTextSetStringWcs (
 Widget widget ,
 wchar_t *wcstring );
```

## Description

**XmTextSetStringWcs** sets the wide character string value of the Text widget. This routine calls the widget's **XmNvalueChangedCallback** and verification callbacks, either **XmNmodifyVerifyCallback** or **XmNmodifyVerifyCallbackWcs** , or both. If both verification callback lists are registered, the procedures of the **XmNmodifyVerifyCallback** list are executed first and the resulting data is passed to the **XmNmodifyVerifyCallbackWcs** callbacks. This function also sets the insertion cursor position to the beginning of the string and calls the widget's **XmNmotionVerifyCallback** callbacks.

*widget*

Specifies the Text widget ID

*value*

Specifies the wide character string value
For a complete definition of Text and its associated resources, see **[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Related

**[xmtext](https://linux.die.net/man/3/xmtext)** (3) and **[xmtextsetstring](https://linux.die.net/man/3/xmtextsetstring)** (3).

## Referenced By

**[xmtextsetmaxlength](https://linux.die.net/man/3/xmtextsetmaxlength)** (3)
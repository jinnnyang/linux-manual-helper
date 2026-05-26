---
title: xmtextfieldinsertwcs(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldinsertwcs"
---

# xmtextfieldinsertwcs(3) - Linux man page

## Name

**XmTextFieldInsertWcs** - A TextField function that inserts a wide character string into a TextField widget

## Synopsis

```
#include <Xm/TextF.h>
 void XmTextFieldInsertWcs (
 Widget widget ,
 XmTextPosition position ,
 wchar_t *wcstring );
```

## Description

**XmTextFieldInsertWcs** inserts a wide character string into the TextField widget at a specified location. The character positions begin at 0 (zero) and are numbered sequentially from the beginning of the text. For example, to insert a string after the fourth character, the *position* parameter must be 4.

This routine calls the widget's **XmNvalueChangedCallback** and verification callbacks, either **XmNmodifyVerifyCallback** or **XmNmodifyVerifyCallbackWcs** , or both. If both verification callback lists are registered, the procedures of the **XmNmodifyVerifyCallback** list are executed first and the resulting data is passed to the **XmNmodifyVerifyCallbackWcs** callbacks. If the **XmNcursorPosition** resource is greater than or is the same value as *position* , the **XmNmotionVerifyCallback** is called.

*widget*

Specifies the TextField widget ID

*position*

Specifies the position in the text string where the new character string is to be inserted

*wcstring*

Specifies the wide character string value to be added to the TextField widget
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3) and **[xmtextfieldinsert](https://linux.die.net/man/3/xmtextfieldinsert)** (3).
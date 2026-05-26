---
title: xmtextfieldshowposition(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldshowposition"
---

# xmtextfieldshowposition(3) - Linux man page

## Name

**XmTextFieldShowPosition** - A TextField function that forces text at a given position to be displayed

## Synopsis

```
#include <Xm/TextF.h>
 void XmTextFieldShowPosition (
 Widget widget ,
 XmTextPosition position );
```

## Description

**XmTextFieldShowPosition** forces text at the specified position to be displayed. The cursor position is not updated nor is the cursor shown at this position.

*widget*

Specifies the TextField widget ID

*position*

Specifies the character position to be displayed. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero). See **[xmtextposition](https://linux.die.net/man/3/xmtextposition)** (3) for details on the **XmTextPosition** data type.
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3) and **[xmtextposition](https://linux.die.net/man/3/xmtextposition)** (3).
---
title: xmtextsetinsertionposition(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextsetinsertionposition"
---

# xmtextsetinsertionposition(3) - Linux man page

## Name

**XmTextSetInsertionPosition** - A Text function that sets the position of the insert cursor

## Synopsis

```
#include <Xm/Text.h>
 void XmTextSetInsertionPosition (
 Widget widget ,
 XmTextPosition position );
```

## Description

**XmTextSetInsertionPosition** sets the insertion cursor position of the Text widget. This routine also calls the widget's **XmNmotionVerifyCallback** callbacks if the insertion cursor position changes.

*widget*

Specifies the Text widget ID

*position*

Specifies the position of the insertion cursor. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).
For a complete definition of Text and its associated resources, see **[xmtext](https://linux.die.net/man/3/xmtext)** (3).

## Related

**[xmtext](https://linux.die.net/man/3/xmtext)** (3).
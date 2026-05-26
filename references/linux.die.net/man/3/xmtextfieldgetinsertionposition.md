---
title: xmtextfieldgetinsertionposition(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldgetinsertionposition"
---

# xmtextfieldgetinsertionposition(3) - Linux man page

## Name

**XmTextFieldGetInsertionPosition** - A TextField function that accesses the position of the insertion cursor

## Synopsis

```
#include <Xm/TextF.h>
 XmTextPosition XmTextFieldGetInsertionPosition (
 Widget widget );
```

## Description

**XmTextFieldGetInsertionPosition** accesses the insertion cursor position of the TextField widget.

*widget*

Specifies the TextField widget ID
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

Returns an **XmTextPosition** value that indicates the state of the **XmNcursorPosition** resource. This is an integer number of characters from the beginning of the text buffer. The first character position is 0 (zero).

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).
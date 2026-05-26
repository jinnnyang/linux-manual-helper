---
title: xmtextfieldgetlastposition(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldgetlastposition"
---

# xmtextfieldgetlastposition(3) - Linux man page

## Name

**XmTextFieldGetLastPosition** - A TextField function that accesses the position of the last text character

## Synopsis

```
#include <Xm/TextF.h>
 XmTextPosition XmTextFieldGetLastPosition (
 Widget widget );
```

## Description

**XmTextFieldGetLastPosition** accesses the position of the last character in the text buffer of the TextField widget.

*widget*

Specifies the TextField widget ID
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

Returns an **XmTextPosition** value that indicates the position of the last character in the text buffer. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero). The last character position is equal to the number of characters in the text buffer.

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).
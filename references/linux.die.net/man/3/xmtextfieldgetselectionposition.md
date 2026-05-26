---
title: xmtextfieldgetselectionposition(3) - Linux man page
source: "https://linux.die.net/man/3/xmtextfieldgetselectionposition"
---

# xmtextfieldgetselectionposition(3) - Linux man page

## Name

**XmTextFieldGetSelectionPosition** - A TextField function that accesses the position of the primary selection

## Synopsis

```
#include <Xm/TextF.h>
 Boolean XmTextFieldGetSelectionPosition (
 Widget widget ,
 XmTextPosition *left ,
 XmTextPosition *right );
```

## Description

**XmTextFieldGetSelectionPosition** accesses the left and right position of the primary selection in the text buffer of the TextField widget.

*widget*

Specifies the TextField widget ID

*left*

Specifies the pointer in which the position of the left boundary of the primary selection is returned. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).

*right*

Specifies the pointer in which the position of the right boundary of the primary selection is returned. This is an integer number of characters from the beginning of the buffer. The first character position is 0 (zero).
For a complete definition of TextField and its associated resources, see **[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).

## Return

This function returns True if the widget owns the primary selection; otherwise, it returns False.

## Related

**[xmtextfield](https://linux.die.net/man/3/xmtextfield)** (3).
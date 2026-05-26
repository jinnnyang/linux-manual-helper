---
title: xmimmbresetic(3) - Linux man page
source: "https://linux.die.net/man/3/xmimmbresetic"
---

# xmimmbresetic(3) - Linux man page

## Name

**XmImMbResetIC** - An input manager function that resets the input context for a widget

## Synopsis

```
#include <Xm/XmIm.h>
 void XmImMbResetIC (
 Widget widget ,
 char **mb );
```

## Description

**XmImMbResetIC** gets the XIC of the widget and resets it. It puts a pointer to a string containing the current preedit string to *mb* . The caller should free the returned string after use by calling **Xfree** .

*widget*

Specifies the ID of the widget.

*mb*

Contains a pointer to the preedit string upon return.

## Return Value

None

## See Also
---
title: xmimunsetfocus(3) - Linux man page
source: "https://linux.die.net/man/3/xmimunsetfocus"
---

# xmimunsetfocus(3) - Linux man page

## Name

**XmImUnsetFocus** - An input manager function that notifies an input method that a widget has lost input focus

## Synopsis

```
#include <Xm/XmIm.h>
 void XmImUnsetFocus (
 Widget widget );
```

## Description

**XmImUnsetFocus** unsets a specified widget's focus, then notifies the input manager that the specified widget has lost its input focus.

Note that the Text, TextField, and List widgets already call the **XmImUnsetFocus** internally. Therefore, further calls to the **XmImUnsetFocus** function for those widgets are unnecessary.

*widget*

Specifies the ID of the widget registered with the input manager

## Related

**[xmimsetfocusvalues](https://linux.die.net/man/3/xmimsetfocusvalues)** (3) and **[xmimvasetfocusvalues](https://linux.die.net/man/3/xmimvasetfocusvalues)** (3).
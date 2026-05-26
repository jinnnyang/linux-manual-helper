---
title: xmimclosexim(3) - Linux man page
source: "https://linux.die.net/man/3/xmimclosexim"
---

# xmimclosexim(3) - Linux man page

## Name

**XmImCloseXIM** - An input manager function that releases the input method associated with a specified widget

## Synopsis

```
#include <Xm/XmIm.h>
 void XmImCloseXIM (
 Widget widget );
```

## Description

**XmImCloseXIM** closes all input contexts associated with the Input Method (IM) of *widget* . *widget* is used to identify the Display that specifies the Input Method opened for the widget. Upon closure, all widgets registered with the input contexts are unregistered. Also, the Input Method specified by Display is closed.

*widget*

Specifies the ID of a widget whose reference Input Method is to be closed.

## Related

**[xmimgetxim](https://linux.die.net/man/3/xmimgetxim)** (3) and **[xmimregister](https://linux.die.net/man/3/xmimregister)** (3).
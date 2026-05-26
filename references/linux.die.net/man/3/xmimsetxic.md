---
title: xmimsetxic(3) - Linux man page
source: "https://linux.die.net/man/3/xmimsetxic"
---

# xmimsetxic(3) - Linux man page

## Name

**XmImSetXIC** - An input manager function that registers an existing XIC with a widget

## Synopsis

```
#include <Xm/XmIm.h>
 XIC XmImSetXIC (
 Widget widget ,
 XIC xic );
```

## Description

**XmImSetXIC** registers the specified X Input Context (XIC) with *widget* . Any existing XIC registered for *widget* is unregistered. The new XIC registered for *widget* is returned.

If *xic* was not created by **XmImGetXIC** or **XmImRegister** , it will not be subject to closing activities when it has no widgets registered with it.

*widget*

Specifies the ID of a widget for which a new Input Context is to be registered.

*xic*

Specifies the Input Context to be registered with the widget. If *xic* is NULL, the function returns the current **XIC** used by *widget* .

## Return

Returns the new XIC registered for *widget* . The application is responsible for freeing the returned XIC. To free the XIC, call **XmImFreeXIC** .

## Related

**[xmimgetxic](https://linux.die.net/man/3/xmimgetxic)** (3) and **[xmimfreexic](https://linux.die.net/man/3/xmimfreexic)** (3).
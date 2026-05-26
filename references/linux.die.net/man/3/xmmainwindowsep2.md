---
title: xmmainwindowsep2(3) - Linux man page
source: "https://linux.die.net/man/3/xmmainwindowsep2"
---

# xmmainwindowsep2(3) - Linux man page

## Name

**XmMainWindowSep2** - A MainWindow function that returns the widget ID of the second Separator widget

## Synopsis

```
#include <Xm/MainW.h>
 Widget XmMainWindowSep2 (
 Widget widget );
```

## Description

**XmMainWindowSep2** returns the widget ID of the second Separator in the MainWindow. The second Separator is located between the Command widget and the ScrolledWindow. This Separator is visible only when **XmNshowSeparator** is True.

**NOTE: XmMainWindowSep2** is obsolete and exists for compatibility with previous releases. Use **XtNameToWidget** instead. Pass a MainWindow variable as the first argument to **XtNameToWidget** and pass **Separator2** as the second argument.

*widget*

Specifies the MainWindow widget ID
For a complete definition of MainWindow and its associated resources, see **[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3).

## Return

Returns the widget ID of the second Separator.

## Related

**[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3).
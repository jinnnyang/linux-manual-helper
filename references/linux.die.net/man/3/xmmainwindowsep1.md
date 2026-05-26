---
title: xmmainwindowsep1(3) - Linux man page
source: "https://linux.die.net/man/3/xmmainwindowsep1"
---

# xmmainwindowsep1(3) - Linux man page

## Name

**XmMainWindowSep1** - A MainWindow function that returns the widget ID of the first Separator

## Synopsis

```
#include <Xm/MainW.h>
 Widget XmMainWindowSep1 (
 Widget widget );
```

## Description

**XmMainWindowSep1** returns the widget ID of the first Separator in the MainWindow. The first Separator is located between the MenuBar and the Command widget. This Separator is visible only when **XmNshowSeparator** is True.

**NOTE: XmMainWindowSep1** is obsolete and exists for compatibility with previous releases. Use **XtNameToWidget** instead. Pass a MainWindow variable as the first argument to **XtNameToWidget** and pass **Separator1** as the second argument.

*widget*

Specifies the MainWindow widget ID
For a complete definition of MainWindow and its associated resources, see **[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3).

## Return

Returns the widget ID of the first Separator.

## Related

**[xmmainwindow](https://linux.die.net/man/3/xmmainwindow)** (3).
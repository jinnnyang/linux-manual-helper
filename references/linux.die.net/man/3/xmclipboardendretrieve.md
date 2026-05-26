---
title: xmclipboardendretrieve(3) - Linux man page
source: "https://linux.die.net/man/3/xmclipboardendretrieve"
---

# xmclipboardendretrieve(3) - Linux man page

## Name

**XmClipboardEndRetrieve** - A clipboard function that completes retrieval of data from the clipboard

## Synopsis

```
#include <Xm/CutPaste.h>
int XmClipboardEndRetrieve ( display, window )
        Display  * display ;
        Window   window ;
( void )
```

## Description

**XmClipboardEndRetrieve** suspends copying data incrementally from the clipboard. It tells the clipboard routines that the application is through copying an item from the clipboard. Until this function is called, data items can be retrieved incrementally from the clipboard with **XmClipboardRetrieve** . The act of copying data is started with the **XmClipboardStartRetrieve** function.

*display*

Specifies a pointer to the **Display** structure that was returned in a previous call to **XOpenDisplay** or **XtDisplay** .

*window*

Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained with **XtWindow** . The same application instance should pass the same window ID to each of the clipboard functions that it calls.

## Return

**XmClipboardSuccess**

: The function was successful.

**XmClipboardLocked**
: The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.

## Related

**[xmclipboardretrieve](https://linux.die.net/man/3/xmclipboardretrieve)** (3), **[xmclipboardstartcopy](https://linux.die.net/man/3/xmclipboardstartcopy)** (3), and **[xmclipboardstartretrieve](https://linux.die.net/man/3/xmclipboardstartretrieve)** (3).

## Referenced By

**[xmclipboardlock](https://linux.die.net/man/3/xmclipboardlock)** (3), **[xmclipboardunlock](https://linux.die.net/man/3/xmclipboardunlock)** (3)
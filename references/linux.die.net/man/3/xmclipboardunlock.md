---
title: xmclipboardunlock(3) - Linux man page
source: "https://linux.die.net/man/3/xmclipboardunlock"
---

# xmclipboardunlock(3) - Linux man page

## Name

**XmClipboardUnlock** - A clipboard function that unlocks the clipboard

## Synopsis

```
#include <Xm/CutPaste.h>
int XmClipboardUnlock ( display, window, remove_all_locks )
        Display  * display ;
        Window   window ;
        Boolean  remove_all_locks ;
( void )
```

## Description

**XmClipboardUnlock** unlocks the clipboard, enabling it to be accessed by other applications.

If multiple calls to **XmClipboardLock** have occurred, the same number of calls to **XmClipboardUnlock** is necessary to unlock the clipboard, unless *remove_all_locks* is set to True.

*display*

Specifies a pointer to the **Display** structure that was returned in a previous call to **XOpenDisplay** or **XtDisplay** .

*window*

Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through **XtWindow** . The same application instance should pass the same window ID to each of the clipboard functions that it calls.
*remove_all_locks*
: When True, indicates that all nested locks should be removed. When False, indicates that only one level of lock should be removed.

## Return

**XmClipboardSuccess**

: The function was successful.

**XmClipboardFail**
: The function failed because the clipboard was not locked or was locked by another application.

## Related

**[xmclipboardcancelcopy](https://linux.die.net/man/3/xmclipboardcancelcopy)** (3), **[xmclipboardcopy](https://linux.die.net/man/3/xmclipboardcopy)** (3), **[xmclipboardendcopy](https://linux.die.net/man/3/xmclipboardendcopy)** (3), **[xmclipboardendretrieve](https://linux.die.net/man/3/xmclipboardendretrieve)** (3), **[xmclipboardinquirecount](https://linux.die.net/man/3/xmclipboardinquirecount)** (3), **[xmclipboardinquireformat](https://linux.die.net/man/3/xmclipboardinquireformat)** (3), **[xmclipboardinquirelength](https://linux.die.net/man/3/xmclipboardinquirelength)** (3), **[xmclipboardinquirependingitems](https://linux.die.net/man/3/xmclipboardinquirependingitems)** (3), **[xmclipboardlock](https://linux.die.net/man/3/xmclipboardlock)** (3), **[xmclipboardregisterformat](https://linux.die.net/man/3/xmclipboardregisterformat)** (3), **[xmclipboardretrieve](https://linux.die.net/man/3/xmclipboardretrieve)** (3), **[xmclipboardstartcopy](https://linux.die.net/man/3/xmclipboardstartcopy)** (3), **[xmclipboardstartretrieve](https://linux.die.net/man/3/xmclipboardstartretrieve)** (3), **[xmclipboardundocopy](https://linux.die.net/man/3/xmclipboardundocopy)** (3), and **[xmclipboardwithdrawformat](https://linux.die.net/man/3/xmclipboardwithdrawformat)** (3).

## Referenced By

**[xmclipboardcopybyname](https://linux.die.net/man/3/xmclipboardcopybyname)** (3)
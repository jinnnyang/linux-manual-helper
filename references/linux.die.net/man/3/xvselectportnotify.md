---
title: xvselectportnotify(3) - Linux man page
source: "https://linux.die.net/man/3/xvselectportnotify"
---

# xvselectportnotify(3) - Linux man page

## Name

XvSelectPortNotify - enable or disable XvPortNotify events

## Synopsis

**#include <X11/extensions/Xvlib.h>**

```
int XvSelectPortNotify(Display *dpy, XvPortID port, Bool onoff);
```

## Arguments

*dpy*
: Specifies the connection to the X server.

*port*
: Specifies the port for which PortNotify events are to be generated when its attributes are changed using ***[xvsetportattribute](https://linux.die.net/man/3/xvsetportattribute)** (3)*

*onoff*
: Specifies whether notification is to be enabled or disabled.

## Description

***XvSelectPortNotify** (3)* enables or disables PortNotify event delivery to the requesting client. ***[xvportnotify](https://linux.die.net/man/3/xvportnotify)** (3)* events are generated when port attributes are changed using ***[xvsetportattribute](https://linux.die.net/man/3/xvsetportattribute)** (3)* .

## Return Values

[Success]
: Returned if ***XvSelectPortNotify** (3)* completed successfully.

[XvBadExtension]
: Returned if the Xv extension is unavailable.

[XvBadAlloc]
: Returned if ***XvSelectPortNotify** (3)* failed to allocate memory to process the request.

## Diagnostics

[XvBadPort]
: Generated if the requested port does not exist.

## See Also

***XvSetPortNotify** (3)* , ***[xvsetportattribute](https://linux.die.net/man/3/xvsetportattribute)** (3)* , ***[xvportnotify](https://linux.die.net/man/3/xvportnotify)** (3)*

## Referenced By

**[xv](https://linux.die.net/man/3/xv)** (3)
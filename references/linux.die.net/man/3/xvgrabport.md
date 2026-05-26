---
title: xvgrabport(3) - Linux man page
source: "https://linux.die.net/man/3/xvgrabport"
---

# xvgrabport(3) - Linux man page

## Name

XvGrabPort - lock port for exclusive use by client

## Synopsis

**#include <X11/extensions/Xvlib.h>**

```
int XvGrabPort(Display *dpy, XvPortID port, Time time);
```

## Arguments

*dpy*
: Specifies the connection to the X server.

*port*
: Defines the port to be grabbed.

*time*
: Specifies the request timestamp.

## Description

***XvGrabPort** (3)* grabs a port. Once a client grabs a port, only that client can make video requests to that port.

If the time is before the current port time, the XvGrabPort request is ignored and XvInvalidTime is returned. If the port is already grabbed by another client, XvAlreadyGrabbed is returned. Otherwise it returns a status of *Success* . The port time is updated when the following requests are processed: ***XvGrabPort** (3)* , ***[xvungrabport](https://linux.die.net/man/3/xvungrabport)** (3)* , ***[xvputvideo](https://linux.die.net/man/3/xvputvideo)** (3)* , ***[xvputstill](https://linux.die.net/man/3/xvputstill)** (3)* , ***[xvgetvideo](https://linux.die.net/man/3/xvgetvideo)** (3)* , ***[xvgetstill](https://linux.die.net/man/3/xvgetstill)** (3)* .

If the port is actively processing video for another client, the video is preempted, and an XvVideoNotify event with detail XvPreempted is generated for its drawable.

## Return Values

[Success]
: Returned if ***XvGrabPort** (3)* completed successfully.

[XvInvalidTime]
: Returned if requested time is older than the current port time.

[XvAlreadyGrabbed]
: Returned if the port is already grabbed by another client.

[XvBadExtension]
: Returned if the Xv extension is unavailable.

[XvBadAlloc]
: Returned if ***XvGrabPort** (3)* failed to allocate memory to process the request.

## Diagnostics

[XvBadPort]
: Generated if the requested port does not exist.

## See Also

***[xvungrabport](https://linux.die.net/man/3/xvungrabport)** (3)* , ***[xvvideonotify](https://linux.die.net/man/3/xvvideonotify)** (3)*

## Referenced By

**[xv](https://linux.die.net/man/3/xv)** (3)
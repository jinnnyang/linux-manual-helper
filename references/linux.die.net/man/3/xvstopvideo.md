---
title: "xvstopvideo(3): stop active video - Linux man page"
source: "https://linux.die.net/man/3/xvstopvideo"
---

# xvstopvideo(3) - Linux man page

## Name

XvStopVideo - stop active video

## Synopsis

**#include <X11/extensions/Xvlib.h>**

```
int XvStopVideo(Display *dpy, XvPortID port, Drawable draw);
```

## Arguments

*dpy*
: Specifies the connection to the X server.

*port*
: Specifies the port for which video is to be stopped.

*draw*
: Specifies the drawable associated with the named port.

## Description

***XvStopVideo** (3)* stops active video for the specified port and drawable. If the port is not processing video, or if it is processing video in a different drawable, the request is ignored. When video is stopped a ***[xvvideonotify](https://linux.die.net/man/3/xvvideonotify)** (3)* event with detail XvStopped is generated for the associated drawable.

## Return Values

[Success]
: Returned if ***XvStopVideo** (3)* completed successfully.

[XvBadExtension]
: Returned if the Xv extension is unavailable.

[XvBadAlloc]
: Returned if ***XvStopVideo** (3)* failed to allocate memory to process the request.

## Diagnostics

[XvBadPort]
: Generated if the requested port does not exist.

[BadDrawable]
: Generated if the requested drawable does not exist.

## See Also

***[xvgetvideo](https://linux.die.net/man/3/xvgetvideo)** (3)* , ***[xvputvideo](https://linux.die.net/man/3/xvputvideo)** (3)* , ***[xvvideonotify](https://linux.die.net/man/3/xvvideonotify)** (3)*

## Referenced By

**[xv](https://linux.die.net/man/3/xv)** (3)
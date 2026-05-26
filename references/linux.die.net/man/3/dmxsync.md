---
title: dmxsync(3) - Linux man page
source: "https://linux.die.net/man/3/dmxsync"
---

# dmxsync(3) - Linux man page

## Name

DMXSync - flush protocol requests between Xdmx and back-end X servers

## Synopsis

**#include <X11/extensions/dmxext.h>**

```
Bool DMXSync(Display *dpy);
```

## Description

**DMXSync()** flushes all pending protocol requests between the ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* server and each back-end X server. It is used by clients that talk directly to back-end X servers to ensure that all pending ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* requests have reached all back-end servers and have been processed by those servers.

## Return Value

**DMXSync()** returns **True** unless there is a protocol error.

## See Also

***[dmx](https://linux.die.net/man/3/dmx)** (3)* , ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)*

## Referenced By

**[dmxgetwindowattributes](https://linux.die.net/man/3/dmxgetwindowattributes)** (3)
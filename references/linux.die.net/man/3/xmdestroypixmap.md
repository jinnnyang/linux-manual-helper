---
title: xmdestroypixmap(3) - Linux man page
source: "https://linux.die.net/man/3/xmdestroypixmap"
---

# xmdestroypixmap(3) - Linux man page

## Name

**XmDestroyPixmap** - A pixmap caching function that removes a pixmap from the pixmap cache

## Synopsis

```
#include <Xm/Xm.h>
 Boolean XmDestroyPixmap (
 Screen * screen ,
 Pixmap pixmap );
```

## Description

**XmDestroyPixmap** removes pixmaps that are no longer used. Pixmaps are completely freed only when there is no further reference to them.

*screen*

Specifies the display screen for which the pixmap was requested

*pixmap*

Specifies the pixmap to be destroyed

## Return

Returns True when successful; returns False if there is no matching screen and pixmap in the pixmap cache.

## Related

**[xminstallimage](https://linux.die.net/man/3/xminstallimage)** (3), **[xmuninstallimage](https://linux.die.net/man/3/xmuninstallimage)** (3), and **[xmgetpixmap](https://linux.die.net/man/3/xmgetpixmap)** (3).

## Referenced By

**[xmgetpixmapbydepth](https://linux.die.net/man/3/xmgetpixmapbydepth)** (3)
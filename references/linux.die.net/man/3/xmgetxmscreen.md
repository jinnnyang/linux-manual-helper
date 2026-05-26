---
title: xmgetxmscreen(3) - Linux man page
source: "https://linux.die.net/man/3/xmgetxmscreen"
---

# xmgetxmscreen(3) - Linux man page

## Name

**XmGetXmScreen** - A Screen function that returns the XmScreen object ID for a specified screen

## Synopsis

```
#include <Xm/Screen.h>
 Widget XmGetXmScreen (
 Screen *screen );
```

## Description

**XmGetXmScreen** returns the **XmScreen** object ID associated with a screen. The application can access and manipulate Screen resources with **XtGetValues** and **XtSetValues** .

*screen*

Specifies the screen for which the **XmScreen** ID is to be returned
For a complete definition of Screen and its associated resources, see **[xmscreen](https://linux.die.net/man/3/xmscreen)** (3).

## Return

Returns the **XmScreen** object ID.

## Related

**[xmscreen](https://linux.die.net/man/3/xmscreen)** (3).
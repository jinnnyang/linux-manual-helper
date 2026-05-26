---
title: xkballockeyboard(3) - Linux man page
source: "https://linux.die.net/man/3/xkballockeyboard"
---

# xkballockeyboard(3) - Linux man page

## Name

XkbAllocKeyboard - Creates a keyboard description from scratch

## Synopsis

**XkbDescRec XkbAllocKeyboard (void);**

## Description

Applications seldom need to directly allocate a keyboard description; calling *XkbGetKeyboard* usually suffices. In the event you need to create a keyboard description from scratch, however, use *XkbAllocKeyboard* rather than directly calling *malloc.*

If *XkbAllocKeyboard* fails to allocate the keyboard description, it returns NULL. Otherwise, it returns a pointer to an empty keyboard description structure. The *device_spec* field will have been initialized to XkbUseCoreKbd. You may then either fill in the structure components or use Xkb functions to obtain values for the structure components from a keyboard device.

## See Also

**malloc** (3F), **XkbUseCoreKbd** (3), **[xkbgetkeyboard](https://linux.die.net/man/3/xkbgetkeyboard)** (3)

## Referenced By

**[xkballocgeometry](https://linux.die.net/man/3/xkballocgeometry)** (3)
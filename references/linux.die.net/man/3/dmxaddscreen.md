---
title: "dmxaddscreen(3): attach new back-end screen - Linux man page"
source: "https://linux.die.net/man/3/dmxaddscreen"
---

# dmxaddscreen(3) - Linux man page

## Name

DMXAddScreen - attach a new back-end screen

## Synopsis

**#include <X11/extensions/dmxext.h>**

```
Bool DMXAddScreen(Display *dpy,                  const char *displayName,
                 unsigned int mask,                  DMXScreenAttributes
*attr,                  int *screen);
```

## Description

**DMXAddScreen()** attaches a back-end screen to the ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* server, in place of the previously detached back-end server specified by *screen* .

*displayName* is the name of the new back-end display, *mask* specifies the field in *attr* that are active, and *screen* returns the new ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* screen number for the attached screen.

The information stored in *mask* " and " attr is identical to that used by the ***[dmxchangescreensattributes](https://linux.die.net/man/3/dmxchangescreensattributes)** (3)* and ***[dmxgetscreenattributes](https://linux.die.net/man/3/dmxgetscreenattributes)** (3)* functions.

## Return Value

**DMXAddScreen()** will return **True** if the screen was successfully attached, and **False** otherwise. **False** will be returned if the *-addremovescreens* command line option was not specified on the ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)* command line, the input value of *screen* is out of range, *screen* is not currently detached, *displayName* cannot be opened, has unexpected visuals, or has characteristics that do not match the previously detached screen.

**DMXAddScreen()** can generate **BadLength** , **BadAlloc** , and **BadValue** errors.

## Notes

Attributes that are not specified will default to 0. This may lead to unintended results.

Unlike other functions in the ***[dmx](https://linux.die.net/man/3/dmx)** (3)* API, this function uses *screen* for both input and output.

## See Also

***[dmxremovescreen](https://linux.die.net/man/3/dmxremovescreen)** (3)* , ***[dmxchangescreensattributes](https://linux.die.net/man/3/dmxchangescreensattributes)** (3)* , ***[dmxgetscreenattributes](https://linux.die.net/man/3/dmxgetscreenattributes)** (3)* , ***[dmx](https://linux.die.net/man/3/dmx)** (3)* , ***[xdmx](https://linux.die.net/man/1/xdmx)** (1)*
---
title: xkbgetkeyboard(3) - Linux man page
source: "https://linux.die.net/man/3/xkbgetkeyboard"
---

# xkbgetkeyboard(3) - Linux man page

## Name

XkbGetKeyboard - Retrieves one or more components of a keyboard device description

## Synopsis

**XkbDescPtr XkbGetKeyboard (Display *** *display* **, unsigned int** *which* **, unsigned int** *device_spec* **);**

## Arguments

*display*

: connection to the X server

*device_spec*
: device ID, or XkbUseCoreKbd

*bits_to_change*
: determines events to be selected / deselected

*values_for_bits*
: 1=>select, 0->deselect; for events in bits_to_change

## Description

*XkbGetKeyboard* allocates and returns a pointer to a keyboard description. It queries the server for those components specified in the *which* parameter for device *device_spec* and copies the results to the XkbDescRec it allocated. The remaining fields in the keyboard description are set to NULL. The valid masks for *which* are those listed in Table 1.

: 
  *XkbGetKeyboard* is used to read the current description for one or more components of a keyboard device. It calls *XkbGetKeyboardByName* as follows:
  
  *XkbGetKeyboardByName(dpy, device_spec,* NULL, *which, which,* False).
  
  ## Diagnostics
  
  BadAlloc
  
  Unable to allocate storage

## Referenced By

**[xkballocgeometry](https://linux.die.net/man/3/xkballocgeometry)** (3), **[xkballockeyboard](https://linux.die.net/man/3/xkballockeyboard)** (3), **[xkbgetgeometry](https://linux.die.net/man/3/xkbgetgeometry)** (3), **[xkbgetmap](https://linux.die.net/man/3/xkbgetmap)** (3)
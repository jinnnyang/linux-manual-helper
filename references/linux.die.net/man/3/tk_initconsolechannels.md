---
title: tk_initconsolechannels(3) - Linux man page
source: "https://linux.die.net/man/3/tk_initconsolechannels"
---

# tk_initconsolechannels(3) - Linux man page

## Name

Tk_InitConsoleChannels - Install the console channels as standard channels

## Synopsis

```
#include <tk.h>

Tk_InitConsoleChannels ( interp )
```

## Arguments

Tcl_Interp **interp* (in)

Interpreter in which the console channels are created.

_________________________________________________________________

## Description

**Tk_InitConsoleChannels** is invoked to create a set of console channels and install them as the standard channels. All I/O on these channels will be discarded until **Tk_CreateConsoleWindow** is called to attach the console to a text widget.

This function is for use by shell applications based on Tk, like **wish** , on platforms which have no standard channels in graphical mode, like Win32.

The *interp* argument is the interpreter in which to create and install the console channels.

**NOTE:** If this function is used it has to be called before the first call to **Tcl_RegisterChannel** , directly, or indirectly through other channel functions. Because otherwise the standard channels will be already initialized to the system defaults, which will be nonsensical for the case **Tk_InitConsoleChannels** is for.

## See Also

**console** (n)

## Keywords

standard channels, console

## Referenced By

**[stdchannels](https://linux.die.net/man/3/stdchannels)** (3), **[tcl_standardchannels](https://linux.die.net/man/3/tcl_standardchannels)** (3)
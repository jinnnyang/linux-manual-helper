---
title: set_window_title(3) - Linux man page
source: "https://linux.die.net/man/3/set_window_title"
---

# set_window_title(3) - Linux man page

## Name

set_window_title - Sets the window title of the Allegro program.

## Synopsis

**#include <allegro.h>**

**void set_window_title(const char *name);**

## Description

On platforms that are capable of it, this routine alters the window title for your Allegro program. Note that Allegro cannot set the window title when running in a DOS box under Windows. Example:

```
set_window_title("Allegro rules!");
```

## See Also

***[set_close_button_callback](https://linux.die.net/man/3/set_close_button_callback)** (3)* , ***[set_uformat](https://linux.die.net/man/3/set_uformat)** (3)* , ***[exunicod](https://linux.die.net/man/3/exunicod)** (3)*

## Referenced By

**[xwin_set_window_name](https://linux.die.net/man/3/xwin_set_window_name)** (3)
---
title: load_datafile(3) - Linux man page
source: "https://linux.die.net/man/3/load_datafile"
---

# load_datafile(3) - Linux man page

## Name

load_datafile - Loads a datafile into memory. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**DATAFILE *load_datafile(const char *filename);**

## Description

Loads a datafile into memory in one go. If the datafile has been encrypted, you must first call packfile_password() to set the appropriate key. If the datafile contains truecolor graphics, you must set the video mode or call set_color_conversion() before loading it. Example:

```
/* Load the resources for our game. */
DATAFILE *dat = load_datafile("game.dat");
if (!dat)
   abort_on_error("Couldn't load sound resources!");
/* Use resources. */
...
/* Destroy them when we don't need them any more. */
unload_datafile(dat);
```

## Return Value

Returns a pointer to the DATAFILE, or NULL on error. Remember to free this DATAFILE later to avoid memory leaks.

## See Also

***[load_datafile_callback](https://linux.die.net/man/3/load_datafile_callback)** (3)* , ***[unload_datafile](https://linux.die.net/man/3/unload_datafile)** (3)* , ***[load_datafile_object](https://linux.die.net/man/3/load_datafile_object)** (3)* , ***[set_color_conversion](https://linux.die.net/man/3/set_color_conversion)** (3)* , ***[fixup_datafile](https://linux.die.net/man/3/fixup_datafile)** (3)* , ***[packfile_password](https://linux.die.net/man/3/packfile_password)** (3)* , ***[find_datafile_object](https://linux.die.net/man/3/find_datafile_object)** (3)* , ***[register_datafile_object](https://linux.die.net/man/3/register_datafile_object)** (3)* , ***[excustom](https://linux.die.net/man/3/excustom)** (3)* , ***[exdata](https://linux.die.net/man/3/exdata)** (3)* , ***[exexedat](https://linux.die.net/man/3/exexedat)** (3)* , ***[exgui](https://linux.die.net/man/3/exgui)** (3)* , ***[exsprite](https://linux.die.net/man/3/exsprite)** (3)* , ***[exunicod](https://linux.die.net/man/3/exunicod)** (3)*

## Referenced By

**[datafile](https://linux.die.net/man/3/datafile)** (3)
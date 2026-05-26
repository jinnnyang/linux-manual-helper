---
title: open_memory_fli(3) - Linux man page
source: "https://linux.die.net/man/3/open_memory_fli"
---

# open_memory_fli(3) - Linux man page

## Name

open_fli, open_memory_fli - Makes a FLI file open and ready for playing. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int open_fli(const char *filename);**

**int open_memory_fli(const void *fli_data);**

## Description

Open FLI files ready for playing, reading the data from disk or memory respectively. Information about the current FLI is held in the global variables fli_bitmap and fli_palette, which you can use if this function succeeds. However, you can only have one animation open at a time. Example:

```
if (open_fli("intro.fli") == FLI_ERROR)
   abort_on_error("Error playing intro");
```

## Return Value

Returns FLI_OK on success, FLI_ERROR if something went wrong, like trying to open another FLI file without closing the previous one.

## See Also

***[close_fli](https://linux.die.net/man/3/close_fli)** (3)* , ***[next_fli_frame](https://linux.die.net/man/3/next_fli_frame)** (3)* , ***[fli_bitmap](https://linux.die.net/man/3/fli_bitmap)** (3)* , ***[fli_palette](https://linux.die.net/man/3/fli_palette)** (3)*
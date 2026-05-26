---
title: fli_timer(3) - Linux man page
source: "https://linux.die.net/man/3/fli_timer"
---

# fli_timer(3) - Linux man page

## Name

fli_timer - Global variable for timing FLI playback. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern volatile int fli_timer;**

## Description

Global variable for timing FLI playback. When you open an FLI file, a timer interrupt is installed which increments this variable every time a new frame should be displayed. Calling next_fli_frame() decrements it, so you can test it and know that it is time to display a new frame if it is greater than zero. Example:

```
while ( next_fli_frame (0) == FLI_OK) {
   /* Do stuff, like play audio stream
      or check keys to skip animation. */
   /* Rest some time until next frame... */
   while (fli_timer <= 0)
       rest (0);
}
```

## See Also

***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[next_fli_frame](https://linux.die.net/man/3/next_fli_frame)** (3)*
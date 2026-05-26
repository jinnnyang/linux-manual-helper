---
title: request_scroll(3) - Linux man page
source: "https://linux.die.net/man/3/request_scroll"
---

# request_scroll(3) - Linux man page

## Name

request_scroll - Queues a hardware scroll request with triple buffering. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int request_scroll(int x, int y);**

## Description

This function is used for triple buffering. It requests a hardware scroll to the specified position, but returns immediately rather than waiting for a retrace. The scroll will then take place during the next vertical retrace, but you can carry on running other code in the meantime and use the poll_scroll() routine to detect when the flip has actually taken place.

Triple buffering is only possible with certain drivers: you can look at the GFX_CAN_TRIPLE_BUFFER bit in the gfx_capabilities flag to see if it will work with the current driver.

## Return Value

This function returns zero on success, non-zero otherwise.

## See Also

***[poll_scroll](https://linux.die.net/man/3/poll_scroll)** (3)* , ***[request_video_bitmap](https://linux.die.net/man/3/request_video_bitmap)** (3)* , ***[gfx_capabilities](https://linux.die.net/man/3/gfx_capabilities)** (3)* , ***[scroll_screen](https://linux.die.net/man/3/scroll_screen)** (3)*

## Referenced By

**[enable_triple_buffer](https://linux.die.net/man/3/enable_triple_buffer)** (3)
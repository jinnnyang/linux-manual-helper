---
title: poll_scroll(3) - Linux man page
source: "https://linux.die.net/man/3/poll_scroll"
---

# poll_scroll(3) - Linux man page

## Name

poll_scroll - Checks the status of a scroll request with triple buffering. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int poll_scroll();**

## Description

This function is used for triple buffering. It checks the status of a hardware scroll previously initiated by the request_scroll() routine.

## Return Value

Returns non-zero if it is still waiting to take place, and zero if the requested scroll has already happened.

## See Also

***[request_scroll](https://linux.die.net/man/3/request_scroll)** (3)* , ***[request_video_bitmap](https://linux.die.net/man/3/request_video_bitmap)** (3)* , ***[ex3buf](https://linux.die.net/man/3/ex3buf)** (3)* , ***[exupdate](https://linux.die.net/man/3/exupdate)** (3)*
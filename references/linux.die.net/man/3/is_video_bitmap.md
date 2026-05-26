---
title: is_video_bitmap(3) - Linux man page
source: "https://linux.die.net/man/3/is_video_bitmap"
---

# is_video_bitmap(3) - Linux man page

## Name

is_video_bitmap - Tells if a bitmap is a screen bitmap, video memory or sub bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int is_video_bitmap(BITMAP *bmp);**

## Description

Returns TRUE if bmp is the screen bitmap, a video memory bitmap, or a sub-bitmap of either.

## See Also

***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[create_video_bitmap](https://linux.die.net/man/3/create_video_bitmap)** (3)* , ***[create_sub_bitmap](https://linux.die.net/man/3/create_sub_bitmap)** (3)*
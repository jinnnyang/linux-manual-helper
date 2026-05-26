---
title: destroy_rle_sprite(3) - Linux man page
source: "https://linux.die.net/man/3/destroy_rle_sprite"
---

# destroy_rle_sprite(3) - Linux man page

## Name

destroy_rle_sprite - Destroys an RLE sprite. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void destroy_rle_sprite(RLE_SPRITE *sprite);**

## Description

Destroys an RLE sprite structure previously returned by get_rle_sprite(). If you pass a NULL pointer this function won't do anything. Use this once you are done with an RLE sprite to avoid memory leaks in your program.

## See Also

***[get_rle_sprite](https://linux.die.net/man/3/get_rle_sprite)** (3)*
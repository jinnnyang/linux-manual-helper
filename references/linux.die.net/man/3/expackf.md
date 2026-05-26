---
title: expackf(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/expackf"
---

# expackf(3) - Linux man page

## Name

expackf - Using custom PACKFILE vtables. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Example expackf**

## Description

This program demonstrates the use of the packfile functions, with some simple tests.

The first test uses the standard packfile functions to transfer a bitmap file into a block of memory, then reads the bitmap out of the block of memory, using a custom packfile vtable.

The second test reads in a bitmap with another custom packfile vtable, which uses libc's filestream functions.

The third test demonstrates seeking with a custom vtable.

The fourth test reads two bitmaps, and dumps them back into a single file, using a custom vtable again.

Tools

## See Also

***[assert](https://linux.die.net/man/3/assert)** (3)* , ***[bitmap](https://linux.die.net/man/3/bitmap)** (3)* , ***[end_of_main](https://linux.die.net/man/3/end_of_main)** (3)* , ***[packfile](https://linux.die.net/man/3/packfile)** (3)* , ***[packfile_vtable](https://linux.die.net/man/3/packfile_vtable)** (3)* , ***[screen_h](https://linux.die.net/man/3/screen_h)** (3)* , ***[screen_w](https://linux.die.net/man/3/screen_w)** (3)* , ***[alert](https://linux.die.net/man/3/alert)** (3)* , ***[allegro_error](https://linux.die.net/man/3/allegro_error)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)* , ***[allegro_message](https://linux.die.net/man/3/allegro_message)** (3)* , ***[blit](https://linux.die.net/man/3/blit)** (3)* , ***[clear_bitmap](https://linux.die.net/man/3/clear_bitmap)** (3)* , ***[destroy_bitmap](https://linux.die.net/man/3/destroy_bitmap)** (3)* , ***[file_size_ex](https://linux.die.net/man/3/file_size_ex)** (3)* , ***[font](https://linux.die.net/man/3/font)** (3)* , ***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[key](https://linux.die.net/man/3/key)** (3)* , ***[load_bmp_pf](https://linux.die.net/man/3/load_bmp_pf)** (3)* , ***[load_pcx](https://linux.die.net/man/3/load_pcx)** (3)* , ***[load_pcx_pf](https://linux.die.net/man/3/load_pcx_pf)** (3)* , ***[load_tga_pf](https://linux.die.net/man/3/load_tga_pf)** (3)* , ***[pack_fclose](https://linux.die.net/man/3/pack_fclose)** (3)* , ***[pack_fopen](https://linux.die.net/man/3/pack_fopen)** (3)* , ***[pack_fopen_vtable](https://linux.die.net/man/3/pack_fopen_vtable)** (3)* , ***[pack_fread](https://linux.die.net/man/3/pack_fread)** (3)* , ***[pack_fseek](https://linux.die.net/man/3/pack_fseek)** (3)* , ***[readkey](https://linux.die.net/man/3/readkey)** (3)* , ***[save_bmp_pf](https://linux.die.net/man/3/save_bmp_pf)** (3)* , ***[save_tga_pf](https://linux.die.net/man/3/save_tga_pf)** (3)* , ***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[text_height](https://linux.die.net/man/3/text_height)** (3)* , ***[textprintf_centre_ex](https://linux.die.net/man/3/textprintf_centre_ex)** (3)* , ***[textprintf_ex](https://linux.die.net/man/3/textprintf_ex)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGXyMiWqvRPtpP5k3AGRR_k&pixel=true) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRtDkdoOmkS6ARuCAhwToMNLD3ZRS1L1NfsglBc8_ED-wZdgQBJ_YUfcdg9c5wSaal6T3lNhQTryJRVPTDucTHE4Eq03Q)
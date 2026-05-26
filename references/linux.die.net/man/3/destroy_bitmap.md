---
title: destroy_bitmap(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/destroy_bitmap"
---

# destroy_bitmap(3) - Linux man page

## Name

destroy_bitmap - Destroys any type of created bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void destroy_bitmap(BITMAP *bitmap);**

## Description

Destroys a memory bitmap, sub-bitmap, video memory bitmap, or system bitmap when you are finished with it. If you pass a NULL pointer this function won't do anything. See above for the restrictions as to when you are allowed to destroy the various types of bitmaps.

The bitmap must not have a mouse cursor shown on it at the time it is destroyed.

## See Also

***[create_bitmap](https://linux.die.net/man/3/create_bitmap)** (3)* , ***[load_bitmap](https://linux.die.net/man/3/load_bitmap)** (3)* , ***[show_mouse](https://linux.die.net/man/3/show_mouse)** (3)*

## Referenced By

**[allegro_exit](https://linux.die.net/man/3/allegro_exit)** (3), **[create_bitmap_ex](https://linux.die.net/man/3/create_bitmap_ex)** (3), **[create_sub_bitmap](https://linux.die.net/man/3/create_sub_bitmap)** (3), **[create_system_bitmap](https://linux.die.net/man/3/create_system_bitmap)** (3), **[create_video_bitmap](https://linux.die.net/man/3/create_video_bitmap)** (3), **[ex12bit](https://linux.die.net/man/3/ex12bit)** (3), **[ex3buf](https://linux.die.net/man/3/ex3buf)** (3), **[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[exaccel](https://linux.die.net/man/3/exaccel)** (3), **[exalpha](https://linux.die.net/man/3/exalpha)** (3), **[exbitmap](https://linux.die.net/man/3/exbitmap)** (3), **[exblend](https://linux.die.net/man/3/exblend)** (3), **[excamera](https://linux.die.net/man/3/excamera)** (3), **[excolmap](https://linux.die.net/man/3/excolmap)** (3), **[excustom](https://linux.die.net/man/3/excustom)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exjoy](https://linux.die.net/man/3/exjoy)** (3), **[exlights](https://linux.die.net/man/3/exlights)** (3), **[exmem](https://linux.die.net/man/3/exmem)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[expackf](https://linux.die.net/man/3/expackf)** (3), **[expat](https://linux.die.net/man/3/expat)** (3), **[exquat](https://linux.die.net/man/3/exquat)** (3), **[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3), **[exscale](https://linux.die.net/man/3/exscale)** (3), **[exscn3d](https://linux.die.net/man/3/exscn3d)** (3), **[exscroll](https://linux.die.net/man/3/exscroll)** (3), **[exshade](https://linux.die.net/man/3/exshade)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[exstars](https://linux.die.net/man/3/exstars)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[extrans](https://linux.die.net/man/3/extrans)** (3), **[exupdate](https://linux.die.net/man/3/exupdate)** (3), **[exxfade](https://linux.die.net/man/3/exxfade)** (3), **[exzbuf](https://linux.die.net/man/3/exzbuf)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPDIMpyYy-1PwLM_it0SkaM&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRrnlYDy8wFYMhSyJRwL3A-gaSy3xX7eW2p8idcTlUZ98m-udAFoY-J6Nsg2ixlEAVhVRrejGlMuSoJW0ahB3bz577P1Q)
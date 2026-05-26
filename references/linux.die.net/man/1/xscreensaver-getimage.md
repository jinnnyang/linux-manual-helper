---
title: xscreensaver-getimage(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/xscreensaver-getimage"
---

# xscreensaver-getimage(1) - Linux man page

## Name

xscreensaver-getimage - put some randomly-selected image on the root window

## Synopsis

**xscreensaver-getimage** [-display *host:display.screen* ] [--verbose] window-id [pixmap-id]

## Description

The *xscreensaver-getimage* program is a helper program for the xscreensaver hacks that manipulate images. This is not a user-level command.

This program selects a random image, and puts it on the specified window or pixmap. This image might be a snapshot of the desktop; or a frame captured from the system's video input; or a randomly-selected image from disk.

If only a window ID is specified, the image will be painted there. If both a window ID and a pixmap ID are specified, then the image will be painted on the pixmap; and the window *may* be modified as a side-effect.

## Options

*xscreensaver-getimage* reads the *~/.xscreensaver* file for configuration information. It uses these settings:

**grabDesktopImages**
: Whether it is acceptable to grab snapshots of the desktop. The security paranoid might want to turn this off, to avoid letting people see (but not touch!) your desktop while the screen is locked.

**grabVideoFrames**
: Whether it is acceptable to grab frames of video from the system's video input. Grabbing of video is done by invoking the ***[xscreensaver-getimage-video](https://linux.die.net/man/1/xscreensaver-getimage-video)** (1)* program.

**chooseRandomImages**
: Whether it is acceptable to display random images found on disk. Selection and loading of images is done by invoking the ***[xscreensaver-getimage-file](https://linux.die.net/man/1/xscreensaver-getimage-file)** (1)* program.

**imageDirectory**
: When loading images from disk, this is the directory to search. The directory will be searched recursively, and all files in it are assumed to be images.

If none of the three options are set to True, then video colorbars will be displayed instead.

## Bugs

When grabbing desktop images, the *window* argument will be unmapped and have its contents modified, causing flicker. (This does not happen when loading image files or video frames.)

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1) **[xscreensaver-demo](https://linux.die.net/man/1/xscreensaver-demo)** (1) **[xscreensaver-getimage-file](https://linux.die.net/man/1/xscreensaver-getimage-file)** (1) **[xscreensaver-getimage-video](https://linux.die.net/man/1/xscreensaver-getimage-video)** (1)*

## Copyright

Copyright © 2001 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Jamie Zawinski <[jwz@jwz.org](mailto:jwz@jwz.org)>, 14-Apr-01

## Referenced By

**[antinspect](https://linux.die.net/man/1/antinspect)** (1), **[antinspect](https://linux.die.net/man/6/antinspect)** (6), **[antmaze](https://linux.die.net/man/6/antmaze)** (6), **[antspotlight](https://linux.die.net/man/1/antspotlight)** (1), **[antspotlight](https://linux.die.net/man/6/antspotlight)** (6), **[blitspin](https://linux.die.net/man/1/blitspin)** (1), **[blitspin](https://linux.die.net/man/6/blitspin)** (6), **[boxfit](https://linux.die.net/man/6/boxfit)** (6), **[bumps](https://linux.die.net/man/1/bumps)** (1), **[bumps](https://linux.die.net/man/6/bumps)** (6), **[carousel](https://linux.die.net/man/6/carousel)** (6), **[decayscreen](https://linux.die.net/man/1/decayscreen)** (1), **[decayscreen](https://linux.die.net/man/6/decayscreen)** (6), **[distort](https://linux.die.net/man/1/distort)** (1), **[distort](https://linux.die.net/man/6/distort)** (6), **[endgame](https://linux.die.net/man/1/endgame)** (1), **[endgame](https://linux.die.net/man/6/endgame)** (6), **[gflux](https://linux.die.net/man/1/gflux)** (1), **[gflux](https://linux.die.net/man/6/gflux)** (6), **[glslideshow](https://linux.die.net/man/1/glslideshow)** (1), **[glslideshow](https://linux.die.net/man/6/glslideshow)** (6), **[jigsaw](https://linux.die.net/man/1/jigsaw)** (1), **[jigsaw](https://linux.die.net/man/6/jigsaw)** (6), **[photopile](https://linux.die.net/man/6/photopile)** (6), **[providence](https://linux.die.net/man/1/providence)** (1), **[providence](https://linux.die.net/man/6/providence)** (6), **[queens](https://linux.die.net/man/1/queens)** (1), **[queens](https://linux.die.net/man/6/queens)** (6), **[rotzoomer](https://linux.die.net/man/1/rotzoomer)** (1), **[rotzoomer](https://linux.die.net/man/6/rotzoomer)** (6), **[slidescreen](https://linux.die.net/man/1/slidescreen)** (1), **[slidescreen](https://linux.die.net/man/6/slidescreen)** (6), **[slip](https://linux.die.net/man/1/slip)** (1), **[slip](https://linux.die.net/man/6/slip)** (6), **[spotlight](https://linux.die.net/man/1/spotlight)** (1), **[spotlight](https://linux.die.net/man/6/spotlight)** (6), **[webcollage](https://linux.die.net/man/6/webcollage)** (6), **[xanalogtv](https://linux.die.net/man/1/xanalogtv)** (1), **[xanalogtv](https://linux.die.net/man/6/xanalogtv)** (6), **[xteevee](https://linux.die.net/man/1/xteevee)** (1), **[zoom](https://linux.die.net/man/1/zoom)** (1), **[zoom](https://linux.die.net/man/6/zoom)** (6) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAbvrK2Ew7yaex7XOGkNpXw&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTTEPD8gBTjpuh6pb952Pzugy6sno3HM3Df4zPwdGhcaHiCf6njQq6mLpsQbQeiGWpUxb_0kMdyuXkPk6hSJCxRotpddQ)
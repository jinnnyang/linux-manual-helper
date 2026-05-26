---
title: "qix(1): bounce colored lines around window - Linux man pagetemutemu"
source: "https://linux.die.net/man/1/qix"
---

# qix(1) - Linux man page

## Name

qix - bounce colored lines around a window

## Synopsis

rwvf+!3=716624%9aihwc)!72029072'9efotm(&2006545?&>`dopb/%92&7&ptpf/%72bgipf+!3=215106%9aihwc)!725201`dopb/%temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEK2i8THGwGO9lCd_QGUyHls&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQf5hImUd7uQbP-kq_uxeXnI8LnzqpnVkymYWRX3yNjl-49IWMuc3wiQpGI7-gMIRCEXBDxa7zL5YgBHrmQgjTPxKcfmQ) **qix** [-display *host:display.screen* ] [-foreground *color* ] [-background *color* ] [-window] [-root] [-mono] [-install] [-visual *visual* ] [-segments *int* ] [-spread *pixels* ] [-size *pixels* ] [-count *int* ] [-color-shift *degrees* ] [-delay *usecs* ] [-random] [-linear] [-solid] [-hollow] [-xor] [-no-xor] [-transparent] [-non-transparent] [-additive] [-subtractive] [-poly *int* ] [-gravity] [-no-gravity]

## Description

The *qix* program bounces a series of line segments around its window. This is truly the swiss army chainsaw of qix programs. If you know of one with more display modes, I want to know about it.

## Options

*qix* accepts the following options:

**-window**
: Draw on a newly-created window. This is the default.

**-root**
: Draw on the root window.

**-mono**
: If on a color display, pretend we're on a monochrome display.

**-install**
: Install a private colormap for the window.

**-visual *visual***
: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-segments *integer***
: How many line segments should be drawn. Default 50.

**-spread *integer***
: How far apart the endpoints of one segment should be from the next. Default 8.

**-size *integer***
: The maximum distance one endpoint of a segment is allowed to be from the opposite end of that segment. Default 0, meaning unlimited.

**-count *integer***
: How many qixes to draw. Default 1.

**-color-shift *degrees***
: If on a color display, the color of the line segments will cycle through the spectrum. This specifies how far the hue of each segment should be from the next, in degrees on the HSV wheel. Default 3.

**-delay *microseconds***
: How much of a delay should be introduced between steps of the animation. Default 25000, or about 0.025 seconds.

**-random**
: The *qix* will wander around the screen semi-randomly. This is the default.

**-linear**
: The opposite of *-random* : the *qix* will travel in straight lines until it reaches a wall, and then it will bounce.

**-solid**
: If this is specified, then the area between the line segments will be filled in with the appropriate color, instead of the *qix* simply being composed of one-pixel-wide line segments. This option looks really good in color.

**-hollow**
: The opposite of *-solid* ; this is the default.

**-xor**
: If this is specified, then qix segments will be drawn and erased with xor, instead of being drawn in some color and erased in the background color. This implies *-mono* , in that only two colors can be used.

**-transparent**
: If this is specified, and *-count* is greater than 1, then each qix will be drawn in one color, and when they overlap, the colors will be mixed. This looks best in conjuction with *-solid* .

**-non-transparent**
: Turns off *-transparent* .

**-additive**
: If *-transparent* is specified, then this option means that the colors will be mixed using an additive color model, as if the qixes were projected light. This is the default.

**-subtractive**
: If *-transparent* is specified, then this option means that the colors will be mixed using a subtractive color model, as if the qixes were translucent filters.

**-poly *int***
: How many vertices each qix-line should have: the default is 2, meaning the traditional qix line shape. Three will yield triangles, and so on.

**-gravity**
**-no-gravity**
: Whether there should be downward attraction. For example, the options **-gravity -linear** will make everything move in nice smooth parabolas. Gravity is off by default.

## Environment

**DISPLAY**
: to get the default host and display number.

**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

***X** (1)* , ***[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)*

## Copyright

Copyright © 1992 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided "as is" without express or implied warranty.

## Author

Jamie Zawinski <[jwz@jwz.org](mailto:jwz@jwz.org)>, 13-aug-92.

Thanks to Ariel Scolnicov for the -poly and -gravity options.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEK2i8THGwGO9lCd_QGUyHls&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSWPcIxrZzsE6oy4Rl_id5vZ3kTys7Qi2cZfqEVKl0fct9C-bZwlOIKkvoDVf3s_0SJGu40dG3Mwd28mEIfG4hze_hwXg)
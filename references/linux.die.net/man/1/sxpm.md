---
title: sxpm(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/sxpm"
---

# sxpm(1) - Linux man page

## Name

sxpm - Show an XPM (X PixMap) file and/or convert XPM 1 or 2 files to XPM 3.

## Synopsis

**sxpm** [ **-d** displayname] [ **-g** geometry] [ **-hints** ] [ **-icon** filename] [ **-plaid |** filename | -] [ **-o** filename | **-o** -] [ **-pcmap** ] [ **-closecolors** ] [ **-nod** ] [ **-nom** ] [ **-mono | -grey4 | -grey | -color** ] [ **-sc** symbol color] [ **-sp** symbol pixel] [ **-cp** color pixel] [ **-rgb** filename] [ **-v** ]

## Description

The *sxpm* program can be used to view any XPM (version 1, 2, or 3) file and/or to convert a file from XPM1 or XPM2 to XPM version 3. If *sxpm* is run with any dummy option specified, the usage is displayed. If no geometry is specified, the show window will have the size of the read pixmap. Pressing the key Q in the window will quit the program.

## Options

**-d** *display*

: Specifies the display to connect to.

**-g** *geom*

Window geometry (default is pixmap's size).

**-hints**

Set ResizeInc for window.
**-icon** *filename*
: Set icon to pixmap created from the file *filename* .

**-plaid**

Show the plaid pixmap which is stored as data **.**
*filename*
: Read from the file *filename* and from standard input if *filename* is '-'. If no input is specified sxpm reads from standard input.

**-o** *filename*
: Write to the file *filename* (overwrite if it already exists) and to standard output if *filename* is '-'.

**-mono**

Use the colors specified for a monochrome visual.

**-grey4**

Use the colors specified for a 4 color greyscale visual.

**-grey**

Use the colors specified for a greyscale visual.

**-color**

Use the colors specified for a color visual.

**-pcmap**

Use a private colormap.
**-closecolors**
: Try to use "close colors" before reverting to other visuals.

**-nod**

Do not display the pixmap in a window. (Useful when using as converter)

**-nom**

Do not use the clipmask if there is any.
**-sc** *symbol colorname*
: Override default color to *symbol* to *colorname* .

**-sp** *symbol pixelvalue*
: Override default color to *symbol* to *pixelvalue* .

**-cp** *colorname pixelvalue*
: Override default color to *colorname* to *pixelvalue* .

**-rgb** *filename*
: Search color names in the file *filename* and write them out instead of the rgb values.

**-v**

Verbose - to print out extensions (stderr).

## Known Bugs

Some window managers may not accept a pixmap which is not a bitmap as icon because this does not respect ICCCM, many of the well known ones will accept it though.

## Author

Arnaud Le Hors ([lehors@sophia.inria.fr](mailto:lehors@sophia.inria.fr))  
Bull Research France  
Copyright © 1989-95 by Groupe Bull.

## Referenced By

**[tgif](https://linux.die.net/man/1/tgif)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESED7Xdk6dn3sV14xlJ-Tfc6c&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTFoUbHiGiYlCb4XDl7NGTfNY1rhiMG6GSUgb7M4XA4SKgWkSmtTWe23Q2JGrg6t93Y-7SFaZnmSfevs8tsUIAjgomQcw)
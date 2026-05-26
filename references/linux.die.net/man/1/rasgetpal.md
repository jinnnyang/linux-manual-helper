---
title: rasgetpal(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/rasgetpal"
---

# rasgetpal(1) - Linux man page

## Name

rasgetpal - extract the color palette of a rasterfile and write it to standard output

## Synopsis

**rasgetpal** [ **-Version** ] *srcfile* [ *dstfile* ]

## Description

Given *srcfile* and no *dstfile* , **rasgetpal** will extract the color palette from *srcfile* and print it in textual form to standard output. Given *srcfile* and *dstfile* , **rasgetpal** will extract the color palette from *srcfile* and save it in file *dstfile* . If the extension of *dstfile* is ".txt", the color palette is saved in textual form. If it is ".pal", the palette is saved in a binary HDF-compatible format.

Once you have a ".pal" color palette you can use it with NCSA's XImage or any other application that uses this format of color palette. A textual color palette can be edited using a standard text editor and then fed back to *ctrans* , *rasview* , or *rascat* in order to get a modified color palette. It's also useful when you simply want to know what's in your color palette. See "man ras_palette" for more information on these different formats.

## Options

**-help**

Print help information.
**-Version**
: Print the version number.

## Example

Let's suppose you have an X Window Dump rasterfile called *window.xwd* and you'd like to get a textual copy of the color palette.

```
% rasgetpal window.xwd window.txt
% vi window.txt /* edit the color table */
% rasview -pal window.txt window.xwd
```
You could also use the command below to get the same palette file:
```
% rasgetpal window.xwd >window.txt
```
Now suppose you'd like to get an HDF-compatible binary palette from "window.xwd":
```
% rasgetpal window.xwd new.pal
```

## Caveats

A color map can be extracted from indexed rasterfiles but not from direct-color rasterfiles.

## See Also

**rasview** (1NCARG), **rascat** (1NCARG), **rasls** (1NCARG), **rassplit** (1NCARG), **ras_formats** (5NCARG), **ras_palette** (5NCARG)

Hardcopy: NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research

The use of this Software is governed by a License Agreement.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP9_GseORojutks8VSBR3K0&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)
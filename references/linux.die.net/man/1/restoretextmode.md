---
title: restoretextmode(1) - Linux man pageTemu
source: "https://linux.die.net/man/1/restoretextmode"
---

# restoretextmode(1) - Linux man page

## Name

restoretextmode - save or restore the SVGA registers for textmode.

## Synopsis

**restoretextmode {-r|-w}** *filename*

## Description

The state of the SVGA is written to or restored from *filename* using the ***[vga_gettextmoderegs](https://linux.die.net/man/3/vga_gettextmoderegs)** (3)* and ***[vga_settextmoderegs](https://linux.die.net/man/3/vga_settextmoderegs)** (3)* functions.

As of this writing this file is 385 bytes long but this might change with future versions.

Please do not fiddle with the contents of the file except when you know what you do. It might even result in hardware damage. Because of that, you should think twice to make this command available to all users on your system.

The purpose of this program is usually to recover from a crashed console due to an svgalib, Xfree or other program bug. First save the state of the SVGA card when on a text console. After the crash restore this state. The ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* and ***[textmode](https://linux.die.net/man/1/textmode)** (1)* script makes this procedure very easy.

## Options

**-w** *filename*
: write the SVGA state to the file *filename* .

**-r** *filename*
: restore the SVGA state from the file *filename* .

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***[libvga.config](https://linux.die.net/man/5/libvga.config)** (5)* , ***[vga_gettextmoderegs](https://linux.die.net/man/3/vga_gettextmoderegs)** (3)* , ***[vga_settextmoderegs](https://linux.die.net/man/3/vga_settextmoderegs)** (3)* , ***[dumpreg](https://linux.die.net/man/1/dumpreg)** (1)* , ***[convfont](https://linux.die.net/man/1/convfont)** (1)* , ***[fix132x43](https://linux.die.net/man/1/fix132x43)** (1)* , ***[restorefont](https://linux.die.net/man/1/restorefont)** (1)* , ***[restorepalette](https://linux.die.net/man/1/restorepalette)** (1)* , ***[runx](https://linux.die.net/man/1/runx)** (1)* , ***[savetextmode](https://linux.die.net/man/1/savetextmode)** (1)* , ***[setmclk](https://linux.die.net/man/1/setmclk)** (1)* , ***[textmode](https://linux.die.net/man/1/textmode)** (1)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced utility as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[vga_puttextfont](https://linux.die.net/man/3/vga_puttextfont)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI8XG-dQyhgD_uIi_gyXEpw&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -40%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -12%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -11%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSw4WTQgDziWDpHqD5hjZNP1Y5Qi6cYhoKt95N-8jwbnBmpMgM6vX9ELuSsRdVheuWhpGTA87Epbdux7bdNUPQgBN_UPQ)
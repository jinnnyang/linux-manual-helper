---
title: "xstdcmap(1): X standard colormap utility - Linux man pagetemutemu"
source: "https://linux.die.net/man/1/xstdcmap"
---

# xstdcmap(1) - Linux man page

## Name

xstdcmap - X standard colormap utility

## Synopsis

**xstdcmap** [-all] [-best] [-blue] [-default] [-delete *map* ] [-display *display* ] [-gray] [-green] [-help] [-red] [-verbose]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEP7ymLlkh1s3NTdh1ys_Vk&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSNbkrDtFjXGK-c80u5G8GC43EiyUR1exCMENPlh6IAtGgJDF7W3rAiQQZh0a1gdCtmd3wegKlqQ5m1HqLWWrxlNuBanQ)

The *xstdcmap* utility can be used to selectively define standard colormap properties. It is intended to be run from a user's X startup script to create standard colormap definitions in order to facilitate sharing of scarce colormap resources among clients. Where at all possible, colormaps are created with read-only allocations.

## Options

The following options may be used with *xstdcmap* :

**-all**
: This option indicates that all six standard colormap properties should be defined on each screen of the display. Not all screens will support visuals under which all six standard colormap properties are meaningful. *xstdcmap* will determine the best allocations and visuals for the colormap properties of a screen. Any previously existing standard colormap properties will be replaced.

**-best**
: This option indicates that the RGB_BEST_MAP should be defined.

**-blue**
: This option indicates that the RGB_BLUE_MAP should be defined.

**-default**
: This option indicates that the RGB_DEFAULT_MAP should be defined.

**-delete *map***
: This option specifies that a specific standard colormap property, or all such properties, should be removed. *map* may be one of: default, best, red, green, blue, gray, or all.

**-display *display***
: This option specifies the host and display to use; see ***[x](https://linux.die.net/man/7/x)** (7)* .

**-gray**
: This option indicates that the RGB_GRAY_MAP should be defined.

**-green**
: This option indicates that the RGB_GREEN_MAP should be defined.

**-help**
: This option indicates that a brief description of the command line arguments should be printed on the standard error. This will be done whenever an unhandled argument is given to *xstdcmap.*

**-red**
: This option indicates that the RGB_RED_MAP should be defined.

**-verbose**
: This option indicates that *xstdcmap* should print logging information as it parses its input and defines the standard colormap properties.

## Environment

**DISPLAY**
: to get default host and display number.

## See Also

***[x](https://linux.die.net/man/7/x)** (7)*

## Author

Donna Converse, MIT X Consortium

## Referenced By

**[gm](https://linux.die.net/man/1/gm)** (1), **[xwud](https://linux.die.net/man/1/xwud)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEP7ymLlkh1s3NTdh1ys_Vk&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)
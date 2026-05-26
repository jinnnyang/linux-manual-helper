---
title: "vttest(1): test VT100-type terminal - Linux man pagetemu"
source: "https://linux.die.net/man/1/vttest"
---

# vttest(1) - Linux man page

## Name

vttest - test VT100-type terminal

## Synopsis

**vttest *[options] [24x80.132]***

## *Description*

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJsEjAr2mAi-67MH6O9z6q4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT0vptTbus5FpAscWjSR38azkFZFoZF-6fMmzlsXE0EIeCbUn6G3F5d12FvKuuGcogl5MHwPpfR7ocCzotbJ4ojNiYZ6A) *Vttest* is a program designed to test the functionality of a VT100 terminal (or emulator thereof). It tests both display (escape sequence handling) and keyboard.

The program is menu-driven and contains full on-line operating instructions. To run a given menu-item, you must enter its number. You can run all menu-items (for a given level) by entering an asterisk, i.e, '*'.

## Options

You can specify the screen geometry in the form *[24x80.132]* , i.e., 24 lines, 80 minimum columns, 132 maximum columns. If your terminal does not switch between 80 and 132 columns you may specify 24x80.80, for example, to avoid a misleading display.

Other options are:

**-f** *file*
: specify a file containing a DRCS (soft character definition) string.

**-l**
: log test results to *vttest.log* .

**-p**
: use padding, e.g., for a VT100 connected to a high-speed line.

**-8**
: use 8-bit controls (this can be changed with a menu option).

## Author

Per Lindberg (mcvax,seismo)!enea!suadb!lindberg sometime 1985.

Modified by Thomas Dickey from June 1996, to support nonstandard screen geometry, VT220-VT420, ISO color and xterm-specific tests.

## Referenced By

**[qodem](https://linux.die.net/man/1/qodem)** (1)
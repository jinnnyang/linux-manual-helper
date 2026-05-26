---
title: twinwave(1) - Linux man page
source: "https://linux.die.net/man/1/twinwave"
---

# twinwave(1) - Linux man page

## Name

twinwave - Wraps multiple GTKWave sessions in one window

## Syntax

twinwave < *arglist1* > + < *arglist2* >

## Description

Wraps multiple GTKWave sessions in one window with synchronized markers, horizontal scrolling, and zooming.

## Examples

To run this program the standard way type:

twinwave filename1.vcd filename1.sav + filename2.vcd filename2.sav
: Two viewers are then opened in one window.

## Limitations

*twinwave* uses the GtkSocket/GtkPlug mechanism to embed two ***[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)* sessions into one window. The amount of coupling is currently limited to communication of temporal information. Other than that, the two gtkwave processes are isolated from each other as if the viewers were spawned separately. Keep in mind that using the same save file for each session may cause unintended behavior problems if the save file is written back to disk: only the session written last will be saved. (i.e., the save file isn't cloned and made unique to each session.)

## Authors

Anthony Bybell <[bybell@nc.rr.com](mailto:bybell@nc.rr.com)>

## See Also

***[gtkwave](https://linux.die.net/man/1/gtkwave)** (1)*
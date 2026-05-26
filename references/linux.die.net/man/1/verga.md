---
title: "verga(1): VERrilog simulator for tkGAte - Linux man pagetemu"
source: "https://linux.die.net/man/1/verga"
---

# verga(1) - Linux man page

## Name

verga - VERrilog simulator for tkGAte

## Synopsis

**verga** [-eslqi] [-d dtype] [-S script] [-P mods] [-t mod] [-B dir] [-D hash] [-W wmode] [files...]

## Description

*Verga* is a verilog simulator designed to be used with tkgate, but it can also be used as a stand-alone simulator.

Verga documentation can be found at:

[http://www.tkgate.org](http://www.tkgate.org/)

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECN_cDrYcItr1K2Yw59GQco&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

The options are as follows:

-e
: Dump the list of error codes and associated messages that can be produced by verga. This option is primarily for developer purposes.

-s
: Scan a Verilog file and output information about its modules and nets. This option is primarily used internally by tkgate.

-l
: Show the verga license.

-q
: Run in 'quiet' mode, suppressing extraneous messages.

-i
: Run in 'interactive' mode. This mode is intended primarily for use when verga is being invoked by tkgate.

-d dtype
: Type of delays to use. Can be 'min', 'max' or 'typical'.

-S script
: Load simulation scripts for each '-S' switch.

-P mod
: Print the named module from the parsed structure for each '-P' specified.

-t mod
: Override the default and designate 'mod' as the top-level module.

-B dir
: Directory to use as base directory when loading files

-D hash
: Delete the input files after loading if 'hash' exactly matches a hash code computed on the file name. This option should only be used by tkgate which writes the file to simulate to a temporary file before invoking the simulator.

-W wmode
: Mode for warning message handling. Can be 1 for "ignore warnings", 2 for "report warnings only if there were errors", 3 for "always report warnings" or 4 for "always report warnings and stop simulator even if only warnings".

## History & Credits

TkGate begin life as an undergraduate project at Carnegie Mellon University (CMU) in 1987. At that time it was called simply 'gate' and ran under the 'wm' window manager, a windowing system developed at CMU before X11 was widely used. In this incarnation it was used by students in the computer architecture course at CMU to develop a simple microprocessor (dubbed "The Bat Computer"). After laying dormant for several years, it was resurrected in 1991 and ported to run under X11 with the Xlib API. In this incarnation it was used several times by students in the introductory digital logic course, but after the author graduated and left CMU, it went into hibernation again. This Tcl/Tk incarnation was begun in 1998. While there is certainly some cruftyness in the implementation in places due to the multiple reincarnations, many new features have been added since the older wm and X11 versions, and the interface has been made much easier to use.

## See Also

***[gmac](https://linux.die.net/man/1/gmac)** (1)* , ***[tkgate](https://linux.die.net/man/1/tkgate)** (1)*

## Author

Jeffery Hansen ([hansen@tkgate.org](mailto:hansen@tkgate.org))

## Copyright

Copyright © 1987-2007 by Jeffery Hansen
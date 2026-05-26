---
title: grolj4(1) - Linux man page
source: "https://linux.die.net/man/1/grolj4"
---

# grolj4(1) - Linux man page

## Name

grolj4 - groff driver for HP Laserjet 4 family

## Synopsis

**grolj4** [ **-lv** ] [ **-d** [ *n* ] ] [ **-c** *n* ] [ **-p** *paper_size* ] [ **-w** *n* ] [ **-F** *dir* ] [ *files...* ]

It is possible to have whitespace between a command line option and its parameter.

## Description

**grolj4** is a driver for **groff** that produces output in PCL5 format suitable for an HP Laserjet 4 printer.

There is an additional drawing command available:

**\D'R** *dh dv* **'**
: Draw a rule (solid black rectangle), with one corner at the current position, and the diagonally opposite corner at the current position +( *dh* , *dv* ). Afterwards the current position will be at the opposite corner. This generates a PCL fill rectangle command, and so will work on printers that do not support HPGL/2 unlike the other **\D** commands.

## Options

**-c** *n*

Print *n* copies of each page.

**-l**

Print the document with a landscape orientation.

**-d [** *n* **]**

Use duplex mode *n* : 1 is long-side binding; 2 is short-side binding; default is 1.

**-p** *size*

Set the paper size to *size* , which must be one of letter, legal, executive, a4, com10, monarch, c5, b5, dl.

**-v**

Print the version number.

**-w** *n*

Set the default line thickness to *n* thousandths of an em. If this option isn't specified, the line thickness defaults to 0.04 em.

**-F** *dir*

Prepend directory *dir* **/dev** *name* to the search path for font and device description files; *name* is the name of the device, usually **lj4** .
The following four commands are available additionally in the font description files:
**pclweight** *N*
: The integer value *N* must be in the range -7 to +7; default is 0.

**pclstyle** *N*
: The integer value *N* must be in the range 0 to 32767; default is 0.

**pclproportional** *N*
: A boolean flag which can be either 0 or 1; default is 0.

**pcltypeface** *N*
: The integer value *N* must be in the range 0 to 65535; default is 0.

## Files

**/usr/share/groff/1.18.1.4/font/devlj4/DESC**

: Device description file.

**/usr/share/groff/1.18.1.4/font/devlj4/** *F*
: Font description file for font *F* .

**/usr/share/groff/1.18.1.4/tmac/lj4.tmac**
: Macros for use with **grolj4** .

## Bugs

Small dots.

## See Also

**[groff](https://linux.die.net/man/1/groff)** (1), **[troff](https://linux.die.net/man/1/troff)** (1), **[groff_out](https://linux.die.net/man/5/groff_out)** (5), **[groff_font](https://linux.die.net/man/5/groff_font)** (5), **[groff_char](https://linux.die.net/man/7/groff_char)** (7)

## Referenced By

**[hpftodit](https://linux.die.net/man/1/hpftodit)** (1)
---
title: pycolor(1) - Linux man page
source: "https://linux.die.net/man/1/pycolor"
---

# pycolor(1) - Linux man page

## Name

pycolor - Colorize a python file or stdin using ANSI and print to stdout.

## Synopsis

**pycolor** [ *options* ] [ *file* ]

## Description

Prints a colorized version of the input file (or standard input if no file is given, or the file name - is given) to standard out.

## Options

**-h, --help**
: Output a brief help message.

**-s, --scheme <scheme>**
: Give the color scheme to use. Currently only Linux (default), LightBG, and NOColor are implemented.

## Author

pycolor was written by Fernando Perez <[fperez@colorado.edu](mailto:fperez@colorado.edu)>. This manual page was written by Jack Moffitt <[jack@xiph.org](mailto:jack@xiph.org)>, for the Debian project (but may be used by others).
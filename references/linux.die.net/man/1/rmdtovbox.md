---
title: "rmdtovbox(1): isdn voice box - Linux man page"
source: "https://linux.die.net/man/1/rmdtovbox"
---

# rmdtovbox(1) - Linux man page

## Name

rmdtovbox - isdn voice box (sound converter)

## Synopsis

**rmdtovbox** *[OPTION] [OPTION] [...] < INFILE > OUTFILE*

## Description

Convert rmd files (vbox 1.x voice files) to new vbox format.

## Options

**rmdtovbox** reads from stdin and writes to stdout.

**-n, --name NAME**
: set the caller name of the new file

**-c, --callerid CALLERID**
: set the callerid of the new file.

**-p, --phone PHONE**
: set the phone number of the new file.

**-l, --location LOCATION**
: set the location of the new file.

**-h, --help**
: Show summary of options.

**-v, --version**
: Show version of program.

## See Also

*****[vboxtoau](https://linux.die.net/man/1/vboxtoau)** (1)*** **, ***[vboxmode](https://linux.die.net/man/1/vboxmode)** (1)* , ***vboxcnvt** (1)* , ***vbox** (5)***

## Author

This manual page was written by Andreas Jellinghaus <[aj@dungeon.inka.de](mailto:aj@dungeon.inka.de)>, for Debian GNU/Linux and isdn4linux.

## Referenced By

**[autovbox](https://linux.die.net/man/1/autovbox)** (1), **[vboxconvert](https://linux.die.net/man/1/vboxconvert)** (1)
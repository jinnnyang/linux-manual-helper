---
title: "vboxtoau(1): isdn voice box - Linux man page"
source: "https://linux.die.net/man/1/vboxtoau"
---

# vboxtoau(1) - Linux man page

## Name

vboxtoau - isdn voice box (sound converter)

## Synopsis

**vboxtoau** *[OPTION] [OPTION] [...] < INFILE > OUTFILE*

## Description

With vboxtoau you can convert files with vbox audio header to .au files (sun audio format). vboxtoau is a link to vboxcnvt.

## Options

Vboxtoau reads from stdin and writes to stdout.

**-r, --samplerate RATE**
: Samplerate to write into the header of the output file. There is no sound conversion! Default is 8000.

**-u, --ulaw**
: Convert to 8-bit ulaw.

**-1, --linear8**
: Convert to 8-bit linear.

**-2, --linear16**
: Convert to 16-bit linear. (Default)

**-h, --help**
: Show summary of options.

**-v, --version**
: Show version of program.

## See Also

*****[autovbox](https://linux.die.net/man/1/autovbox)** (1)*** **, ***[rmdtovbox](https://linux.die.net/man/1/rmdtovbox)** (1)* , ***[vboxmode](https://linux.die.net/man/1/vboxmode)** (1)* , ***vboxcnvt** (1)* , ***vbox** (5)***

## Author

This manual page was written by Andreas Jellinghaus <[aj@dungeon.inka.de](mailto:aj@dungeon.inka.de)>, for Debian GNU/Linux and isdn4linux.

## Referenced By

**[vbox](https://linux.die.net/man/1/vbox)** (1), **[vbox_file](https://linux.die.net/man/5/vbox_file)** (5), **[vboxconvert](https://linux.die.net/man/1/vboxconvert)** (1)
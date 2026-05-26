---
title: "autovbox(1): ISDN voice box - Linux man page"
source: "https://linux.die.net/man/1/autovbox"
---

# autovbox(1) - Linux man page

## Name

autovbox - ISDN voice box (sound converter)

## Synopsis

autovbox [-2 | -3 | -4 | -h | -v] [-n name] [-p phone] [-l location]

## Description

Convert .au files (Sun audio format) on standard input into vbox files (vbox audio header) on standard output. autovbox is a link to ***vboxcnvt** (1)* .

## Options

Autovbox reads from stdin and writes to stdout.

**-2, --adpcm-2**
: Convert to ADPCM 2 format.

**-3, --adpcm-3**
: Convert to ADPCM 3 format.

**-4, --adpcm-4**
: Convert to ADPCM 4 format.

**-u, --ulaw**
: Convert to ulaw format (default).

**-n NAME, --name NAME**
: Name to write into the header.

**-p, --phone PHONE**
: Telephone number to write into the header.

**-l LOCATION, --location LOCATION**
: City to write into the header.

**-h, --help**
: Show summary of options.

**-v, --version**
: Show version of program.

## See Also

***[rmdtovbox](https://linux.die.net/man/1/rmdtovbox)** (1)* , ***[vboxtoau](https://linux.die.net/man/1/vboxtoau)** (1)* , ***[vboxmode](https://linux.die.net/man/1/vboxmode)** (1)* , ***vboxcnvt** (1)* , ***vbox** (5)* .

## Author

This manual page was written by Andreas Jellinghaus <[aj@dungeon.inka.de](mailto:aj@dungeon.inka.de)>, for Debian GNU/Linux and isdn4linux.  
Now maintained by Paul Slootman <[paul@debian.org](mailto:paul@debian.org)>.

## Referenced By

**[vbox](https://linux.die.net/man/1/vbox)** (1), **[vbox_file](https://linux.die.net/man/5/vbox_file)** (5), **[vboxconvert](https://linux.die.net/man/1/vboxconvert)** (1)
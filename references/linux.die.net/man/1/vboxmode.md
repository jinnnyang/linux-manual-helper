---
title: "vboxmode(1): detect format of isdn voice file - Linux man page"
source: "https://linux.die.net/man/1/vboxmode"
---

# vboxmode(1) - Linux man page

## Name

vboxmode - detect format of isdn voice file

## Synopsis

**vboxmode** *[OPTION] [OPTION] [...] FILENAME*

## Description

Vboxmode detects format of isdn voice files and au files (sun audio format).

## Options

**-q, --quiet**

: Don't print information about the file, only detect format and return an error code.

**-h, --help**
: Show summary of options.

**-v, --version**
: Show version of program.

## Return Code

The format of the file is returned as an error code:

**o**

for .au files a value between 128 and 150

**o**

for vbox files a value between 2 and 6

**o**

for unknown format or errors 255

## See Also

****[autovbox](https://linux.die.net/man/1/autovbox)** (1), **[rmdtovbox](https://linux.die.net/man/1/rmdtovbox)** (1), **[vboxtoau](https://linux.die.net/man/1/vboxtoau)** (1), **vboxcnvt** (1), **vbox** (5)**

## Author

This manual page was written by Andreas Jellinghaus <[aj@dungeon.inka.de](mailto:aj@dungeon.inka.de)>, for Debian GNU/Linux and isdn4linux.

## Referenced By

**[vbox](https://linux.die.net/man/1/vbox)** (1), **[vbox_file](https://linux.die.net/man/5/vbox_file)** (5), **[vboxconvert](https://linux.die.net/man/1/vboxconvert)** (1)
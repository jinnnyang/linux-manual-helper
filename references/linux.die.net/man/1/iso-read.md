---
title: "iso-read(1): manual page for iso-read - Linux man page"
source: "https://linux.die.net/man/1/iso-read"
---

# iso-read(1) - Linux man page

## Name

iso-read - manual page for iso-read

## Synopsis

**iso-read** *OPTION* ...

Reads portions of an ISO 9660 image.

## Description

**-d** , **--debug** = *INT*
: Set debugging to LEVEL.

**-i** , **--image** = *FILE*
: Read from ISO-9660 image. This option is mandatory

**-e** , **--extract** = *FILE*
: Extract FILE from ISO-9660 image. This option is mandatory.

**-k** , **--ignore**
: Ignore read **error** (s), i.e. keep going

**--no-header**
: Don't display header and copyright (for regression testing)

**-o** , **--output-file** = *FILE*
: Output file. This option is mandatory.

**-V** , **--version**
: display version and copyright information and exit

### Help options:

-?, **--help**
: Show this help message

**--usage**
: Display brief usage message

## Author

Rocky Bernstein <[rocky@panix.com](mailto:rocky@panix.com)>

## Copyright

Copyright © 2003, 2004, 2005, 2007, 2008 R. Bernstein  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. Have driver: GNU/Linux ioctl and MMC driver Have driver: cdrdao (TOC) disk image driver Have driver: bin/cuesheet disk image driver Have driver: Nero NRG disk image driver No CD-ROM device found.

## See Also

***CWiso-info** (1)* for information about an ISO-9660 image. ***CWcd-read** (1)* to read portions of an ISO 9660 image.
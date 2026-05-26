---
title: "vbox_file(5): file format - Linux man page"
source: "https://linux.die.net/man/5/vbox_file"
---

# vbox_file(5) - Linux man page

## Name

vbox files - file format

## Format

With version 2.0.0 of vbox the recorded files have a new header, that does not only include compression mode and connection information, but also information about the caller.

The current headers hold this information:

: **time** of recording the message, **  
  compression** mode, **  
  CALLER** ID, **  
  name** , **  
  telephone** number, **  
  city**

With this information it's possible for other programs to get the information about a message. The detailed format is described in the file libvbox.h as structure vaheader_t (this file is not included in debian gnu/linux; if you want to develop isdn programs you should get the source code).

## See Also

****[autovbox](https://linux.die.net/man/1/autovbox)** (1), **[vboxtoau](https://linux.die.net/man/1/vboxtoau)** (1), **[vboxmode](https://linux.die.net/man/1/vboxmode)** (1), **vboxcnvt** (1)**

## Author

This manual page was written by Andreas Jellinghaus <[aj@dungeon.inka.de](mailto:aj@dungeon.inka.de)>, for Debian GNU/Linux and isdn4linux.
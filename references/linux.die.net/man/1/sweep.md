---
title: "sweep(1): sound wave editor - Linux man page"
source: "https://linux.die.net/man/1/sweep"
---

# sweep(1) - Linux man page

## Name

Sweep - a sound wave editor

## Synopsis

**sweep** [-h] [--help] [-v] [--version] [--display *display* ] [--ignore-failed-lock] [ *filename* ]...

## Description

*Sweep* is a sound wave editor.

## Options

*Sweep* accepts the following options:

**-h, --help**
: Display a list of all commandline options.

**-v, --version**
: Output the version info.

**--ignore-failed-lock**
: Continue when attempt to lock the preferences file fails. For use when the users home directory is on an NFS file system. (possibly unsafe)

**--display** *display*
: Use the designated X display.

## Environment

**DISPLAY**

to get the default host and display number.
**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## See Also

**X** (1)

## Copyright

Copyright © 2000 Conrad Parker

## Other Info

More information is available at [http://sweep.sourceforge.net/](http://sweep.sourceforge.net/)

## Author

Conrad Parker

## Referenced By

**[lamclean](https://linux.die.net/man/1/lamclean)** (1), **[mpimsg](https://linux.die.net/man/1/mpimsg)** (1), **[nsend](https://linux.die.net/man/2/nsend)** (2), **[trecv](https://linux.die.net/man/2/trecv)** (2)
---
title: intltoolize(8) - Linux man page
source: "https://linux.die.net/man/8/intltoolize"
---

# intltoolize(8) - Linux man page

## Name

intltoolize - copy intltool related files to software package

## Synopsis

**intltoolize** [ *option* ]...

## Description

This prepares a package to use intltool by linking or copying various files needed by intltool into place for use when building. Note that you must change your working directory to the top level directory of the package before running **intltoolize.**

## Options

**--automake**

: Work silently and assume that *automake* is being used in software.

**-c**
**--copy**
: Copy files rather than creating symbolic links to them.

**--debug**
: Enable verbose shell tracing.

**-n**
**--dry-run**
: Print commands only, instead of executing them.

**-f**
**--force**
: Replace existing files if they exist.

**--help**
: Show usage and basic help information.

**--version**
: Show version information.

## Reporting Bugs

Report bugs to [http://bugs.launchpad.net/intltool](http://bugs.launchpad.net/intltool)

## Author

Darin Adler <[darin@bentspoon.com](mailto:darin@bentspoon.com)>  
Kenneth Christiansen <[kenneth@gnu.org](mailto:kenneth@gnu.org)>  
Maciej Stachowiak <[mjs@eazel.com](mailto:mjs@eazel.com)>

## See Also

**[intltool-prepare](https://linux.die.net/man/8/intltool-prepare)** (8), **[intltool-extract](https://linux.die.net/man/8/intltool-extract)** (8), **[intltool-merge](https://linux.die.net/man/8/intltool-merge)** (8), **[intltool-update](https://linux.die.net/man/8/intltool-update)** (8)
---
title: intltool-extract(8) - Linux man page
source: "https://linux.die.net/man/8/intltool-extract"
---

# intltool-extract(8) - Linux man page

## Name

intltool-extract - generate header files which can be read by gettext

## Synopsis

**intltool-extract** *[options]... SOURCE_FILE*

## Description

**intltool-extract** extracts strings in the specified XML/INI type *SOURCE_FILE* and writes them into a C header file. Then **[xgettext](https://linux.die.net/man/1/xgettext)** (1) can merge these strings inside header file into po template.

**intltool-extract** is usually not executed manually, but called from **[intltool-update](https://linux.die.net/man/8/intltool-update)** (8) instead.

## Options

**-l**
**--local**
: Creates a subdirectory under current working directory (named " **tmp/** ") and writes files there. This option can't be used with **--update** option.

**--update**
: Writes header file into the same directory the source file is in. New file name is the source file name appending ".h" extension. This option can't be used with **-l** / **--local** option. Besides, this option is the default option if neither **--local** nor **--update** is specified.

**--type** = *TYPE*
: Specify the type of source file. Currently supported types are:  
  "gettext/glade" (.glade, .glade2)  
  "gettext/ini" (Generic INI file)  
  "gettext/keys" (.keys)  
  "gettext/rfc822deb" (RFC 822 format file)  
  "gettext/quoted" (all strings within "")  
  "gettext/schemas" (.schemas)  
  "gettext/scheme" (.scm)  
  "gettext/xml" (Generic XML file)

**-v**
**--version**
: Show version information.

**-h**
**--help**
: Show usage and basic help information.

**-q**
**--quiet**
: Be quiet while running.

## Reporting Bugs

Report bugs to [http://bugs.launchpad.net/intltool](http://bugs.launchpad.net/intltool)

## Author

Darin Adler <[darin@bentspoon.com](mailto:darin@bentspoon.com)>  
Kenneth Christiansen <[kenneth@gnu.org](mailto:kenneth@gnu.org)>  
Maciej Stachowiak <[mjs@eazel.com](mailto:mjs@eazel.com)>

## See Also

**[intltoolize](https://linux.die.net/man/8/intltoolize)** (8), **[intltool-prepare](https://linux.die.net/man/8/intltool-prepare)** (8), **[intltool-merge](https://linux.die.net/man/8/intltool-merge)** (8), **[intltool-update](https://linux.die.net/man/8/intltool-update)** (8), **[xgettext](https://linux.die.net/man/1/xgettext)** (1)
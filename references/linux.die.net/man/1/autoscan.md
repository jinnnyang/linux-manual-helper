---
title: "autoscan(1): make preliminary configure.in - Linux man page"
source: "https://linux.die.net/man/1/autoscan"
---

# autoscan(1) - Linux man page

## Name

autoscan - Generate a preliminary configure.in

## Synopsis

**autoscan** [ *OPTION* ]... [ *SRCDIR* ]

## Description

Examine source files in the directory tree rooted at SRCDIR, or the current directory if none is given. Search the source files for common portability problems, check for incompleteness of 'configure.ac', and create a file 'configure.scan' which is a preliminary 'configure.ac' for that package.

**-h** , **--help**
: print this help, then exit

**-V** , **--version**
: print version number, then exit

**-v** , **--verbose**
: verbosely report processing

**-d** , **--debug**
: don't remove temporary files

### Library directories:

**-B** , **--prepend-include** = *DIR*
: prepend directory DIR to search path

**-I** , **--include** = *DIR*
: append directory DIR to search path

## Author

Written by David J. MacKenzie and Akim Demaille.

## Reporting Bugs

Report bugs to <[bug-autoconf@gnu.org](mailto:bug-autoconf@gnu.org)>.

## Copyright

Copyright © 2008 Free Software Foundation, Inc. License GPLv2+: GNU GPL version 2 or later <[http://gnu.org/licenses/old-licenses/gpl-2.0.html](http://gnu.org/licenses/old-licenses/gpl-2.0.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[autoconf](https://linux.die.net/man/1/autoconf)** (1)* , ***[automake](https://linux.die.net/man/1/automake)** (1)* , ***[autoreconf](https://linux.die.net/man/1/autoreconf)** (1)* , ***[autoupdate](https://linux.die.net/man/1/autoupdate)** (1)* , ***[autoheader](https://linux.die.net/man/1/autoheader)** (1)* , ***autoscan** (1)* , ***[config.guess](https://linux.die.net/man/1/config.guess)** (1)* , ***[config.sub](https://linux.die.net/man/1/config.sub)** (1)* , ***[ifnames](https://linux.die.net/man/1/ifnames)** (1)* , ***libtool** (1)* .

The full documentation for **autoscan** is maintained as a Texinfo manual. If the **info** and **autoscan** programs are properly installed at your site, the command

**info autoscan**

should give you access to the complete manual.

## Referenced By

**[autom4te](https://linux.die.net/man/1/autom4te)** (1)
---
title: autoheader(1) - Linux man page
source: "https://linux.die.net/man/1/autoheader"
---

# autoheader(1) - Linux man page

## Name

autoheader - Create a template header for configure

## Synopsis

**autoheader** [ *OPTION* ]... [ *TEMPLATE-FILE* ]

## Description

Create a template file of C '#define' statements for 'configure' to use. To this end, scan TEMPLATE-FILE, or 'configure.ac' if present, or else 'configure.in'.

**-h** , **--help**
: print this help, then exit

**-V** , **--version**
: print version number, then exit

**-v** , **--verbose**
: verbosely report processing

**-d** , **--debug**
: don't remove temporary files

**-f** , **--force**
: consider all files obsolete

**-W** , **--warnings** = *CATEGORY*
: report the warnings falling in CATEGORY

### Warning categories include:

'cross'
: cross compilation issues

'gnu'
: GNU coding standards (default in gnu and gnits modes)

'obsolete'
: obsolete features or constructions

'override'
: user redefinitions of Automake rules or variables

'portability'
: portability issues (default in gnu and gnits modes)

'syntax'
: dubious syntactic constructs (default)

'unsupported'
: unsupported or incomplete features (default)

'all'
: all the warnings

'no-CATEGORY'
: turn off warnings in CATEGORY

'none'
: turn off all the warnings

'error'
: treat warnings as errors

### Library directories:

**-B** , **--prepend-include** = *DIR*
: prepend directory DIR to search path

**-I** , **--include** = *DIR*
: append directory DIR to search path

## Author

Written by Roland McGrath and Akim Demaille.

## Reporting Bugs

Report bugs to <[bug-autoconf@gnu.org](mailto:bug-autoconf@gnu.org)>.

## Copyright

Copyright © 2008 Free Software Foundation, Inc. License GPLv2+: GNU GPL version 2 or later <[http://gnu.org/licenses/old-licenses/gpl-2.0.html](http://gnu.org/licenses/old-licenses/gpl-2.0.html)>  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[autoconf](https://linux.die.net/man/1/autoconf)** (1)* , ***[automake](https://linux.die.net/man/1/automake)** (1)* , ***[autoreconf](https://linux.die.net/man/1/autoreconf)** (1)* , ***[autoupdate](https://linux.die.net/man/1/autoupdate)** (1)* , ***autoheader** (1)* , ***[autoscan](https://linux.die.net/man/1/autoscan)** (1)* , ***[config.guess](https://linux.die.net/man/1/config.guess)** (1)* , ***[config.sub](https://linux.die.net/man/1/config.sub)** (1)* , ***[ifnames](https://linux.die.net/man/1/ifnames)** (1)* , ***libtool** (1)* .

The full documentation for **autoheader** is maintained as a Texinfo manual. If the **info** and **autoheader** programs are properly installed at your site, the command

**info autoheader**

should give you access to the complete manual.

## Referenced By

**[autom4te](https://linux.die.net/man/1/autom4te)** (1), **[gpt-undefines](https://linux.die.net/man/8/gpt-undefines)** (8)
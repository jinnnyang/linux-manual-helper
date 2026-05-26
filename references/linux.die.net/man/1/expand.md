---
title: "expand(1): convert tabs to spaces - Linux man page"
source: "https://linux.die.net/man/1/expand"
---

# expand(1) - Linux man page

## Name

expand - convert tabs to spaces

## Synopsis

**expand** [ *OPTION* ]... [ *FILE* ]...

## Description

Convert tabs in each FILE to spaces, writing to standard output. With no FILE, or when FILE is -, read standard input.

Mandatory arguments to long options are mandatory for short options too.

**-i** , **--initial**
: do not convert tabs after non blanks

**-t** , **--tabs** = *NUMBER*
: have tabs NUMBER characters apart, not 8

**-t** , **--tabs** = *LIST*
: use comma separated list of explicit tab positions

**--help**
: display this help and exit

**--version**
: output version information and exit

## Author

Written by David MacKenzie.

## Reporting Bugs

Report expand bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report expand translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[unexpand](https://linux.die.net/man/1/unexpand)** (1)*

The full documentation for **expand** is maintained as a Texinfo manual. If the **info** and **expand** programs are properly installed at your site, the command

**info coreutils aqexpand invocationaq**

should give you access to the complete manual.

## Referenced By

**[col](https://linux.die.net/man/1/col)** (1), **[colrm](https://linux.die.net/man/1/colrm)** (1), **[perlmodlib](https://linux.die.net/man/1/perlmodlib)** (1)
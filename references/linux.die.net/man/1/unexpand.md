---
title: "unexpand(1): convert spaces to tabs - Linux man page"
source: "https://linux.die.net/man/1/unexpand"
---

# unexpand(1) - Linux man page

## Name

unexpand - convert spaces to tabs

## Synopsis

**unexpand** [ *OPTION* ]... [ *FILE* ]...

## Description

Convert blanks in each FILE to tabs, writing to standard output. With no FILE, or when FILE is -, read standard input.

Mandatory arguments to long options are mandatory for short options too.

**-a** , **--all**
: convert all blanks, instead of just initial blanks

**--first-only**
: convert only leading sequences of blanks (overrides **-a** )

**-t** , **--tabs** = *N*
: have tabs N characters apart instead of 8 (enables **-a** )

**-t** , **--tabs** = *LIST*
: use comma separated LIST of tab positions (enables **-a** )

**--help**
: display this help and exit

**--version**
: output version information and exit

## Author

Written by David MacKenzie.

## Reporting Bugs

Report unexpand bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report unexpand translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[expand](https://linux.die.net/man/1/expand)** (1)*

The full documentation for **unexpand** is maintained as a Texinfo manual. If the **info** and **unexpand** programs are properly installed at your site, the command

**info coreutils aqunexpand invocationaq**

should give you access to the complete manual.

## Referenced By

**[perlmodlib](https://linux.die.net/man/1/perlmodlib)** (1)
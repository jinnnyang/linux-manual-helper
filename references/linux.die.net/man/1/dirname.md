---
title: dirname(1) - Linux man page
source: "https://linux.die.net/man/1/dirname"
---

# dirname(1) - Linux man page

## Name

dirname - strip non-directory suffix from file name

## Synopsis

**dirname** *NAME*  
**dirname** *OPTION*

## Description

Print NAME with its trailing /component removed; if NAME contains no /'s, output '.' (meaning the current directory).

**--help**
: display this help and exit

**--version**
: output version information and exit

## Examples

dirname /usr/bin/sort
: Output "/usr/bin".

dirname stdio.h
: Output ".".

## Author

Written by David MacKenzie and Jim Meyering.

## Reporting Bugs

Report dirname bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report dirname translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[basename](https://linux.die.net/man/1/basename)** (1)* , ***[readlink](https://linux.die.net/man/1/readlink)** (1)*

The full documentation for **dirname** is maintained as a Texinfo manual. If the **info** and **dirname** programs are properly installed at your site, the command

**info coreutils aqdirname invocationaq**

should give you access to the complete manual.

## Referenced By

**[cksfv](https://linux.die.net/man/1/cksfv)** (1), **[dirname](https://linux.die.net/man/3/dirname)** (3), **[realpath](https://linux.die.net/man/1/realpath)** (1)
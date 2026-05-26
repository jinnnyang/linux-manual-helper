---
title: basename(1) - Linux man page
source: "https://linux.die.net/man/1/basename"
---

# basename(1) - Linux man page

## Name

basename - strip directory and suffix from filenames

## Synopsis

**basename** *NAME* [ *SUFFIX* ]  
**basename** *OPTION*

## Description

Print NAME with any leading directory components removed. If specified, also remove a trailing SUFFIX.

**--help**
: display this help and exit

**--version**
: output version information and exit

## Examples

basename /usr/bin/sort
: Output "sort".

basename include/stdio.h .h
: Output "stdio".

## Author

Written by David MacKenzie.

## Reporting Bugs

Report basename bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report basename translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[dirname](https://linux.die.net/man/1/dirname)** (1)* , ***[readlink](https://linux.die.net/man/1/readlink)** (1)*

The full documentation for **basename** is maintained as a Texinfo manual. If the **info** and **basename** programs are properly installed at your site, the command

**info coreutils aqbasename invocationaq**

should give you access to the complete manual.

## Referenced By

**[cksfv](https://linux.die.net/man/1/cksfv)** (1), **[dirname](https://linux.die.net/man/3/dirname)** (3), **[fontdatabase](https://linux.die.net/man/5/fontdatabase)** (5), **[libmagic](https://linux.die.net/man/3/libmagic)** (3), **[modprobe](https://linux.die.net/man/8/modprobe)** (8), **[realpath](https://linux.die.net/man/1/realpath)** (1), **[tnftp](https://linux.die.net/man/1/tnftp)** (1)
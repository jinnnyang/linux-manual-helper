---
title: "tee(1): read from stdin/write to stdout/files - Linux man page"
source: "https://linux.die.net/man/1/tee"
---

# tee(1) - Linux man page

## Name

tee - read from standard input and write to standard output and files

## Synopsis

**tee** [ *OPTION* ]... [ *FILE* ]...

## Description

Copy standard input to each FILE, and also to standard output.

**-a** , **--append**
: append to the given FILEs, do not overwrite

**-i** , **--ignore-interrupts**
: ignore interrupt signals

**--help**
: display this help and exit

**--version**
: output version information and exit

If a FILE is -, copy again to standard output.

## Author

Written by Mike Parker, Richard M. Stallman, and David MacKenzie.

## Reporting Bugs

Report tee bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report tee translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **tee** is maintained as a Texinfo manual. If the **info** and **tee** programs are properly installed at your site, the command

**info coreutils aqtee invocationaq**

should give you access to the complete manual.

## Referenced By

**[auto-build](https://linux.die.net/man/1/auto-build)** (1), **[pee](https://linux.die.net/man/1/pee)** (1), **[tee](https://linux.die.net/man/2/tee)** (2), **[tpipe](https://linux.die.net/man/1/tpipe)** (1), **[xs](https://linux.die.net/man/1/xs)** (1)
---
title: "pwd(1): print name of current/working directory - Linux man page"
source: "https://linux.die.net/man/1/pwd"
---

# pwd(1) - Linux man page

## Name

pwd - print name of current/working directory

## Synopsis

**pwd** [ *OPTION* ]...

## Description

Print the full filename of the current working directory.

**-L** , **--logical**
: use PWD from environment, even if it contains symlinks

**-P** , **--physical**
: avoid all symlinks

**--help**
: display this help and exit

**--version**
: output version information and exit

NOTE: your shell may have its own version of pwd, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.

## Author

Written by Jim Meyering.

## Reporting Bugs

Report pwd bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report pwd translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[getcwd](https://linux.die.net/man/3/getcwd)** (3)*

The full documentation for **pwd** is maintained as a Texinfo manual. If the **info** and **pwd** programs are properly installed at your site, the command

**info coreutils aqpwd invocationaq**

should give you access to the complete manual.

## Referenced By

**[iftab](https://linux.die.net/man/5/iftab)** (5), **[indxbib](https://linux.die.net/man/1/indxbib)** (1), **[pawd](https://linux.die.net/man/1/pawd)** (1)
---
title: "mkdir(1): make directories - Linux man page"
source: "https://linux.die.net/man/1/mkdir"
---

# mkdir(1) - Linux man page

## Name

mkdir - make directories

## Synopsis

**mkdir** [ *OPTION* ]... *DIRECTORY* ...

## Description

Create the DIRECTORY(ies), if they do not already exist.

Mandatory arguments to long options are mandatory for short options too.

**-m** , **--mode** = *MODE*
: set file mode (as in chmod), not a=rwx - umask

**-p** , **--parents**
: no error if existing, make parent directories as needed

**-v** , **--verbose**
: print a message for each created directory

**-Z** , **--context** = *CTX*
: set the SELinux security context of each created directory to CTX

**--help**
: display this help and exit

**--version**
: output version information and exit

## Author

Written by David MacKenzie.

## Reporting Bugs

Report mkdir bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report mkdir translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[mkdir](https://linux.die.net/man/2/mkdir)** (2)*

The full documentation for **mkdir** is maintained as a Texinfo manual. If the **info** and **mkdir** programs are properly installed at your site, the command

**info coreutils aqmkdir invocationaq**

should give you access to the complete manual.

## Referenced By

**[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[jk_init](https://linux.die.net/man/8/jk_init)** (8), **[libarchive-formats](https://linux.die.net/man/5/libarchive-formats)** (5), **[librrd](https://linux.die.net/man/3/librrd)** (3), **[mkdirhier](https://linux.die.net/man/1/mkdirhier)** (1), **[rfmkdir](https://linux.die.net/man/1/rfmkdir)** (1)
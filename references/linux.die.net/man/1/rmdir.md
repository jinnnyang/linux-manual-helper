---
title: "rmdir(1): remove empty directories - Linux man page"
source: "https://linux.die.net/man/1/rmdir"
---

# rmdir(1) - Linux man page

## Name

rmdir - remove empty directories

## Synopsis

**rmdir** [ *OPTION* ]... *DIRECTORY* ...

## Description

Remove the DIRECTORY(ies), if they are empty.

**--ignore-fail-on-non-empty**
ignore each failure that is solely because a directory
is non-empty
**-p** , **--parents**
: remove DIRECTORY and its ancestors; e.g., 'rmdir **-p** a/b/c' is similar to 'rmdir a/b/c a/b a'

**-v** , **--verbose**
: output a diagnostic for every directory processed

**--help**
: display this help and exit

**--version**
: output version information and exit

## Author

Written by David MacKenzie.

## Reporting Bugs

Report rmdir bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report rmdir translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

***[rmdir](https://linux.die.net/man/2/rmdir)** (2)*

The full documentation for **rmdir** is maintained as a Texinfo manual. If the **info** and **rmdir** programs are properly installed at your site, the command

**info coreutils aqrmdir invocationaq**

should give you access to the complete manual.

## Referenced By

**[cpuset](https://linux.die.net/man/7/cpuset)** (7)
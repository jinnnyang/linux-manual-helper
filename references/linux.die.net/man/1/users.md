---
title: users(1) - Linux man page
source: "https://linux.die.net/man/1/users"
---

# users(1) - Linux man page

## Name

users - print the user names of users currently logged in to the current host

## Synopsis

**users** [ *OPTION* ]... [ *FILE* ]

## Description

Output who is currently logged in according to FILE. If FILE is not specified, use /var/run/utmp. /var/log/wtmp as FILE is common.

**--help**
: display this help and exit

**--version**
: output version information and exit

## Author

Written by Joseph Arceneaux and David MacKenzie.

## Reporting Bugs

Report users bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report users translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **users** is maintained as a Texinfo manual. If the **info** and **users** programs are properly installed at your site, the command

**info coreutils aqusers invocationaq**

should give you access to the complete manual.

## Referenced By

**[rusers](https://linux.die.net/man/1/rusers)** (1)
---
title: "echo(1): line of text - Linux man page"
source: "https://linux.die.net/man/1/echo"
---

# echo(1) - Linux man page

## Name

echo - display a line of text

## Synopsis

**echo** [ *SHORT-OPTION* ]... [ *STRING* ]...  
**echo** *LONG-OPTION*

## Description

Echo the **STRING** (s) to standard output.

**-n**
: do not output the trailing newline

**-e**
: enable interpretation of backslash escapes

**-E**
: disable interpretation of backslash escapes (default)

**--help**
: display this help and exit

**--version**
: output version information and exit

If **-e** is in effect, the following sequences are recognized:

\\
: backslash

\a
: alert (BEL)

\b
: backspace

\c
: produce no further output

\e
: escape

\f
: form feed

\n
: new line

\r
: carriage return

\t
: horizontal tab

\v
: vertical tab

\0NNN
: byte with octal value NNN (1 to 3 digits)

\xHH
: byte with hexadecimal value HH (1 to 2 digits)

NOTE: your shell may have its own version of echo, which usually supersedes the version described here. Please refer to your shell's documentation for details about the options it supports.

## Author

Written by Brian Fox and Chet Ramey.

## Reporting Bugs

Report echo bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report echo translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **echo** is maintained as a Texinfo manual. If the **info** and **echo** programs are properly installed at your site, the command

**info coreutils aqecho invocationaq**

should give you access to the complete manual.

## Referenced By

**[ash](https://linux.die.net/man/1/ash)** (1), **[cmdtest](https://linux.die.net/man/1/cmdtest)** (1), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[csh](https://linux.die.net/man/1/csh)** (1), **[dash](https://linux.die.net/man/1/dash)** (1), **[foomatic-rip](https://linux.die.net/man/1/foomatic-rip)** (1), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[ldapcompare](https://linux.die.net/man/1/ldapcompare)** (1), **[libarchive-formats](https://linux.die.net/man/5/libarchive-formats)** (5), **[mailx](https://linux.die.net/man/1/mailx)** (1), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[nawk](https://linux.die.net/man/1/nawk)** (1), **[texmfstart](https://linux.die.net/man/1/texmfstart)** (1), **[xmessage](https://linux.die.net/man/1/xmessage)** (1), **[zshoptions](https://linux.die.net/man/1/zshoptions)** (1)
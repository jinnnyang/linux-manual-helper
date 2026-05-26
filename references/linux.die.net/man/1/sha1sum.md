---
title: "sha1sum(1): compute/check SHA1 message digest - Linux man page"
source: "https://linux.die.net/man/1/sha1sum"
---

# sha1sum(1) - Linux man page

## Name

sha1sum - compute and check SHA1 message digest

## Synopsis

**sha1sum** [ *OPTION* ]... [ *FILE* ]...

## Description

Print or check SHA1 (160-bit) checksums. With no FILE, or when FILE is -, read standard input.

**-b** , **--binary**
: read in binary mode

**-c** , **--check**
: read SHA1 sums from the FILEs and check them

**-t** , **--text**
: read in text mode (default)

Note: There is no difference between binary and text mode option on GNU system.

### The following three options are useful only when verifying checksums:

**--quiet**
: don't print OK for each successfully verified file

**--status**
: don't output anything, status code shows success

**-w** , **--warn**
: warn about improperly formatted checksum lines

**--help**
: display this help and exit

**--version**
: output version information and exit

The sums are computed as described in FIPS-180-1. When checking, the input should be a former output of this program. The default mode is to print a line with checksum, a character indicating type ('*' for binary, ' ' for text), and name for each FILE.

## Author

Written by Ulrich Drepper, Scott Miller, and David Madore.

## Reporting Bugs

Report sha1sum bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report sha1sum translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **sha1sum** is maintained as a Texinfo manual. If the **info** and **sha1sum** programs are properly installed at your site, the command

**info coreutils aqsha1sum invocationaq**

should give you access to the complete manual.

## Referenced By

**[cksfv](https://linux.die.net/man/1/cksfv)** (1), **[monit](https://linux.die.net/man/1/monit)** (1), **[openvpn](https://linux.die.net/man/8/openvpn)** (8), **[prelink](https://linux.die.net/man/8/prelink)** (8)
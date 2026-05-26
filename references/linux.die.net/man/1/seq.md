---
title: "seq(1): print sequence of numbers - Linux man page"
source: "https://linux.die.net/man/1/seq"
---

# seq(1) - Linux man page

## Name

seq - print a sequence of numbers

## Synopsis

**seq** [ *OPTION* ]... *LAST*  
**seq** [ *OPTION* ]... *FIRST LAST*  
**seq** [ *OPTION* ]... *FIRST INCREMENT LAST*

## Description

Print numbers from FIRST to LAST, in steps of INCREMENT.

**-f** , **--format** = *FORMAT*
: use printf style floating-point FORMAT

**-s** , **--separator** = *STRING*
: use STRING to separate numbers (default: \n)

**-w** , **--equal-width**
: equalize width by padding with leading zeroes

**--help**
: display this help and exit

**--version**
: output version information and exit

If FIRST or INCREMENT is omitted, it defaults to 1. That is, an omitted INCREMENT defaults to 1 even when LAST is smaller than FIRST. FIRST, INCREMENT, and LAST are interpreted as floating point values. INCREMENT is usually positive if FIRST is smaller than LAST, and INCREMENT is usually negative if FIRST is greater than LAST. FORMAT must be suitable for printing one argument of type 'double'; it defaults to %.PRECf if FIRST, INCREMENT, and LAST are all fixed point decimal numbers with maximum precision PREC, and to %g otherwise.

## Author

Written by Ulrich Drepper.

## Reporting Bugs

Report seq bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report seq translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **seq** is maintained as a Texinfo manual. If the **info** and **seq** programs are properly installed at your site, the command

**info coreutils aqseq invocationaq**

should give you access to the complete manual.
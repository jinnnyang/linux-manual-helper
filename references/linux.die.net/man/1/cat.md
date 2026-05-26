---
title: "cat(1): concatenate files/print on stdout - Linux man page"
source: "https://linux.die.net/man/1/cat"
---

# cat(1) - Linux man page

## Name

cat - concatenate files and print on the standard output

## Synopsis

**cat** [ *OPTION* ]... [ *FILE* ]...

## Description

Concatenate **FILE** (s), or standard input, to standard output.

**-A** , **--show-all**
: equivalent to **-vET**

**-b** , **--number-nonblank**
: number nonempty output lines

**-e**
: equivalent to **-vE**

**-E** , **--show-ends**
: display $ at end of each line

**-n** , **--number**
: number all output lines

**-s** , **--squeeze-blank**
: suppress repeated empty output lines

**-t**
: equivalent to **-vT**

**-T** , **--show-tabs**
: display TAB characters as ^I

**-u**
: (ignored)

**-v** , **--show-nonprinting**
: use ^ and M- notation, except for LFD and TAB

**--help**
: display this help and exit

**--version**
: output version information and exit

With no FILE, or when FILE is -, read standard input.

## Examples

cat f - g
: Output f's contents, then standard input, then g's contents.

cat
: Copy standard input to standard output.

## Author

Written by Torbjorn Granlund and Richard M. Stallman.

## Reporting Bugs

Report cat bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report cat translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **cat** is maintained as a Texinfo manual. If the **info** and **cat** programs are properly installed at your site, the command

**info coreutils aqcat invocationaq**

should give you access to the complete manual.

## Referenced By

**[catdoc](https://linux.die.net/man/1/catdoc)** (1), **[catppt](https://linux.die.net/man/1/catppt)** (1), **[catspeech](https://linux.die.net/man/1/catspeech)** (1), **[console](https://linux.die.net/man/1/console)** (1), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[devio](https://linux.die.net/man/1/devio)** (1), **[fetchlog](https://linux.die.net/man/1/fetchlog)** (1), **[foomatic-rip](https://linux.die.net/man/1/foomatic-rip)** (1), **[groffer](https://linux.die.net/man/1/groffer)** (1), **[iftab](https://linux.die.net/man/5/iftab)** (5), **[kcc](https://linux.die.net/man/1/kcc)** (1), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[memcat](https://linux.die.net/man/1/memcat)** (1), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[nc](https://linux.die.net/man/1/nc)** (1), **[oggz-merge](https://linux.die.net/man/1/oggz-merge)** (1), **[perltie](https://linux.die.net/man/1/perltie)** (1), **[pmlogrewrite](https://linux.die.net/man/1/pmlogrewrite)** (1), **[proc](https://linux.die.net/man/5/proc)** (5), **[pv](https://linux.die.net/man/1/pv)** (1), **[rfcat](https://linux.die.net/man/1/rfcat)** (1), **[srec_examples](https://linux.die.net/man/1/srec_examples)** (1), **[tpipe](https://linux.die.net/man/1/tpipe)** (1), **[ul](https://linux.die.net/man/1/ul)** (1), **[xls2csv](https://linux.die.net/man/1/xls2csv)** (1), **[xmessage](https://linux.die.net/man/1/xmessage)** (1), **[xz](https://linux.die.net/man/1/xz)** (1)
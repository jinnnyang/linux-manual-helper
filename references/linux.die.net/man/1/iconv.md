---
title: iconv(1) - Linux man page
source: "https://linux.die.net/man/1/iconv"
---

# iconv(1) - Linux man page

## Name

iconv - Convert encoding of given files from one encoding to another

## Synopsis

iconv **-f** *encoding* **-t** *encoding inputfile*

## Description

The **iconv** program converts the encoding of characters in *inputfile* from one coded character set to another. The result is written to standard output unless otherwise specified by the **--output** option.

**--from-code** , **-f** *encoding*

Convert characters from *encoding*

**--to-code** , **-t** *encoding*

Convert characters to *encoding*

**--list**

List known coded character sets

**--output** , **-o** *file*

Specify output file (instead of stdout)

**--verbose**

Print progress information.

## Examples

Following examples convert from code set ISO88592 "input.txt" to UTF8 code set or ASCII and stores the result as "output.txt".

**iconv -f ISO88592 -t UTF8 < input.txt > output.txt**

**iconv -f ISO88592 -t ASCII//TRANSLIT < input.txt > output.txt**

## Author

iconv is written by Ulrich Drepper as part of the GNU C Library.

This man page is written by Joel Klecker <[espy@debian.org](mailto:espy@debian.org)>, for the Debian GNU/Linux system.

## Referenced By

**[applevolumes.default](https://linux.die.net/man/5/applevolumes.default)** (5), **[dasher](https://linux.die.net/man/1/dasher)** (1), **[db2x_docbook2man](https://linux.die.net/man/1/db2x_docbook2man)** (1), **[db2x_docbook2texi](https://linux.die.net/man/1/db2x_docbook2texi)** (1), **[db2x_manxml](https://linux.die.net/man/1/db2x_manxml)** (1), **[db2x_texixml](https://linux.die.net/man/1/db2x_texixml)** (1), **[dictl](https://linux.die.net/man/1/dictl)** (1), **[enconv](https://linux.die.net/man/1/enconv)** (1), **[hivexregedit](https://linux.die.net/man/1/hivexregedit)** (1), **[hspell](https://linux.die.net/man/1/hspell)** (1), **[iconv_open](https://linux.die.net/man/3/iconv_open)** (3), **[intltool-merge](https://linux.die.net/man/8/intltool-merge)** (8), **[muttrc](https://linux.die.net/man/5/muttrc)** (5), **[perlebcdic](https://linux.die.net/man/1/perlebcdic)** (1), **[piconv](https://linux.die.net/man/1/piconv)** (1), **[uconv](https://linux.die.net/man/1/uconv)** (1), **[ujconv](https://linux.die.net/man/1/ujconv)** (1), **[uniconv](https://linux.die.net/man/1/uniconv)** (1), **[yaz-iconv](https://linux.die.net/man/1/yaz-iconv)** (1)
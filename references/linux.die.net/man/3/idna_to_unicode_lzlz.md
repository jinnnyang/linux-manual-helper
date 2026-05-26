---
title: "idna_to_unicode_lzlz(3): API function - Linux man page"
source: "https://linux.die.net/man/3/idna_to_unicode_lzlz"
---

# idna_to_unicode_lzlz(3) - Linux man page

## Name

idna_to_unicode_lzlz - API function

## Synopsis

**#include <idna.h>**

**int idna_to_unicode_lzlz(const char *** *input* **, char **** *output* **, int** *flags* **);**

## Arguments

const char * input
: zero-terminated string encoded in the current locale's character set.

char ** output
: pointer to newly allocated output string encoded in the current locale's character set.

int flags
: an **Idna_flags** value, e.g., **IDNA_ALLOW_UNASSIGNED** or **IDNA_USE_STD3_ASCII_RULES** .

## Description

Convert possibly ACE encoded domain name in the locale's character set into a string encoded in the current locale's character set. The domain name may contain several labels, separated by dots. The output buffer must be deallocated by the caller.

## Return Value

Returns **IDNA_SUCCESS** on success, or error code.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
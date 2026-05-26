---
title: "stringprep_utf8_to_unichar(3): API function - Linux man page"
source: "https://linux.die.net/man/3/stringprep_utf8_to_unichar"
---

# stringprep_utf8_to_unichar(3) - Linux man page

## Name

stringprep_utf8_to_unichar - API function

## Synopsis

**#include <stringprep.h>**

**uint32_t stringprep_utf8_to_unichar(const char *** *p* **);**

## Arguments

const char * p
: a pointer to Unicode character encoded as UTF-8

## Description

Converts a sequence of bytes encoded as UTF-8 to a Unicode character. If *p* does not point to a valid UTF-8 encoded character, results are undefined.

## Return Value

the resulting character.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
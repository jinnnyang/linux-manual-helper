---
title: "stringprep_utf8_to_locale(3): API function - Linux man page"
source: "https://linux.die.net/man/3/stringprep_utf8_to_locale"
---

# stringprep_utf8_to_locale(3) - Linux man page

## Name

stringprep_utf8_to_locale - API function

## Synopsis

**#include <stringprep.h>**

**char * stringprep_utf8_to_locale(const char *** *str* **);**

## Arguments

const char * str
: input zero terminated string.

## Description

Convert string encoded in UTF-8 into the locale's character set by using **stringprep_convert()** .

## Return Value

Returns newly allocated zero-terminated string which is *str* transcoded into the locale's character set.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
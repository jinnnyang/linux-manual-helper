---
title: "stringprep_unichar_to_utf8(3): API function - Linux man page"
source: "https://linux.die.net/man/3/stringprep_unichar_to_utf8"
---

# stringprep_unichar_to_utf8(3) - Linux man page

## Name

stringprep_unichar_to_utf8 - API function

## Synopsis

**#include <stringprep.h>**

**int stringprep_unichar_to_utf8(uint32_t** *c* **, char *** *outbuf* **);**

## Arguments

uint32_t c
: a ISO10646 character code

char * outbuf
: output buffer, must have at least 6 bytes of space. If **NULL** , the length will be computed and returned and nothing will be written to *outbuf* .

## Description

Converts a single character to UTF-8.

## Return Value

number of bytes written.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
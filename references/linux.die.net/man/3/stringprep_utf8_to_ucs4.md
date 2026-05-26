---
title: "stringprep_utf8_to_ucs4(3): API function - Linux man page"
source: "https://linux.die.net/man/3/stringprep_utf8_to_ucs4"
---

# stringprep_utf8_to_ucs4(3) - Linux man page

## Name

stringprep_utf8_to_ucs4 - API function

## Synopsis

**#include <stringprep.h>**

**uint32_t * stringprep_utf8_to_ucs4(const char *** *str* **, ssize_t** *len* **, size_t *** *items_written* **);**

## Arguments

const char * str
: a UTF-8 encoded string

ssize_t len
: the maximum length of *str* to use. If *len* < 0, then the string is nul-terminated.

size_t * items_written
: location to store the number of characters in the result, or **NULL** .

## Description

Convert a string from UTF-8 to a 32-bit fixed width representation as UCS-4, assuming valid UTF-8 input. This function does no error checking on the input.

## Return Value

a pointer to a newly allocated UCS-4 string. This value must be deallocated by the caller.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
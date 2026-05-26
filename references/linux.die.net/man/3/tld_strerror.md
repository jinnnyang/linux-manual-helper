---
title: "tld_strerror(3): API function - Linux man page"
source: "https://linux.die.net/man/3/tld_strerror"
---

# tld_strerror(3) - Linux man page

## Name

tld_strerror - API function

## Synopsis

**#include <tld.h>**

**const char * tld_strerror(Tld_rc** *rc* **);**

## Arguments

Tld_rc rc
: tld return code

## Description

Convert a return code integer to a text string. This string can be used to output a diagnostic message to the user.

## Tld_success

Successful operation. This value is guaranteed to always be zero, the remaining ones are only guaranteed to hold non-zero values, for logical comparison purposes.

## Tld_invalid

Invalid character found.

## Tld_nodata

No input data was provided.

## Tld_malloc_error

Error during memory allocation.

## Tld_iconv_error

Error during iconv string conversion.

## Tld_no_tld

No top-level domain found in domain string.

## Return Value

Returns a pointer to a statically allocated string containing a description of the error with the return code *rc* .

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
---
title: "tld_check_4t(3): API function - Linux man page"
source: "https://linux.die.net/man/3/tld_check_4t"
---

# tld_check_4t(3) - Linux man page

## Name

tld_check_4t - API function

## Synopsis

**#include <tld.h>**

**int tld_check_4t(const uint32_t *** *in* **, size_t** *inlen* **, size_t *** *errpos* **, const Tld_table *** *tld* **);**

## Arguments

const uint32_t * in
: Array of unicode code points to process. Does not need to be zero terminated.

size_t inlen
: Number of unicode code points.

size_t * errpos
: Position of offending character is returned here.

const Tld_table * tld
: A **Tld_table** data structure representing the restrictions for which the input should be tested.

## Description

Test each of the code points in *in* for whether or not they are allowed by the data structure in *tld* , return the position of the first character for which this is not the case in *errpos* .

## Return Value

Returns the **Tld_rc** value **TLD_SUCCESS** if all code points are valid or when *tld* is null, **TLD_INVALID** if a character is not allowed, or additional error codes on general failure conditions.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
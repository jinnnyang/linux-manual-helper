---
title: "stringprep_check_version(3): API function - Linux man page"
source: "https://linux.die.net/man/3/stringprep_check_version"
---

# stringprep_check_version(3) - Linux man page

## Name

stringprep_check_version - API function

## Synopsis

**#include <stringprep.h>**

**const char * stringprep_check_version(const char *** *req_version* **);**

## Arguments

const char * req_version
: Required version number, or NULL.

## Description

Check that the version of the library is at minimum the requested one and return the version string; return NULL if the condition is not satisfied. If a NULL is passed to this function, no check is done, but the version string is simply returned.

See **STRINGPREP_VERSION** for a suitable *req_version* string.

## Return Value

Version string of run-time library, or NULL if the run-time library does not meet the required version number.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
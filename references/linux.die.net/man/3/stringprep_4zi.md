---
title: "stringprep_4zi(3): API function - Linux man page"
source: "https://linux.die.net/man/3/stringprep_4zi"
---

# stringprep_4zi(3) - Linux man page

## Name

stringprep_4zi - API function

## Synopsis

**#include <stringprep.h>**

**int stringprep_4zi(uint32_t *** *ucs4* **, size_t** *maxucs4len* **, Stringprep_profile_flags** *flags* **, const Stringprep_profile *** *profile* **);**

## Arguments

uint32_t * ucs4
: input/output array with zero terminated string to prepare.

size_t maxucs4len
: maximum length of input/output array.

Stringprep_profile_flags flags
: a **Stringprep_profile_flags** value, or 0.

const Stringprep_profile * profile
: pointer to **Stringprep_profile** to use.

## Description

Prepare the input zero terminated UCS-4 string according to the stringprep profile, and write back the result to the input string.

Since the stringprep operation can expand the string, *maxucs4len* indicate how large the buffer holding the string is. This function will not read or write to code points outside that size.

The *flags* are one of **Stringprep_profile_flags** values, or 0.

The *profile* contain the **Stringprep_profile** instructions to perform. Your application can define new profiles, possibly re-using the generic stringprep tables that always will be part of the library, or use one of the currently supported profiles.

## Return Value

Returns **STRINGPREP_OK** iff successful, or an **Stringprep_rc** error code.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.
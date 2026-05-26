---
title: "stringprep(3): API function - Linux man page"
source: "https://linux.die.net/man/3/stringprep"
---

# stringprep(3) - Linux man page

## Name

stringprep - API function

## Synopsis

**#include <stringprep.h>**

**int stringprep(char *** *in* **, size_t** *maxlen* **, Stringprep_profile_flags** *flags* **, const Stringprep_profile *** *profile* **);**

## Arguments

char * in
: input/ouput array with string to prepare.

size_t maxlen
: maximum length of input/output array.

Stringprep_profile_flags flags
: a **Stringprep_profile_flags** value, or 0.

const Stringprep_profile * profile
: pointer to **Stringprep_profile** to use.

## Description

Prepare the input zero terminated UTF-8 string according to the stringprep profile, and write back the result to the input string.

Note that you must convert strings entered in the systems locale into UTF-8 before using this function, see **stringprep_locale_to_utf8()** .

Since the stringprep operation can expand the string, *maxlen* indicate how large the buffer holding the string is. This function will not read or write to characters outside that size.

The *flags* are one of **Stringprep_profile_flags** values, or 0.

The *profile* contain the **Stringprep_profile** instructions to perform. Your application can define new profiles, possibly re-using the generic stringprep tables that always will be part of the library, or use one of the currently supported profiles.

## Return Value

Returns **STRINGPREP_OK** iff successful, or an error code.

## Reporting Bugs

Report bugs to <[bug-libidn@gnu.org](mailto:bug-libidn@gnu.org)>. GNU Libidn home page: [http://www.gnu.org/software/libidn/](http://www.gnu.org/software/libidn/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010 Simon Josefsson.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libidn** is maintained as a Texinfo manual. If the **info** and **libidn** programs are properly installed at your site, the command

**info libidn**

should give you access to the complete manual.